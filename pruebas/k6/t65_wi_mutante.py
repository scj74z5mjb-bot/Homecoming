"""Comprueba que t65-wi detecta una cifra distinta en la respuesta grande de la V8."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

RAIZ = Path(__file__).resolve().parents[2]
ORIGINAL = RAIZ / 'app' / 'index.html'
MUTANTE = RAIZ / 'app' / 'mutante-t65-wi.html'
SCRIPT = r'''
<script>
(() => {
  const cambiar = () => {
    if (typeof S === 'undefined' || S.salary !== 900000 || S.debts.length !== 1 || S.debts[0].balance !== 120000) return;
    const q = document.querySelector('#sheet .chips .chip.on'), campo = document.getElementById('wAmt');
    if (!q || q.dataset.k !== 'extra' || !campo || num('wAmt') !== 15000) return;
    for (const n of document.querySelectorAll('#wRes .ys-g .ys-n')) {
      if (n.dataset.mutanteT65) continue;
      n.dataset.mutanteT65 = '1';
      n.textContent = n.textContent.replace(/^\d+/, x => x + '0');
    }
  };
  new MutationObserver(cambiar).observe(document.documentElement, { childList: true, subtree: true });
  setInterval(cambiar, 20);
  cambiar();
})();
</script>
'''


def principal():
    try:
        MUTANTE.write_text(ORIGINAL.read_text(encoding='utf-8') + SCRIPT, encoding='utf-8')
        with tempfile.TemporaryDirectory(prefix='mutante-t65-wi-', dir=RAIZ / 'app') as carpeta, tempfile.TemporaryFile(mode='w+', encoding='utf-8') as salida:
            destino = Path(carpeta)
            for recurso in (RAIZ / 'app').iterdir():
                if recurso.name not in (destino.name, MUTANTE.name, 'index.html'):
                    os.symlink(recurso, destino / recurso.name)
            os.symlink(MUTANTE, destino / 'index.html')
            p = subprocess.run(
                [sys.executable, str(RAIZ / 'pruebas' / 'v765' / 't65-wi.py'), str(destino)],
                cwd=RAIZ,
                env=dict(os.environ),
                stdout=salida,
                stderr=subprocess.STDOUT,
            )
            salida.seek(0)
            texto = salida.read()
        print(texto)
        if p.returncode == 0:
            raise AssertionError('el mutante pasó: t65-wi no detectó la cifra cambiada')
        esperada = '"ok_es_va_meses_320_linea_cajitas_y_abajo_como_T5": false'
        if esperada not in texto or '"excepcion"' in texto:
            raise AssertionError('la corrida no falló por la cifra esperada de va_meses')
        print('Mutante t65-wi: muere por la cifra visible de va_meses')
    finally:
        MUTANTE.unlink(missing_ok=True)


if __name__ == '__main__':
    principal()
