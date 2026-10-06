import sys, importlib.util, math
spec=importlib.util.spec_from_file_location('c', sys.argv[1]); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
S=c.S; N=c.NETLIFY
# 1) solo lo NUEVO: sin aperturas (ya existen), sin respaldo 6j (ya existe), sin deploys/peso (ya existen hoy)
for n in (100,1000,10000):
    calls=n*(S['dep_calls']+S['rec_calls']+S['del_calls']+S['push_per_person'])
    req=calls/1e4*N['req_credits_per_10k']
    sec=n*(S['dep_calls']*S['dep_ms']+S['rec_calls']*S['rec_ms']+S['del_calls']*S['del_ms']+S['push_per_person']*S['push_ms'])/1000+S['cron_runs']*S['cron_ms']/1000
    comp=sec/3600*N['compute_credits_per_GBh']
    blobs=n*S['blob_ops_per_person']/1e4*N['req_credits_per_10k']
    ex=c.creditos(n,0); hoy=n*60/1e4*2 + n*S['sync_calls']/1e4*2 + n*S['sync_calls']*S['sync_ms']/1000/3600*10
    print(f"N={n}: nuevo={req+comp+blobs:.1f} (req {req:.1f} comp {comp:.1f} blobs {blobs:.1f}); ya existe hoy (aperturas+respaldo) ~{hoy:.1f}; total del informe {ex['total']:.1f}")
# 2) si el teléfono NO conserva la app en la caché HTTP y cada apertura baja la app entera
for n in (100,1000):
    bw=n*60*S['app_gzip_MB']/1000*20
    print(f"N={n}: 60 aperturas con la app entera = {bw:.0f} créditos de ancho de banda al mes")
# 3) foto con el modelo mediano en el nivel de alta resolución (doc de visión: 4.7 y posteriores, 2576 px, 4784 tokens)
w,h=1170,2532
img=math.ceil(w/28)*math.ceil(h/28); img=min(img,4784)
print("mediano alta res:",img,"tokens; USD", (img+300)*2/1e6+400*10/1e6)
# el caso que falla: con la fórmula del informe (tope 1568) da otro número
print("informe mediano:", c.foto('mediano'))
