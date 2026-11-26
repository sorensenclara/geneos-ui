"""Íconos de acción: catálogo, sprite, tokens, tag gn_action y sección del catálogo."""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
from django.template import Context, Template, TemplateSyntaxError
from django.test import Client, override_settings

from geneos_ui import action_icons

ROOT = Path(__file__).resolve().parent.parent
SPRITES = [ROOT / "geneos_ui/templates/geneos_ui/components/icon_sprite.html", ROOT / "geneos_ui/static/geneos_ui/icons/sprite.svg"]
TOKENS = (ROOT / "geneos_ui/static/geneos_ui/css/tokens.css").read_text(encoding="utf-8")
CSS = (ROOT / "geneos_ui/static/geneos_ui/css/geneos-ui.css").read_text(encoding="utf-8")
SVG_NS = "{http://www.w3.org/2000/svg}"

# Las acciones que pidió el catálogo (nombre → clave de gn_icon).
EXPECTED_COUNTS = {"consultar": 16, "editar": 15, "comunicar": 10, "documentos": 16, "flujos": 19}


def symbols(path):
    text = path.read_text(encoding="utf-8")
    body = text[text.index("<svg"):]
    root = ET.fromstring(body)  # el sprite completo es XML válido
    return {s.get("id"): s for s in root.iter(f"{SVG_NS}symbol")}


def render(tpl, **ctx):
    return Template("{% load geneos_ui %}" + tpl).render(Context(ctx))


def test_categorias_y_cantidad_de_acciones():
    counts = {cat: len(rows) for cat, _t, rows in action_icons.CATEGORIES}
    assert counts == EXPECTED_COUNTS
    assert len(action_icons.ACTIONS) == sum(EXPECTED_COUNTS.values()) == 76
    assert all(a["tone"] in action_icons.TONES for a in action_icons.ACTIONS.values())


@pytest.mark.parametrize("sprite", SPRITES, ids=["template", "static"])
def test_cada_clave_resuelve_a_un_svg_valido(sprite):
    syms = symbols(sprite)
    for a in action_icons.ACTIONS.values():
        s = syms.get(a["icon"])
        assert s is not None, f"{a['label']}: falta {a['icon']}"
        assert s.get("viewBox") == "0 0 24 24"
        assert len(list(s)) > 0, a["icon"]
    assert "i-chevup" in syms  # Expandir o contraer usa los dos chevrons


def test_los_dos_sprites_tienen_los_mismos_simbolos_de_accion():
    a, b = (symbols(p) for p in SPRITES)
    for icon in {x["icon"] for x in action_icons.ACTIONS.values()}:
        assert ET.tostring(a[icon]) == ET.tostring(b[icon]), icon


def test_nombres_publicos_anteriores_siguen_disponibles():
    syms = symbols(SPRITES[0])
    for old in "i-edit i-trash i-eye i-more i-download i-upload i-file i-file-out i-mail i-check".split():
        assert old in syms


def test_reutilizados_existian_y_nuevos_no_duplican_ids():
    syms = symbols(SPRITES[0])
    assert action_icons.REUSED <= set(syms)
    assert len(re.findall(r'<symbol id="', SPRITES[0].read_text())) == len(syms)


def _hex(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def _lum(c):
    f = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4  # noqa: E731
    r, g, b = map(f, c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _ratio(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _mix(c, base, p):
    return [x * p + y * (1 - p) for x, y in zip(c, base)]


def test_tokens_coinciden_con_los_valores_de_referencia():
    light, dark = TOKENS.split(":root[data-gn-theme=\"dark\"]", 1)
    for k, (lv, dv) in action_icons.TONE_VALUES.items():
        assert f"--gn-tone-{k}: {lv};" in light, k
        assert f"--gn-tone-{k}: {dv};" in dark, k


@pytest.mark.parametrize("tone", list(action_icons.TONE_VALUES))
def test_contraste_del_icono_sobre_su_fondo(tone):
    lv, dv = action_icons.TONE_VALUES[tone]
    # claro: fondo al 12 % (reposo) y 18 % (hover) sobre blanco y superficies de tabla
    for base in ("#ffffff", "#f7f7f8", "#eeeef0"):
        for p in (0.12, 0.18):
            assert _ratio(_hex(lv), _mix(_hex(lv), _hex(base), p)) >= 3, (tone, base, p)
    assert _ratio(_hex(lv), _mix(_hex(lv), _hex("#ffffff"), 0.12)) >= 4.5
    # oscuro: 16 % y 24 % sobre las superficies oscuras
    for base in ("#171717", "#1c1c1c", "#242424"):
        for p in (0.16, 0.24):
            assert _ratio(_hex(dv), _mix(_hex(dv), _hex(base), p)) >= 4.5, (tone, base, p)


def test_estilo_nuevo_solo_con_la_variante():
    start = CSS.rindex("/*", 0, CSS.index("Botón circular de acción con fondo suave"))
    block = CSS[start:CSS.index("/* acciones de fila con botones circulares */")]
    block = re.sub(r"(?s)/\*.*?\*/", "", block)
    for sel in re.findall(r"([^;{}]+)\{", block):
        if sel.strip().startswith("@"):
            continue
        for part in re.split(r",(?![^()]*\))", sel):
            assert "icon-soft" in part or "gn-btn--tone-" in part, part


def test_gn_action_enlace_boton_y_deshabilitado():
    link = render('{% gn_action "editar" href="/c/1/" name="Matafuegos Sur" %}')
    assert link.startswith("<a ") and 'href="/c/1/"' in link
    assert "gn-btn gn-btn--icon gn-btn--sm gn-btn--icon-soft gn-btn--tone-blue" in link
    assert 'aria-label="Editar: Matafuegos Sur"' in link and 'data-gn-tooltip="Editar"' in link and "#i-pencil" in link

    btn = render('{% gn_action "eliminar" name="X" data_gn_modal_open="confirmar" %}')
    assert btn.startswith('<button type="button"') and 'data-gn-modal-open="confirmar"' in btn and "gn-btn--tone-red" in btn

    off = render('{% gn_action "enviar-correo" name="X" disabled=True tooltip="Sin correo cargado" %}')
    assert 'aria-disabled="true"' in off and off.startswith("<button") and "<a " not in off
    assert 'aria-label="Enviar por correo: X. Sin correo cargado"' in off


def test_gn_action_con_icono_y_tono_propios_y_errores():
    html = render('{% gn_action icon="i-star" tone="amber" label="Favorito" %}')
    assert "gn-btn--tone-amber" in html and "#i-star" in html
    with pytest.raises(TemplateSyntaxError):
        render('{% gn_action "no-existe" %}')
    with pytest.raises(TemplateSyntaxError):
        render('{% gn_action "editar" tone="fucsia" %}')


@override_settings(DEBUG=True)
def test_catalogo_muestra_todas_las_acciones_y_los_ejemplos_de_gema():
    html = Client().get("/").content.decode()
    assert 'href="#iconos-de-accion"' in html and 'id="iconos-de-accion"' in html
    gallery = html[html.index('id="iconos-de-accion-galeria"'):html.index('id="iconos-de-accion-estados"')]
    for a in action_icons.ACTIONS.values():
        assert f'data-kit-action="{a["slug"]}"' in gallery, a["slug"]
        assert f"<code>{a['icon']}" in gallery
    clientes = html[html.index('id="iconos-de-accion-clientes"'):html.index('id="iconos-de-accion-ordenes"')]
    heads = re.findall(r'<th scope="col"[^>]*>([^<]+)</th>', clientes)
    assert heads == ["Código", "Cliente", "CUIT/CUIL", "Contacto", "Estado", "Acciones"]
    first_row = clientes[clientes.index("<tbody>"):clientes.index("</tr>", clientes.index("<tbody>"))]
    order = re.findall(r"#(i-pencil|i-file-pdf|i-mail-send|i-trash-can)\"", first_row)
    assert order == ["i-pencil", "i-file-pdf", "i-mail-send", "i-trash-can"]
    ordenes = html[html.index('id="iconos-de-accion-ordenes"'):html.index('id="iconos-de-accion-codigo"')]
    for icon in ("i-play", "i-check-circle", "i-printer", "i-cash-register"):
        assert f"#{icon}" in ordenes
