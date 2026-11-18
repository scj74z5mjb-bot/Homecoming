"""mutantes.py · K6 del borrador de convenciones (v5): cada prueba de la v7.66 tiene que agarrar su mutante.

Cada mutante es un cambio chico en una copia de app/ (el texto viejo tiene que aparecer una sola vez, regla 4); se corre la prueba que lo tiene que
agarrar con APP=la copia y se espera que FALLE (código distinto de 0 y la prueba en «fallan»). Si un mutante pasa, la prueba no mide lo que dice.
Las escribió quien construye (regla 12: se dice aquí y en _v766.py).

Uso (desde pruebas/):  CHROME=... python v766/mutantes.py            todos
                       CHROME=... python v766/mutantes.py m01,m07    algunos
                       N=40 limita los escenarios al azar de t66-dia (por defecto 40 aquí, para que el mutante no tarde)
Imprime un JSON por mutante ({mutante, prueba, falla, fallan, segundos}) y al final el resumen; termina con assert (todos tienen que fallar).
"""
import json, os, shutil, subprocess, sys, tempfile, time

AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app'))
RUNNER = os.path.join(AQUI, '..', 'v766test.py')

# (id, prueba que lo agarra, qué rompe, [(texto viejo, texto nuevo)])
MUTANTES = [
    ('m01', 't66-dia', 'K6 M1 · «Por día» con los días que faltan (daysToPayday) en vez de los días del período',
     [("function dayAmount(){const free=freeCash(),pd=paydays(),st=(S.cur||'₡')==='₡'?100:1;return free>0?Math.floor(Math.floor(free/pd.days)/st)*st:0;}",
       "function dayAmount(){const free=freeCash(),pd=paydays(),st=(S.cur||'₡')==='₡'?100:1;return free>0?Math.floor(Math.floor(free/daysToPayday())/st)*st:0;}")]),
    ('m02', 't66-dia', 'K6 M2 · «Por día» sin redondear a la centena',
     [("function dayAmount(){const free=freeCash(),pd=paydays(),st=(S.cur||'₡')==='₡'?100:1;", "function dayAmount(){const free=freeCash(),pd=paydays(),st=1;")]),
    ('m03', 't66-dia', 'K6 M3 · «Por día» redondeado al más cercano (Math.round) en vez de hacia abajo',
     [("return free>0?Math.floor(Math.floor(free/pd.days)/st)*st:0;}", "return free>0?Math.round(Math.floor(free/pd.days)/st)*st:0;}")]),
    ('m04', 't66-c5', 'C5 · la cajita «Por día» sale aunque la cuenta dé 0',
     [("<div class=\"cajitas${dy>0?'':' uno'}\">${dy>0?cajita('mnDay'", "<div class=\"cajitas\">${true?cajita('mnDay'")]),
    ('m05', 't66-semana', 'C7 · el consejo de Tu plata sigue diciendo «por semana»',
     [("y cuánto es por día. Tu ahorro de emergencia está en Progreso.\"", "y cuánto es por semana. Tu ahorro de emergencia está en Progreso.\"")]),   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
    ('m06', 't66-ing', 'C32 · el aguinaldo cuenta sin mirar el año (S.aguiYear)',
     [("function aguiOk(){const yr=today().getFullYear();return S.aguinaldo>0&&(S.aguiYear==null?yr:S.aguiYear)===yr;}", "function aguiOk(){return S.aguinaldo>0;}")]),
    # v7.116: ingSave empieza con fixSnap (6bu.20) y las reglas de 6bu.6 y 6bu.19; el ancla de m07 y m24 es ahora el comentario de 70-Q11 de antes
    ('m07', 't66-guardar', 'K6 · guardar en la hoja suma 1 al salario',
     [("/* v7.70 · 70-Q11 · una quincena que no vale no guarda nada: se sacude y «Cambiar» sigue */if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}", "/* v7.70 · 70-Q11 · una quincena que no vale no guarda nada: se sacude y «Cambiar» sigue */if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v+1;}")]),
    # v7.116 · spec 6bu.19: «15,5» ya no se redondea, se rechaza; el mutante del día sin redondear ya no cambia nada con un día bueno. Se cambia por
    # la hoja sin la regla del día: con «15,5» guarda 16 y el monto, como la v7.115
    ('m08', 't66-guardar', '6bu.19 · la hoja «Lo que te llega al mes» guarda un día que no es de 1 o 2 cifras (15,5 → 16)',
     [("if(edited('sPay')&&!onbDayOk($('sPay').value)){failAt('sPay',t('day_range'));return;} /* v7.116 · 6bu.19 · nada de la hoja se guarda */", "")]),
    # m09 era «Para vos = S.aguinaldo − ahorro − deuda» (sin redondear el aguinaldo): es un mutante equivalente en pantalla, porque money() redondea y
    # Math.round(a − k) = Math.round(a) − k con k entero; ninguna prueba que mire la pantalla puede agarrarlo. Se cambió por uno que sí cambia lo que se ve:
    ('m09', 't66-sug', 'C15 · «Para vos» resta el 70 % del resto aunque la deuda sea más chica (sin el min con el saldo): las filas no suman el aguinaldo',
     [("return {A,toFund,toDebt,you:rest-toDebt,tg};}", "return {A,toFund,toDebt,you:rest-(tg?Math.round(rest*.7):0),tg};}")]),
    ('m10', 't66-sug', 'C15 · la mitad del aguinaldo escrito (sin redondear antes)',
     [("Math.round(Math.min(Math.max(0,S.essentials*3-S.fund.balance),Math.round(A*.5)))", "Math.round(Math.min(Math.max(0,S.essentials*3-S.fund.balance),S.aguinaldo*.5))")]),
    ('m11', 't66-sug', 'C33 · «A {name}» con targetDebt() (la primera de «Lo de más va a») y no la de «Anotar un pago extra»',
     [("rest=A-toFund,tg=extraTarget()||targetDebt(),", "rest=A-toFund,tg=targetDebt(),")]),
    ('m12', 't66-u6a', 'C26 · horas al mes con 4,33 en vez de 52 ÷ 12',
     [("function onbHm(){const h=Math.round(onbData.hw);return h>=1&&h<=112?Math.round(h*52/12):173;}", "function onbHm(){const h=Math.round(onbData.hw);return h>=1&&h<=112?Math.round(h*4.33):173;}"),
      ("S.hours=Math.round(h*52/12);}}}", "S.hours=Math.round(h*4.33);}}}")]),
    ('m13', 't66-u6a', 'C26 · horas al mes con floor',
     [("function onbHm(){const h=Math.round(onbData.hw);return h>=1&&h<=112?Math.round(h*52/12):173;}", "function onbHm(){const h=Math.round(onbData.hw);return h>=1&&h<=112?Math.floor(h*52/12):173;}"),
      ("S.hours=Math.round(h*52/12);}}}", "S.hours=Math.floor(h*52/12);}}}")]),
    ('m14', 't66-u6a', 'C27 · la revelación sigue dividiendo entre 173',
     [("  else{const hr=onbData.sal/onbHm(),h=hr>0?onbData.debt/hr:0;", "  else{const hr=onbData.sal/173,h=hr>0?onbData.debt/hr:0;")]),
    ('m15', 't66-u6a', 'U6 cálculo 6 · onbFinish con 173 fijo',
     [("salary:onbData.sal,hours:onbHm(),", "salary:onbData.sal,hours:173,")]),
    ('m16', 't66-u6b', 'U6 · el aviso «por hora» con 173',
     [("function onbLow(){if(onbWarnedH)return false;const hr=onbData.sal/onbHm();", "function onbLow(){if(onbWarnedH)return false;const hr=onbData.sal/173;")]),
    ('m17', 't66-u6b', 'U6 · el tope del borrador sin las horas (recargar con horas malas salta a la revelación)',
     [("(onbData.sal>0?(onbData.hw>0?6:5):4)", "(onbData.sal>0?6:4)")]),
    ('m18', 't66-u6aj', 'U6 · Ajustes guarda siempre al tocar «Guardar» (170 → 173 sin tocar)',
     # v7.116 · spec 6bu.2 d (T2): la línea ahora lee el texto antes del número; el mutante es el mismo («Guardar» guarda aunque no se tocó), con el ancla más corta
     [("  else if(k==='hrs'){if(edited('sHrs')){", "  else if(k==='hrs'){if(true){")]),
    ('m19', 't66-u6aj', 'C30 · «0 h» sin salario',
     [("hourly()>0?`<span data-roll=\"${Math.round(th)}\">${hrs(th)}</span> h`:'—'", "true?`<span data-roll=\"${Math.round(th)}\">${hrs(th)}</span> h`:'—'")]),
    ('m20', 't66-u6aj', 'C31 · recortar a 112 al mostrar',
     [("isFinite(h)&&h>0?Math.round(h*12/52):null;}", "isFinite(h)&&h>0?Math.min(112,Math.round(h*12/52)):null;}")]),
    ('m21', 't66-u6c', 'U6 prueba 8 · «No sé» con espacio normal en el botón',
     [('ob_h_skip:"No sé"', 'ob_h_skip:"No sé"')]),
    ('m22', 't66-u6dis', 'U6 prueba 10 · tarjetas de ancho fijo (200 px)',
     [(".hw-grid .chip{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:2px;width:100%;",
       ".hw-grid .chip{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:2px;width:200px;")]),
    ('m23', 't66-ing', '66-Q4 · el paso «Tu aguinaldo» abre la hoja con las cajitas (sin los campos)',
     [("shIng(true,'#sAgui');break;", "shIng(false);break;")]),
    ('m24', 't66-guardar', '6o.2 b · «Guardar» de la hoja no guarda el monto',
     [("/* v7.70 · 70-Q11 · una quincena que no vale no guarda nada: se sacude y «Cambiar» sigue */if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}", "/* v7.70 · 70-Q11 · una quincena que no vale no guarda nada: se sacude y «Cambiar» sigue */if(false){const v=num('sSal');if(v>0)S.salary=v;}")]),
    ('m26', 't66-u6a', '6bu.18 · onbFinish no escribe S.startAt (la clave de la v7.116 que la prueba 13 espera)',
     [("planDone:false,startAt:okStart(S.startAt)?S.startAt:localISO()", "planDone:false")]),
    ('m27', 't66-u6a', '6bu.18 · onbFinish escribe S.startAt con la hora (toISOString) y no con localISO',
     [("planDone:false,startAt:okStart(S.startAt)?S.startAt:localISO()", "planDone:false,startAt:new Date().toISOString()")]),
    ('m25', 't66-u6b', 'U6 · «Atrás» de la bienvenida con onbBack, que ya era otra función (la de S.onbGone): desde la revelación no vuelve (el error que se vio construyendo)',
     [("    case 'onb-back':onbPrev();break;", "    case 'onb-back':onbBack();break;")]),
]


def aplicar(src, pares):
    s = open(src, encoding='utf-8').read()
    for a, b in pares:
        n = s.count(a)
        if n != 1:
            return None, f'el texto viejo aparece {n} veces: {a[:90]!r}'
        s = s.replace(a, b, 1)
    return s, None


def main():
    pedidos = set(x.strip() for x in (sys.argv[1] if len(sys.argv) > 1 else '').split(',') if x.strip())
    lista = [m for m in MUTANTES if not pedidos or m[0] in pedidos]
    res = []
    for mid, prueba, que, pares in lista:
        t0 = time.time()
        tmp = tempfile.mkdtemp(prefix='mut766-')
        dst = os.path.join(tmp, 'app')
        shutil.copytree(APP, dst)
        s, err = aplicar(os.path.join(APP, 'index.html'), pares)
        if err:
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': None, 'error': err}
        else:
            open(os.path.join(dst, 'index.html'), 'w', encoding='utf-8').write(s)
            env = dict(os.environ, APP=dst, SOLO=prueba, N=os.environ.get('N', '40'))
            p = subprocess.run([sys.executable, RUNNER], env=env, capture_output=True, text=True, cwd=os.path.dirname(RUNNER))
            fallan = None
            for l in p.stdout.splitlines()[::-1]:
                if l.startswith('{"resumen"'):
                    fallan = json.loads(l).get('fallan'); break
            oks = []
            dec = json.JSONDecoder(); i = 0; txt = p.stdout
            while True:
                j = txt.find('{', i)
                if j < 0:
                    break
                try:
                    d, k = dec.raw_decode(txt, j)
                except Exception:
                    i = j + 1; continue
                i = k
                if isinstance(d, dict) and d.get('caso') == prueba:
                    oks = [kk for kk, v in d.items() if (kk.startswith('ok_') and v is False) or (kk.startswith('errores') and v)]
            r = {'mutante': mid, 'prueba': prueba, 'que': que, 'falla': p.returncode != 0 and bool(fallan) and prueba in fallan, 'fallan': fallan,
                 'lo_que_agarra': oks[:12]}
        r['segundos'] = round(time.time() - t0)
        shutil.rmtree(tmp, ignore_errors=True)
        print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush()
        res.append(r)
    malos = [r['mutante'] for r in res if not r.get('falla')]
    print(json.dumps({'resumen': 'mutantes v766', 'total': len(res), 'no_agarrados': malos}, ensure_ascii=False))
    assert not malos, 'mutantes que ninguna prueba agarra: ' + ', '.join(malos)


if __name__ == '__main__':
    main()
