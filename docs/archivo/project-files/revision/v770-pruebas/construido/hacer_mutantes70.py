# Mutantes del revisor · v7.70 PRO construido · 21 oct 2026.
# Cada mutante es una o más sustituciones exactas sobre una copia de app/index.html. Cada texto viejo tiene que salir UNA sola vez (regla 4).
# Nombres: los de C1–C9 del borrador v6 (M1–M53) cuando calzan; las letras (M14b…) son de esta ronda.
# Columna 2: la prueba de App que debería agarrarlo (SOLO=…). Columna 3: si mi r70_cuenta.py lo puede ver (False = no lo mira: parseo, botones).
# Uso: python3 -I hacer_mutantes70.py APP_DIR SALIDA [ID,...]   → SALIDA/<id>/ con la carpeta app entera y el index.html cambiado.
import os, sys, shutil

M = [
 # C2 · el período y lo gastado
 ('M9',  't70-r05', True,  'contar los gastos de antes de L', [("proSum(localISO(paydays().last),localISO())", "proSum('0000-01-01',localISO())")]),
 ('M10', 't70-r05', True,  'contar los gastos de mañana', [("proSum(localISO(paydays().last),localISO())", "proSum(localISO(paydays().last),'9999-12-31')")]),
 ('M11', 't70-r05', True,  'G = Q + B (lo básico entero)', [("G:Q+Math.max(0,B-e)", "G:Q+B")]),
 ('M12', 't70-r05', True,  'd > L en vez de d ≥ L (también en la quincena)', [("if(x.d>=a&&x.d<=b){", "if(x.d>a&&x.d<=b){")]),
 ('M49', 't70-r01', True,  'usar el g guardado aunque no calce con k', [("if(proGrp(x.k)==='b')B+=x.a", "if((x.g||proGrp(x.k))==='b')B+=x.a")]),
 # C3 · «Por semana»
 ('M13', 't70-r07', True,  'dividir entre paydays().days', [("st=(S.cur||'₡')==='₡'?1000:1,d=daysToPayday();", "st=(S.cur||'₡')==='₡'?1000:1,d=paydays().days;")]),
 ('M14', 't70-r07', True,  'semana al millar más cercano', [("n:Math.floor(7*per/st)*st", "n:Math.round(7*per/st)*st")]),
 ('M14b','t70-r07', True,  'por día sin bajar (7·r/d)', [("const per=Math.floor(r/d);", "const per=r/d;")]),
 ('M15', 't70-r07', True,  'sin el tope de 7 días', [("if(d<7)return {k:'until'", "if(d<0)return {k:'until'")]),
 ('M15b','t70-r07', True,  'tope de 7 días con ≤', [("if(d<7)return {k:'until'", "if(d<=7)return {k:'until'")]),
 ('M16', 't70-r07', True,  'st = 100', [("st=(S.cur||'₡')==='₡'?1000:1,d=daysToPayday();", "st=(S.cur||'₡')==='₡'?100:1,d=daysToPayday();")]),
 ('M17', 't70-r07', True,  'd desde la hora de ahora (sin medianoche)', [("st=(S.cur||'₡')==='₡'?1000:1,d=daysToPayday();", "st=(S.cur||'₡')==='₡'?1000:1,d=Math.max(1,Math.round((paydays().next-today())/864e5));")]),
 ('M18', 't70-r07', True,  'r = free sin restar G', [("r=free-G,st=", "r=free,st=")]),
 ('M18b','t70-r07', True,  'hasta el día al millar más cercano', [("return {k:'until',n:Math.floor(r/st)*st", "return {k:'until',n:Math.round(r/st)*st")]),
 # C4 · «Esta semana»
 ('M19', 't70-r08', True,  'los últimos 7 días', [("mo.setDate(h.getDate()-((h.getDay()+6)%7))", "mo.setDate(h.getDate()-6)")]),
 ('M20', 't70-r08', True,  'la semana desde el domingo', [("mo.setDate(h.getDate()-((h.getDay()+6)%7))", "mo.setDate(h.getDate()-h.getDay())")]),
 ('M21', 't70-r08', True,  'solo lo de lo que te queda', [("filter(x=>x.d>=a&&x.d<=b)", "filter(x=>x.d>=a&&x.d<=b&&proGrp(x.k)==='q')")]),
 ('M22', 't70-r08', True,  'cortar en el día de pago', [("filter(x=>x.d>=a&&x.d<=b)", "filter(x=>x.d>=(a>localISO(paydays().last)?a:localISO(paydays().last))&&x.d<=b)")]),
 ('M22b','t70-r08', True,  'Sin grupo cuenta también Gustitos', [("n:L.filter(x=>x.k==='').length", "n:L.filter(x=>proGrp(x.k)==='q').length")]),
 # C5 · las barras
 ('M23', 't70-r09', True,  'deudas: solo lo pagado, sin part', [("a+(x.paidTotal||0)+(x.part||0)", "a+(x.paidTotal||0)")]),
 ('M24', 't70-r09', True,  'ahorro desde el 1 del mes', [("x.amount>0&&x.date>=L)", "x.amount>0&&x.date>=localISO().slice(0,8)+'01')")]),
 ('M25', 't70-r09', True,  'barra del total también con free ≤ 0', [("tot:free>0?Math.min(1,s.G/free):null", "tot:free>-1e15?Math.min(1,s.G/Math.max(1,free)):null")]),
 ('M51', 't70-r09', True,  'línea del total con free ≥ 0', [("line:free>0&&s.G>0?", "line:free>=0&&s.G>0?")]),
 ('M52', 't70-r09', True,  'barra de deudas con las filas también sin deudas con saldo', [("if(p.debt>0)debt=p.live?", "if(p.debt>0)debt=true?")]),
 ('M23b','t70-r09', True,  'barra de lo básico con G', [("ess:p.ess>0?Math.min(1,s.B/p.ess):0", "ess:p.ess>0?Math.min(1,s.G/p.ess):0")]),
 # C6 · la quincena del plan
 ('M26', 't70-r10', True,  'peso con x.amount en vez de x.plan', [("w+=p.live&&!x.d.gone?(x.plan||0):(x.paidTotal||0)", "w+=p.live&&!x.d.gone?(x.amount||0):(x.paidTotal||0)")]),
 ('M27', 't70-r10', True,  'el ahorro por mitades', [("s1=e1+dA+y1,s2=e2+dB+y2+p.fund", "s1=e1+dA+y1+Math.floor(p.fund/2),s2=e2+dB+y2+p.fund-Math.floor(p.fund/2)")]),
 ('M28', 't70-r10', True,  'e1 = ⌈ess ÷ 2⌉', [("e1=Math.floor(p.ess/2)", "e1=Math.ceil(p.ess/2)")]),
 ('M28b','t70-r10', True,  'a1 con Math.floor', [("a1=Math.min(Math.round(P.q.a),inc)", "a1=Math.min(Math.floor(P.q.a),inc)")]),
 ('M28c','t70-r10', True,  'y1 = ⌈yr ÷ 2⌉', [("y1=Math.floor(p.yr/2)", "y1=Math.ceil(p.yr/2)")]),
 ('M29', 't70-r10', True,  'dA sin mín(debt, …)', [("dA=Math.min(p.debt,Math.round(w))", "dA=Math.round(w)")]),
 ('M30', 't70-r10', True,  '< 15 en vez de ≤ 15', [("if(dueThisMonth(x.d)<=15)", "if(dueThisMonth(x.d)<15)")]),
 ('M50', 't70-r10', True,  'sin deudas con saldo, dA = 0', [("if(p.debt>0)monthPayments().forEach", "if(p.debt>0&&p.live)monthPayments().forEach")]),
 ('M53', 't70-r10', True,  'la parte del plan también sin deudas con saldo', [("w+=p.live&&!x.d.gone?", "w+=!x.d.gone?")]),
 ('M53b','t70-r10', True,  'deuda quitada con la parte del plan', [("w+=p.live&&!x.d.gone?", "w+=p.live?")]),
 # C7 · la quincena de hoy y sus frases
 ('M31', 't70-r10b', True, 'Gh resta Bh entero', [("Gh=Qh+Math.max(0,Bh-eh)", "Gh=Qh+Bh")]),
 ('M32', 't70-r10b', True, 'ess en vez de eh', [("Gh=Qh+Math.max(0,Bh-eh)", "Gh=Qh+Math.max(0,Bh-p.ess)")]),
 ('M33', 't70-r10b', True, 'G del período en vez de Gh', [("Gh=Qh+Math.max(0,Bh-eh)", "Gh=proSpent().G")]),
 ('M34', 't70-r10b', True, 'cortar en el 14', [("h=+hoy.slice(8,10)<=15?1:2", "h=+hoy.slice(8,10)<=14?1:2")]),
 ('M34b','t70-r10b', True, 'cortar en el 16', [("h=+hoy.slice(8,10)<=15?1:2", "h=+hoy.slice(8,10)<=16?1:2")]),
 ('M35', 't70-r10b', True, 'contar los gastos de mañana en la quincena', [("{B:Bh,Q:Qh}=proSum(I,hoy)", "{B:Bh,Q:Qh}=proSum(I,'9999-12-31')")]),
 ('M35b','t70-r10b', True, 'la quincena desde L (no desde I)', [("{B:Bh,Q:Qh}=proSum(I,hoy)", "{B:Bh,Q:Qh}=proSum(I>localISO(paydays().last)?I:localISO(paydays().last),hoy)")]),
 ('M36', 't70-r10b', True, 'la otra cajita también resta Gh', [("pfSigned(Q.h===1?Q.qhp:Q.q1)", "pfSigned(Q.h===1?Q.qhp:Q.q1-Q.Gh)")]),
 ('M37', 't70-r10b', True, '«Pasá…» siempre con el plan', [("move=Gh>0&&h===1?pl(q1p,q2):pl(q1,q2)", "move=pl(q1,q2)")]),
 ('M38', 't70-r10b', True, '«Pasá…» con lo de hoy también desde el 16', [("move=Gh>0&&h===1?pl(q1p,q2):pl(q1,q2)", "move=Gh>0?pl(q1p,q2p):pl(q1,q2)")]),
 ('M38b','t70-r10b', True, 'P3 2 en A: con Gh > 0 solo la segunda negativa', [("move=Gh>0&&h===1?pl(q1p,q2):pl(q1,q2)", "move=Gh>0&&h===1?(q2<0&&q1p>=-q2?-q2:null):pl(q1,q2)")]),
 ('M39', 't70-r10b', True, '«no alcanza» también con qh < 0', [("short=move==null&&qh>=0&&qhp<0?-qhp:null", "short=move==null&&qhp<0?-qhp:null")]),
 ('M40', 't70-r10b', True, 'eh = e1 en la segunda', [("eh=h===1?e1:e2", "eh=e1")]),
 ('M41', 't70-r10b', True, 'la hoja con «Pasá…» del plan', [("const ph=pfQPhrase(Q);openSheet(", "const ph=pfQPhrase({move:(Q.q1<0&&Q.q2>=-Q.q1?-Q.q1:Q.q2<0&&Q.q1>=-Q.q2?-Q.q2:null),short:Q.short});openSheet(")]),
 ('M42', 't70-c03', True,  '«desde el 16» en la primera', [("t(k===1?'pf_q_since_1':'pf_q_since_16')", "t(k===2?'pf_q_since_1':'pf_q_since_16')")]),
 ('M42b','t70-c03', True,  'la hoja: Sale sin signo', [("pfSigned(-(k===1?Q.s1:Q.s2))", "pfSigned((k===1?Q.s1:Q.s2))")]),
 # C8 · lo que no tiene que cambiar
 ('M43', 't70-r14', True,  'freeCash resta G', [("return p.inc-p.ess-p.debt-p.fund-p.yr;}", "return p.inc-p.ess-p.debt-p.fund-p.yr-(proOn()?proSpent().G:0);}")]),
 ('M45', 't70-r14', False, 'apagar el PRO borra los gastos', [("P.on=!was;save();closeSheet(true);", "P.on=!was;if(was)P.g=[];save();closeSheet(true);")]),
 # C9 · archivos y datos rotos
 ('M47', 't70-r01', True,  'un gasto roto tira todos', [("g:Array.isArray(p.g)?p.g.filter(proOk).map(", "g:Array.isArray(p.g)&&p.g.every(proOk)?p.g.map(")]),
 ('M48', 't70-r01', True,  'contar montos negativos', [("x.a>=1&&x.a<1e12&&PRO_K", "x.a!==0&&x.a<1e12&&PRO_K")]),
 ('M48b','t70-r01', True,  'contar montos con decimales', [("Number.isInteger(x.a)&&x.a>=1", "typeof x.a==='number'&&x.a>=1")]),
 ('M48d','t70-r01', True,  'aceptar un grupo desconocido', [("PRO_K.includes(x.k)&&(x.m==null", "typeof x.k==='string'&&(x.m==null")]),
 ('M48e','t70-r01', True,  'aceptar un src raro', [("&&PRO_SRC.includes(x.src);}", "&&true;}")]),
 # C1 · leer el monto (mi r70_cuenta no lo mira; va en sonda_parse70.py)
 ('M2',  't70-r02', False, 'primero el número de antes', [("let v=w==='colon'?null:proAfter(s,i+L);if(v==null)v=proBefore(s,i);", "let v=proBefore(s,i);if(v==null&&w!=='colon')v=proAfter(s,i+L);")]),
 ('M3',  't70-r02', False, '«colon» con el número de después', [("let v=w==='colon'?null:proAfter(s,i+L);", "let v=proAfter(s,i+L);")]),
 ('M4',  't70-r02', False, 'el número puede terminar pegado a / o :', [("function proBad(c){return proLetter(c)||c==='/'||c===':'||c==='-';}", "function proBad(c){return proLetter(c)||c==='-';}")]),
 ('M5',  't70-r02', False, 'Math.floor en vez de Math.round', [("const a=Math.round(numS(v.replace(", "const a=Math.floor(numS(v.replace(")]),
 ('M6',  't70-c02', False, 'pegar con la app en otra moneda', [("function pfPaste(){if(S.cur&&S.cur!=='₡'){shHand('pf_onlycrc');return;}", "function pfPaste(){")]),
 ('M7',  't70-r02', False, 'tope 10¹³', [("return a>=1&&a<1e12?a:0;}", "return a>=1&&a<1e13?a:0;}")]),
 ('M8',  't70-c02', False, 'sin esc() en el título de la hoja del gasto', [("openSheet(`<h3>${x.m?esc(x.m):pfKName(x.k)}</h3>", "openSheet(`<h3>${x.m?x.m:pfKName(x.k)}</h3>")]),
 # P8 · B1
 ('B1a', 't70-p8', False,  'fundStep sin el medio céntimo', [("S.fund.balance>=n*S.essentials-.005;}", "S.fund.balance>=n*S.essentials;}")]),
 ('B1b', 't70-p8', False,  'savNext sin el medio céntimo', [("nxt=steps.find(x=>f<x[0]-.005)", "nxt=steps.find(x=>f<x[0])")]),
 ('B1c', 't70-p8', False,  'achMissText con fundMonths otra vez', [("const m=fundStep(pr[1])?0:Math.ceil(pr[1]*e-S.fund.balance);", "const m=fundMonths()>=pr[1]?0:Math.ceil(pr[1]*e-S.fund.balance);")]),
 ('B1d', 't70-p8', False,  'savNext: «listo» sin el medio céntimo', [("if(goal>0&&f>=goal-.005)line=t('sav_goal_done');", "if(goal>0&&f>=goal)line=t('sav_goal_done');")]),
]

def hacer(app_dir, salida, ids=None):
    src = open(os.path.join(app_dir, 'index.html'), encoding='utf-8').read()
    hechos = []
    for mid, prueba, mia, desc, subs in M:
        if ids and mid not in ids: continue
        s = src
        for old, new in subs:
            n = s.count(old)
            if n != 1: raise SystemExit(f'{mid}: el texto viejo sale {n} veces (tiene que ser 1)')
            s = s.replace(old, new)
        d = os.path.join(salida, mid)
        if os.path.exists(d): shutil.rmtree(d)
        shutil.copytree(app_dir, d)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s)
        hechos.append(mid)
    return hechos

if __name__ == '__main__':
    ids = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
    print(' '.join(hacer(sys.argv[1], sys.argv[2], ids)))
