"""Íconos de acción en Chromium: tamaño, fila, área táctil, temas, teclado y deshabilitado."""
from pathlib import Path

import pytest

sync_api = pytest.importorskip("playwright.sync_api")
DIST = Path(__file__).resolve().parents[2] / "dist" / "ui-kit.html"
pytestmark = pytest.mark.skipif(not DIST.exists(), reason="falta dist/ui-kit.html")
PRODUCTS = ("gelectric", "gema", "geagro-cereales", "geagro-vid")


@pytest.fixture(scope="module")
def browser():
    with sync_api.sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception as exc:
            pytest.skip(f"Chromium no disponible: {exc}")
        yield browser
        browser.close()


def open_page(browser, width, theme="light"):
    page = browser.new_page(viewport={"width": width, "height": 900})
    page.route("https://**/*", lambda route: route.abort())
    page.goto(DIST.as_uri() + "#iconos-de-accion")
    page.evaluate(f"GN.setTheme('{theme}')")
    page.add_style_tag(content=".gn-btn { transition: none !important; }")
    return page


INSIDE = """() => {
  const out = [];
  document.querySelectorAll('#iconos-de-accion-clientes tbody tr, #iconos-de-accion-ordenes tbody tr').forEach(tr => {
    const t = tr.getBoundingClientRect();
    tr.querySelectorAll('.gn-btn--icon-soft').forEach(b => {
      const r = b.getBoundingClientRect();
      if (r.top < t.top - .5 || r.bottom > t.bottom + .5 || r.left < t.left - .5 || r.right > t.right + .5) out.push(b.getAttribute('aria-label'));
    });
  });
  return out;
}"""


@pytest.mark.parametrize("scale", ["compacta", "legible"])
@pytest.mark.parametrize("product", PRODUCTS)
def test_circulo_de_36_icono_de_20_y_dentro_de_la_fila(browser, product, scale):
    page = open_page(browser, 1440)
    page.locator(f'[data-kit-switch="{product}"]').click()
    page.get_by_label("Escala tipográfica").select_option(scale)
    sizes = page.locator("#iconos-de-accion-clientes .gn-btn--icon-soft").evaluate_all(
        "bs => [...new Set(bs.map(b => [b.offsetWidth, b.offsetHeight, getComputedStyle(b.querySelector('svg')).width, getComputedStyle(b).borderRadius].join()))]")
    assert sizes == ["36,36,20px,50%"]
    assert page.evaluate(INSIDE) == []
    # la columna de acciones entra completa (sin recorte) y en una sola línea
    tops = page.locator("#iconos-de-accion-clientes tbody tr:first-child .gn-btn--icon-soft").evaluate_all(
        "bs => [...new Set(bs.map(b => Math.round(b.getBoundingClientRect().top)))]")
    assert len(tops) == 1
    page.close()


def test_movil_area_tactil_de_44_y_sin_desborde(browser):
    page = open_page(browser, 390)
    page.locator("#iconos-de-accion-clientes .gn-row-summary__btn").first.click()
    btns = page.locator("#iconos-de-accion-clientes tr.is-open .gn-btn--icon-soft")
    assert btns.count() == 4
    hit = btns.first.evaluate("""b => { const r = b.getBoundingClientRect(), a = getComputedStyle(b, '::after');
        const inset = parseFloat(a.top); return [r.width, r.width - 2 * inset]; }""")
    assert hit == [36, 44]
    lefts = btns.evaluate_all("bs => bs.map(b => b.getBoundingClientRect().left)")
    assert all(b - a >= 44 for a, b in zip(lefts, lefts[1:]))  # las áreas táctiles no se pisan
    assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth")
    page.close()


@pytest.mark.parametrize("theme,mix,hover", [("light", "0.12", "0.18"), ("dark", "0.16", "0.24")])
def test_fondo_transparente_e_icono_opaco_en_cada_tema(browser, theme, mix, hover):
    page = open_page(browser, 1440, theme)
    btn = page.locator("#iconos-de-accion-clientes .gn-btn--icon-soft").first
    page.mouse.move(0, 0)
    bg = btn.evaluate("b => getComputedStyle(b).backgroundColor")
    color = btn.evaluate("b => getComputedStyle(b).color")
    assert bg.endswith(f"/ {mix})") and "/" not in color and btn.evaluate("b => getComputedStyle(b).opacity") == "1"
    btn.hover()
    assert btn.evaluate("b => getComputedStyle(b).backgroundColor").endswith(f"/ {hover})")
    page.close()


def test_teclado_foco_tooltip_y_deshabilitado(browser):
    page = open_page(browser, 1440)
    first = page.locator("#iconos-de-accion-ordenes .gn-btn--icon-soft").first
    first.focus()
    labels = []
    for _ in range(3):
        labels.append(page.evaluate("document.activeElement.getAttribute('aria-label')"))
        assert page.evaluate("getComputedStyle(document.activeElement).outlineStyle") == "solid"
        page.keyboard.press("Tab")
    assert labels == ["Editar: OT-2026-0412", "Abrir PDF: OT-2026-0412", "Iniciar: OT-2026-0412"]
    off = page.locator('#iconos-de-accion-clientes [aria-disabled="true"]').first
    off.focus()
    assert page.locator("#gn-tooltip").inner_text() == "Sin correo cargado"
    url = page.url
    page.keyboard.press("Enter")
    off.click(force=True)
    assert page.url == url and page.locator(".gn-toast").count() == 0
    page.close()


def test_sin_la_variante_gn_btn_icon_no_cambia(browser):
    page = open_page(browser, 1440)
    plain = page.evaluate("""() => {
      const b = [...document.querySelectorAll('.gn-btn--icon:not(.gn-btn--icon-soft)')].find(x => x.offsetParent);
      const s = getComputedStyle(b); return [s.borderRadius, s.backgroundColor];
    }""")
    assert plain[0] == "32px" and plain[1] in ("rgba(0, 0, 0, 0)", "transparent")
    page.close()
