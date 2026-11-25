"""Mutante K077: cambia un byte del presupuesto en una copia."""
import os
from pathlib import Path
import subprocess
import sys
R=Path(__file__).resolve().parents[2];src=R/'borradores/presupuesto.html';p=R/'app/mutante-presupuesto.html';p.write_bytes(src.read_bytes()+b' ')
try:
 q=subprocess.run([sys.executable,str(R/'pruebas/v760test.py')],cwd=R,env=dict(os.environ,PRESUPUESTO=str(p),SOLO='m-02',MOTORES='chromium'),capture_output=True,text=True);lines=(q.stdout+q.stderr).strip().splitlines();print('un_byte_distinto',q.returncode,lines[-1] if lines else 'sin salida');assert q.returncode!=0,'VIVE'
finally:p.unlink(missing_ok=True)
print('1 de 1 mutante K077 muere')
