"""Catálogo de íconos de acción de GENEOS UI.

Cada acción tiene una clave estable (``slug``), el nombre que se muestra, la clave
real de ``gn_icon`` (un ``<symbol>`` del sprite) y el tono del botón circular
``gn-btn--icon-soft``. Dos acciones pueden compartir el mismo dibujo con nombres
distintos (por ejemplo Iniciar y Reanudar).

Lo usan el tag ``{% gn_action %}``, la galería del catálogo y las pruebas.
"""

# Tonos del botón circular: clase ``gn-btn--tone-<clave>`` y tokens ``--gn-tone-<clave>``.
TONES = {
    "blue": "Azul",
    "orange": "Naranja",
    "green": "Verde",
    "amber": "Ámbar",
    "red": "Rojo",
    "violet": "Violeta",
    "slate": "Gris azulado",
    "whatsapp": "Verde WhatsApp",
}

# Valores de referencia de cada tono (claro, oscuro). Los tokens viven en tokens.css;
# las pruebas verifican que coincidan y que el contraste alcance.
TONE_VALUES = {
    "blue": ("#145AA0", "#8CBEF5"),
    "orange": ("#A34C00", "#F5AE6E"),
    "green": ("#137247", "#6FD3A3"),
    "amber": ("#805700", "#E9C15A"),
    "red": ("#B42328", "#F59A9C"),
    "violet": ("#6941A5", "#C1A9F2"),
    "slate": ("#475569", "#B8C2D0"),
    "whatsapp": ("#14734E", "#62D69C"),
}


def tones():
    """Tonos con nombre y valores de referencia, para el catálogo y la documentación."""
    return [{"key": k, "label": v, "light": TONE_VALUES[k][0], "dark": TONE_VALUES[k][1]} for k, v in TONES.items()]


# (slug, acción, clave de gn_icon, tono, dibujo)
CATEGORIES = [
    ("consultar", "Consultar y organizar", [
        ("ver-detalle", "Ver detalle", "i-eye", "slate", "Ojo"),
        ("ver-historial", "Ver historial", "i-history", "slate", "Reloj con flecha hacia atrás"),
        ("ver-actividad", "Ver actividad", "i-activity", "slate", "Lista con marcas de tiempo"),
        ("abrir-ficha", "Abrir ficha relacionada", "i-link", "slate", "Eslabón"),
        ("abrir-enlace", "Abrir enlace externo", "i-external", "slate", "Cuadrado con flecha diagonal saliente"),
        ("ver-ubicacion", "Ver ubicación", "i-map-pin", "slate", "Pin de mapa"),
        ("ver-calendario", "Ver en calendario", "i-calendar", "slate", "Calendario"),
        ("ver-adjuntos", "Ver adjuntos", "i-paperclip", "slate", "Clip"),
        ("ver-observaciones", "Ver observaciones", "i-comment", "slate", "Globo de diálogo con líneas"),
        ("ver-estadisticas", "Ver estadísticas", "i-bars", "slate", "Gráfico de barras"),
        ("ver-pendientes", "Ver pendientes", "i-list-clock", "amber", "Lista con reloj"),
        ("fijar", "Fijar fila", "i-pin", "slate", "Chincheta"),
        ("favorito", "Marcar como favorito", "i-star", "amber", "Estrella"),
        ("cambiar-orden", "Cambiar orden", "i-sort", "slate", "Flechas verticales"),
        ("mas-acciones", "Más acciones", "i-more", "slate", "Tres puntos horizontales"),
        ("expandir", "Expandir o contraer fila", "i-chevdown", "slate", "Chevron abajo (i-chevup al contraer)"),
    ]),
    ("editar", "Editar y gestionar registros", [
        ("editar", "Editar", "i-pencil", "blue", "Lápiz diagonal de la captura de Clientes"),
        ("guardar", "Guardar", "i-save", "green", "Disquete"),
        ("agregar", "Agregar elemento relacionado", "i-plus", "blue", "Signo más"),
        ("duplicar", "Duplicar registro", "i-copy-plus", "blue", "Dos hojas superpuestas con un más"),
        ("copiar", "Copiar dato", "i-copy", "slate", "Dos hojas superpuestas"),
        ("mover", "Mover a otro grupo", "i-folder-move", "blue", "Carpeta con flecha"),
        ("vincular", "Vincular registros", "i-link-plus", "blue", "Eslabón con un más"),
        ("desvincular", "Desvincular registros", "i-unlink", "red", "Eslabón abierto"),
        ("asignar", "Asignar responsable", "i-user-plus", "blue", "Persona con un más"),
        ("cambiar-responsable", "Cambiar responsable", "i-user-swap", "blue", "Persona con flechas de intercambio"),
        ("permisos", "Administrar permisos", "i-shield-key", "violet", "Escudo con llave"),
        ("etiquetar", "Agregar etiqueta", "i-tag-plus", "blue", "Etiqueta con un más"),
        ("archivar", "Archivar", "i-archive", "slate", "Caja de archivo con flecha hacia abajo"),
        ("restaurar", "Restaurar", "i-archive-restore", "blue", "Caja de archivo con flecha hacia arriba"),
        ("eliminar", "Eliminar", "i-trash-can", "red", "Tacho de la captura de Clientes"),
    ]),
    ("comunicar", "Contactar y comunicar", [
        ("redactar-correo", "Redactar correo", "i-mail", "blue", "Sobre"),
        ("enviar-correo", "Enviar por correo", "i-mail-send", "blue", "Sobre con flecha saliente"),
        ("whatsapp", "Abrir WhatsApp", "i-whatsapp", "whatsapp", "Globo redondo con teléfono"),
        ("llamar", "Llamar", "i-phone", "blue", "Auricular telefónico"),
        ("enviar-mensaje", "Enviar mensaje", "i-message-send", "blue", "Globo de diálogo con flecha saliente"),
        ("comentar", "Agregar comentario", "i-comment-plus", "blue", "Globo de diálogo con un más"),
        ("notificar", "Notificar", "i-bell", "blue", "Campana"),
        ("programar-aviso", "Programar aviso", "i-bell-clock", "violet", "Campana con reloj"),
        ("silenciar", "Silenciar avisos", "i-bell-off", "slate", "Campana tachada"),
        ("compartir", "Compartir", "i-share", "blue", "Tres nodos conectados"),
    ]),
    ("documentos", "Documentos, archivos y facturación", [
        ("abrir-pdf", "Abrir PDF", "i-file-pdf", "orange", "Hoja con esquina doblada y letras PDF"),
        ("descargar-pdf", "Descargar PDF", "i-file-pdf-down", "orange", "Hoja PDF con flecha hacia abajo"),
        ("descargar", "Descargar archivo", "i-download", "slate", "Flecha hacia abajo sobre bandeja"),
        ("subir", "Subir archivo", "i-upload", "blue", "Flecha hacia arriba sobre bandeja"),
        ("adjuntar", "Adjuntar archivo", "i-paperclip-plus", "blue", "Clip con un más"),
        ("exportar", "Exportar datos", "i-table-export", "blue", "Tabla con flecha saliente"),
        ("importar", "Importar datos", "i-table-import", "blue", "Tabla con flecha entrante"),
        ("imprimir", "Imprimir", "i-printer", "orange", "Impresora"),
        ("emitir-comprobante", "Emitir comprobante", "i-receipt", "orange", "Recibo"),
        ("facturar", "Facturar", "i-cash-register", "orange", "Caja registradora"),
        ("ver-factura", "Ver factura", "i-invoice", "orange", "Hoja de factura con símbolo monetario"),
        ("registrar-pago", "Registrar pago", "i-cash-check", "green", "Billete con tilde"),
        ("anular-comprobante", "Anular comprobante", "i-receipt-x", "red", "Recibo con una cruz"),
        ("generar-informe", "Generar informe", "i-file-chart", "orange", "Hoja con gráfico"),
        ("generar-etiqueta", "Generar etiqueta u oblea", "i-label-code", "orange", "Etiqueta rectangular con código"),
        ("ver-qr", "Ver código QR", "i-qr", "slate", "Cuadrícula QR"),
    ]),
    ("flujos", "Flujos y cambios de estado", [
        ("iniciar", "Iniciar", "i-play", "blue", "Triángulo hacia la derecha"),
        ("pausar", "Pausar", "i-pause", "amber", "Dos barras verticales"),
        ("reanudar", "Reanudar", "i-play", "blue", "Triángulo hacia la derecha"),
        ("finalizar", "Finalizar", "i-check-circle", "green", "Tilde dentro de un círculo"),
        ("aprobar", "Aprobar", "i-check", "green", "Tilde"),
        ("rechazar", "Rechazar", "i-x-circle", "red", "Cruz dentro de un círculo"),
        ("cancelar", "Cancelar trámite u orden", "i-ban", "red", "Círculo con barra diagonal"),
        ("reabrir", "Reabrir", "i-reopen", "blue", "Flecha circular con punta hacia arriba"),
        ("activar", "Activar", "i-toggle-on", "green", "Interruptor encendido"),
        ("desactivar", "Desactivar", "i-toggle-off", "slate", "Interruptor apagado"),
        ("bloquear", "Bloquear", "i-lock", "red", "Candado cerrado"),
        ("desbloquear", "Desbloquear", "i-unlock", "blue", "Candado abierto"),
        ("marcar-revision", "Marcar para revisión", "i-flag", "amber", "Bandera"),
        ("programar", "Programar", "i-calendar-clock", "violet", "Calendario con reloj"),
        ("reprogramar", "Reprogramar", "i-calendar-repeat", "violet", "Calendario con flecha circular"),
        ("automatizar", "Automatizar", "i-zap", "violet", "Rayo"),
        ("sincronizar", "Sincronizar", "i-sync", "blue", "Dos flechas circulares"),
        ("reintentar", "Reintentar", "i-retry", "blue", "Flecha circular"),
        ("deshacer", "Deshacer", "i-undo", "slate", "Flecha curva hacia la izquierda"),
    ]),
]

# Símbolos que ya estaban en el sprite antes de 0.10.x y que el catálogo reutiliza.
REUSED = frozenset(
    "i-eye i-calendar i-bars i-sort i-more i-chevdown i-chevup i-plus i-user-plus i-mail i-phone i-bell "
    "i-download i-upload i-receipt i-check-circle i-check i-x-circle i-lock i-flag".split()
)

ACTIONS = {
    slug: {"slug": slug, "label": label, "icon": icon, "tone": tone, "drawing": drawing, "category": cat}
    for cat, _title, rows in CATEGORIES
    for slug, label, icon, tone, drawing in rows
}


def get(slug):
    """Datos de una acción del catálogo, o ``None`` si la clave no existe."""
    return ACTIONS.get(slug)


def gallery():
    """Categorías con sus acciones, en el orden del catálogo."""
    return [
        {"key": cat, "title": title,
         "actions": [{**ACTIONS[slug], "tone_label": TONES[ACTIONS[slug]["tone"]], "reused": ACTIONS[slug]["icon"] in REUSED}
                     for slug, *_ in rows]}
        for cat, title, rows in CATEGORIES
    ]
