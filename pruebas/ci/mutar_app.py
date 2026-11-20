"""Copia app/index.html con un error a propósito, para ver que las pruebas fallan (lo usa .github/workflows/pruebas.yml con «[ci mutante]» en el mensaje del commit).
  python3 ci/mutar_app.py interes  salida.html   # el interés del mes de simulate con /1300 en vez de /1200 (lo tiene que ver mathcheck.py)
  python3 ci/mutar_app.py reparto  salida.html   # cada fila pendiente de «Pagos de este mes» con ₡1 de más (lo tiene que ver invariantes.py, i1)
Sale con error si el texto a cambiar no está una sola vez. La copia va en app/ (junto a index.html), para que cargue los stickers
y los íconos; si no, invariantes.py ve errores de archivo que no son del mutante."""
import os, sys
CAMBIOS = {
    'interes': ('ds.forEach((d,i)=>{let it=cents(Math.max(d.balance,0)*d.apr/1200);', 'ds.forEach((d,i)=>{let it=cents(Math.max(d.balance,0)*d.apr/1300);'),
    'reparto': ('return{d,amount:pend,paid:undefined', 'return{d,amount:pend+1,paid:undefined'),
}
cual, salida = sys.argv[1], sys.argv[2]
app = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'app', 'index.html')
s = open(app, encoding='utf-8').read()
a, b = CAMBIOS[cual]
if s.count(a) != 1:
    sys.exit(f'mutar_app: «{a}» está {s.count(a)} veces')
open(salida, 'w', encoding='utf-8').write(s.replace(a, b))
print(f'mutante {cual}: {salida}')
