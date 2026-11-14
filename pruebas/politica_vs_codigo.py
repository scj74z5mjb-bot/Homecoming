"""Comprueba que lo que dice la politica de privacidad sigue siendo cierto en el codigo.
Uso: python3 -I politica_vs_codigo.py <index.html> <encuesta.html>
Sin argumentos (desde pruebas/, como las demas de CLAUDE.md): ../app/index.html y ../app/encuesta.html de esta copia (spec 6v8.10 punto 5).
Falla (exit 1) si aparece una salida de red nueva o si cambian las condiciones que la politica describe.
Viene de /mnt/project-files/legal/ (14 nov); solo se agrego lo de correr sin argumentos."""
import re, sys, os
if len(sys.argv) < 3:
    _app = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app')
    sys.argv[1:] = [os.path.join(_app, 'index.html'), os.path.join(_app, 'encuesta.html')]
idx = open(sys.argv[1], encoding='utf-8').read()
idx = '\n'.join(l for l in idx.split('\n') if 'const WEBP=' not in l)
enc = open(sys.argv[2], encoding='utf-8').read()
fallas = []
def chk(cond, msg):
    if not cond: fallas.append(msg)
# 1. Las unicas llamadas de red de la app son al calendario (/api/cal/) y al respaldo (/api/sync)
apis = re.findall(r'(fetch\(|XMLHttpRequest|sendBeacon|new WebSocket|EventSource\(|importScripts\()', idx)
fetch_targets = set(re.findall(r'fetch\(\s*([A-Za-z_]+)', idx))
chk(fetch_targets <= {'CAL_API', 'API'}, f'fetch a destinos nuevos: {fetch_targets}')
chk(not [a for a in apis if a != 'fetch('], f'otras APIs de red: {set(apis)}')
# 2. Ningun dominio externo cargado (fuentes, analitica, anuncios); solo xmlns de SVG y wa.me
urls = set(re.findall(r'https?://([a-zA-Z0-9.-]+)', idx))
chk(urls <= {'www.w3.org', 'wa.me'}, f'dominios externos en la app: {urls - {"www.w3.org", "wa.me"}}')
chk(not re.search(r'document\.cookie\s*=', idx), 'la app escribe cookies')
# 3. El respaldo con servidor sigue apagado por defecto
chk('const SW_RESPALDO=window.HC_RESPALDO===true' in idx, 'el interruptor del respaldo cambio')
# 4. El calendario por suscripcion no lleva montos: en modo sub, DESCRIPTION usa cal_desc
chk("icsEsc(sub?t('cal_desc'):t('rem_desc',{amount:amt}))" in idx, 'cambio lo que el calendario sube (posibles montos)')
m = re.search(r'cal_desc:"([^"]*)"', idx)
chk(m and not re.search(r'[₡$]|\{amount', m.group(1)), 'cal_desc lleva montos')
# 5. La encuesta solo sale por WhatsApp (o copiar); sin fetch ni otros dominios
chk(not re.search(r'fetch\(|XMLHttpRequest|sendBeacon', enc), 'la encuesta manda datos por red')
eurls = set(re.findall(r'https?://([a-zA-Z0-9.-]+)', enc)) - {'www.w3.org'}
chk(eurls <= {'wa.me'}, f'la encuesta usa otros dominios: {eurls}')
# 6. Direcciones armadas por pedazos ('https:'+'//...') o imagenes/scripts creados con src externo
chk(not re.search(r'["\'`]https?:["\'`]|["\'`]//[a-z0-9]', idx), 'URL armada por pedazos (posible salida de red escondida)')
otros = re.findall(r"new Image\(\);[^;]*?\.src=([^;]{0,20})", idx) + re.findall(r'createElement\(["\']script["\']\)', idx)
chk(all(o.startswith("'stk/") for o in otros), f'la app crea imagenes o scripts con origen nuevo: {otros}')
# 7. «Borrar todo» borra el calendario del servidor
chk('if(CAL)calDelete();' in idx, '«Borrar todo» ya no borra el calendario del servidor')
# 8. El titulo de los eventos del calendario no lleva montos: en remindersICS no hay money( fuera de la DESCRIPTION sin suscripcion
m = re.search(r'function remindersICS\(sub\)\{(.*?)\nfunction ', idx, re.S)
cuerpo = (m.group(1) if m else '').replace("icsEsc(sub?t('cal_desc'):t('rem_desc',{amount:amt}))", '')
chk(m is not None, 'no encontre remindersICS')
titulos = re.findall(r'title=(t\([^;]*?\))[,;]', cuerpo)
chk(sorted(set(titulos)) == ["t('rem_pay_title')", "t('rem_title',{name:d.name})"], f'el titulo del calendario cambio: {titulos}')
chk(all(x in ("'SUMMARY:'+icsEsc(title)",) for x in re.findall(r"'SUMMARY:'\+[^,]*", cuerpo)), 'el SUMMARY del calendario cambio')
if fallas:
    print('FALLA:'); [print(' -', f) for f in fallas]; sys.exit(1)
print('OK: la politica coincide con el codigo (8 grupos de comprobaciones)')
