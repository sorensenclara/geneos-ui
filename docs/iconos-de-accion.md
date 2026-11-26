# Íconos de acción

Catálogo de acciones para tablas y fichas de todos los productos. Fuente: `geneos_ui/action_icons.py` (clave, nombre, ícono y tono). Lo usan el tag `{% gn_action "<clave>" %}`, la sección **Íconos de acción** del catálogo (`/ui-kit/#iconos-de-accion`) y `tests/test_action_icons.py`, que verifica que cada clave resuelva a un `<symbol>` válido en los dos sprites y el contraste de los tonos.

Componente y variables: ver [Botón circular de acción](componentes.md#botón-circular-de-acción-gn-btn--icon-soft).

- **Reutilizado**: el símbolo ya existía en el sprite. **Nuevo**: agregado en esta versión con el mismo trazo de 1,8.
- Los íconos de módulo siguen siendo los originales de cada producto ([`iconografia.md`](iconografia.md)); estos son solo de acción.
- `i-receipt`, `i-bars` e `i-phone` venían del set de GELECTRIC marcados como «solo GELECTRIC»; ahora son acciones compartidas.
- `i-edit` e `i-trash` siguen disponibles sin cambios. Para el botón circular se usan `i-pencil` e `i-trash-can`, dibujados según la captura de Clientes.
- `i-file-pdf` muestra la hoja con las letras PDF (no reproduce el logotipo de Acrobat). `i-whatsapp` es un globo con teléfono dibujado con el trazo del sprite, no el logotipo oficial.

## Tonos

| Tono | Clase | Claro | Oscuro |
| --- | --- | --- | --- |
| Azul | `gn-btn--tone-blue` | `#145AA0` | `#8CBEF5` |
| Naranja | `gn-btn--tone-orange` | `#A34C00` | `#F5AE6E` |
| Verde | `gn-btn--tone-green` | `#137247` | `#6FD3A3` |
| Ámbar | `gn-btn--tone-amber` | `#805700` | `#E9C15A` |
| Rojo | `gn-btn--tone-red` | `#B42328` | `#F59A9C` |
| Violeta | `gn-btn--tone-violet` | `#6941A5` | `#C1A9F2` |
| Gris azulado | `gn-btn--tone-slate` | `#475569` | `#B8C2D0` |
| Verde WhatsApp | `gn-btn--tone-whatsapp` | `#14734E` | `#62D69C` |

En claro el fondo es el tono al 12 % (18 % en hover); en oscuro, al 16 % (24 %). Contraste del ícono sobre su fondo: ≥ 4,5:1 en reposo sobre blanco y en oscuro; ≥ 3:1 en todos los casos (WCAG 1.4.11).

## Consultar y organizar

| Acción | Clave de acción | Clave de `gn_icon` | Dibujo | Tono | Origen |
| --- | --- | --- | --- | --- | --- |
| Ver detalle | `ver-detalle` | `i-eye` | Ojo | Gris azulado | reutilizado |
| Ver historial | `ver-historial` | `i-history` | Reloj con flecha hacia atrás | Gris azulado | nuevo |
| Ver actividad | `ver-actividad` | `i-activity` | Lista con marcas de tiempo | Gris azulado | nuevo |
| Abrir ficha relacionada | `abrir-ficha` | `i-link` | Eslabón | Gris azulado | nuevo |
| Abrir enlace externo | `abrir-enlace` | `i-external` | Cuadrado con flecha diagonal saliente | Gris azulado | nuevo |
| Ver ubicación | `ver-ubicacion` | `i-map-pin` | Pin de mapa | Gris azulado | nuevo |
| Ver en calendario | `ver-calendario` | `i-calendar` | Calendario | Gris azulado | reutilizado |
| Ver adjuntos | `ver-adjuntos` | `i-paperclip` | Clip | Gris azulado | nuevo |
| Ver observaciones | `ver-observaciones` | `i-comment` | Globo de diálogo con líneas | Gris azulado | nuevo |
| Ver estadísticas | `ver-estadisticas` | `i-bars` | Gráfico de barras | Gris azulado | reutilizado |
| Ver pendientes | `ver-pendientes` | `i-list-clock` | Lista con reloj | Ámbar | nuevo |
| Fijar fila | `fijar` | `i-pin` | Chincheta | Gris azulado | nuevo |
| Marcar como favorito | `favorito` | `i-star` | Estrella | Ámbar | nuevo |
| Cambiar orden | `cambiar-orden` | `i-sort` | Flechas verticales | Gris azulado | reutilizado |
| Más acciones | `mas-acciones` | `i-more` | Tres puntos horizontales | Gris azulado | reutilizado |
| Expandir o contraer fila | `expandir` | `i-chevdown` · `i-chevup` | Chevron abajo (i-chevup al contraer) | Gris azulado | reutilizado |

## Editar y gestionar registros

| Acción | Clave de acción | Clave de `gn_icon` | Dibujo | Tono | Origen |
| --- | --- | --- | --- | --- | --- |
| Editar | `editar` | `i-pencil` | Lápiz diagonal de la captura de Clientes | Azul | nuevo |
| Guardar | `guardar` | `i-save` | Disquete | Verde | nuevo |
| Agregar elemento relacionado | `agregar` | `i-plus` | Signo más | Azul | reutilizado |
| Duplicar registro | `duplicar` | `i-copy-plus` | Dos hojas superpuestas con un más | Azul | nuevo |
| Copiar dato | `copiar` | `i-copy` | Dos hojas superpuestas | Gris azulado | nuevo |
| Mover a otro grupo | `mover` | `i-folder-move` | Carpeta con flecha | Azul | nuevo |
| Vincular registros | `vincular` | `i-link-plus` | Eslabón con un más | Azul | nuevo |
| Desvincular registros | `desvincular` | `i-unlink` | Eslabón abierto | Rojo | nuevo |
| Asignar responsable | `asignar` | `i-user-plus` | Persona con un más | Azul | reutilizado |
| Cambiar responsable | `cambiar-responsable` | `i-user-swap` | Persona con flechas de intercambio | Azul | nuevo |
| Administrar permisos | `permisos` | `i-shield-key` | Escudo con llave | Violeta | nuevo |
| Agregar etiqueta | `etiquetar` | `i-tag-plus` | Etiqueta con un más | Azul | nuevo |
| Archivar | `archivar` | `i-archive` | Caja de archivo con flecha hacia abajo | Gris azulado | nuevo |
| Restaurar | `restaurar` | `i-archive-restore` | Caja de archivo con flecha hacia arriba | Azul | nuevo |
| Eliminar | `eliminar` | `i-trash-can` | Tacho de la captura de Clientes | Rojo | nuevo |

## Contactar y comunicar

| Acción | Clave de acción | Clave de `gn_icon` | Dibujo | Tono | Origen |
| --- | --- | --- | --- | --- | --- |
| Redactar correo | `redactar-correo` | `i-mail` | Sobre | Azul | reutilizado |
| Enviar por correo | `enviar-correo` | `i-mail-send` | Sobre con flecha saliente | Azul | nuevo |
| Abrir WhatsApp | `whatsapp` | `i-whatsapp` | Globo redondo con teléfono | Verde WhatsApp | nuevo |
| Llamar | `llamar` | `i-phone` | Auricular telefónico | Azul | reutilizado |
| Enviar mensaje | `enviar-mensaje` | `i-message-send` | Globo de diálogo con flecha saliente | Azul | nuevo |
| Agregar comentario | `comentar` | `i-comment-plus` | Globo de diálogo con un más | Azul | nuevo |
| Notificar | `notificar` | `i-bell` | Campana | Azul | reutilizado |
| Programar aviso | `programar-aviso` | `i-bell-clock` | Campana con reloj | Violeta | nuevo |
| Silenciar avisos | `silenciar` | `i-bell-off` | Campana tachada | Gris azulado | nuevo |
| Compartir | `compartir` | `i-share` | Tres nodos conectados | Azul | nuevo |

## Documentos, archivos y facturación

| Acción | Clave de acción | Clave de `gn_icon` | Dibujo | Tono | Origen |
| --- | --- | --- | --- | --- | --- |
| Abrir PDF | `abrir-pdf` | `i-file-pdf` | Hoja con esquina doblada y letras PDF | Naranja | nuevo |
| Descargar PDF | `descargar-pdf` | `i-file-pdf-down` | Hoja PDF con flecha hacia abajo | Naranja | nuevo |
| Descargar archivo | `descargar` | `i-download` | Flecha hacia abajo sobre bandeja | Gris azulado | reutilizado |
| Subir archivo | `subir` | `i-upload` | Flecha hacia arriba sobre bandeja | Azul | reutilizado |
| Adjuntar archivo | `adjuntar` | `i-paperclip-plus` | Clip con un más | Azul | nuevo |
| Exportar datos | `exportar` | `i-table-export` | Tabla con flecha saliente | Azul | nuevo |
| Importar datos | `importar` | `i-table-import` | Tabla con flecha entrante | Azul | nuevo |
| Imprimir | `imprimir` | `i-printer` | Impresora | Naranja | nuevo |
| Emitir comprobante | `emitir-comprobante` | `i-receipt` | Recibo | Naranja | reutilizado |
| Facturar | `facturar` | `i-cash-register` | Caja registradora | Naranja | nuevo |
| Ver factura | `ver-factura` | `i-invoice` | Hoja de factura con símbolo monetario | Naranja | nuevo |
| Registrar pago | `registrar-pago` | `i-cash-check` | Billete con tilde | Verde | nuevo |
| Anular comprobante | `anular-comprobante` | `i-receipt-x` | Recibo con una cruz | Rojo | nuevo |
| Generar informe | `generar-informe` | `i-file-chart` | Hoja con gráfico | Naranja | nuevo |
| Generar etiqueta u oblea | `generar-etiqueta` | `i-label-code` | Etiqueta rectangular con código | Naranja | nuevo |
| Ver código QR | `ver-qr` | `i-qr` | Cuadrícula QR | Gris azulado | nuevo |

## Flujos y cambios de estado

| Acción | Clave de acción | Clave de `gn_icon` | Dibujo | Tono | Origen |
| --- | --- | --- | --- | --- | --- |
| Iniciar | `iniciar` | `i-play` | Triángulo hacia la derecha | Azul | nuevo |
| Pausar | `pausar` | `i-pause` | Dos barras verticales | Ámbar | nuevo |
| Reanudar | `reanudar` | `i-play` | Triángulo hacia la derecha | Azul | nuevo |
| Finalizar | `finalizar` | `i-check-circle` | Tilde dentro de un círculo | Verde | reutilizado |
| Aprobar | `aprobar` | `i-check` | Tilde | Verde | reutilizado |
| Rechazar | `rechazar` | `i-x-circle` | Cruz dentro de un círculo | Rojo | reutilizado |
| Cancelar trámite u orden | `cancelar` | `i-ban` | Círculo con barra diagonal | Rojo | nuevo |
| Reabrir | `reabrir` | `i-reopen` | Flecha circular con punta hacia arriba | Azul | nuevo |
| Activar | `activar` | `i-toggle-on` | Interruptor encendido | Verde | nuevo |
| Desactivar | `desactivar` | `i-toggle-off` | Interruptor apagado | Gris azulado | nuevo |
| Bloquear | `bloquear` | `i-lock` | Candado cerrado | Rojo | reutilizado |
| Desbloquear | `desbloquear` | `i-unlock` | Candado abierto | Azul | nuevo |
| Marcar para revisión | `marcar-revision` | `i-flag` | Bandera | Ámbar | reutilizado |
| Programar | `programar` | `i-calendar-clock` | Calendario con reloj | Violeta | nuevo |
| Reprogramar | `reprogramar` | `i-calendar-repeat` | Calendario con flecha circular | Violeta | nuevo |
| Automatizar | `automatizar` | `i-zap` | Rayo | Violeta | nuevo |
| Sincronizar | `sincronizar` | `i-sync` | Dos flechas circulares | Azul | nuevo |
| Reintentar | `reintentar` | `i-retry` | Flecha circular | Azul | nuevo |
| Deshacer | `deshacer` | `i-undo` | Flecha curva hacia la izquierda | Gris azulado | nuevo |

## Resumen

76 acciones, 76 símbolos (contando `i-chevup`): 20 reutilizados y 56 nuevos. Iniciar y Reanudar comparten `i-play`.

**Reutilizados:** `i-bars`, `i-bell`, `i-calendar`, `i-check`, `i-check-circle`, `i-chevdown`, `i-chevup`, `i-download`, `i-eye`, `i-flag`, `i-lock`, `i-mail`, `i-more`, `i-phone`, `i-plus`, `i-receipt`, `i-sort`, `i-upload`, `i-user-plus`, `i-x-circle`.

**Nuevos:** `i-activity`, `i-archive`, `i-archive-restore`, `i-ban`, `i-bell-clock`, `i-bell-off`, `i-calendar-clock`, `i-calendar-repeat`, `i-cash-check`, `i-cash-register`, `i-comment`, `i-comment-plus`, `i-copy`, `i-copy-plus`, `i-external`, `i-file-chart`, `i-file-pdf`, `i-file-pdf-down`, `i-folder-move`, `i-history`, `i-invoice`, `i-label-code`, `i-link`, `i-link-plus`, `i-list-clock`, `i-mail-send`, `i-map-pin`, `i-message-send`, `i-paperclip`, `i-paperclip-plus`, `i-pause`, `i-pencil`, `i-pin`, `i-play`, `i-printer`, `i-qr`, `i-receipt-x`, `i-reopen`, `i-retry`, `i-save`, `i-share`, `i-shield-key`, `i-star`, `i-sync`, `i-table-export`, `i-table-import`, `i-tag-plus`, `i-toggle-off`, `i-toggle-on`, `i-trash-can`, `i-undo`, `i-unlink`, `i-unlock`, `i-user-swap`, `i-whatsapp`, `i-zap`.
