"""Barra compacta de filtros para tablas (gn-table-toolbar, gn-filterbar, gn-pills--status)."""
import re
from pathlib import Path

from django.test import Client, override_settings

CSS = (Path(__file__).resolve().parent.parent / "geneos_ui/static/geneos_ui/css/geneos-ui.css").read_text(encoding="utf-8")


def test_clases_de_la_barra_y_de_los_tonos():
    for cls in (".gn-table-toolbar", ".gn-filterbar", ".gn-filterbar__field", ".gn-filterbar__field--wide",
                ".gn-filterbar__actions", ".gn-pills--status"):
        assert cls + " " in CSS or cls + "{" in CSS, cls
    for tono in ("slate", "neutral", "warning", "critical", "good", "info"):
        assert f".gn-pills--status .gn-pill-toggle--{tono}" in CSS


def test_el_elegido_se_marca_con_aria_pressed_o_aria_current():
    assert re.search(r'\.gn-pills--status \.gn-pill-toggle:is\(\[aria-pressed="true"\], \[aria-current\]', CSS)
    assert '.gn-pill-toggle[aria-current]:not([aria-current="false"])' in CSS


def test_dentro_de_la_capa_de_la_biblioteca():
    assert CSS.index(".gn-filterbar {") < CSS.rindex("} /* @layer geneos-ui */")


@override_settings(DEBUG=True)
def test_el_catalogo_muestra_el_ejemplo():
    html = Client().get("/?static=1").content.decode()
    assert 'id="barra-filtros-tabla"' in html
    assert 'class="gn-pills gn-pills--status"' in html
    assert 'class="gn-filterbar" role="search"' in html
