"""Tablas 0.10.0rc2: la compacta y la editable de v0.10.0rc1 sin cambios, más selección, orden,
búsqueda, totales opcionales y las variantes gn-table--fit y gn-table--inline.

Ver docs/tablas.md. Lo existente (gn-table--responsive, gn-table--accordion, gn-table--compact,
gn-table--editable) debe quedar igual; lo nuevo solo actúa con clases nuevas y, donde toca una
propiedad que ya define otra regla, con más especificidad (no depende del orden de declaración).
"""
import re
from pathlib import Path

import pytest
from django.template import Context, Template
from django.test import Client, RequestFactory, override_settings

from geneos_ui.templatetags.geneos_ui import _sort_options

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "geneos_ui/static/geneos_ui/css/geneos-ui.css").read_text(encoding="utf-8")
JS = (ROOT / "geneos_ui/static/geneos_ui/js/geneos-ui.js").read_text(encoding="utf-8")
rf = RequestFactory()

OPT_IN = ("gn-table--fit", "gn-table--inline", "is-title", "gn-row-select", "gn-row-summary__end",
          "gn-row-summary__main", "is-selected", "gn-table__totals", "gn-sort-select", "gn-table-tools", "gn-table-empty")
MOBILE_START = "/* 0.10.0 · capacidades nuevas en pantallas angostas"


def render(tpl, request=None, **ctx):
    return Template("{% load geneos_ui %}" + tpl).render(Context({"request": request, **ctx}))


# ------------------------------------------------------------------ CSS

def test_bloque_responsive_y_acordeon_aprobado_sin_cambios():
    # v0.10.0rc1 agregó reglas al final del mismo bloque: todo lo de 0.9.0 sigue igual
    original = (ROOT / "tests/snapshots/tablas-0.9.0-responsive.css").read_text(encoding="utf-8").strip()
    assert original.endswith("}")
    assert original[:-1].rstrip() in CSS


def test_compacta_y_editable_de_rc1_sin_cambios():
    snap = (ROOT / "tests/snapshots/compacta-0.10.0rc1.css").read_text(encoding="utf-8")
    partes = [p.strip("\n") for p in snap.split("*/\n", 1)[1].split("/* --- */\n")]
    assert len(partes) == 3
    for parte in partes:
        assert parte in CSS


def _media_block(start):
    i = CSS.index(start)
    j = CSS.index("/* paginación */", i)
    return CSS[i:j]


# Cambios aprobados el 18/11/2026 que alcanzan también a las tablas existentes:
# área táctil de 44 px en los botones de fila (sin cambiar su tamaño visible).
APROBADOS_PARA_TODAS = (".gn-table--responsive td.is-actions .gn-btn--icon::after",
                        # corrección: en 0.9.0 las acciones de la fila abierta quedaban en bloque
                        ".gn-table--accordion:not(.gn-table--editable) tbody tr.is-open > td.is-actions:not(.gn-accordion-hide)")


def test_reglas_moviles_nuevas_son_opcionales():
    block = _media_block(MOBILE_START)
    body = re.sub(r"/\*.*?\*/", "", block[block.index("@media"):], flags=re.S)
    selectors = re.findall(r"^\s*([^{}@/][^{}]*)\{", body, flags=re.M)
    assert selectors
    for sel in selectors:
        for part in _split_args(sel):
            if part.strip() in APROBADOS_PARA_TODAS:
                continue
            assert any(tok in part for tok in OPT_IN), f"regla sin clase opcional: {part.strip()}"


def test_las_variantes_estan_definidas():
    for cls in (".gn-table--compact", ".gn-table--editable", ".gn-table--fit", ".gn-table--inline", "td.is-title",
                "td.gn-row-select", "tfoot.gn-table__totals"):
        assert cls in CSS


# ------------------------------------------------------------------ especificidad

def _split_args(s):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur); cur = ""
        else:
            cur += ch
    return out + [cur]


def specificity(sel):
    """(ids, clases/atributos/pseudoclases, elementos) de un selector simple de este CSS."""
    a = b = c = 0
    i = 0
    sel = sel.strip()
    while i < len(sel):
        ch = sel[i]
        if ch == ":" and sel[i:i + 2] == "::":
            j = i + 2
            while j < len(sel) and (sel[j].isalnum() or sel[j] == "-"):
                j += 1
            c += 1; i = j; continue
        if ch == ":":
            j = i + 1
            while j < len(sel) and (sel[j].isalnum() or sel[j] == "-"):
                j += 1
            name = sel[i + 1:j]
            if j < len(sel) and sel[j] == "(":
                depth, k = 0, j
                while True:
                    if sel[k] == "(":
                        depth += 1
                    elif sel[k] == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    k += 1
                inner = sel[j + 1:k]
                if name in ("is", "not", "has"):
                    sp = max(specificity(x) for x in _split_args(inner))
                    a, b, c = a + sp[0], b + sp[1], c + sp[2]
                elif name != "where":
                    b += 1
                i = k + 1; continue
            b += 1; i = j; continue
        if ch == ".":
            b += 1
            i += 1
            while i < len(sel) and (sel[i].isalnum() or sel[i] in "-_"):
                i += 1
            continue
        if ch == "[":
            b += 1; i = sel.index("]", i) + 1; continue
        if ch == "#":
            a += 1; i += 1; continue
        if ch.isalpha():
            c += 1
            while i < len(sel) and (sel[i].isalnum() or sel[i] == "-"):
                i += 1
            continue
        i += 1
    return (a, b, c)


def test_especificidad_basica():
    assert specificity(".gn-table--compact :is(th, td)") == (0, 1, 1)
    assert specificity(".gn-table:is(.gn-table--compact, .gn-table--editable) tfoot td") == (0, 2, 2)
    assert specificity("td:where(:not(.a, .b))") == (0, 0, 1)


# Cada par: (regla existente, regla nueva que toca la misma propiedad). La nueva tiene que ganar
# por especificidad, no por estar más abajo en el archivo.
SOLAPAMIENTOS = [
    (".gn-table--compact", ".gn-table.gn-table--compact.gn-table--fit"),
    (".gn-table.gn-table--compact.gn-table--fit td:where(:not(.is-actions, .gn-row-summary, .gn-row-select, :has(input, select, textarea, button, .gn-dropdown)))",
     ".gn-table.gn-table--compact.gn-table--fit.gn-table--responsive td"),
    (".gn-table--compact :is(th, td)", ".gn-table th.gn-row-select"),
    (".gn-table th.gn-row-select", ".gn-table.gn-table--compact th.gn-row-select"),
    (".gn-table:is(.gn-table--compact, .gn-table--editable) tfoot td", ".gn-table tfoot.gn-table__totals > tr > :is(td, th)"),
    (".gn-table th", ".gn-table tfoot.gn-table__totals > tr > th"),
    (".gn-table tbody tr:hover td", '.gn-table tbody tr.is-selected:not(:focus-within, [data-gn-row-state]) > td'),
    (".gn-table--compact :is(th, td)", ".gn-table tbody tr.gn-table-empty > td"),
    (".gn-sort-select", ".gn-sort-select.gn-sort-select--always"),
    (".gn-table--responsive:is(.gn-table--compact, .gn-table--editable) tfoot td", ".gn-table.gn-table--responsive tfoot.gn-table__totals > tr > :is(td, th)"),
    (".gn-table--responsive td", ".gn-table--responsive.gn-table--inline td:not(:has(input, select, textarea))"),
    (".gn-table--responsive td::before", ".gn-table--responsive.gn-table--inline td:not(:has(input, select, textarea))::before"),
    (".gn-row-summary__btn", ".gn-table--inline.gn-table--accordion .gn-row-summary__btn"),
    (".gn-table--accordion td:not(.gn-row-summary)", ".gn-table--inline.gn-table--accordion tbody td:not(.gn-row-summary):not(.gn-row-select)"),
    (".gn-table--accordion tr.is-open td.is-actions", ".gn-table--accordion:not(.gn-table--editable) tbody tr.is-open > td.is-actions:not(.gn-accordion-hide)"),
    (".gn-table--responsive td.is-actions", ".gn-table--responsive.gn-table--inline:not(.gn-table--accordion) tbody td.is-actions"),
    (".gn-table--accordion tbody tr:has(> td.gn-row-select) > td", ".gn-table--accordion tbody tr:has(> td.gn-row-select) > td.gn-row-select"),
    (".gn-table--accordion tbody tr:has(> td.gn-row-select) > td", ".gn-table--accordion tbody tr:has(> td.gn-row-select) > td.gn-row-summary"),
    (".gn-table--accordion td:not(.gn-row-summary)", ".gn-table--accordion tbody tr:has(> td.gn-row-select) > td.gn-row-select"),
    ('.gn-table tbody tr.is-selected:not(:focus-within, [data-gn-row-state]) > td', '.gn-table.gn-table--responsive tbody tr.is-selected:not(:focus-within, [data-gn-row-state]) > td'),
    (".gn-table--editable tbody tr:is(:focus-within, [data-gn-row-state=\"editing\"]) > td", '.gn-table tbody tr.is-selected:not(:focus-within, [data-gn-row-state]) > td'),
]


@pytest.mark.parametrize("existente,nueva", SOLAPAMIENTOS)
def test_las_reglas_nuevas_no_dependen_del_orden(existente, nueva):
    assert existente in CSS and nueva in CSS, (existente, nueva)
    assert specificity(nueva) > specificity(existente), (specificity(existente), specificity(nueva))


def test_casilla_de_seleccion_de_44_px_en_movil():
    block = _media_block(MOBILE_START)
    assert re.search(r"\.gn-row-select__hit \{ min-width: 44px; min-height: 44px; \}", block)


# ------------------------------------------------------------------ JS

def test_js_expone_orden_busqueda_y_seleccion():
    for name in ("function sortTable", "function filterTable", "function syncSelection", "data-gn-sort-select",
                 "data-gn-select-all", "data-gn-select-count", "data-gn-select-action", "data-gn-table-search",
                 '"gn:selection"', "window.GN.sortTable", "window.GN.filterTable", "window.GN.syncSelection"):
        assert name in JS, name


def test_js_conserva_el_desfase_de_la_celda_resumen():
    assert 'classList.contains("gn-row-summary")' in JS


def test_js_tipos_de_orden():
    assert 'type === "date"' in JS and 'type === "number"' in JS


# ------------------------------------------------------------------ gn_sort_select

def test_sort_options():
    assert _sort_options("nombre=Nombre|-fecha=Más recientes| x |vacio=") == [
        ("nombre", "Nombre"), ("-fecha", "Más recientes"), ("x", "x"), ("vacio", "vacio")]


def test_gn_sort_select_servidor_conserva_filtros_y_vuelve_a_la_pagina_1():
    req = rf.get("/socios/", {"q": "pérez", "estado": ["activo", "moroso"], "page": "4", "o": "-fecha", "page_size": "50"})
    html = render('{% gn_sort_select "nombre=Nombre|-fecha=Más recientes" %}', req)
    assert '<form method="get" class="gn-sort-select">' in html
    assert 'name="o"' in html and 'data-gn-sort-select="server"' in html
    assert '<option value="-fecha" selected>Más recientes</option>' in html
    hidden = dict(re.findall(r'<input type="hidden" name="([^"]+)" value="([^"]*)">', html))
    assert set(hidden) == {"q", "estado", "page_size"}
    assert html.count('name="estado"') == 2
    assert 'name="page"' not in html and 'name="o" value' not in html
    assert "<noscript>" in html


def test_gn_sort_select_sin_orden_actual_muestra_la_etiqueta():
    html = render('{% gn_sort_select "nombre=Nombre" label="Ordenar" %}', rf.get("/"))
    assert '<option value="" selected>Ordenar…</option>' in html


def test_gn_sort_select_escapa_textos():
    html = render('{% gn_sort_select spec %}', rf.get("/", {"x": '"><script>'}), spec='a=<b>')
    assert "<b>" not in html and "<script>" not in html


def test_gn_sort_select_navegador():
    html = render('{% gn_sort_select "-fecha=Más recientes" table="cobros" always=True %}', rf.get("/", {"o": "x"}))
    assert html.startswith('<div class="gn-sort-select gn-sort-select--always">')
    assert 'data-gn-sort-select="cobros"' in html and "<form" not in html
    assert '<option value="" selected disabled>Ordenar por…</option>' in html
    assert 'id="gn-sort-cobros"' in html and 'for="gn-sort-cobros"' in html


# ------------------------------------------------------------------ catálogo

@pytest.fixture(scope="module")
def catalog_html():
    with override_settings(DEBUG=True):
        return Client().get("/?static=1").content.decode()


def test_catalogo_muestra_las_variantes(catalog_html):
    sec = catalog_html[catalog_html.index('id="tablas-variantes"'):]
    sec = sec[:sec.index("</section>")]
    assert 'class="gn-table gn-table--responsive" id="kit-tv-std"' in sec
    assert 'class="gn-table gn-table--compact gn-table--responsive" id="kit-tv-cmp"' in sec
    assert 'class="gn-table gn-table--responsive gn-table--accordion" id="kit-tv-acc"' in sec
    assert 'class="gn-table gn-table--compact gn-table--fit gn-table--inline gn-table--responsive gn-table--accordion" id="kit-tv-cac"' in sec
    assert 'class="gn-table gn-table--compact gn-table--fit gn-table--inline gn-table--responsive" id="kit-tv-fit"' in sec
    assert sec.count('data-gn-sort="client"') == 5
    assert sec.count("data-gn-sort-select=") == 5
    assert sec.count('<tfoot class="gn-table__totals">') == 3
    # la compacta de ancho fijo define sus anchos en el encabezado
    cmp_ = sec[sec.index('id="kit-tv-cmp"'):]
    assert 'class="is-actions" style="width:88px"' in cmp_[:cmp_.index("</thead>")]


def test_catalogo_conserva_las_tablas_de_gestion_de_rc1(catalog_html):
    assert 'id="tablas-de-gestion"' in catalog_html
    assert 'class="gn-table gn-table--compact gn-table--editable gn-table--responsive gn-table--accordion" data-kit-editable-table' in catalog_html


def test_catalogo_misma_cantidad_de_columnas_en_cada_fila(catalog_html):
    sec = catalog_html[catalog_html.index('id="tablas-variantes"'):]
    sec = sec[:sec.index("</section>")]
    for table in re.findall(r"<table.*?</table>", sec, flags=re.S):
        head = len(re.findall(r"<th\b", table.split("</thead>")[0]))
        body = table.split("<tbody>")[1].split("</tbody>")[0]
        for tr in re.findall(r"<tr>(.*?)</tr>", body, flags=re.S):
            tds = re.findall(r"<td\b([^>]*)>", tr)
            cols = sum(1 for a in tds if "gn-row-summary" not in a)
            assert cols == head
        foot = table.split("<tfoot")[1] if "<tfoot" in table else ""
        if foot:
            tags = re.findall(r"<t[dh]\b([^>]*)>", foot)
            spans = sum(int((re.search(r'colspan="(\d+)"', a) or [None, 1])[1]) for a in tags)
            assert spans == head


def test_documentacion_de_variantes():
    doc = (ROOT / "docs/tablas.md").read_text(encoding="utf-8")
    for s in ("gn-table--compact", "gn-table--editable", "gn-table--fit", "gn-table--inline", "Cómo elegir",
              "Árbol rápido", "gn_sort_select", "data-gn-select-all", "data-gn-table-search", "gn-table__totals",
              "--gn-table-fit-max", "Compatibilidad"):
        assert s in doc
    assert "tablas.md" in (ROOT / "docs/componentes.md").read_text(encoding="utf-8")


def test_acciones_de_fila_con_iconos_de_20_px_y_area_de_44():
    assert ".gn-table td.is-actions > .gn-btn--icon .gn-icon," in CSS
    assert ".gn-table td.is-actions > .gn-dropdown > .gn-btn--icon .gn-icon { width: 20px; height: 20px; }" in CSS
    block = _media_block(MOBILE_START)
    assert "width: 44px; height: 44px; transform: translate(-50%, -50%)" in block


def test_el_resumen_se_ve_completo_al_abrir():
    block = _media_block(MOBILE_START)
    assert re.search(r"\.gn-table--inline\.gn-table--accordion tr\.is-open \.gn-row-summary__title,\s*\.gn-table--inline\.gn-table--accordion tr\.is-open \.gn-row-summary__meta \{ white-space: normal;", block)
