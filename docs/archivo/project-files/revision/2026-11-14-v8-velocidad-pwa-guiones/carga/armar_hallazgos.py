# Arma HALLAZGOS.md desde hallazgos_plantilla.md con las tablas que sacan los scripts de resumen.
import subprocess,os,json
W=os.path.dirname(os.path.abspath(__file__))
run=lambda f:subprocess.run(['python3',os.path.join(W,f)],capture_output=True,text=True,check=True).stdout
s=open(os.path.join(W,'hallazgos_plantilla.md')).read()
s=s.replace('<!--TABLAS-->',run('resumen.py').strip())
s=s.replace('<!--TRAZAS-->',run('trazas_resumen.py').strip())
s=s.replace('<!--BYTES-->','```\n'+run('bytes_resumen.py').strip()+'\n```')
s=s.replace('<!--ACTUALIZACION-->','```\n'+open(os.path.join(W,'raw','actualizacion.json')).read().strip()+'\n```')
d=json.load(open(os.path.join(W,'raw','desglose_v8.json'))); v=json.load(open(os.path.join(W,'raw','desglose_v7115.json')))
vv={b['bloque']:b for b in v['bloques']}
t=['| bloque | líneas | crudo | gzip -9 | brotli 11 | v7.115 brotli |','|---|---|---|---|---|---|']
for b in d['bloques']:
    o=vv.get(b['bloque']);t.append(f"| {b['bloque']} | {b['lineas']} | {b['crudo']:,} | {b['gzip']:,} | {b['brotli']:,} | {o['brotli']:,} |" if o else f"| {b['bloque']} | {b['lineas']} | {b['crudo']:,} | {b['gzip']:,} | {b['brotli']:,} | – |")
t.append(f"| **total** | | {d['total']:,} | | | |")
t.append('\nLíneas: '+json.dumps(d['lineas'])+'. WEBP tiene 93 entradas (`carga/raw/webp_entries_v8.txt`): 27 `pila_*` (3,40 MB), 10 `jar*` (1,12 MB), 26 `stk_*` (0,65 MB), `deudas` 0,99 MB, `wallet` 0,82 MB, y el resto. Tamaños en caracteres base64.')
s=s.replace('<!--DESGLOSE-->','\n'.join(t).replace(',', ' ') if False else '\n'.join(t))
open(os.path.join(W,'HALLAZGOS.md'),'w').write(s)
print('ok',len(s))
