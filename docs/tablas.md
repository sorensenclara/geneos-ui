# Tablas

Una sola familia de tablas para todos los productos GENEOS. La base es la misma tabla HTML; las variantes son clases que se suman. Ningún producto escribe CSS o JS propio para ordenar, buscar, seleccionar, editar o apilar filas en el celular.

## 1. Variantes y capacidades

### Variantes de presentación

| Clases | Escritorio | Celular (≤ 860 px) | Desde |
|---|---|---|---|
| `gn-table` | Filas de ~44–60 px, ancho automático | — (scroll horizontal) | 0.2 |
| `+ gn-table--responsive` | Igual | Tarjeta por fila, rótulo arriba del valor | 0.2 |
| `+ gn-table--accordion` | Igual | Fila cerrada con un resumen; se abre para ver el resto | 0.2 |
| `+ gn-table--compact` | **Filas de 36 px, ancho fijo, una línea con «…»** | Con `--responsive`: tarjetas de altura natural | 0.10.0rc1 |
| `+ gn-table--editable` | Campos de 28 px; Enter / Mayús+Enter pasan a la fila siguiente o anterior | Los campos ocupan el ancho de la tarjeta | 0.10.0rc1 |
| `gn-table--compact + gn-table--fit` | Filas de 36 px, **anchos según el contenido**, el texto largo se corta en `--gn-table-fit-max` | — | 0.10.0rc2 |
| `+ gn-table--inline` | — | **Rótulo y valor en una línea**; primera línea con casilla, título y acciones; con acordeón, filas cerradas de 52–60 px | 0.10.0rc2 |

`--fit` solo se usa junto con `--compact`. `--inline` solo actúa con `--responsive`. Las demás combinaciones son libres.

### Capacidades (en cualquier variante)

| Capacidad | Marcado |
|---|---|
| Orden en el servidor | `{% gn_sort_th %}` y, para el celular, `{% gn_sort_select "…" %}` |
| Orden en el navegador | `data-gn-sort="client"`, `data-gn-type`, `data-gn-sort-key`, `{% gn_sort_select "…" table="id" %}` |
| Búsqueda en el navegador | `<input type="search" data-gn-table-search="id">` y `tr.gn-table-empty` |
| Selección y acciones masivas | `td.gn-row-select`, `data-gn-select-all`, `data-gn-select-count`, `data-gn-select-action`, evento `gn:selection` |
| Totales | `tfoot` (la compacta y la editable lo destacan solas); `tfoot.gn-table__totals` para líneas rótulo / valor en el celular |
| Encabezado y totales fijos | `gn-table-wrap--scroll` y `gn-table-wrap--sticky-totals` |
| Paginación y filtros | `{% gn_pagination %}`, `gn-filters`, `gn-pills`: sin cambios |

## 2. Cómo elegir (criterios para personas e IA)

Contestá con la pantalla real:

1. ¿El usuario **edita valores** en la tabla (cantidades, precios)? → `--editable` (con `--compact` si son muchas líneas).
2. ¿Las columnas y su contenido **los conoce quien diseña la pantalla**? → `--compact` con anchos en el encabezado.
   ¿O el listado **se genera** (un CRUD, columnas configurables, textos de largo variable)? → `--compact --fit`.
3. ¿Hay **más de 15 filas**, totales o hay que comparar filas? → compacta; si no, estándar.
4. En el celular: ¿con **2–3 datos** ya se decide? → `--accordion`. ¿Son **valores cortos** que conviene ver juntos? → `--inline`. Las dos se combinan en los listados largos de trabajo diario.
5. ¿Se actúa sobre **varias filas a la vez**? → selección con barra de acciones.

| Pantalla típica | Clases |
|---|---|
| Líneas de un pedido o comprobante que se editan | `gn-table gn-table--compact gn-table--editable gn-table--responsive gn-table--accordion` |
| Detalle de un comprobante, solo lectura, con totales | `gn-table gn-table--compact gn-table--responsive` + anchos + `tfoot` |
| Listado generado, largo, de trabajo diario (padrón, cuotas, pagos, deudas) | `gn-table gn-table--compact gn-table--fit gn-table--inline gn-table--responsive gn-table--accordion` + selección |
| Listado generado con pocas columnas (configuración) | `gn-table gn-table--compact gn-table--fit gn-table--inline gn-table--responsive` |
| Muchas columnas o textos largos que se leen completos | `gn-table gn-table--responsive gn-table--accordion` |
| Pocas filas, consulta ocasional | `gn-table gn-table--responsive` |
| Dos columnas concepto / valor | No es una tabla: `gn-dl` |

**Árbol rápido (agentes):**

```
¿se editan valores?                      → compact + editable (+ responsive accordion)
¿columnas conocidas y pocas?             → compact + anchos en <th>
¿listado generado o textos variables?    → compact + fit
¿celular: decide con 2–3 datos?          → + responsive + accordion
¿celular: valores cortos juntos?         → + responsive + inline
¿acciones sobre varias filas?            → + selección
```

Ante la duda, la de **menos altura en el celular** siempre que el usuario pueda decidir sin abrir la fila.

**Reglas que no cambian con la variante:** el mismo HTML para escritorio y celular; lo que se ordena o filtra en el servidor sigue en el servidor; las acciones frecuentes en `td.is-actions` con `aria-label`; las destructivas o raras en «Más acciones»; nada interactivo por debajo de 44 px en el celular.

## 3. API

### Compacta (`gn-table--compact`)

Filas de 36 px (`--gn-table-row-h`), padding 2 × 8 px, una línea con «…», `table-layout: fixed`. **Definí los anchos** de las columnas cortas en el `<th>` o con `<colgroup>`, incluida la de acciones (`<th class="is-actions" style="width:88px">`); sin ancho, una columna fija recibe una parte igual del espacio y la de acciones (`width: 1%`) queda angosta. La casilla de selección (`th.gn-row-select`) ya mide 40 px. `gn-table__truncate` corta un texto conservando el contenido completo en el HTML.

### Editable (`gn-table--editable`)

`gn-input` y `gn-select` de 28 px dentro de las celdas. Cada campo con nombre accesible. Enter / Mayús+Enter recorren los inputs con el mismo `data-gn-table-input` del mismo `tbody`; un valor inválido conserva el foco y, en el acordeón, abre la fila. `data-gn-row-state="editing" | "invalid"` destaca la fila. Acciones dentro de `<span class="gn-table__actions">`.

### Fit (`gn-table--compact gn-table--fit`)

`table-layout: auto`: cada columna toma el ancho de su contenido; con el texto en una línea. Las celdas de texto tienen un máximo de `--gn-table-fit-max` (28 caracteres por defecto); cuando falta espacio, el texto se corta con «…»; cuando sobra, las columnas se reparten el espacio libre. La casilla y las acciones nunca se comprimen. Para cambiar el máximo en una tabla: `style="--gn-table-fit-max: 36ch"`.

### Inline (`gn-table--inline`, con `--responsive`)

En el celular: rótulo a la izquierda y valor a la derecha. Sin acordeón, la primera línea de la tarjeta junta la casilla (`td.gn-row-select`), el título (`td.is-title`) y las acciones. Con acordeón, el resumen mide 52–60 px; el título y los datos se cortan con «…» y se ven completos al abrir la fila. Las celdas con campos (`input`, `select`, `textarea`) mantienen el rótulo arriba, así que convive con la editable.

### Resumen del acordeón

```html
<td class="gn-row-summary"><button type="button" class="gn-row-summary__btn" aria-expanded="false">
  <span class="gn-row-summary__main"><span class="gn-row-summary__title">…</span><span class="gn-row-summary__meta">…</span></span>
  <span class="gn-row-summary__end">$ 1.200,00<span class="gn-badge …">Pagado</span></span>
  {% gn_icon "i-chevdown" %}
</button></td>
```

`td.gn-accordion-hide` evita repetir al abrir lo que ya está en el resumen.

### Orden

- **Servidor:** `{% gn_sort_th "Fecha" "fecha" %}` en el encabezado y `{% gn_sort_select "-fecha=Más recientes|nombre=Nombre" %}` para el celular. Envía `?o=` y conserva filtros, búsqueda y tamaño de página; vuelve a la página 1. Sin JS muestra «Aplicar».
- **Navegador:** `data-gn-sort="client"` en la tabla; en cada `<th>`, `data-gn-sort-key` y `data-gn-type` (`text`, `number`, `date`). Valor de la celda: `data-value`, el valor del campo (editable) o el texto (`1.234,50`, `dd/mm/aaaa`). Vacíos al final. `{% gn_sort_select "…" table="id" %}` queda sincronizado con el encabezado.

`gn_sort_select` admite `param`, `label`, `always=True` (también en escritorio) e `id`.

### Selección y acciones masivas

```html
<div class="gn-table-tools">
  <div class="gn-table-selbar">
    <label class="gn-check gn-row-select__hit"><input type="checkbox" data-gn-select-all="cuotas"><span>Todos</span></label>
    <span class="gn-table-selbar__count" data-gn-select-count="cuotas" aria-hidden="true">0 seleccionados</span>
    <button type="submit" class="gn-btn gn-btn--secondary gn-btn--sm" data-gn-select-action="cuotas" disabled>Notificar</button>
  </div>
</div>
<table class="gn-table …" id="cuotas">
  <thead><tr><th class="gn-row-select"><label class="gn-check gn-row-select__hit"><input type="checkbox" data-gn-select-all><span class="gn-visually-hidden">Seleccionar todos</span></label></th>…</tr></thead>
  <tbody><tr><td class="gn-row-select"><label class="gn-check gn-row-select__hit"><input type="checkbox" name="ids" value="12"><span class="gn-visually-hidden">Seleccionar …</span></label></td>…</tr></tbody>
</table>
```

- «Todos» marca solo las filas visibles (respeta la búsqueda) y queda indeterminado con una selección parcial. El de afuera de la tabla (`data-gn-select-all="id"`) hace falta para el celular.
- `tr.is-selected`, cantidad, botones habilitados con al menos una fila y evento `gn:selection` (`detail.count`, `detail.values`).
- La acción la define el producto (formulario, vista): la librería no decide qué se hace con la selección.
- En el acordeón la casilla queda visible con la fila cerrada y no la abre. En la editable, la fila en edición conserva su color aunque esté seleccionada.
- En una tabla con columna de resumen y de selección, el orden por columnas sigue funcionando.

### Búsqueda en el navegador

`<input type="search" data-gn-table-search="id">`: sin distinguir mayúsculas ni tildes, todas las palabras, anuncia la cantidad. `data-gn-search-text` en el `tr` para buscar sobre otro texto. Una fila `tr.gn-table-empty` con `hidden` muestra «sin resultados» y queda siempre al final al ordenar.

### JavaScript

Se inicia solo con `GN.init()`, también en contenido cargado por HTMX. `GN.sortTable(table, th, "ascending"|"descending")`, `GN.filterTable(table, texto)`, `GN.syncSelection(table)`.

## 4. Compatibilidad

- `gn-table--compact`, `gn-table--editable`, `gn-table-wrap--scroll` y `--sticky-totals` se ven y funcionan como en v0.10.0rc1 (comparado elemento por elemento con `tests/visual/comparar_dom.py`).
- `gn-table--responsive` y `gn-table--accordion` funcionan como en 0.9.0. Cambios visibles aprobados el 18/11/2026: íconos de 20 px en los botones de ícono hijos directos de `.is-actions` (no alcanza a `.gn-table__actions`), menú «Más acciones» alineado y, en el celular, área táctil de 44 px y acciones de la fila abierta del acordeón en línea (salvo en la editable).
- Las reglas nuevas solo actúan con clases nuevas. Donde tocan una propiedad que ya define otra regla, tienen más especificidad (`tests/test_tablas.py` lo comprueba): el resultado no depende del orden de declaración.

## 5. Pendiente

- Adaptación al ancho del contenedor (`@container`): hoy el cambio a tarjetas depende del ancho de la ventana.
- Selección entre páginas.
