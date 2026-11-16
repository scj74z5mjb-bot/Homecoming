# Prueba que puede fallar: ningún cuadro de los videos es casi blanco (brillo medio > 200), y dice el brillo del primero y del último.
import subprocess, sys, numpy as np
mal = 0
for o in sys.argv[1:]:
    raw = subprocess.run(['/usr/bin/ffmpeg', '-v', 'error', '-i', o, '-vf', 'scale=44:101,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 101, 44)[:, 8:, :]   # sin la banda del nombre
    m = a.reshape(len(a), -1).mean(1); b = int((m > 200).sum()); mal += b
    print(o.split('/')[-1], 'cuadros', len(a), 'blancos', b, 'primero', round(float(m[0]), 1), 'ultimo', round(float(m[-1]), 1), 'max', round(float(m.max()), 1))
sys.exit(1 if mal else 0)
