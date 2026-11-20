"""Variantes de tabla (0.10.0) en el navegador, sobre el catálogo construido.

Comprueba con Chromium real, en 1440, 768, 390 y 320 px y con la escala
legible de los productos: sin desplazamiento horizontal, alturas de fila,
áreas táctiles, orden por encabezado y por desplegable, búsqueda sin tildes,
selección (visibles, indeterminado, acciones, evento) y acordeón por teclado.
Se saltea si no está Playwright o falta dist/ui-kit.html (python tools/build_catalog.py).
"""
from pathlib import Path

import pytest

sync_api = pytest.importorskip("playwright.sync_api")
DIST = Path(__file__).resolve().parents[2] / "dist" / "ui-kit.html"
pytestmark = pytest.mark.skipif(not DIST.exists(), reason="falta dist/ui-kit.html")

IDS = ("kit-tv-std", "kit-tv-cmp", "kit-tv-acc", "kit-tv-cac", "kit-tv-fit")
CLIENTS = """(id) => [...document.getElementById(id).tBodies[0].rows]
  .filter(r => !r.hidden && !r.classList.contains('gn-table-empty'))
  .map(r => r.querySelector('td[data-th="Cliente"]').firstChild.textContent.trim())"""
HEIGHTS = """(id) => [...document.getElementById(id).tBodies[0].rows]
  .filter(r => !r.hidden && !r.classList.contains('gn-table-empty')).map(r => r.getBoundingClientRect().height)"""


@pytest.fixture(scope="module")
def browser():
    with sync_api.sync_playwright() as pw:
        try:
            b = pw.chromium.launch()
        except Exception as exc:  # sin Chromium instalado
            pytest.skip(f"Chromium no disponible: {exc}")
        yield b
        b.close()


@pytest.fixture
def open_page(browser):
    pages = []

    def _open(width):
        ctx = browser.new_context(viewport={"width": width, "height": 900})
        page = ctx.new_page()
        page.errors = []
        page.on("pageerror", lambda e: page.errors.append(str(e)))
        page.goto(DIST.as_uri() + "#tablas-variantes")
        page.wait_for_function("() => !!window.GN")
        page.evaluate("() => document.documentElement.setAttribute('data-gn-type', 'legible')")
        pages.append(page)
        return page

    yield _open
    for p in pages:
        assert p.errors == []
        p.context.close()


@pytest.mark.parametrize("width", [1440, 768, 390, 320])
def test_sin_desplazamiento_horizontal(open_page, width):
    page = open_page(width)
    assert not page.evaluate("() => document.documentElement.scrollWidth > window.innerWidth")
    for tid in IDS:
        assert not page.evaluate("(id) => { const c = document.getElementById(id).closest('.gn-card'); return c.scrollWidth > c.clientWidth + 1; }", tid)


def test_alturas_de_fila(open_page):
    page = open_page(1440)
    assert max(page.evaluate(HEIGHTS, "kit-tv-cmp")) <= 44          # compacta en escritorio
    assert min(page.evaluate(HEIGHTS, "kit-tv-std")) >= 50          # estándar sin cambios
    for w in (390, 320):
        page = open_page(w)
        assert max(page.evaluate(HEIGHTS, "kit-tv-cac")) <= 64      # compacta + acordeón cerrada
        std, fit = page.evaluate(HEIGHTS, "kit-tv-std"), page.evaluate(HEIGHTS, "kit-tv-fit")
        assert sum(fit) < sum(std) * 0.6                             # inline ocupa mucho menos


@pytest.mark.parametrize("width", [390, 320])
def test_areas_tactiles_en_el_celular(open_page, width):
    page = open_page(width)
    small = page.evaluate("""() => [...document.querySelectorAll('#tablas-variantes tbody .gn-row-select__hit, #tablas-variantes tbody .is-actions .gn-btn, #tablas-variantes .gn-row-summary__btn')]
        .filter(e => e.offsetParent).map(e => e.getBoundingClientRect()).filter(b => Math.min(b.width, b.height) < 40).length""")
    assert small == 0


def test_orden_por_encabezado_con_fechas(open_page):
    page = open_page(1440)
    for tid in IDS:
        page.click(f'#{tid} th[data-gn-sort-key="fecha"] button')
        order = page.evaluate(CLIENTS, tid)
        assert order[0].startswith("Cooperativa") and order[-1].startswith("Ibáñez")
        assert page.get_attribute(f'#{tid} th[data-gn-sort-key="fecha"]', "aria-sort") == "ascending"
        assert page.input_value(f'select[data-gn-sort-select="{tid}"]') == "fecha"


def test_orden_por_desplegable_en_el_celular(open_page):
    page = open_page(390)
    for tid in IDS:
        page.select_option(f'select[data-gn-sort-select="{tid}"]', "-importe")
        order = page.evaluate(CLIENTS, tid)
        assert order[:2] == ["Cooperativa Los Álamos Ltda.", "Ferreyra Hnos. S.R.L."] and order[-1] == "Ibáñez, Rocío"
        assert page.get_attribute(f'#{tid} th[data-gn-sort-key="importe"]', "aria-sort") == "descending"


@pytest.mark.parametrize("width", [1440, 390])
def test_busqueda_y_seleccion(open_page, width):
    page = open_page(width)
    search = 'input[data-gn-table-search="kit-tv-cac"]'
    page.fill(search, "gomez")
    page.wait_for_timeout(250)
    assert page.evaluate(CLIENTS, "kit-tv-cac") == ["Gómez, Pablo Andrés"]
    page.fill(search, "zzzz")
    page.wait_for_timeout(250)
    assert page.is_visible("#kit-tv-cac tr.gn-table-empty")
    page.fill(search, "pendiente")
    page.wait_for_timeout(250)
    assert not page.is_enabled('[data-gn-select-action="kit-tv-cac"]')
    page.check('input[data-gn-select-all="kit-tv-cac"]')                 # solo las visibles
    assert page.text_content('[data-gn-select-count="kit-tv-cac"]') == "2 seleccionados"
    assert page.is_enabled('[data-gn-select-action="kit-tv-cac"]')
    page.fill(search, "")
    page.wait_for_timeout(250)
    assert page.evaluate("() => { const a = document.querySelector('[data-gn-select-all=\"kit-tv-cac\"]'); return [a.checked, a.indeterminate]; }") == [False, True]
    assert page.locator("#kit-tv-cac tr.is-selected").count() == 2
    page.evaluate("() => document.getElementById('kit-tv-cmp').addEventListener('gn:selection', e => window.__sel = e.detail)")
    page.locator("#kit-tv-cmp td.gn-row-select input").first.check()
    assert page.evaluate("() => window.__sel.count") == 1


def test_acordeon_con_seleccion_en_el_celular(open_page):
    page = open_page(390)
    rows = page.locator("#kit-tv-cac tbody tr:not(.gn-table-empty)")
    assert rows.nth(2).locator("td.gn-row-select input").is_visible()            # casilla con la fila cerrada
    hit = rows.nth(2).locator(".gn-row-select__hit").bounding_box()
    assert hit["width"] >= 44 and hit["height"] >= 44
    rows.nth(2).locator(".gn-row-select__hit").click()
    assert "is-open" not in (rows.nth(2).get_attribute("class") or "")          # marcar no abre la fila
    btn = rows.nth(0).locator(".gn-row-summary__btn")
    btn.focus()
    page.keyboard.press("Enter")
    assert btn.get_attribute("aria-expanded") == "true"
    assert rows.nth(0).locator("td.is-actions").is_visible()
    assert rows.nth(0).locator('td[data-th="Cliente"]').is_visible()


def test_tablas_existentes_sin_cambios_de_altura(open_page):
    """La tabla del catálogo con gn-table--accordion (0.9.0) mide lo mismo que antes en el celular."""
    page = open_page(390)
    h = page.evaluate("""() => [...document.querySelectorAll('#datos .gn-table--accordion')].find(t => t.offsetParent)
        .tBodies[0].rows[0].getBoundingClientRect().height""")
    assert 50 <= h <= 90


@pytest.mark.parametrize("width", [390, 320])
def test_lo_truncado_se_ve_completo_al_abrir(open_page, width):
    page = open_page(width)
    row = page.locator("#kit-tv-cac tbody tr:not(.gn-table-empty)").filter(has_text="Cooperativa").first
    title = row.locator(".gn-row-summary__title")
    cut = "e => e.scrollWidth > e.clientWidth + 1"
    assert title.evaluate(cut)                                   # cerrada: cortado con «…»
    row.locator(".gn-row-summary__btn").evaluate("e => e.click()")
    assert not title.evaluate(cut)                               # abierta: completo
    assert not row.locator(".gn-row-summary__meta").evaluate(cut)


@pytest.mark.parametrize("width", [1440, 390])
def test_iconos_de_acciones_de_20_px(open_page, width):
    page = open_page(width)
    sizes = page.evaluate("""() => [...document.querySelectorAll('#tablas-variantes td.is-actions .gn-btn--icon .gn-icon')]
        .filter(e => e.closest('tr').offsetParent && e.getBoundingClientRect().width).map(e => Math.round(e.getBoundingClientRect().width))""")
    assert sizes and set(sizes) == {20}


@pytest.mark.parametrize("width", [390, 320])
def test_area_tactil_de_44_px_en_acciones(open_page, width):
    page = open_page(width)
    page.evaluate("() => ['kit-tv-acc', 'kit-tv-cac'].forEach(id => document.querySelector('#' + id + ' .gn-row-summary__btn').click())")
    misses = page.evaluate("""() => {
      const out = [];
      document.querySelectorAll('#kit-tv-cmp tbody td.is-actions .gn-btn--icon, #kit-tv-acc tr.is-open td.is-actions .gn-btn--icon, #kit-tv-cac tr.is-open td.is-actions .gn-btn--icon').forEach(b => {
        b.scrollIntoView({block: 'center'});
        const r = b.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
        for (const [dx, dy] of [[-21, 0], [21, 0], [0, -21], [0, 21]]) {
          const hit = document.elementFromPoint(cx + dx, cy + dy);
          if (!hit || hit.closest('.gn-btn') !== b) out.push([b.getAttribute('aria-label'), dx, dy]);
        }
      });
      return out; }""")
    assert misses == []


OVERFLOW = """(sel) => [...document.querySelectorAll(sel)].filter(e => e.offsetParent)
  .filter(td => td.scrollWidth > td.clientWidth + 1).map(td => td.closest('table').id + ' ' + td.className)"""


def test_compacta_de_rc1_en_escritorio(open_page):
    page = open_page(1440)
    alturas = page.evaluate(HEIGHTS, "kit-tv-cmp")
    assert alturas and max(alturas) <= 37.5                          # filas de 36 px de v0.10.0rc1
    assert page.evaluate(OVERFLOW, "#kit-tv-cmp td.is-actions, #kit-tv-cmp td.gn-row-select") == []
    ancho = page.evaluate("() => document.querySelector('#kit-tv-cmp th.gn-row-select').getBoundingClientRect().width")
    assert 38 <= ancho <= 42
    assert page.evaluate("() => getComputedStyle(document.getElementById('kit-tv-cmp')).tableLayout") == "fixed"


@pytest.mark.parametrize("tid", ["kit-tv-cac", "kit-tv-fit"])
def test_fit_reparte_anchos_sin_comprimir_seleccion_ni_acciones(open_page, tid):
    page = open_page(1440)
    assert page.evaluate("(id) => getComputedStyle(document.getElementById(id)).tableLayout", tid) == "auto"
    assert max(page.evaluate(HEIGHTS, tid)) <= 37.5
    assert page.evaluate(OVERFLOW, f"#{tid} td.is-actions, #{tid} td.gn-row-select") == []
    w = page.evaluate("""(id) => { const t = document.getElementById(id);
      const th = k => t.querySelector('thead th[data-gn-sort-key="' + k + '"]').getBoundingClientRect().width;
      return {cliente: th('cliente'), fecha: th('fecha'), acciones: t.querySelector('thead th.is-actions').getBoundingClientRect().width}; }""", tid)
    assert w["cliente"] > w["fecha"]                                 # según el contenido
    assert w["acciones"] >= 2 * 28                                   # dos botones sin comprimir


def test_fit_corta_el_texto_largo_al_limite(open_page):
    page = open_page(1440)
    r = page.evaluate("""() => { const t = document.getElementById('kit-tv-fit');
      t.style.setProperty('--gn-table-fit-max', '10ch');
      t.closest('.gn-table-wrap').style.width = '640px';            // sin espacio de sobra
      const td = [...t.querySelectorAll('tbody td[data-th="Cliente"]')].find(c => c.textContent.includes('Cooperativa'));
      return {cortado: td.scrollWidth > td.clientWidth + 1, ellipsis: getComputedStyle(td).textOverflow, texto: td.textContent.trim().length}; }""")
    assert r["cortado"] and r["ellipsis"] == "ellipsis" and r["texto"] > 10


@pytest.mark.parametrize("width", [390, 320])
def test_compacta_sin_inline_conserva_el_rotulo_arriba(open_page, width):
    page = open_page(width)
    estilos = page.evaluate("""() => { const td = document.querySelector('#kit-tv-cmp tbody td[data-th="Cliente"]');
      const b = getComputedStyle(td, '::before'); return [b.float, b.display]; }""")
    assert estilos == ["none", "block"]
    inline = page.evaluate("""() => { const td = document.querySelector('#kit-tv-fit tbody td[data-th="Cliente"]');
      return getComputedStyle(td, '::before').float; }""")
    assert inline == "left"


EDITABLE = "table[data-kit-editable-table]"


@pytest.mark.parametrize("width", [1440, 390])
def test_editable_de_rc1_con_inline_y_enter(open_page, width):
    page = open_page(width)
    page.evaluate(f"() => document.querySelector('{EDITABLE}').classList.add('gn-table--inline')")
    if width == 390:
        # las celdas con campos conservan el rótulo arriba y el campo a lo ancho
        r = page.evaluate(f"""() => {{ const td = document.querySelector('{EDITABLE} tbody tr.is-open td[data-th="Cantidad"]');
          const i = td.querySelector('input'); return [getComputedStyle(td, '::before').float, i.getBoundingClientRect().width / td.getBoundingClientRect().width]; }}""")
        assert r[0] == "none" and r[1] > 0.8
    first = page.locator(f"{EDITABLE} tbody tr").first.locator("input[data-gn-table-input]")
    first.focus()
    page.keyboard.press("Enter")
    nombre = page.evaluate("() => document.activeElement.name")
    if width == 1440:
        assert nombre == "cantidad_B"                                # Enter pasa a la fila siguiente
    else:
        assert nombre in ("cantidad_A", "cantidad_B")                # en el celular salta solo a filas abiertas


def test_orden_de_la_editable_por_valor_del_campo(open_page):
    page = open_page(1440)
    vals = page.evaluate(f"""() => {{ const t = document.querySelector('{EDITABLE}');
      const ins = t.querySelectorAll('tbody input[data-gn-table-input]'); [5, 1, 9, 3, 7, 2].forEach((v, i) => ins[i].value = v);
      const th = t.querySelectorAll('thead th')[1]; GN.sortTable(t, th, 'ascending');
      return [...t.querySelectorAll('tbody input[data-gn-table-input]')].map(i => +i.value); }}""")
    assert vals == sorted(vals)


def test_seleccion_en_la_editable_respeta_la_fila_en_edicion(open_page):
    page = open_page(1440)
    r = page.evaluate(f"""() => {{ const t = document.querySelector('{EDITABLE}');
      const tr = t.tBodies[0].rows[1]; tr.classList.add('is-selected');
      const libre = getComputedStyle(tr.cells[1]).backgroundColor;
      tr.setAttribute('data-gn-row-state', 'editing');
      const edicion = getComputedStyle(tr.cells[1]).backgroundColor;
      return [libre, edicion]; }}""")
    assert r[0] != r[1]                                              # la fila en edición conserva su color


def test_fila_seleccionada_en_el_acordeon_no_tapa_el_resumen(open_page):
    page = open_page(390)
    page.evaluate("() => document.querySelectorAll('#kit-tv-cac td.gn-row-select input')[0].click()")
    r = page.evaluate("""() => { const tr = document.querySelector('#kit-tv-cac tbody tr');
      tr.scrollIntoView({block: 'center'});
      const sel = tr.querySelector('td.gn-row-select').getBoundingClientRect(), sum = tr.querySelector('td.gn-row-summary').getBoundingClientRect();
      const t = tr.querySelector('.gn-row-summary__title').getBoundingClientRect();
      return {selDer: sel.right, sumIzq: sum.left, visible: document.elementFromPoint(t.left + 5, t.top + t.height / 2).closest('.gn-row-summary') !== null}; }""")
    assert r["selDer"] <= r["sumIzq"] + 1 and r["visible"]


@pytest.mark.parametrize("width", [390, 320])
def test_fit_usa_todo_el_ancho_en_el_celular(open_page, width):
    page = open_page(width)
    page.evaluate("() => document.querySelectorAll('#kit-tv-cac .gn-row-summary__btn')[1].click()")
    r = page.evaluate("""() => { const tr = document.querySelectorAll('#kit-tv-cac tbody tr')[1];
      const w = tr.getBoundingClientRect().width;
      return [...tr.cells].filter(td => td.offsetParent && !td.matches('.gn-row-summary, .gn-row-select')).map(td => td.getBoundingClientRect().width / w); }""")
    assert r and min(r) > 0.95
    r = page.evaluate("""() => [...document.querySelectorAll('#kit-tv-fit tbody tr')[0].cells].filter(td => !td.matches('.gn-row-select, .is-title, .is-actions'))
      .map(td => td.getBoundingClientRect().width / td.closest('tr').getBoundingClientRect().width)""")
    assert min(r) > 0.85                                            # tarjeta con 12 px de margen interno


VISIBLE = """(el) => { el.scrollIntoView({block: 'center'}); const r = el.getBoundingClientRect();
  const h = document.elementFromPoint(r.left + Math.min(8, r.width / 2), r.top + r.height / 2);
  return !!h && (h === el || el.contains(h)); }"""


@pytest.mark.parametrize("width", [390, 320])
def test_fila_seleccionada_cerrada_y_abierta(open_page, width):
    page = open_page(width)
    page.evaluate("""() => { const t = document.getElementById('kit-tv-cac'); const c = t.querySelectorAll('td.gn-row-select input');
      c[0].click(); c[1].click(); t.querySelectorAll('.gn-row-summary__btn')[1].click(); }""")
    rows = page.locator("#kit-tv-cac tbody tr:not(.gn-table-empty)")
    for i, abierta in ((0, False), (1, True)):
        tr = rows.nth(i)
        assert "is-selected" in tr.get_attribute("class")
        for sel in (".gn-row-summary__title", ".gn-row-summary__end", "td.gn-row-select input"):
            assert tr.locator(sel).evaluate(VISIBLE), (i, sel)
        alto = tr.evaluate("""tr => { const s = tr.querySelector('td.gn-row-summary').getBoundingClientRect(),
          c = tr.querySelector('td.gn-row-select').getBoundingClientRect(); return [Math.round(s.height), Math.round(c.height), Math.round(tr.getBoundingClientRect().height)]; }""")
        assert alto[0] == alto[1]                                        # la casilla no deja una franja propia
        if abierta:
            for b in tr.locator("td.is-actions .gn-btn").all():
                assert b.evaluate(VISIBLE)
        else:
            assert alto[2] <= alto[0] + 3                                # cerrada: solo el resumen
    fit = page.locator("#kit-tv-fit tbody tr").first
    fit.locator("td.gn-row-select input").evaluate("e => e.click()")
    for sel in ("td.is-title", "td.is-actions .gn-btn", "td.gn-row-select input"):
        assert fit.locator(sel).first.evaluate(VISIBLE), sel


@pytest.mark.parametrize("width", [390, 320])
def test_barra_de_busqueda_orden_y_seleccion_alineada(open_page, width):
    page = open_page(width)
    r = page.evaluate("""() => { const tools = document.querySelector('#tv-compacta-acordeon .gn-table-tools');
      const box = e => e.getBoundingClientRect();
      const sel = box(tools.querySelector('.gn-table-selbar')), q = box(tools.querySelector('input[type=search]')),
            ord = box(tools.querySelector('.gn-sort-select')), btn = box(tools.querySelector('[data-gn-select-action]')), t = box(tools);
      return {t: [t.left, t.right], sel: sel.left, btn: btn.right, q: [q.left, q.top, q.height], ord: [ord.right, ord.top, ord.height]}; }""")
    izq, der = r["t"]
    assert abs(r["sel"] - izq) <= 1 and abs(r["q"][0] - izq) <= 1          # mismo borde izquierdo
    assert abs(r["btn"] - der) <= 1 and abs(r["ord"][0] - der) <= 1        # mismo borde derecho
    assert r["q"][2] == r["ord"][2] == 40                                  # alto de control del sistema
    if width >= 390:
        assert abs(r["q"][1] - r["ord"][1]) <= 2                           # búsqueda y orden en una fila


@pytest.mark.parametrize("width", [390, 320])
def test_titulo_abierto_se_lee_sin_cortar_palabras(open_page, width):
    page = open_page(width)
    page.evaluate("() => document.querySelectorAll('#kit-tv-cac .gn-row-summary__btn')[3].click()")
    r = page.evaluate("""() => { const t = document.querySelectorAll('#kit-tv-cac tbody tr')[3].querySelector('.gn-row-summary__title');
      const range = document.createRange(); range.selectNodeContents(t);
      const lineas = new Set([...range.getClientRects()].map(x => Math.round(x.top))).size;
      return {texto: t.textContent.trim(), ancho: t.getBoundingClientRect().width, lineas,
              corta: t.scrollWidth > t.clientWidth + 1}; }""")
    assert r["texto"] == "Cooperativa Los Álamos Ltda." and not r["corta"]
    assert r["ancho"] > 140 and r["lineas"] <= 2                       # título a lo ancho, sin partir palabras


def test_importe_abierto_no_se_parte_en_320(open_page):
    page = open_page(320)
    page.evaluate("() => document.querySelectorAll('#kit-tv-cac .gn-row-summary__btn')[3].click()")
    alto = page.evaluate("""() => { const e = document.querySelectorAll('#kit-tv-cac tbody tr')[3].querySelector('.gn-row-summary__end');
      const r = document.createRange(); r.setStart(e.firstChild, 0); r.setEnd(e.firstChild, e.firstChild.length);
      return new Set([...r.getClientRects()].map(x => Math.round(x.top))).size; }""")
    assert alto == 1
