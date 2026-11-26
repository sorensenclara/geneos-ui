# Componentes de GENEOS UI

Referencia rápida de markup. El catálogo (`/ui-kit/` o `dist/ui-kit.html`) muestra cada uno funcionando con los cuatro temas.

## Tokens

| Token | Uso |
| --- | --- |
| `--gn-c-*` | Colores de identidad que define cada tema. No usarlos en componentes. |
| `--gn-brand`, `--gn-brand-hover`, `--gn-brand-press`, `--gn-on-brand` | Acción principal. |
| `--gn-brand-ink` | Texto y bordes con color de marca sobre fondo claro (contraste ≥ 4,5:1). |
| `--gn-brand-soft`, `--gn-brand-soft-2` | Fondos tenues de marca (hover de secundarios, íconos). |
| `--gn-accent` | Indicador de activo: barra del sidebar, pestaña seleccionada. |
| `--gn-good` / `-soft` / `-ink` (y `warning`, `critical`, `info`) | Estados. `-ink` es la versión legible para texto. |
| `--gn-bg`, `--gn-surface`, `--gn-surface-2`, `--gn-border`, `--gn-text`, `--gn-text-2`, `--gn-text-muted` | Neutros compartidos. |
| `--gn-space-1…10`, `--gn-radius*`, `--gn-fs-*` | Espaciado, radios y tipografía. |

Personalizar: redefinir cualquier `--gn-*` en el CSS del producto, después de `{% gn_css %}`.

### Escala tipográfica

Los componentes no usan tamaños fijos: toman `--gn-fs-*` por función, y la escala se elige con `GENEOS_UI["TYPE_SCALE"]`. Todos los productos usan Legible 15 por defecto. Compacta se puede elegir con `TYPE_SCALE = "compacta"`. La escala legible se activa con `data-gn-type="legible"` en `<html>`.

| Token | Uso | Compacta | Legible |
|---|---|---|---|
| `--gn-fs-2xs`, `--gn-fs-label`, `--gn-fs-counter` | Rótulos en mayúsculas, contadores | 10,5 · 11 · 9,5 | 12 |
| `--gn-fs-xs`, `--gn-fs-meta` | Ayudas, badges, encabezados de tabla, tooltips, metadatos | 11,5 · 12 | 13 |
| `--gn-fs-sm`, `--gn-fs-control` | Secundarios, celdas de tabla, botones, solapas, etiquetas de campo | 12,5 · 13 | 14 |
| `--gn-fs-base`, `--gn-fs-body`, `--gn-fs-nav`, `--gn-fs-input` | Texto base, menús, alertas, campos | 13,5 · 13 · 13,5 · 13,5 | 15 (campos 16 hasta 860 px) |
| `--gn-fs-md`, `--gn-fs-emph` | Énfasis, títulos chicos | 15 · 14 | 16 |
| `--gn-fs-card-title` · `--gn-fs-modal-title` · `--gn-fs-auth-title` | Títulos | 16 · 18 · 19 | 18 · 20 · 20 |
| `--gn-fs-2xl` · `--gn-fs-3xl` | Título de página · valor de KPI | 26 · 28 | 26 · 30 (22 · 26 hasta 860 px) |
| `--gn-control-sm` · `--gn-control` · `--gn-control-lg` | Alto de controles | 28 · 32 · 40 | 30 · 36 · 42 (40 · 40 · 44 hasta 860 px) |
| `--gn-field-h` | Alto de campos, buscador, botón del menú y avatar del encabezado en el celular | 36 | 36 (40 hasta 860 px) |
| `--gn-choice-pad` | Área táctil extra (arriba y abajo) de casillas e interruptores, sin mover el contenido | 0 | 0 (9 hasta 860 px) |
| `--gn-fs-kpi-trend` | Texto bajo el valor de un KPI | 12 | 14 |
| `--gn-lh-base` | Interlineado | 1,45 | 1,5 |

Un producto que ajusta tamaños en su CSS usa estos tokens en lugar de valores en px, así sigue la escala elegida.

## Navegación

**Sidebar**: `{% gn_sidebar %}` (lo incluye `layouts/app.html`). Atributos que usa el JS: `data-gn-sidebar`, `data-gn-group-toggle`, `data-gn-sidebar-toggle` (botón de menú), `data-gn-scrim`, `data-gn-keywords` (sinónimos para el buscador).

**Breadcrumbs**: `{% gn_breadcrumbs crumbs %}`.

**Pie del menú y menú del usuario**: `GENEOS_UI["NAV_FOOTER"]`, `["USER_MENU"]` y `["LOGOUT_URL"]`. Un ítem sin destino real no se muestra.

## Vista de módulo

**Encabezado**: `{% gn_page_head title=modulo.nombre subtitle="10 funcionalidades" eyebrow="Módulo" icon="gelectric:contabilidad" %}<a class="gn-btn gn-btn--secondary" href="/">Volver</a>{% endgn_page_head %}`. El ícono es el original del módulo (`producto:módulo`, ruta de estáticos o `i-*`); si no hay ícono, no se reserva lugar.

**Lista de funcionalidades**: el mismo componente para todos los módulos.
```django
{% gn_link_list items=funcionalidades columns=2 empty_status="En definición" %}

{% gn_link_list %}
  {% gn_link_item label="Ficha del asociado" href=url_ficha description="Consulta y edición" icon="i-id-card" %}
  {% gn_link_item label="Reintegro al darse de baja" status="Próximamente" status_kind="neutral" %}
{% endgn_link_list %}
```
Un ítem con `href` es un enlace; sin `href` es una fila estática con su estado (`empty_status` por defecto). Dos columnas en escritorio y una en el celular (≤ 860 px); el nombre ocupa hasta dos líneas y completo queda en `title`.

**Pestañas**
```html
<div class="gn-tabs" role="tablist" aria-label="Ficha">
  <button class="gn-tabs__tab" role="tab" aria-controls="p1" aria-selected="true">Datos</button>
  <button class="gn-tabs__tab" role="tab" aria-controls="p2" aria-selected="false">Historial</button>
</div>
<div class="gn-tab-panel" role="tabpanel" id="p1">…</div>
<div class="gn-tab-panel" role="tabpanel" id="p2" hidden>…</div>
```

**Menú desplegable / menú de acciones**
```html
<div class="gn-dropdown">
  <button class="gn-btn gn-btn--ghost gn-btn--icon" data-gn-dropdown="m1" aria-label="Más acciones">{% gn_icon "i-more" %}</button>
  <div class="gn-dropdown__menu" id="m1" role="menu" hidden>
    <button class="gn-dropdown__item" role="menuitem">{% gn_icon "i-edit" %}Editar</button>
    <div class="gn-dropdown__sep" role="separator"></div>
    <button class="gn-dropdown__item gn-dropdown__item--danger" role="menuitem">{% gn_icon "i-trash" %}Eliminar</button>
  </div>
</div>
```

## Botones

`gn-btn` + una variante: `--primary`, `--secondary`, `--tertiary`, `--ghost`, `--danger` (`--solid` para confirmaciones), `--success`, `--warning`, `--info`. Modificadores: `--sm`, `--lg`, `--icon`, `--block`. Estados: `disabled`, `aria-disabled="true"`, `.is-loading` (o `GN.setLoading(btn, true, "Guardando…")`).

El radio de todos los `gn-btn` sale de `--gn-radius-btn` (32 px), incluidos los botones de icono y las acciones dentro de `gn-modal`. Usá las mismas clases en diálogos, confirmaciones y páginas. El pie del modal solo distribuye las acciones en el espacio disponible.

Los colores siguen los tokens del producto. Las acciones primarias usan `--gn-brand` y `--gn-on-brand`. En las confirmaciones destructivas, `gn-btn--danger gn-btn--solid` usa `--gn-critical-strong` y `--gn-on-critical` para el fondo y el texto, respectivamente. En pantallas que conviven con Bootstrap, aplicá `gn-btn` y su variante sin agregar `.btn` al mismo elemento.

### Botón circular de acción (`gn-btn--icon-soft`)

Variante optativa para las acciones de una fila: círculo de 36 px, ícono sólido de 20 px y fondo del mismo tono con transparencia (12 % en reposo y 18 % en hover en claro; 16 % y 24 % en oscuro). Se combina con `gn-btn gn-btn--icon gn-btn--sm` y un tono `gn-btn--tone-*`: sin `gn-btn--icon-soft`, `gn-btn--icon` se ve igual que antes. Catálogo completo de acciones, claves y tonos en [`iconos-de-accion.md`](iconos-de-accion.md).

```django
{% gn_action "editar" href=cliente.get_absolute_url name=cliente %}       {# enlace: navega #}
{% gn_action "eliminar" name=cliente data_gn_modal_open="confirmar" %}   {# botón: ejecuta #}
{% gn_action "enviar-correo" name=cliente disabled=True tooltip="Sin correo cargado" %}
{% gn_action icon="i-star" tone="amber" label="Favorito" aria_pressed="true" %}
```

- Nombre accesible: `aria-label` = «Acción: registro» (más el motivo si está deshabilitado); tooltip con `data-gn-tooltip`; foco visible con `--gn-focus`.
- Deshabilitado: `aria-disabled="true"` (sigue enfocable y muestra el tooltip; `geneos-ui.js` bloquea clic y Enter). Fondo `--gn-disabled-bg`, sin bajar la opacidad.
- `aria-pressed="true"` para acciones que alternan (Fijar, Favorito): fondo de hover y aro del tono.
- En pantallas de hasta 860 px el círculo sigue en 36 px y el área táctil crece a 44 px (`--gn-icon-btn-hit`).

| Variable | Dónde | Uso |
| --- | --- | --- |
| `--gn-tone-blue`, `-orange`, `-green`, `-amber`, `-red`, `-violet`, `-slate`, `-whatsapp` | tema (`tokens.css`, claro y oscuro) | Color sólido del ícono de cada tono. |
| `--gn-tone-<tono>-bg`, `--gn-tone-<tono>-bg-hover` | tema (opcional) | Fondo fijo de un tono en reposo y hover; si no se define, se calcula con el porcentaje. |
| `--gn-icon-btn-mix`, `--gn-icon-btn-mix-hover` | tema | Opacidad del fondo: 12 % / 18 % en claro, 16 % / 24 % en oscuro. |
| `--gn-icon-btn-color`, `--gn-icon-btn-bg`, `--gn-icon-btn-bg-hover` | botón | Par de colores de un botón puntual (sin clase de tono). |
| `--gn-icon-btn-size`, `--gn-icon-btn-icon`, `--gn-icon-btn-gap`, `--gn-icon-btn-hit` | tema | 36 px, 20 px, 10 px y 44 px. |

Personalizar desde el tema de un producto (CSS propio, después de `{% gn_css %}`):

```css
[data-gn-product="gema"] { --gn-tone-orange: #b0530a; --gn-tone-orange-bg: #f6e8dc; --gn-tone-orange-bg-hover: #f0dccb; }
[data-gn-theme="dark"] [data-gn-product="gema"] { --gn-tone-orange: #f5ae6e; }
```

## Formularios y filtros

```html
<div class="gn-field">
  <label class="gn-field__label" for="serie">Número de serie<span class="gn-required" aria-hidden="true">*</span></label>
  <input class="gn-input" id="serie" aria-invalid="true" aria-describedby="serie-e" required>
  <span class="gn-field__error" id="serie-e">{% gn_icon "i-alert" %}Ya existe en otro cliente.</span>
</div>
```
Controles: `gn-input`, `gn-select`, `gn-textarea`, `gn-check` (checkbox y radio), `gn-switch`, `gn-search`, `gn-input-group`. Grillas: `gn-form-grid`, `gn-form-grid--3`, `gn-field--full`.

Filtros combinados: `gn-filters` con `gn-pills` (filtro rápido), `gn-filters__panel` (colapsable en móvil con `data-gn-filters-toggle`), `gn-filter` por campo y el constructor "+ Agregar filtro" (`data-gn-filter-builder="id-del-json"`, mismo formato de datos que GELECTRIC). Nada se envía hasta presionar Filtrar.

### Filtros progresivos

Usá el formulario GET del producto y agrupá los filtros principales y secundarios según lo que la persona necesite ver primero. Cada hijo directo de `data-gn-filters-secondary` representa un filtro, incluso si contiene varios controles, como un rango de fechas.

```django
<form method="get" action="{% url 'pedidos' %}" aria-label="Filtrar pedidos"
      class="gn-card gn-card--padded gn-filters gn-filters--progressive" data-gn-filters-progressive>
  <div class="gn-filters__group">
    <div class="gn-filter">
      <label class="gn-filter__label" for="pedido">Pedido</label>
      <input class="gn-input" id="pedido" type="search" name="q" value="{{ request.GET.q }}">
    </div>
  </div>
  <button type="button" class="gn-btn gn-btn--secondary gn-btn--sm gn-filters__more"
          data-gn-filters-more aria-controls="pedidos-secundarios" aria-expanded="false" hidden>
    <span data-gn-filters-more-label>Más filtros</span>
    <span class="gn-badge gn-badge--brand" data-gn-filters-more-count aria-hidden="true" hidden></span>
  </button>
  <div class="gn-filters__group" id="pedidos-secundarios" data-gn-filters-secondary
       role="group" aria-label="Filtros secundarios">
    <div class="gn-filter">
      <label class="gn-filter__label" for="canal">Canal</label>
      <select class="gn-select" id="canal" name="canal">
        <option value="">Todos</option>
        <option value="tienda"{% if request.GET.canal == "tienda" %} selected{% endif %}>Tienda</option>
      </select>
    </div>
  </div>
  <div class="gn-filters__actions">
    <button type="submit" class="gn-btn gn-btn--primary gn-btn--sm">Filtrar</button>
    <a class="gn-btn gn-btn--tertiary gn-btn--sm" href="{% url 'pedidos' %}">Limpiar</a>
    <button type="submit" class="gn-btn gn-btn--secondary gn-btn--sm"
            formaction="{% url 'pedidos-exportar' %}">Exportar</button>
  </div>
</form>
```

- A partir de 992 px se ven todos los filtros. Por debajo, el botón alterna «Más filtros» y «Menos filtros» y expone el estado con `aria-expanded`. La grilla tiene dos columnas y las fechas ocupan todo el ancho por debajo de 360 px. Sin JavaScript, todos los campos quedan visibles.
- Cada grupo secundario necesita un ID único y estable para `aria-controls` y la preferencia guardada en la sesión de la pestaña. Los secundarios activos al cargar abren el panel aunque la última elección haya sido contraerlo.
- El contador omite controles deshabilitados, ocultos por tipo y sin nombre. El valor neutro es la primera opción de un select simple o el valor vacío de un campo. Usá `data-gn-filter-default="todos"` en un control con otro valor neutro, o `data-gn-filter-default="true"` en un checkbox marcado por defecto. Para radios, poné el valor neutro en cada opción del grupo. Un select múltiple cuenta como activo si tiene alguna selección habilitada distinta del valor neutro.
- Contraer solo oculta visualmente los campos. Filtrar y Exportar pueden enviar el mismo formulario, incluso con destinos distintos mediante `formaction`. La vista del producto debe volver a renderizar los valores aplicados y usar el mismo criterio de filtrado al exportar.
- El comportamiento se inicializa con el JavaScript habitual de GENEOS UI. Si insertás un formulario después de cargar la página, usá `GN.init(formulario)`.

## Fecha y hora (0.5.0)

```python
from geneos_ui.widgets import GnDateInput, GnDateTimeInput, GnTimeInput

class TurnoForm(forms.Form):
    inicio = forms.DateTimeField(
        widget=GnDateTimeInput(default_time="09:00", minute_step=5, attrs={"min": "2026-01-01T00:00"}),
        error_messages={"invalid": "Ingresá una fecha y hora válidas"},
    )
    dia = forms.DateField(widget=GnDateInput())
    hora = forms.TimeField(widget=GnTimeInput(minute_step=15))
```
En el template: `{{ form.media }}` (o `{% gn_datetime_js %}` si el formulario no se arma con Django) y el campo dentro de `gn-field` como cualquier otro.

- **Un solo input**, con el `name` del campo. Sin JavaScript es nativo y envía ISO; con JavaScript se ve y se envía `dd/mm/aaaa HH:mm` (`dd/mm/aaaa`, `HH:mm`). El widget convierte a ISO antes de que valide el campo.
- **Botón** a la derecha del campo (`aria-haspopup="dialog"`, `aria-expanded`, `aria-controls`) que abre el panel. **Alt+↓** también lo abre desde el campo.
- **Panel** (`gn-popover`): junto al campo, en este orden: abajo si entra; arriba (sin tapar la etiqueta); desplazando lo justo el contenedor con scroll; al costado o dentro de la ventana, siempre entero y con «Ahora»/«Listo» visibles. Scroll interno solo si la ventana es más baja que el panel, con el pie fijo. No lo recortan contenedores con `overflow` (si un ancestro con `transform` lo atraparía, se lleva al `<body>` mientras está abierto); en el celular, hoja inferior compacta con la hora y las acciones fijas abajo. Calendario (`gn-calendar`), hora y minutos (`gn-time`: dos campos `HH : mm` de 24 horas que se escriben directo o se ajustan con ↑/↓, Inicio/Fin; un valor vacío o fuera de rango se marca con un mensaje y no se corrige solo), «Ahora»/«Hoy» y «Listo». En fecha sola, elegir un día cierra el panel. Escape cierra y devuelve el foco al botón; tocar fuera o salir con Tab también cierra.
- **Validación en el navegador**: al salir del campo y al enviar. Lo escrito se normaliza; si no es válido o queda fuera de `min`/`max`, se marca `aria-invalid` y se muestra el error debajo, vinculado con `aria-describedby`. El servidor valida igual (y es quien decide).
- **Opciones**: `minute_step` (paso de la lista de minutos; a mano se puede escribir cualquiera), `default_time` (hora que se completa al elegir solo el día), `invalid_message`, `picker_label` (nombre del botón y del panel, p. ej. «Elegir fecha de finalización»).
- **JavaScript**: `GN.datetime.value(input)` devuelve ISO (`""` vacío, `null` inválido) y `GN.datetime.setValue(input, iso)` lo cambia y dispara `input` y `change`. Útil para reglas entre campos (fin posterior al inicio).

Sueltos:
```html
<calendar-date data-gn-calendar locale="es-AR" first-day-of-week="1" value="2026-11-05" aria-label="Vencimientos del mes"></calendar-date>

<button type="button" class="gn-btn gn-btn--secondary" data-gn-popover="ayuda">Ver detalle</button>
<div class="gn-popover" id="ayuda" role="dialog" aria-label="Detalle" hidden>
  …<button type="button" class="gn-btn gn-btn--primary gn-btn--sm" data-gn-popover-close>Entendido</button>
</div>
```
El calendario es [Cally 0.9.2](https://github.com/WickyNilliams/cally) (MIT) en `static/geneos_ui/vendor/cally/`, sin modificar; se carga como módulo y se estiliza con `::part()` y tokens. Si no carga, los campos de fecha quedan nativos. El rango de fechas (`gn-date-range-picker`) y la migración del filtro `daterange` quedan para la 0.6.0.

## Datos → Tablas

### Estándar

```html
<div class="gn-table-wrap">
  <table class="gn-table gn-table--responsive">
    <thead><tr><th scope="col">Cliente</th>{% gn_sort_th "Saldo" "saldo" "o" "is-num" %}</tr></thead>
    <tbody><tr>{% gn_cell "Cliente" %}…{% endgn_cell %}{% gn_cell "Saldo" "is-num" %}…{% endgn_cell %}</tr></tbody>
  </table>
</div>
{% gn_pagination page_obj %}
```
`--responsive`: en móvil cada fila es una tarjeta con la etiqueta de cada columna. `--accordion`: además, la fila se abre y cierra; requiere una primera celda `td.gn-row-summary` con un `button.gn-row-summary__btn`. Orden en el navegador para tablas chicas: `data-gn-sort="client"`.

### Compacta

Agregá `gn-table--compact` para filas de 36 px, padding reducido y columnas de ancho fijo. Definí los anchos de las columnas cortas en el encabezado o con `colgroup`. Usá `is-num` tanto en el encabezado como en las celdas numéricas. Envolvé los textos largos con `gn-table__truncate` para mostrar puntos suspensivos conservando el texto completo en el HTML.

```html
<table class="gn-table gn-table--compact">
  <thead><tr><th scope="col">Producto</th><th scope="col" class="is-num" style="width:25%">Stock</th></tr></thead>
  <tbody><tr><td><span class="gn-table__truncate">Descripción del producto</span></td><td class="is-num">240</td></tr></tbody>
</table>
```

**Acciones con botones circulares.** Dentro de `gn-table__actions` la separación pasa a `--gn-icon-btn-gap`. En tablas de diseño fijo (`gn-table--compact`) reservá el ancho de la columna con `gn-table__actions-col` y la cantidad de botones: `<th scope="col" class="is-actions gn-table__actions-col" style="--gn-actions: 4">`. Con círculos de 36 px la fila compacta pasa de 36 a 40 px. Para dos líneas cortas en una celda (nombre y cantidad, WhatsApp y correo) usá `<span class="gn-table__stack">` con un hijo por línea; cada una se recorta con «…».

### Editable compacta

Combiná `gn-table--compact gn-table--editable`. Editable también se puede usar con la altura de fila estándar. Los `gn-input` y `gn-select` del cuerpo miden 28 px. Cada campo necesita un nombre accesible, por ejemplo «Cantidad de producto A».

```html
<table class="gn-table gn-table--compact gn-table--editable">
  <thead><tr><th scope="col">Producto</th><th scope="col" class="is-num">Cantidad</th><th scope="col" class="is-actions" style="width:30%">Acciones</th></tr></thead>
  <tbody><tr data-gn-row-state="editing">
    <td><span class="gn-table__truncate">Producto A</span></td>
    <td class="is-num"><input class="gn-input gn-input--sm" type="number" name="cantidad_a"
      aria-label="Cantidad de producto A" data-gn-table-input="cantidad" min="1" value="2" required></td>
    <td class="is-actions"><span class="gn-table__actions"><button type="button" class="gn-btn gn-btn--tertiary gn-btn--sm">Restablecer</button></span></td>
  </tr></tbody>
</table>
```

- **Teclado.** Tab y Mayús+Tab recorren los controles nativos. Enter y Mayús+Enter avanzan o retroceden entre inputs de texto o número con el mismo valor de `data-gn-table-input` dentro del mismo `tbody`. Se omiten los campos ocultos, deshabilitados o de solo lectura. Un valor inválido conserva el foco. Enter al final de la columna conserva el foco y el envío se hace con la acción explícita del formulario.
- **Estados y acciones.** La fila enfocada se destaca. El producto puede marcarla con `data-gn-row-state="editing"` o `"invalid"` y vincular el error con `aria-invalid` y `aria-describedby`. Usá `gn-badge` con texto para estados y `is-actions` + `gn-table__actions` con botones pequeños para acciones por fila. El formulario del producto define cómo guardar, restablecer y calcular valores.
- **Encabezado y totales fijos.** Agregá `gn-table-wrap--scroll` al contenedor `gn-table-wrap` para fijar el encabezado durante el scroll vertical. Ajustá el máximo con `--gn-table-max-height` si hace falta. Sumá `gn-table-wrap--sticky-totals` y un `tfoot` con una fila de `td` para fijar los totales al pie. El contenedor desplazable puede llevar `tabindex="0"` y un nombre accesible.
- **Responsive y acordeón.** Agregá `gn-table--responsive gn-table--accordion`, el resumen de fila y `data-th` como en la tabla estándar. En celular, las tarjetas recuperan su altura natural, los totales siguen en el flujo y el teclado recorre los campos de las filas abiertas. Si falla una validación nativa en una fila cerrada, el acordeón se abre para mostrar el campo.

### Barra compacta de filtros para tablas

Para listados con muchos registros: filtros rápidos de estado y una sola fila de controles, dentro de la misma tarjeta que la tabla y pegados a su encabezado. Es la alternativa compacta a los filtros progresivos cuando hay pocos filtros (hasta cuatro controles) y se usan todo el tiempo.

```django
<div class="gn-card gn-card--padded">
  <div class="gn-table-toolbar">
    <nav class="gn-pills gn-pills--status" aria-label="Filtros rápidos por vencimiento">
      <a href="?filtro=todos" class="gn-pill-toggle gn-pill-toggle--slate" aria-current="true">Todos<span>14</span></a>
      <a href="?filtro=proximos" class="gn-pill-toggle gn-pill-toggle--warning">Próximos a vencer<span>0</span></a>
      <a href="?filtro=vencidos" class="gn-pill-toggle gn-pill-toggle--critical">Vencidos<span>14</span></a>
      <a href="?filtro=sin_notificar" class="gn-pill-toggle gn-pill-toggle--neutral">Sin notificar<span>14</span></a>
      <a href="?filtro=notificados" class="gn-pill-toggle gn-pill-toggle--good">Notificados<span>0</span></a>
    </nav>
    <form method="get" class="gn-filterbar" role="search" aria-label="Buscar y filtrar matafuegos">
      <input type="hidden" name="filtro" value="{{ filtro_actual }}">
      <div class="gn-filterbar__field gn-filterbar__field--wide">
        <label class="gn-search">{% gn_icon "i-search" %}<span class="gn-visually-hidden">Buscar cliente, matafuego o tipo</span>
          <input type="search" name="q" value="{{ q }}" placeholder="Buscar cliente, matafuego o tipo…"></label>
      </div>
      <div class="gn-filterbar__field">
        <label class="gn-visually-hidden" for="f-tipo">Tipo</label>
        <select class="gn-select" id="f-tipo" name="tipo">…</select>
      </div>
      <div class="gn-filterbar__field">…Estado…</div>
      <div class="gn-filterbar__field gn-filterbar__field--wide">…Cliente…</div>
      <div class="gn-filterbar__actions">
        <button type="submit" class="gn-btn gn-btn--primary">{% gn_icon "i-search" %}Buscar</button>
        <a class="gn-btn gn-btn--tertiary" href="?filtro={{ filtro_actual }}">Limpiar</a>
      </div>
    </form>
  </div>
  <div class="gn-table-wrap"><table class="gn-table gn-table--compact">…</table></div>
</div>
```

- **Fila de controles** (`gn-filterbar`). Cada control va en un `gn-filterbar__field` (crece desde 10 rem); `gn-filterbar__field--wide` le da el doble de espacio (buscador, selector de cliente). Los controles miden `--gn-field-h`. Por debajo de 860 px, los campos comunes ocupan media fila y los anchos y las acciones, la fila entera.
- **Acciones** (`gn-filterbar__actions`). Buscar es el botón primario del producto (`gn-btn--primary`) y Limpiar, un botón de texto (`gn-btn--tertiary`) a su derecha. Miden lo mismo que los controles y quedan alineados con ellos en la misma fila.
- **Etiquetas accesibles.** La barra no muestra rótulos: cada control lleva su `<label>` con `gn-visually-hidden` (o el texto oculto dentro de `gn-search`). El formulario lleva `role="search"` y un `aria-label`.
- **Filtros rápidos de estado** (`gn-pills--status`). Cada filtro conserva su color y su contador aunque no esté elegido, también en cero: borde y texto del tono, contador en una píldora sólida del mismo tono. El elegido se rellena con el tono. Tonos: `gn-pill-toggle--slate`, `--neutral`, `--warning` (ámbar `--gn-tone-amber`, 6,3:1 sobre blanco), `--critical`, `--good`, `--info`.
- **Enlaces o botones.** Si los filtros se resuelven en el servidor, usá enlaces con `aria-current="true"` en el elegido (y `<nav>` con nombre). Si filtran en el navegador, usá botones con `aria-pressed` dentro de `data-gn-pills`.
- **Combinación.** Los filtros rápidos tienen que conservar la búsqueda y los selectores (armá su `href` con los parámetros actuales, sin la página) y el formulario tiene que conservar el filtro rápido (campo oculto). La paginación (`gn_pagination`) conserva todos los parámetros.
- **Ejemplo de uso:** listado de Matafuegos (vencimientos: Todos, Próximos a vencer, Vencidos, Sin notificar, Notificados).

## Tarjetas, indicadores y gráficos

`gn-card` (`__head`, `__body`, `__foot`, `--link`), `gn-kpi`, `gn-grid--2/3/4/main-aside`, `gn-list`, `gn-dl`, `gn-bars`.

Para fichas con espaciado uniforme, agregá uno de estos modificadores a `gn-card`. Funcionan con contenido directo o con `gn-card__head`, `__body` y `__foot`.

| Variante | Padding exterior del contenido |
| --- | --- |
| `gn-card--padded` | 20 px en cada lado mediante `--gn-space-5`. |
| `gn-card--compact` | 12 px mediante `--gn-space-3`. |
| `gn-card--flush` | 0 px. Para tablas, combiná `gn-card gn-card--flush gn-table-wrap` en el mismo contenedor. |

El modificador centraliza el padding en la ficha. Usá `gn-grid` o `gn-filters__group` para separar columnas con `gap` y mantener los 20 px hasta el primer campo. Al migrar desde Bootstrap, quitá `p-3`/`p-4`, `row`, `g-*` y `col-*` de esa grilla para eliminar el margen negativo y el padding de las columnas. Una `gn-card` sin modificador conserva su espaciado previo.

Gráficos sin librerías: `<div class="gn-chart" data-gn-chart="line" data-gn-source="id-json" data-gn-unit="MWh" data-gn-title="…">` y `data-gn-chart="donut"`. Los datos van en `{{ datos|json_script:"id-json" }}` como `[{"label": "May", "value": 2580}]`. Cada gráfico incluye una tabla oculta para lectores de pantalla.

## Estados e interacción

- **Badges**: `gn-badge gn-badge--good|warning|critical|info|neutral|brand|solid`, `--dot`. Tag: `{% gn_badge "Vencido" "critical" True %}`.
- **Alertas**: `gn-alert gn-alert--good|warning|critical|info`, cierre con `data-gn-dismiss`.
- **Notificaciones**: `GN.toast("Mensaje", {kind: "good", title: "…"})`. Los `messages` de Django se muestran solos (`{% gn_messages_json %}` en el layout).
- **Modales**: `<dialog class="gn-modal" id="x">` + botón `data-gn-modal-open="x"`. Usá `gn-btn gn-btn--tertiary` para Cancelar, `gn-btn gn-btn--primary` para Confirmar o `gn-btn gn-btn--danger gn-btn--solid` para una acción destructiva. Para un cierre solo con ícono, usá `gn-btn gn-btn--ghost gn-btn--icon gn-btn--sm` con `aria-label="Cerrar"`. El cierre se maneja con `data-gn-modal-close`, `Esc` o clic en el fondo.
- **Tooltips**: `data-gn-tooltip="Texto"`.
- **Acordeones**: `<div class="gn-accordion"><details><summary>…</summary><div class="gn-accordion__body">…</div></details></div>`.
- **Pasos**: `<ol class="gn-steps">` con `li.is-done` / `li.is-current`.
- **Vacío y carga**: `gn-empty`, `gn-skeleton`.

## Accesibilidad

- Foco visible en todos los controles (`--gn-focus`).
- Sidebar: `aria-current`, `aria-expanded`, `/` para buscar, flechas para recorrer, `Esc` cierra el cajón móvil, foco atrapado en el cajón.
- Dropdowns: `aria-expanded`, flechas, `Home`/`End`, `Esc` devuelve el foco.
- Pestañas: patrón WAI-ARIA con flechas.
- Fecha y hora: botón con `aria-haspopup="dialog"` y `aria-expanded`; panel `role="dialog"` con nombre; grilla de Cally con días como botones (`aria-pressed`, `aria-current="date"`, nombre completo «13 de noviembre») y el mes anunciado en `aria-live`; formato del campo anunciado por `aria-describedby`; `Esc` devuelve el foco al botón. Verificado con Chromium en `tests/visual/test_datetime.py`.
- Mensajes dinámicos anunciados con `aria-live` (`GN.announce()`).
- Se respeta `prefers-reduced-motion`.
