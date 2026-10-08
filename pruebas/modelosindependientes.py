# modelosindependientes.py · corre los modelos que escribió el adversario de la revisión de v7.59 (modelo_ind_mp.py y modelo_ind_u2.py) con semillas fijas.
# Cubre lo que mathcheck.py (escrito por quien hizo el motor) y cazatest.py (su modelo es anterior a D1) no cubren con otra mano: P2 b, pago a medias, D1 y el interés de «Ya pagué» (U2).
# Usa assert dentro de cada modelo; este script solo los llama y falla si alguno falla. APP_HTML=ruta para probar otra versión (debe fallar con las mutaciones).
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
corridas = [('modelo_ind_mp.py', ['sim', '600', '11']), ('modelo_ind_mp.py', ['d1', '300', '12']), ('modelo_ind_mp.py', ['p6', '300', '13']), ('modelo_ind_mp.py', ['p6', '300', '14']),
            ('modelo_ind_u2.py', ['300', '4242']), ('modelo_ind_u2.py', ['300', '1']), ('modelo_ind_u2.py', ['300', '2'])]
malas = []
for prog, args in corridas:
    r = subprocess.run([sys.executable, os.path.join(AQUI, prog)] + args, capture_output=True, text=True)
    resumen = [l for l in r.stdout.splitlines() if 'nbad' in l or 'modo' in l]
    print(prog, ' '.join(args), 'rc=%d' % r.returncode, ' '.join(resumen)[:240])
    if r.returncode != 0: malas.append((prog, args)); print((r.stderr or r.stdout)[-1500:])
assert not malas, malas
print('modelosindependientes: PASA', len(corridas), 'corridas')
