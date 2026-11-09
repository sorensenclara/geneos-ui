# Pendientes

Funcionalidades y recursos que existen en los productos o que se necesitan, pero que todavía no se incorporan a GENEOS UI. Relevado sobre las ramas de trabajo (`2026`, `2026-cereales`, `2026-vid`); los repositorios de los productos no se modificaron.

## Funcionalidades

| Producto | Funcionalidad | Situación | Decisión |
| --- | --- | --- | --- |
| GEAGRO Cereales y Vid | Historial (portal del productor) | Existe el template `agro_system/templates/pages/historial.html`, pero ninguna URL lo sirve y no figura en `templates/partials/sidebar.html`. | No se agrega al sidebar hasta que tenga URL y navegación activa (27/10/2026). |

## Accesibilidad y componentes (relevado en GEPIX v2)

Detectado al integrar GENEOS UI 0.6.0 en el panel de GEPIX v2 (ramas `feature/v2-navegacion` y `feature/v2-panel-juegos`, noviembre de 2026). Solo registro: la biblioteca no se modificó.

| N.º | Prioridad | Componente | Situación | Qué falta |
| --- | --- | --- | --- | --- |
| 26 | Alta | Botón de usuario (`.gn-user-chip`) | En tablet y celular el botón muestra solo las iniciales y axe informa `button-name`: el lector de pantalla no anuncia un nombre. | Nombre accesible con el nombre de la persona y la acción (por ejemplo, `aria-label="Menú de Clara Sorensen"`) cuando se ocultan el nombre y el rol. |
| 20 | Media | Menú lateral (`.gn-nav`) | axe informa `list`: la lista del menú contiene elementos que no son `<li>` (títulos de sección y grupos). | Marcado de lista válido: títulos de sección fuera de la `<ul>` o dentro de `<li role="presentation">`, y subgrupos como `<ul>` anidadas. |
| 21 | Media | Pestaña de preferencias (`.gn-prefs__tab`) | En tablet y celular la pestaña fija del borde izquierdo queda encima del contenido (campos, tarjetas y tablas). | Ubicación que no tape contenido en pantallas angostas (por ejemplo, dentro del menú de usuario o con margen reservado). |
| 25 | Media | Tipografía | La hoja de estilos carga Inter desde Google Fonts: sin conexión externa la fuente no carga (errores en consola) y el pedido sale a un tercero. | Opción de fuente local incluida en la distribución (`static/geneos_ui/fonts`) y la carga externa solo como alternativa. |

## Propuestas para próximas versiones (relevado en GEPIX v2)

| Propuesta | Situación en GEPIX v2 | Qué haría falta en GENEOS UI |
| --- | --- | --- |
| Menú en acordeón | GEPIX cierra los grupos abiertos al abrir otro, salvo el grupo activo, con código propio en `static/panel/panel.js` (solo menú vertical). | Opción del componente de navegación (por ejemplo, `data-gn-nav-accordion`) con el mismo comportamiento, documentada en el catálogo. |
| Filtros como enlaces | El listado de juegos usa `.gn-pill-toggle` como enlaces con `aria-current="true"`; GENEOS UI solo define el estado `aria-pressed` (botones). | Estado `[aria-current]` para `.gn-pill-toggle` y ejemplo de filtros que funcionan sin JavaScript. |
| Base de páginas públicas | Las páginas de jugadores (ingreso por QR, juegos, cupones) y otras páginas públicas no usan el layout del panel. | Plantilla base pública (sin menú lateral, con encabezado de marca, preferencias de tema y tipografía) para productos con páginas abiertas al público. |

## Íconos originales

| Producto | Ítem | Interfaz | Hoy en el producto | En GENEOS UI | Qué falta |
| --- | --- | --- | --- | --- | --- |
| GEAGRO Vid | Fenología | Portal del productor | `mdi mdi-sprout-outline` | Marcador pendiente | Ícono original definitivo, versión blanca para el sidebar. |
| GEAGRO Vid | Informes | Portal del productor | `mdi mdi-chart-bar` | Marcador pendiente | Ícono original definitivo en SVG blanco o monocromático. El PNG a color «GEAGRO - Icon Gráficos» queda como recurso disponible y no se usa en el sidebar. |
| GEAGRO Vid | Monitoreo de cultivo | Backoffice (Jazzmin, app `crop_monitoring`) | Sin ícono asignado en `JAZZMIN_SETTINGS["icons"]` | Marcador pendiente en la referencia del backoffice | Ícono original definitivo. |

Los pendientes de íconos están registrados en `geneos_ui/product_icons.json` con estado `pendiente` y sin archivo. Cuando lleguen los archivos definitivos, se agregan a la rama del producto y se vuelve a ejecutar `tools/import_product_icons.py`.
