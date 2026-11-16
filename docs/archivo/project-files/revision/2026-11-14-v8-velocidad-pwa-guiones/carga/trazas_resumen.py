# Resume raw/trazas_cpu.jsonl: hilo principal en la primera visita sin límite de red (solo CPU). Mediana (mín–máx), n.
import json,os,statistics as st
W=os.path.dirname(os.path.abspath(__file__))
R=[json.loads(l) for l in open(os.path.join(W,'raw','trazas_cpu.jsonl'))]
def f(v): return f'{st.median(v):.0f} ({min(v):.0f}–{max(v):.0f})' if v else '–'
def prop(r,n): return dict(r['propio']).get(n,0)
def den(r,n): return dict((r.get('scriptGrande') or {}).get('dentro',[])).get(n,0)
casos={}
for r in R: casos.setdefault((r['etiqueta'],r['cpu']),[]).append(r)
print('| versión | CPU | n | DOMContentLoaded ms | hilo principal ocupado ms | ParseHTML ms | decodificar texto ms | script grande (EvaluateScript) ms | V8.ParseProgram ms | v8.compile ms | tarea más larga ms | loadavg |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for (e,c),rs in sorted(casos.items()):
    print(f"| {e} | {c}× | {len(rs)} | {f([r['nav']['dcl'] for r in rs])} | {f([r['ocupadoMs'] for r in rs])} | {f([r['parseHTML']['totalMs'] for r in rs])} | {f([prop(r,'TextResourceDecoder::Decode') for r in rs])} | {f([(r.get('scriptGrande') or {}).get('durMs',0) for r in rs])} | {f([den(r,'V8.ParseProgram') for r in rs])} | {f([den(r,'v8.compile') for r in rs])} | {f([max([t[1] for t in r['tareas50']] or [0]) for r in rs])} | {','.join(r['loadavg'].split()[0] for r in rs)} |")
