"""El nombre del caché de la versión de hoy, fijo (regla 3 de CLAUDE.md).

Las pruebas de caché piden dos cosas: que app/sw.js y APP_V de app/index.html
coincidan, y que el nombre sea este. Con solo la primera, si nadie sube el caché
ni APP_V ninguna falla (Revisión, cierre de la tanda 4, 21 nov).
Al publicar una versión nueva, primero se cambia este nombre y después sw.js y APP_V.
"""
CACHE_HOY = 'homecoming-v8.0-vista7'
