# Arma inv.json y las miniaturas para la página, desde inventario.json. La regla y la lista de «sin cajitas» están escritas aquí.
import json, os, sys
from PIL import Image
S = os.path.dirname(os.path.abspath(__file__)); FOT = sys.argv[1]
r = json.load(open(f'{FOT}/inventario.json'))
RESP = {'shSync','shSyncKey','shSyncConf','shSyncJoin','syncPair'}
LISTA = {'shAlbum','shPays','shHist','shTotal','shMore','shBgList'}
TECLADO = 378   # alto del teclado de iOS con su barra, medido por App en una captura de Wil (15:20Z); no medido en vivo
# Juicio de Diseño: sin cajitas y con datos o frases que conviene pasar a cajitas
REHACER = ['hoy-pagos-del-mes','deudas-deuda-por-deuda','plata-por-dia','pro-otros','pro-gastos-de-un-grupo','pro-un-grupo','pro-cuanto-a-cada-grupo','pro-un-gasto',
           'plata-que-podes-mover','progreso-pagos-anotados','hoy-instalar','deudas-por-que-este-orden','plata-gasto-del-ano-otra-vez','plata-lo-basico','ajustes-mas','progreso-album']
FIX = {'hoy-pagos-del-mes':'filas sin cajitas + texto','pro-un-gasto':'monto y fecha sueltos, botones de grupo','progreso-album':'lista de stickers',
       'progreso-un-sticker':'sticker grande','progreso-un-sticker-pendiente':'sticker pendiente','ajustes-un-dato-idioma':'botones para elegir','ajustes-un-dato-tema':'botones para elegir','ajustes-moneda':'botones para elegir'}
DONDE = {'shMonth':'Hoy › Ver los pagos del mes','shCuotas':'Deudas › Tus cuotas','shTotal':'Deudas › Ver deuda por deuda','shFundLog':'Tu plata › Ahorro › Entradas y salidas','shPerDay':'Tu plata › Por día',
 'shBgGroup':'Tu plata (PRO) › una cajita de grupo','shBgList':'Tu plata (PRO) › Otros, o Ver los gastos','shBgSplit':'Tu plata (PRO) › Lo básico al mes','shBgColor':'PRO › el color de un grupo','shPro':'Tu plata › fila del PRO',
 'shGasto':'PRO › un gasto anotado','shHand':'PRO › Anotar a mano','shPaste':'Tu plata (PRO) › Pegar lo del banco','shQuin':'Tu plata (PRO) › Por quincena','shMove':'Tu plata › con «No alcanza»','shSavNext':'Tu plata › Ahorro › Siguiente paso',
 'shWay':'Progreso › Cuánto del camino llevás','shPays':'Progreso › Historial de pagos','shInst':'Hoy › tarjeta de instalar','shPay':'Hoy › Ya pagué','shPayAll':'Después de «Ya pagué» con menos del plan','shExtra':'Hoy › Anotar un pago extra',
 'shHist':'Deudas › una deuda','shWhy':'Deudas › ¿Qué es cada camino?','shStk':'Progreso › un sticker','shAlbum':'Progreso › Ver el álbum','shDebt':'Deudas › Cambiar o + Agregar','shBudget':'Deudas › Cambiar mi pago','shWhatIf':'Deudas › ¿Y si…?',
 'shFund':'Tu plata › Ahorro › Agregué o Usé','shYearlyView':'Tu plata › Gastos del año › uno','shYearlyWhich':'Gasto del año › Ya lo pagué','shYearlyAgain':'Gasto del año pagado › Ya lo pagué','shYearly':'Gasto del año › Cambiar o + Agregar',
 'shEss':'Tu plata › Lo básico','shSettings':'El engranaje','shSetField':'Ajustes › un dato','shIng':'Tu plata o Ajustes › Lo que te llega','shSync':'Ajustes › Tu respaldo','shCurrency':'Ajustes › Moneda','shMore':'Ajustes › Más',
 'shSyncKey':'Respaldo › clave','shSyncConf':'Respaldo › confirmar clave','shSyncJoin':'Bienvenida › otro teléfono','syncPair':'Respaldo › otro teléfono'}
rows = []
for h in [h for h in r['hojas'] if h['theme'] == 'light']:
    fn = h['fn']; v = FIX.get(h['foto'], h.get('veredicto', '')); why = ''
    if fn in RESP: dest = 'apagada en la beta'
    elif h.get('pantalla_completa'): dest = 'ya es pantalla'
    elif fn == 'shPro': dest = 'pantalla completa'; why = 'se cambia por «Lo que trae el PRO»'
    else:
        sc, inp, w = h['sh_scroll'], h['inputs'], []
        if inp >= 2: w.append(f'{inp} campos')
        if inp >= 1 and sc + TECLADO > 956: w.append('el teclado tapa el final')
        if sc > 0.6 * 956: w.append(f'alta ({round(sc / 956 * 100)} %)')
        if fn in LISTA: w.append('lista que crece')
        dest = 'pantalla completa' if w else 'hoja corta'; why = ', '.join(w)
        if fn == 'shBgGroup' and not w: why = f'en el borde: con teclado le sobran {956 - sc - TECLADO} px'
    cj = 'sí' if (v.startswith('cajitas') or 'con cajitas' in v) else 'no'
    if h['foto'] in REHACER: cj = 'rehacer'
    elif cj == 'no': cj = 'no lleva'
    img = None
    if h.get('fotos'):
        im = Image.open(f"{FOT}/{h['fotos'][0]}"); W, H = im.size; k = W / 440
        top = 0 if h.get('pantalla_completa') else max(0, 956 - h['sh_vis'] - 20)
        c = im.crop((0, int(top * k), W, H)); c = c.resize((330, int(c.size[1] * 330 / W))); img = h['foto'] + '.jpg'; c.save(f'{S}/img/{img}', quality=76)
    rows.append({'f': h['foto'], 'fn': fn, 't': h.get('title') or '—', 'donde': DONDE.get(fn, ''), 'v': v, 'cj': cj, 'dest': dest, 'why': why, 'img': img, 'nota': h.get('nota', '')})
json.dump(rows, open(f'{S}/inv.json', 'w'), ensure_ascii=False)
from collections import Counter
print(len(rows), Counter(x['dest'] for x in rows)); print(Counter(x['cj'] for x in rows))
print('pantalla:', [x['t'] + ('' if x['f'] == 'ajustes-mas' else '') for x in rows if x['dest'] == 'pantalla completa'])
print('rehacer:', len([x for x in rows if x['cj'] == 'rehacer']), 'sitios', r['sitios']['total'], r['sitios']['cubiertos'])
assert all(f in [x['f'] for x in rows] for f in REHACER)
