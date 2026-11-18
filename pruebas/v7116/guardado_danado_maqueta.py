"""guardado_danado_maqueta.py · maqueta del arreglo de spec 6cc.2 (puntos 1 a 7, con 116-Q47, 116-Q49 y 116-Q52) y del aviso de 6cc.3 (116-Q53) y sus mutantes, para ver que
pruebas/v7116/guardado_danado.py pasa con algo que cumple el spec y falla con cada error. NO es el arreglo: no se publica.

Uso: python guardado_danado_maqueta.py ORIGEN DESTINO VARIANTE
  ORIGEN y DESTINO son carpetas con app/, servidor/ y package.json (por ejemplo, git archive de la v7.116 en /dev/shm). DESTINO no existe.
Variantes:
  maqueta · 6cc.2 entero con 116-Q52: forma revisada a mano (debts y payments listas de objetos, fund objeto); copia en .danado si no
            existe, si no en .danado2 (si el texto no es igual a una copia); si la copia no se puede escribir, save() no escribe en la
            sesión; sin variable en memoria para el freno: hayCopia() (hay .danado o .danado2) y porDano() (hayCopia() y la bienvenida sin
            terminar) se calculan en cada llamada; syncNow no hace nada mientras hayCopia(); calSync no sube mientras porDano(); .wiz raro
            se quita; «Borrar todo» quita las dos copias; si load() encontró un dato dañado en esta apertura, ask(bad_data) con
            «Restaurar un respaldo» (abre #restoreFile, como Ajustes) y «Cerrar» (116-Q53).
  m1  la copia .danado se pisa en cada daño          m1b una sola copia (nunca .danado2)          m1c .danado2 solo si no existe
  m1d sin mirar si el texto es igual a una copia    m2  copia y después guarda el ejemplo al cargar m4  guarda el ejemplo a los 1.5 s
  m5  syncNow sin freno                              m5b syncNow frenado solo con porDano() (no por la copia con la bienvenida terminada)
  m6  copia siempre, también un plan sano            m7  deja pasar debts que no es lista          m7b deja pasar debts:[null] y fund:null
  m8  si la copia no se puede escribir, sigue guardando
  (mr y mr2, de la v3, ya no aplican: con 116-Q52 el freno no tiene variable en memoria que una forma rara pueda dejar en false)
  x4a «Borrar todo» deja el freno del respaldo en memoria (se calcula una vez al abrir y no se vuelve a mirar en la sesión)
  x7  el freno del calendario en calResume, no en calSync          x13 freno del calendario en memoria que el primer save() apaga
  m11 freno del calendario en memoria que solo apaga la bienvenida o «Borrar todo» (la maqueta de la v3)
  a1  el aviso sale siempre (también con un plan sano y en el primer uso)
  a2  el aviso sale sin «Restaurar un respaldo» (un solo botón útil: «Cerrar»)   a2b «Restaurar un respaldo» no abre el selector
  a3  el aviso sale también después de recargar sin daño (mientras haya copia y la bienvenida sin terminar)
  a4  bad_data falta en inglés (rompe la paridad I18N)
  m9  calSync sin freno                              m10 «Borrar todo» no quita .danado2
  c1  copia también sin nada guardado (control ctrl_primer_uso)        c2  «Borrar todo» no quita la principal (ctrl_borrar_todo)
  c3  quita todo .wiz, también uno sano (ctrl_wiz_sano)                 c4  syncNow frenado siempre (ctrl_respaldo, ctrl_respaldo_tras_borrar)
  c5  calSync frenado mientras haya copia (ctrl_calendario)            c6  «Borrar todo» no quita ninguna copia (ctrl_respaldo_tras_borrar)
"""
import os, shutil, sys

ORIG, DEST, VAR = sys.argv[1], sys.argv[2], sys.argv[3]
VARIANTES = 'maqueta m1 m1b m1c m1d m2 m4 m5 m5b m6 m7 m7b m8 m9 m10 m11 x4a x7 x13 a1 a2 a2b a3 a4 c1 c2 c3 c4 c5 c6'.split()
assert VAR in VARIANTES, 'variante desconocida: ' + VAR

OBJ = "(x=>!!x&&typeof x==='object'&&!Array.isArray(x))"
FORMA = ("function okForma(o){const ob=" + OBJ + ";return ob(o)&&Array.isArray(o.debts)&&Array.isArray(o.payments)"
         "&&o.debts.every(ob)&&o.payments.every(ob)&&(o.fund===undefined||ob(o.fund));}")
if VAR == 'm7':
    FORMA = ("function okForma(o){const ob=" + OBJ + ";return ob(o)&&Array.isArray(o.payments)&&o.payments.every(ob)"
             "&&(o.fund===undefined||ob(o.fund));}")
if VAR == 'm7b':
    FORMA = "function okForma(o){const ob=" + OBJ + ";return ob(o)&&Array.isArray(o.debts)&&Array.isArray(o.payments);}"
HAYCOPIA = ("function hayCopia(){try{return localStorage.getItem(KEY+'.danado')!==null||localStorage.getItem(KEY+'.danado2')!==null;}catch(e){return true;}}"
            "function porDano(){return hayCopia()&&!(S&&S.onboarded===true);}")

C1, C2 = "localStorage.getItem(KEY+'.danado')", "localStorage.getItem(KEY+'.danado2')"
COPIA = ("const c1=" + C1 + ",c2=" + C2 + ";if(c1===null)localStorage.setItem(KEY+'.danado',r);"
         "else if(r!==c1&&r!==c2)localStorage.setItem(KEY+'.danado2',r);")
if VAR == 'm1':
    COPIA = "localStorage.setItem(KEY+'.danado',r);"
if VAR == 'm1b':
    COPIA = "if(" + C1 + "===null)localStorage.setItem(KEY+'.danado',r);"
if VAR == 'm1c':
    COPIA = ("const c1=" + C1 + ",c2=" + C2 + ";if(c1===null)localStorage.setItem(KEY+'.danado',r);"
             "else if(r!==c1&&c2===null)localStorage.setItem(KEY+'.danado2',r);")
if VAR == 'm1d':
    COPIA = "if(" + C1 + "===null)localStorage.setItem(KEY+'.danado',r);else localStorage.setItem(KEY+'.danado2',r);"
FALLA_COPIA = "" if VAR == 'm8' else "NOSAVE=true;"
MARCA = ("DANADO_M=true;" if VAR in ('x13', 'm11') else "") + "AVISO=true;"
TRAS = {'m2': 'save(true);', 'm4': 'setTimeout(()=>save(true),1500);'}.get(VAR, '')
ANTES = "if(r&&" + C1 + "===null)localStorage.setItem(KEY+'.danado',r);" if VAR == 'm6' else ''
SINNADA = "try{if(" + C1 + "===null)localStorage.setItem(KEY+'.danado',String(r));}catch(e2){}" if VAR == 'c1' else ''
FRENO_SYNC = {'m5': '', 'm5b': 'if(porDano())return;', 'c4': 'return;',
              'x4a': 'if(FRENO_S)return;'}.get(VAR, 'if(hayCopia())return;')
FRENO_CAL = {'m9': '', 'x7': '', 'c5': 'if(hayCopia())return Promise.resolve();', 'x13': 'if(DANADO_M)return Promise.resolve();',
             'm11': 'if(DANADO_M)return Promise.resolve();'}.get(VAR, 'if(porDano())return Promise.resolve();')
ES = 'bad_data:"No pude leer tus datos guardados. Los guardé aparte para no perderlos. Si tenés un respaldo, restauralo.",'
EN = 'bad_data:"I couldn\'t read your saved data. I saved it separately so it isn\'t lost. If you have a backup, restore it.",'
CUANDO = {'a1': 'true', 'a3': 'AVISO||(hayCopia()&&!(S&&S.onboarded===true))'}.get(VAR, 'AVISO')
BOTONES = {'a2': "t('ach_zoom_close'),false,t('cancel')"}.get(VAR, "t('restore_btn'),false,t('ach_zoom_close')")
ABRE = '' if VAR in ('a2', 'a2b') else "if(y)$('restoreFile').click();"
AVISO_JS = "if(" + CUANDO + ")setTimeout(()=>{ask(t('bad_data')," + BOTONES + ").then(y=>{" + ABRE + "});},0);"
RESET = {'c2': "localStorage.removeItem(KEY+'.danado');localStorage.removeItem(KEY+'.danado2');",
         'm10': "localStorage.removeItem(KEY);localStorage.removeItem(KEY+'.danado');",
         'c6': "localStorage.removeItem(KEY);"}.get(VAR, "localStorage.removeItem(KEY);localStorage.removeItem(KEY+'.danado');localStorage.removeItem(KEY+'.danado2');")

E = [
    # 6cc.2.1 y 6cc.2.2: load()
    ("function load(){try{const r=localStorage.getItem(KEY);if(r){S=cleanNudge(restIn(normPlan(cleanPays(JSON.parse(r)))));",
     "var DANADO_M=false,NOSAVE=false,FRENO_S=null,AVISO=false;" + FORMA + HAYCOPIA + "function load(){let r=null;try{r=localStorage.getItem(KEY);" + ANTES +
     "if(r){const o0=JSON.parse(r);if(!okForma(o0))throw new Error('forma');S=cleanNudge(restIn(normPlan(cleanPays(o0))));"),
    ("}else{S=sample();S.lang='es';S.onboarded=false;",
     "}else{" + SINNADA + "S=sample();S.lang='es';S.onboarded=false;"),
    ("}catch(e){S=sample();S.onboarded=false;}}",
     "}catch(e){" + MARCA + "if(r!==null){try{" + COPIA + "}catch(e2){" + FALLA_COPIA + "}}S=sample();S.onboarded=false;" + TRAS + "}}"),
    # 6cc.2.7: sin copia no se escribe la principal en esta sesión
    ("function save(q,nf){let ok=true;", "function save(q,nf){if(NOSAVE)return true;" + ("DANADO_M=false;" if VAR == 'x13' else "") + "let ok=true;"),
    # 6cc.2.3: syncNow no hace nada con el ejemplo por daño ni con una copia en el teléfono
    ("async function syncNow(){if(!SY||", "async function syncNow(){" + FRENO_SYNC + "if(!SY||"),
    # 6cc.2.6: calSync no sube el ejemplo por daño
    ("function calSync(revive){if(!calOn())return Promise.resolve();", "function calSync(revive){" + FRENO_CAL + "if(!calOn())return Promise.resolve();"),
    ("load();bgBoot();", "load();" + ("FRENO_S=hayCopia();" if VAR == 'x4a' else "") + AVISO_JS + "bgBoot();"),
    ('restore_btn:"Restaurar un respaldo",', 'restore_btn:"Restaurar un respaldo",' + ES),
    ('restore_btn:"Restore a backup",', 'restore_btn:"Restore a backup",' + ("" if VAR == 'a4' else EN)),
    ("function onbFinish(){nudgeBoot=false;", "function onbFinish(){DANADO_M=false;nudgeBoot=false;"),
    ("function calResume(){if(!CAL)return;", "function calResume(){" + ("if(porDano())return;" if VAR == 'x7' else "") + "if(!CAL)return;"),
    # 6cc.2.5: «Borrar todo» quita también las copias
    ("localStorage.removeItem(KEY);localStorage.removeItem(KEY+'.wizPausa');", RESET + "localStorage.removeItem(KEY+'.wizPausa');DANADO_M=false;"),
    # 6cc.2.4: .wiz con forma rara se ignora y se quita
    ("try{const w=localStorage.getItem(KEY+'.wiz');if(w&&S.onboarded){wiz=JSON.parse(w);if(wiz)wiz.moreEdit=false;}}catch(e){}",
     "try{const w=localStorage.getItem(KEY+'.wiz');if(w&&S.onboarded){const o=JSON.parse(w);if(" +
     ("false" if VAR == 'c3' else "o&&typeof o==='object'&&!Array.isArray(o)&&Array.isArray(o.debts)") +
     "){wiz=o;wiz.moreEdit=false;}else{wiz=null;localStorage.removeItem(KEY+'.wiz');}}}catch(e){wiz=null;try{localStorage.removeItem(KEY+'.wiz');}catch(e2){}}"),
]

assert not os.path.exists(DEST), 'DESTINO ya existe'
os.makedirs(DEST)
for d in ('app', 'servidor'):
    shutil.copytree(os.path.join(ORIG, d), os.path.join(DEST, d))
shutil.copy(os.path.join(ORIG, 'package.json'), DEST)
f = os.path.join(DEST, 'app', 'index.html')
src = open(f, encoding='utf-8').read()
for a, b in E:
    n = src.count(a)
    assert n == 1, f'el texto aparece {n} veces: {a[:60]}'
    src = src.replace(a, b)
assert '(?<' not in b
open(f, 'w', encoding='utf-8').write(src)
print('listo', VAR, DEST)
