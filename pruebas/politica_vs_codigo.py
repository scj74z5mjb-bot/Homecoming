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
# 2. Ningun dominio externo cargado (fuentes, analitica, anuncios); solo xmlns de SVG, wa.me y el enlace aprobado de la capa 82
urls = set(re.findall(r'https?://([a-zA-Z0-9.-]+)', idx))
kofi = "const KOFI = 'https://ko-fi.com/homecomingcr';"
enlaces_kofi = re.findall(r'https?://ko-fi\.com[^\'"`\s<]*', idx)
chk(urls <= {'www.w3.org', 'wa.me', 'ko-fi.com'} and (not enlaces_kofi or (enlaces_kofi == ['https://ko-fi.com/homecomingcr'] and idx.count(kofi) == 1)),
    f'dominios externos en la app: {urls - {"www.w3.org", "wa.me", "ko-fi.com"}} o Ko-fi fuera de la capa 82')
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
# 9 y 10 (spec 6v8.11 g, S2): lo que el servidor del calendario guarda. Se lee de la misma copia: ../servidor/calendario.mjs y ../app/privacidad.html
_raiz = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), '..')
_cal, _pol = os.path.join(_raiz, 'servidor', 'calendario.mjs'), os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'privacidad.html')
cal = open(_cal, encoding='utf-8').read() if os.path.exists(_cal) else ''
pol = re.sub(r'<[^>]+>', '', open(_pol, encoding='utf-8').read()) if os.path.exists(_pol) else ''
chk(cal and pol, 'no encontre servidor/calendario.mjs o app/privacidad.html junto a la app')
chk('Ko-fi' in pol, 'la política no nombra Ko-fi y la capa 82 sí enlaza a ese sitio')
# 9. Los días sin uso: si el servidor borra solo, la política dice el mismo número; si la política lo dice, el servidor lo hace
m = re.search(r'diasSinUso:\s*(\d+)', cal); n_srv = m.group(1) if m else None
m = re.search(r'(\d+) días sin que', pol); n_pol = m.group(1) if m else None
chk(n_srv == n_pol, f'días sin uso: el servidor dice {n_srv}, la política dice {n_pol}')
if n_srv: chk(re.search(r'tienda\.del\(k\)', cal) and 'r.data.u < limite' in cal, 'el servidor ya no borra los calendarios sin uso')
# 10. El IP: el servidor solo guarda su huella, la borra a más tardar al día siguiente, y la política lo dice
usa_ip = re.search(r'\bop\.ip\b|\bcontext\.ip\b|\bip\b', cal)
if usa_ip:
    usos = [l.strip() for l in cal.split('\n') if re.search(r'\bip\b', l) and not l.strip().startswith('//')]
    # el IP solo entra a la huella (SHA-256 o HMAC con sal) o pasa de una función a otra; nunca va a la tienda ni a una clave tal cual
    # (desde 8842212f la huella es crypto.subtle.sign('HMAC', llave, …ip…) con la sal del día)
    # se quitan de cada renglón los usos permitidos (y el comentario); si todavía queda «ip», es un uso fuera de la huella
    PERMITIDOS = [r"subtle\.sign\('HMAC', \w+, new TextEncoder\(\)\.encode\('ip:' \+ \(ip \|\| '[^']*'\)\)\)", r"\b(huella|hmac|HMAC|firma)\w*\([^()]*\)", r"^\s*(async\s+)?function \w+\([^)]*\)", r"\b\w+\(tienda, op\.ip, ahora\)"]
    def resto(u):
        u = re.sub(r"//.*$", '', u)
        for x in PERMITIDOS: u = re.sub(x, '', u)
        return u
    raros = [u for u in usos if re.search(r'\bip\b', resto(u))]
    chk(not raros, f'el servidor usa el IP fuera de la huella: {raros}')
    chk(not re.search(r"tienda\.set\([^;]*\bip\b", cal), 'el servidor guarda el IP en la tienda')
    chk("for (const k of await tienda.list('n/h/')) if (k.slice(4, 17) < hh) await tienda.del(k);" in cal and "schedule: '@daily'" in open(os.path.join(_raiz, 'netlify', 'functions', 'cal-limpiar.mjs'), encoding='utf-8').read(), 'las huellas del IP ya no se borran cada día')
chk(bool(usa_ip) == ('huella de tu IP' in pol), 'la política y el servidor no dicen lo mismo de la huella del IP')
# la limpieza corre una vez al día (medianoche UTC): una huella puede vivir hasta unas 48 h; la política dice «en menos de dos días»
if usa_ip: chk('La borra en menos de dos días' in pol, 'la política no dice cuánto vive la huella del IP («La borra en menos de dos días»)')
if fallas:
    print('FALLA:'); [print(' -', f) for f in fallas]; sys.exit(1)
print('OK: la politica coincide con el codigo (10 grupos de comprobaciones)')
