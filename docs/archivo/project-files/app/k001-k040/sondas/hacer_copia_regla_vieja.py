"""Arma la copia de prueba con la regla vieja de la quincena (B9/N7) desde la v7.114 de beta-prueba, fuera del repo.
UNA línea cambiada en app/index.html: `Qh=bs.otros,Gh=bgState().G` → `Qh=bs.otros,Gh=Math.max(0,Bh-eh)+Qh`. No es la v7.80 real.
Los demás archivos de la app van como enlaces a /tmp/claude-0/wbeta/app (no se copian ni se tocan)."""
import os
SRC = '/tmp/claude-0/wbeta/app'; DST = '/tmp/claude-0/k001k040/mut/app'
os.makedirs(DST, exist_ok=True)
for f in os.listdir(SRC):
    if f != 'index.html' and not os.path.exists(os.path.join(DST, f)):
        os.symlink(os.path.join(SRC, f), os.path.join(DST, f))
s = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
a = 'Qh=bs.otros,Gh=bgState().G'
assert s.count(a) == 1
open(os.path.join(DST, 'index.html'), 'w', encoding='utf-8').write(s.replace(a, 'Qh=bs.otros,Gh=Math.max(0,Bh-eh)+Qh'))
print('listo', DST)
