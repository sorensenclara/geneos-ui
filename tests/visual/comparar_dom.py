"""Compara elemento por elemento (estilos calculados y medidas) una sección del catálogo en dos
versiones. Sirve cuando una captura cambia solo por un corrimiento de la página.

    python tests/visual/comparar_dom.py <ui-kit de referencia> <ui-kit actual> "#tablas-de-gestion" ["#otra"]

Mide en 1440, 768, 390 y 320 px con la escala legible. Los elementos ocultos o fuera de la sección
se comparan solo por estilo y tamaño, no por posición. Sale con código 1 si hay diferencias.
"""
import sys, json
from playwright.sync_api import sync_playwright
PROPS = ["display","width","height","paddingTop","paddingRight","paddingBottom","paddingLeft","fontSize","fontWeight","backgroundColor","color","whiteSpace","tableLayout","float","textAlign","borderTopWidth","gap","justifyContent","position","overflow","textOverflow"]
JS = """([sel, props]) => { const root = document.querySelector(sel); const o = root.getBoundingClientRect();
  return [...root.querySelectorAll('*')].map((e, i) => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); const b = getComputedStyle(e, '::before');
    return [i, e.tagName + '.' + (e.className.baseVal ?? e.className), Math.round(r.left - o.left), Math.round(r.top - o.top), Math.round(r.width), Math.round(r.height),
            props.map(p => cs[p]).join('|'), b.content + '|' + b.float + '|' + b.display]; }); }"""
def run(url, width, sel, prep):
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": width, "height": 900})
        pg.route("https://**/*", lambda r: r.abort()); pg.goto(url); pg.wait_for_function("() => !!window.GN")
        pg.evaluate(prep); pg.wait_for_timeout(200)
        return pg.evaluate(JS, [sel, PROPS])
a, b_ = [__import__('pathlib').Path(x).resolve().as_uri() if not x.startswith('file:') else x for x in sys.argv[1:3]]
total = 0
sels = sys.argv[3:]
prep = "() => { document.documentElement.setAttribute('data-gn-type','legible'); const s=document.createElement('style'); s.textContent='#tablas-de-gestion{display:flex!important}*{transition:none!important}'; document.head.appendChild(s); }"
for sel in sels:
    for w in (1440, 768, 390, 320):
        x, y = run(a, w, sel, prep), run(b_, w, sel, prep)
        def norm(e):
            visible = e[4] > 0 and e[5] > 0 and -100 < e[3] < 5000
            return (e[1],) + ((e[2], e[3], e[4], e[5]) if visible else (e[4], e[5])) + (e[6], e[7])
        diffs = [(i, p, q) for i, (p, q) in enumerate(zip(x, y)) if norm(p) != norm(q)]
        total += len(diffs) + (len(x) != len(y))
        print(f"{sel} {w}px: elementos {len(x)} vs {len(y)}, diferencias {len(diffs)}")
        for d in diffs[:4]: print("   rc1:", d[1][1:6], d[1][6][:120], "\n   rc2:", d[2][1:6], d[2][6][:120])

sys.exit(1 if total else 0)
