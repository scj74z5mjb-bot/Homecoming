# Arma las 4 copias (hoy, a, b, c) de la app v7.64 en ../copias/<x>/. No toca el original.
# Cada cambio se aplica con un reemplazo que tiene que aparecer EXACTAMENTE una vez (regla 4 del proyecto).
import shutil,os,sys
BASE=os.environ.get('BASE','/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/bp/app')
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','copias')
A_COLOR='#E32C1E'
CAMBIOS={
 'hoy':[],
 'a':[('--paper:#F6F1E7;--red:#F08A82;','--paper:#F6F1E7;--red:%s;'%A_COLOR)],
 'b':[('.btn.danger{background:var(--red);color:#fff}',
       '.btn.danger{background:var(--red);color:#fff}\n:root:not(.light):not([data-theme="light"]) .btn.danger{color:var(--ink)} /* rojo-noche B: letra de tinta oscura (#202532) sobre el rojo de noche */')],
 'c':[('.btn.danger{background:var(--red);color:#fff}',
       '.btn.danger{background:var(--red);color:#fff}\n:root:not(.light):not([data-theme="light"]) .btn.danger{background:#B3261E;color:#fff;border:2px solid var(--red);padding:12px 16px} /* rojo-noche C: rojo de día con borde del rojo de noche; el token --red no cambia */')],
}
for k,cs in CAMBIOS.items():
    d=os.path.join(OUT,k)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(BASE,d)
    p=os.path.join(d,'index.html')
    s=open(p,encoding='utf-8').read()
    for a,b in cs:
        n=s.count(a)
        assert n==1,(k,a,n)
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
    print(k,'ok',len(cs),'cambio(s)')
