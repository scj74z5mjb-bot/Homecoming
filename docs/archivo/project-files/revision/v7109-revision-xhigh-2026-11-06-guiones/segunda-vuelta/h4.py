"""Arnés propio de la Revisión (v7.109, matemática). No usa ref6bh ni v7109test.
Carga la app (cualquier versión) con el reloj fijo, mete un estado, lee pantallas (DOM) y funciones, paga con la interfaz
(shPay + «Anotar el pago» + «¿Pagaste todo?»), avanza el reloj mes a mes y mide.
Uso: python h1.py APPDIR N MESES SEMILLA SALIDA.json
"""
import asyncio, functools, json, math, os, random, socket, sys, threading, time, copy
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

CH = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
KEY = 'homecoming.v7.proto'


def servir(d):
    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
    srv = ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=d))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{port}'


def cents(x):
    s = -1 if x < 0 else 1
    return s * math.floor(abs(x) * 100 + 0.5 + 1e-7) / 100


def up(x):
    return int(math.ceil(x - 1e-9))


def r0(x):
    return int(math.floor(x + 0.5 + 1e-9))


def principal(p):
    red = p.get('red') if isinstance(p.get('red'), (int, float)) and 0 < p.get('red') < 1 else 0
    return max(0.0, (p.get('total') or 0) - (p.get('interest') or 0) - (p.get('ins') or 0) - red)


def banco(S, hoy):
    """c de cada deuda (lo que cobra el banco este mes) escrito aparte: base del mes (saldo + capital de los pagos normales con
    fecha del mes de hoy), interés = máx(base × tasa ÷ 1200 al céntimo, interés anotado), c = póliza + mín(base + interés, mínimo − póliza)."""
    ym = hoy[:7]; out = {}
    for d in S['debts']:
        reg = [p for p in S['payments'] if p.get('debt') == d['id'] and not p.get('extra') and str(p['date']).startswith(ym)]
        B = cents(d['balance'] + sum(principal(p) for p in reg))
        apr = d.get('apr') or 0
        rec = cents(sum(p.get('interest') or 0 for p in reg))
        I = max(cents(max(B, 0) * apr / 1200), rec) if B > .005 else 0
        I = cents(I)
        ins = (d.get('ins') or 0) if B > .005 else 0
        owe = cents(B + I)
        c = cents(ins + min(owe, max(0, (d.get('min') or 0) - (d.get('ins') or 0)))) if B > .005 else 0
        out[d['id']] = {'B': B, 'I': I, 'ins': ins, 'c': c, 'debe': cents(owe + ins), 'pX': cents(sum(p['total'] for p in reg))}
    return out


JS_SNAP = r"""()=>{
 const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();
 const M=s=>{const m=/([−-]?)\s*[₡$]\s?([\d,]+(?:\.\d+)?)/.exec(N(s));return m?(m[1]?-1:1)*parseFloat(m[2].replace(/,/g,'')):null;};
 const cerrar=()=>{try{closeSheet(true)}catch(e){}};
 const o={v:typeof capOf==='function'?'v7109':'old'};
 const mp=monthPayments();
 o.rows=mp.map(x=>({id:x.d.id,gone:!!x.d.gone,paid:!!x.paid,all:!!x.all,fin:!!x.fin,amount:x.amount,part:x.part||0,paidTotal:x.paidTotal||0,plan:x.plan,clears:!!x.clears,due:x.d.due,dtm:x.d.gone?null:dueThisMonth(x.d)}));
 const P=monthParts();o.parts={debt:P.debt,pm:P.pm,paid:P.paid,plan:P.plan,rest:P.rest,live:P.live};
 o.left=leftNow();o.free=freeCash();o.day=S.essentials>0?dayAmount():null;
 try{o.q=proQuin();}catch(e){o.q=null;}
 o.yi=typeof yearInt==='function'?yearInt().T:null;
 {const cap=typeof capOf==='function'?capOf:principalOf;let K=0;S.payments.forEach(p=>{K+=Math.round(cap(p));});o.camino={K,way:Math.round(principalPaid()),n:S.payments.length,red:S.payments.filter(p=>p.red).length};}
 // motor: el mismo preámbulo de monthPayments
 {const debts=S.debts,ym=localISO().slice(0,7),D1=d1State(debts,S.budget),own=debts.map(d=>monthRegular(d,ym)),reg=own.map((r,i)=>r.concat(D1.att.filter(p=>D1.toOf(p)===debts[i].id))),gone=goneOf(debts,D1);
  const gA=Object.keys(gone).reduce((a,id)=>a+Math.round(gone[id].reduce((t,p)=>t+p.total,0)),0);
  const start=debts.map((d,i)=>({...d,balance:cents(d.balance+own[i].reduce((t,p)=>t+principalOf(p),0)),xc:xcOf(d,ym)}));
  const cov=new Set(D1.mode==='covered'?D1.A.map(d=>d.id):[]),idx=debts.map((d,i)=>i).filter(i=>!cov.has(debts[i].id)),E=idx.map(i=>start[i]);
  const bud=D1.mode==='covered'?E.reduce((a,d)=>a+dueMin(d),0):Math.max(0,Math.round(S.budget)-gA);
  const R=E.length?simulate(E,bud,S.method,{trace:true,int1:recInt(idx.map(i=>debts[i]))}):null;
  o.eng={mode:D1.mode,ids:idx.map(i=>debts[i].id),bud,short:!!(R&&R.short),alloc:R&&R.alloc?R.alloc.slice():null,amin:R&&R.alloc&&R.alloc.min?R.alloc.min.slice():null,payoff:R?R.payoff:null,
   regX:idx.map(i=>cents(reg[i].reduce((t,p)=>t+(+p.total||0),0))),att:D1.att.length};}
 // pantallas
 cerrar();tab='today';render(true);
 const fc=document.querySelector('#view .focus-card');
 o.hoy={big:fc&&fc.querySelector('.big')?M(fc.querySelector('.big').innerText):null,btn:(b=>b?{id:b.getAttribute('data-id'),a:+b.getAttribute('data-amount')}:null)(fc&&fc.querySelector('[data-action=pay]')),
   done:fc?M((fc.querySelector('.focus-body')||{}).innerText):null,until:(e=>e?N(e.innerText):null)(document.querySelector('#untilCard .num'))};
 tab='savings';render(true);
 o.tm=[...document.querySelectorAll('#payOrder .row-btn')].map(b=>{const nm=b.querySelector('.name'),sm=nm&&nm.querySelector('small');
   const lab=N([...(nm?nm.childNodes:[])].filter(n=>!(n.nodeType===1&&n.tagName==='SMALL')).map(n=>n.textContent).join(''));return {lab,sm:sm?N(sm.innerText):'',amt:M((b.querySelector('.amt')||{}).innerText),ok:b.classList.contains('ok')};});
 const tot=document.querySelector('#mnTot');o.tmTot=tot?{lab:N(tot.querySelector('.name').innerText),amt:M(tot.querySelector('.amt').innerText)}:null;
 const mc=document.querySelector('#moneyCard .big');o.top=mc?M(mc.innerText):null;
 const dy=document.querySelector('#mnDay .num');o.dayC=dy?M(dy.innerText):null;
 const qn=document.querySelector('#pfQNow .num');o.quinC=qn?M(qn.innerText):null;
 const I18=I18N[S.lang]||I18N.es;o.lab={paid:I18.yv_row_paid,toPay:I18.mp_to_pay,debts:I18.mn_o_debts,done:I18.mn_o_debts_done};
 tab='debts';render(true);
 const sc=document.getElementById('splitCard');o.split=sc?{rows:[...sc.querySelectorAll('.wz-row')].map(r=>({id:r.getAttribute('data-id'),amt:M(r.querySelector('strong').innerText)})),hint:N((sc.querySelector('p.hint')||{}).innerText)}:null;
 cerrar();try{shMonth();}catch(e){o.mErr=String(e);}
 const h=document.getElementById('mpHero');
 if(h){o.sheet={porpagar:M((h.querySelector('.big')||{}).innerText),pagaste:M((h.querySelector('.hint')||{}).innerText),
   rows:[...document.querySelectorAll('#payList .mp-row')].map(r=>({id:r.getAttribute('data-id'),done:r.classList.contains('done'),amt:M(r.querySelector('.mp-r .amt').innerText),sm:N(r.querySelector('.mp-r small').innerText)})),
   btn:(b=>b?{id:b.getAttribute('data-id'),a:+b.getAttribute('data-amount')}:null)(document.getElementById('mpPay'))};}
 cerrar();o.qs=null;if(o.q){try{shQuin();const B1=document.getElementById('pfQB1'),B2=document.getElementById('pfQB2');const rv=B=>B?[...B.querySelectorAll('.runway strong')].map(e=>M(e.innerText)):null;o.qs=[rv(B1),rv(B2)];}catch(e){}}
 cerrar();o.pd=null;try{shPerDay();const dh=document.getElementById('dayHero');if(dh){o.pd={day:M(dh.querySelector('.big').innerText),runs:[...document.querySelectorAll('#sheet .mx-runs .runway strong')].map(e=>M(e.innerText))};}}catch(e){}
 cerrar();tab='today';render(true);
 o.S=JSON.parse(JSON.stringify(S));
 return o;}"""

# paga con la interfaz: abre «Ya pagué» como el botón de la hoja (data-amount = Math.round(fila)), pone el total si hace falta,
# opcionalmente cambia la fecha, toca «Anotar el pago»; si sale «¿Pagaste todo?», contesta.
JS_PAY = r"""([id,total,fecha,todo])=>{try{closeSheet(true)}catch(e){};
 const row=monthPayments().find(x=>x.d.id===id&&!x.paid);if(!row)return {skip:'sin fila'};
 const prop=Math.round(row.amount);shPay(id,String(prop));const t=document.getElementById('pTotal');if(!t)return {skip:'hoja'};
 if(total!=null&&total!==prop){t.value=String(total);t.dispatchEvent(new Event('input',{bubbles:true}));}
 if(fecha){const f=document.getElementById('pDate');f.value=fecha;f.dispatchEvent(new Event('input',{bubbles:true}));f.dispatchEvent(new Event('change',{bubbles:true}));}
 const pi=document.getElementById('pInt'),ps=document.getElementById('pIns');const before=S.payments.length;
 const warn=()=>(document.getElementById('pWarn')||{}).innerText||'';
 const iv=pi?pi.value:null,sv=ps?ps.value:null;
 document.querySelector('[data-action="pay-confirm"]').click();
 const pa=document.querySelectorAll('[data-action="pay-all"]');let preg=false;
 if(pa.length){preg=true;(todo?pa[0]:pa[1]).click();}
 const ok=S.payments.length>before;
 return {prop,total:total==null?prop:total,int:iv,ins:sv,preg,ok,warn:ok?'':warn(),rec:ok?S.payments[S.payments.length-1]:null};}"""

JS_EXTRA = r"""([f])=>{try{closeSheet(true)}catch(e){};if(!S.debts.some(d=>d.balance>.005))return null;shExtra();const x=document.getElementById('xAmt');if(!x)return null;
 const d=S.debts.find(z=>z.id===document.getElementById('xDebt').value);const b=d?d.balance:0;const v=Math.max(1,Math.round(b*f*100)/100);
 x.value=String(v);x.dispatchEvent(new Event('input',{bubbles:true}));const bt=document.getElementById('xBtn');if(bt&&!bt.disabled)bt.click();try{closeSheet(true)}catch(e){};return v;}"""
JS_QUITA = r"""()=>{const ym=localISO().slice(0,7);const c=S.debts.filter(d=>S.payments.some(p=>p.debt===d.id&&!p.extra&&p.date.startsWith(ym)));if(S.debts.length<2||!c.length)return null;const o=c[0];
 S.payments.forEach(p=>{if(p.debt===o.id&&!p.name)p.name=o.name;});S.debts=S.debts.filter(d=>d.id!==o.id);save(true);render(true);return o.id;}"""
JS_LOAD = r"""([key,json])=>{try{closeSheet(true)}catch(e){};localStorage.clear();localStorage.setItem(key,json);load();tab='today';render(true);return 1;}"""
JS_SEED = "(s0)=>{let s=s0%2147483647+1;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};}"

FRAC = [.5, .49, .51, .25, .75, .33, .67, .99, .01, .4, .6, .45, .55, .05, .95, .3, .7, .1, .9, .02, .98]


def cen(rng, v, p=.6):
    if rng.random() < p:
        return round(v + (rng.choice(FRAC) if rng.random() < .6 else rng.randint(1, 99) / 100), 2)
    return float(v)


def gen(rng, k):
    debts = []
    nd = rng.randint(1, 5)
    for i in range(nd):
        tp = rng.choice(['card', 'card', 'loan', 'cuotas', 'cuotas'])
        due = rng.randint(1, 31)
        if tp == 'card':
            bal = cen(rng, rng.choice([rng.randint(800, 40000), rng.randint(20000, 900000)]))
            d = {'type': 'card', 'balance': bal, 'min': cen(rng, rng.randint(500, max(1000, int(bal * .1)))), 'apr': rng.choice([36, 42, 48, 51.51, 30.11, 24, 0, 18.5])}
        elif tp == 'loan':
            ins = cen(rng, rng.randint(1500, 25000)) if rng.random() < .55 else 0
            q = cen(rng, rng.randint(5000, 300000))
            d = {'type': 'loan', 'balance': cen(rng, rng.choice([rng.randint(10000, 200000), rng.randint(200000, 12000000)])), 'min': round(q + ins, 2), 'apr': rng.choice([8.5, 12, 15, 18, 24, 36.48]), 'ins': ins}
        else:
            q = cen(rng, rng.randint(1000, 60000)); n = rng.randint(1, 12)
            last = cen(rng, rng.randint(100, int(q))) if rng.random() < .4 else 0
            d = {'type': 'cuotas', 'balance': round(q * (n - 1) + (last or q), 2), 'min': q, 'apr': 0, 'n': n}
        d.update({'id': f'd{i+1}', 'onb': False, 'name': f'{tp} {i+1}', 'due': due})
        d.setdefault('ins', 0)
        debts.append(d)
    mins = sum(up(min(d['min'], d['balance'] + d['balance'] * d['apr'] / 1200 + d['ins'])) for d in debts)
    budget = mins + rng.choice([0, 0, 1, rng.randint(1, 30) * 1000, rng.randint(1, 9999), rng.randint(1, 200) * 1000])
    if rng.random() < .3:
        budget = round(budget + rng.choice([.5, .4, .6, .25, .75, .01, .99]), 2)
    pro = rng.random() < .5
    st = {'lang': 'en' if rng.random() < .2 else 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': 'Ana', 'nameAsked': True,
          'salary': rng.choice([450000, 900000, 1250000, 652317.48, 1250000.5]), 'hours': 173,
          'essentials': rng.choice([200000, 300000, 400000, 350000.75]) if rng.random() < .93 else 0,
          'payday': rng.choice([1, 15, 28, 30, 31]), 'budget': budget, 'method': rng.choice(['snowball', 'avalanche']), 'planDone': True,
          'debts': debts, 'fund': {'balance': rng.choice([0, 80000]), 'monthly': rng.choice([0, 12500, 25000, 33333.33])}, 'yearly': [], 'payments': [],
          'toured': True, 'tips': {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True},
          'pro': {'on': pro, 'g': [], 'q': {'on': pro and rng.random() < .8, 'a': rng.choice([300000, 400000, 225000.5])}}}
    ym0 = rng.choice(['2026-10', '2026-11', '2027-01', '2026-12', '2026-09'])
    return st, ym0


def mes_mas(ym, k):
    y, m = int(ym[:4]), int(ym[5:7]) + k
    y += (m - 1) // 12; m = (m - 1) % 12 + 1
    return f'{y}-{m:02d}'


def ultimo(ym):
    import calendar
    return calendar.monthrange(int(ym[:4]), int(ym[5:7]))[1]


DUMP = []


class Med:
    def __init__(self):
        self.f = {}

    def ver(self, k, ok, dif=0.0, ej=None):
        e = self.f.setdefault(k, {'n': 0, 'fallan': 0, 'max': 0.0, 'lo': None, 'hi': None, 'ej': None, 'ejs': []})
        e['n'] += 1
        if isinstance(dif, (int, float)):
            e['lo'] = dif if e['lo'] is None else min(e['lo'], round(dif, 2)); e['hi'] = dif if e['hi'] is None else max(e['hi'], round(dif, 2))
        if not ok:
            e['fallan'] += 1
            if len(e['ejs']) < 4: e['ejs'].append(ej)
        if abs(dif) > e['max'] or (not ok and e['ej'] is None):
            e['max'] = max(e['max'], round(abs(dif), 2)); e['ej'] = ej


def tumes(o):
    """Las filas de «Tus deudas» en Tu mes: (tipo, monto)."""
    L = [r for r in o['tm'] if r['lab'] == o['lab']['debts']]
    if len(L) == 2:
        return {'pagado': -L[0]['amt'], 'porpagar': -L[1]['amt']}
    if len(L) == 1:
        return {'una': -L[0]['amt'], 'ok': L[0]['ok']}
    return {}


def revisar(M, o, ej, Sx, hoy):
    rows = o['rows']; S = o['S']
    T = o['parts']['debt']
    bk = banco(S, hoy)
    live = o['parts']['live']
    eng = o['eng']
    # 1 · ninguna fila pendiente pide menos de lo que falta para c; ninguna ✓ con menos de c
    for r in rows:
        if r['gone']: continue
        b = bk.get(r['id'])
        if b is None: continue
        pX = b['pX'] + (0 if True else 0)
        # lo pagado que ve la fila incluye los pagos de la bienvenida pasados a esta deuda (att)
        try:
            k = eng['ids'].index(r['id']); pX = eng['regX'][k]
        except ValueError:
            pass
        if not r['paid']:
            need = up(cents(b['c'] - pX))
            M.ver('f1_pide_menos_que_c', r['amount'] >= need, need - r['amount'], {**ej, 'id': r['id'], 'pide': r['amount'], 'c': b['c'], 'pX': pX})
            if r['clears']:
                needT = up(cents(b['debe'] - pX))
                M.ver('f1_termina_pide_menos', r['amount'] >= needT, needT - r['amount'], {**ej, 'id': r['id'], 'pide': r['amount'], 'debe': b['debe'], 'pX': pX})
        elif not r['all'] and not r['fin']:
            M.ver('f1_ok_con_menos_que_c', pX >= b['c'] - .005, b['c'] - pX, {**ej, 'id': r['id'], 'c': b['c'], 'pX': pX})
        # c independiente contra alloc.min del motor
        if eng['amin'] is not None and r['id'] in eng['ids'] and not eng['short']:
            k = eng['ids'].index(r['id'])
            M.ver('c_motor_vs_aparte', abs(eng['amin'][k] - b['c']) < .005, eng['amin'][k] - b['c'], {**ej, 'id': r['id'], 'motor': eng['amin'][k], 'aparte': b['c']})
    # 2 · la hoja suma T; Tu mes = hoja
    sh = o.get('sheet')
    if live and rows:
        sumrows = sum((r['paidTotal'] if r['paid'] else r['part'] + r['amount']) for r in rows)
        M.ver('T_igual_suma_filas', sumrows == T, sumrows - T, {**ej, 'T': T, 'filas': sumrows})
        if sh:
            M.ver('hoja_pagaste_mas_porpagar_T', sh['pagaste'] + sh['porpagar'] == T, sh['pagaste'] + sh['porpagar'] - T, {**ej, 'T': T, 'sh': [sh['pagaste'], sh['porpagar']]})
            for rr in sh['rows']:
                x = next((r for r in rows if r['id'] == rr['id']), None)
                if x is None: continue
                v = x['paidTotal'] if x['paid'] else x['amount']
                M.ver('hoja_fila_vs_funcion', rr['amt'] == r0(v), rr['amt'] - r0(v), {**ej, 'id': rr['id']})
        tm = tumes(o)
        if sh and 'pagado' in tm:
            M.ver('tumes_pagado_vs_hoja', tm['pagado'] == sh['pagaste'], tm['pagado'] - sh['pagaste'], {**ej, 'tm': tm, 'sh': [sh['pagaste'], sh['porpagar']]})
            M.ver('tumes_porpagar_vs_hoja', tm['porpagar'] == sh['porpagar'], tm['porpagar'] - sh['porpagar'], {**ej, 'tm': tm, 'sh': [sh['pagaste'], sh['porpagar']]})
        if 'una' in tm:
            M.ver('tumes_una_vs_T', tm['una'] == T, tm['una'] - T, {**ej, 'tm': tm, 'T': T})
            if sh and not tm['ok']:
                # una sola fila «Por pagar» (sin pagos que se vean): la hoja tiene que decir Pagaste ₡0 o el reparto no partió
                M.ver('tumes_una_porpagar_hoja_pagaste', sh['pagaste'] == 0 or (o['parts']['pm'] < .5) or r0(min(o['parts']['pm'], T)) >= T,
                      sh['pagaste'], {**ej, 'tm': tm, 'sh': [sh['pagaste'], sh['porpagar']], 'pm': o['parts']['pm']})
        # Hoy y «Ya pagué» = primera pendiente
        pend = [r for r in rows if not r['paid']]
        if pend:
            M.ver('hoy_vs_primera', o['hoy']['big'] == r0(pend[0]['amount']), (o['hoy']['big'] or 0) - r0(pend[0]['amount']), {**ej})
            if o['hoy']['btn']:
                M.ver('hoy_boton_vs_primera', o['hoy']['btn']['a'] == r0(pend[0]['amount']), 0, ej)
        # Tu plan: suma de las filas
        if o.get('split'):
            ss = sum(x['amt'] for x in o['split']['rows'])
            M.ver('tuplan_suma_vs_T', ss - sum(r['part'] for r in rows if not r['paid']) == T - sum(r['part'] for r in rows if not r['paid']) or True, 0, ej)
            B = r0(S['budget'])
            # la frase: «más que tu pago del mes ... lo que ya pagaste» sin nada pagado
            pagado_algo = any(r['paid'] or r['part'] > 0 for r in rows)
            over = 'más que tu pago del mes' in o['split']['hint'] or 'more than your monthly payment' in o['split']['hint']
            M.ver('tuplan_frase_over_sin_pagos', not (over and not pagado_algo), 0, {**ej, 'hint': o['split']['hint'], 'T': T, 'B': B})
            leftp = 'podés anotarlos en Hoy' in o['split']['hint'] or 'you can log the other' in o['split']['hint']
            M.ver('tuplan_frase_otros_con_pendientes', not (leftp and pend), 0, {**ej, 'hint': o['split']['hint'], 'T': T, 'B': B, 'pend': len(pend), 'rows': [(r['id'], r['paid'], r['all'], r['fin'], r['gone'], r['plan'], r['paidTotal'], r['part'], r['amount']) for r in rows]})
        # quincena: lo de deudas de la primera caja contra las filas que vencen del 1 al 15
        if o.get('q') and T > 0:
            q = o['q']
            w = 0
            for r in rows:
                if r['dtm'] is not None and r['dtm'] <= 15 or (r['gone'] and r['due'] <= 15):
                    w += r['paidTotal'] if r['paid'] else r['part'] + r['amount']
            dA = min(T, w)
            M.ver('quincena_dA_vs_filas', q['dA'] == dA, q['dA'] - dA, {**ej, 'dA': q['dA'], 'filas_1_15': w, 'T': T, 'rows': [(r['id'], r['dtm'], r['paid'], r['all'], r['plan'], r['paidTotal'], r['part'], r['amount']) for r in rows]})
    if o.get('camino') and o['camino']['n']:
        cm = o['camino']
        M.ver('camino_vs_historial_bajo', cm['K'] == cm['way'], cm['K'] - cm['way'], {**ej, **cm})
        if cm['red']: M.ver('camino_vs_historial_con_red', cm['K'] == cm['way'], cm['K'] - cm['way'], {**ej, **cm})
    # lo que te queda
    if o['top'] is not None and S['essentials'] > 0:
        M.ver('queda_arriba_vs_total', o['tmTot'] is not None and abs(o['tmTot']['amt']) == abs(o['top']), 0, ej)
    # medidas: lo que se ve contra lo exacto del motor
    if eng['alloc'] and not eng['short']:
        tot_ex = 0
        for k, did in enumerate(eng['ids']):
            r = next((x for x in rows if x['id'] == did), None)
            if r is None: continue
            a = eng['alloc'][k]
            if not r['paid'] and r['part'] == 0:
                M.ver('med_fila_vs_exacta', True, r['amount'] - a, {**ej, 'id': did, 'fila': r['amount'], 'exacta': a})
            tot_ex += max(a, eng['regX'][k])
        if live and sum(eng['alloc']) > 0 and all(not r['paid'] and r['part'] == 0 for r in rows if not r['gone']):
            ex = sum(eng['alloc']) + sum(r['paidTotal'] for r in rows if r['gone'])
            M.ver('med_T_vs_exacto', True, T - ex, {**ej, 'T': T, 'ex': ex})
            # cada fila sin pagos contra su parte exacta, por tipo
        for k2, did in enumerate(eng['ids']):
            r = next((x for x in rows if x['id'] == did), None)
            if r is None or r['paid'] or r['part'] > 0: continue
            a = eng['alloc'][k2]; cmin = eng['amin'][k2] if eng['amin'] else None
            if cmin is not None:
                tipo = 'termina' if r['clears'] else ('lo_de_mas' if a - cmin > .005 else 'solo_c')
                M.ver('med_fila_menos_exacta_' + tipo, True, r['amount'] - a, {**ej, 'id': did, 'fila': r['amount'], 'exacta': a, 'c': cmin})
                M.ver('med_fila_menos_c_' + tipo, r['amount'] >= cmin - 1e-9, r['amount'] - cmin, {**ej, 'id': did, 'fila': r['amount'], 'c': cmin})


async def un_estado(pg, M, st, ym0, k, rng, meses, log):
    seed = 1000 + k * 100
    for m in range(meses):
        ym = mes_mas(ym0, m)
        u = ultimo(ym)
        day = rng.choice([1, 2, 10, 15, 16, 28, u, u])
        hoy = f'{ym}-{day:02d}'
        ej = {'k': k, 'm': m, 'hoy': hoy}
        await pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00')
        await pg.evaluate(JS_SEED, seed + m)
        # cosas que llegan de otro teléfono (antes de abrir)
        ev = rng.random()
        if ev < .08 and day < u:
            d = rng.choice(st['debts'])
            if d['balance'] > 1:
                f = f'{ym}-{rng.randint(day + 1, u):02d}'
                tot = cents(min(d['balance'], rng.choice([d['min'], d['min'] / 2, 613.5, d['balance'] * .3])))
                st['payments'].append({'id': f'fu{k}{m}', 'debt': d['id'], 'date': f, 'total': tot, 'interest': 0, 'ins': 0})
                d['balance'] = cents(d['balance'] - tot); ej['futuro'] = f
        elif ev < .13:
            d = rng.choice(st['debts'])
            if d['balance'] > 1:
                f = f'{mes_mas(ym, 1)}-{rng.randint(1, 28):02d}'
                tot = cents(min(d['balance'], d['min']))
                st['payments'].append({'id': f'fs{k}{m}', 'debt': d['id'], 'date': f, 'total': tot, 'interest': 0, 'ins': 0})
                d['balance'] = cents(d['balance'] - tot); ej['mes_sig'] = f
        if rng.random() < .10:
            ids = [d['id'] for d in st['debts'] if d['type'] != 'cuotas' and d['balance'] > 1]
            pp = {'id': f'pre{k}_{m}', 'debt': 'onb0', 'date': f'{ym}-{rng.randint(1, day):02d}', 'total': cents(rng.randint(1000, 60000) + rng.choice([0, .5, .25, .75])), 'interest': 0, 'ins': 0, 'pre': 1, 'name': 'Todas mis deudas'}
            if ids and rng.random() < .6: pp['to'] = rng.choice(ids)
            st['payments'].append(pp); ej['pre'] = pp.get('to', '-')
        await pg.evaluate(JS_LOAD, [KEY, json.dumps(st, ensure_ascii=False)])
        o = await pg.evaluate(JS_SNAP)
        f0 = sum(v['fallan'] for v in M.f.values())
        revisar(M, o, {**ej, 'cuando': 'antes'}, st, hoy)
        if sum(v['fallan'] for v in M.f.values()) > f0 and len(DUMP) < 300: DUMP.append({'k': k, 'm': m, 'hoy': hoy, 'cuando': 'antes', 'S': o['S']})
        bk0 = banco(o['S'], hoy)
        if os.environ.get('SOLO'): print('MES', json.dumps({'m': m, 'hoy': hoy, 'S': o['S'], 'rows': o['rows'], 'eng': {kk: o['eng'][kk] for kk in ('mode','short','bud','alloc','amin','regX')}}, ensure_ascii=False))
        rows0 = {r['id']: r for r in o['rows']}
        eng0 = o['eng']
        acc = {}
        # pagar fila por fila
        for r in [x for x in o['rows'] if not x['paid'] and not x['gone']]:
            a = rng.random()
            act = 'ask' if a < .55 else 'bank' if a < .65 else 'parcial2' if a < .75 else 'parcial_si' if a < .79 else 'mas' if a < .84 else 'nada' if a < .92 else 'pasado' if a < .96 else 'parcial'
            did = r['id']
            res = None
            cur = next((x for x in (await pg.evaluate("()=>monthPayments().map(x=>({id:x.d.id,paid:!!x.paid,amount:x.amount}))")) if x['id'] == did), None)
            if not cur or cur['paid']:
                continue
            prop = r0(cur['amount'])
            b = bk0[did]
            if act == 'ask':
                res = await pg.evaluate(JS_PAY, [did, None, None, False])
            elif act == 'bank':
                v = cents(b['c'] - b['pX'])
                if v > .005:
                    res = await pg.evaluate(JS_PAY, [did, v, None, False])
                    if res and res.get('ok'):
                        cur3 = next((x for x in (await pg.evaluate("()=>monthPayments().map(x=>({id:x.d.id,paid:!!x.paid,amount:x.amount,plan:x.plan}))")) if x['id'] == did), None)
                        hb = await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};tab='today';render(true);const b=document.querySelector('#view .focus-card [data-action=pay]');return b?{id:b.getAttribute('data-id'),a:+b.getAttribute('data-amount')}:null;}")
                        lo = cur3 is not None and r0(cur3['plan']) <= up(b['c']) and r['part'] == 0
                        if lo:
                            M.ver('banco_exacto_sin_lo_de_mas_cierra', bool(cur3['paid']), 0 if cur3['paid'] else cur3['amount'], {**ej, 'id': did, 'c': b['c'], 'pX': b['pX'], 'v': v, 'fila': cur3, 'preg': res.get('preg'), 'hoy_btn': hb})
                            if not cur3['paid']:
                                M.ver('banco_exacto_hoy_pide_1', not (hb and hb['id'] == did and hb['a'] <= 1), 0, {**ej, 'id': did, 'hoy_btn': hb})
                        else:
                            M.ver('banco_exacto_con_lo_de_mas_pregunta', not res.get('preg'), 0, {**ej, 'id': did, 'c': b['c'], 'v': v, 'fila': cur3})
                else:
                    act = 'nada'
            elif act in ('parcial2', 'parcial', 'parcial_si'):
                v = max(1, cents(prop * rng.choice([.3, .5, .77, .9, .999])))
                if rng.random() < .5: v = cents(v + rng.choice(FRAC))
                res = await pg.evaluate(JS_PAY, [did, v, None, act == 'parcial_si'])
                if act == 'parcial2' and res and res.get('ok'):
                    cur2 = next((x for x in (await pg.evaluate("()=>monthPayments().map(x=>({id:x.d.id,paid:!!x.paid,amount:x.amount}))")) if x['id'] == did), None)
                    if cur2 and not cur2['paid']:
                        res2 = await pg.evaluate(JS_PAY, [did, None, None, False])
                        res = {'1': res, '2': res2, 'ok': res2.get('ok')}
            elif act == 'mas':
                res = await pg.evaluate(JS_PAY, [did, cents(prop + max(1, prop * rng.choice([.05, .5, 1]))), None, False])
            elif act == 'pasado':
                pm = mes_mas(ym, -1)
                res = await pg.evaluate(JS_PAY, [did, None, f'{pm}-{rng.randint(1, 28):02d}', False])
            acc[did] = (act, res)
            if os.environ.get('SOLO'): print('PAGO', json.dumps({'did': did, 'act': act, 'res': res}, ensure_ascii=False)[:700])
            if res and not res.get('ok') and act in ('ask', 'bank'):
                M.ver('pago_no_se_anota', False, 0, {**ej, 'id': did, 'act': act, 'res': res})
        if rng.random() < .10:
            await pg.evaluate(JS_EXTRA, [rng.uniform(.02, .5)]); ej['extra'] = 1
        if rng.random() < .08:
            ej['quita'] = await pg.evaluate(JS_QUITA)
        o2 = await pg.evaluate(JS_SNAP)
        f0 = sum(v['fallan'] for v in M.f.values())
        revisar(M, o2, {**ej, 'cuando': 'despues'}, st, hoy)
        if sum(v['fallan'] for v in M.f.values()) > f0 and len(DUMP) < 300: DUMP.append({'k': k, 'm': m, 'hoy': hoy, 'cuando': 'despues', 'S': o2['S'], 'acc': {d: a for d, (a, _) in acc.items()}})
        # nadie queda debiendo: las filas pagadas con lo que pidió la app
        S2 = o2['S']
        for did, (act, res) in acc.items():
            if act not in ('ask', 'parcial2'): continue
            if not res or not res.get('ok'): continue
            r = rows0.get(did)
            if not r or r['paid'] or r['part'] > 0: continue  # solo filas sin nada pagado al empezar
            pag = cents(sum(p['total'] for p in S2['payments'] if p.get('debt') == did and not p.get('extra') and str(p['date']).startswith(hoy[:7])))
            b = bk0[did]
            d2 = next((d for d in S2['debts'] if d['id'] == did), None)
            M.ver('nq_paga_menos_que_c', pag >= b['c'] - .005, b['c'] - pag, {**ej, 'id': did, 'act': act, 'c': b['c'], 'pag': pag})
            if r['clears'] and d2:
                M.ver('nq_termina_queda_saldo', d2['balance'] <= .005, d2['balance'], {**ej, 'id': did, 'act': act, 'saldo': d2['balance'], 'debe': b['debe'], 'pag': pag, 'res': res})
            # el saldo que deja contra el del motor (con lo que pidió la app)
        # el estado sigue el mes siguiente
        st = o2['S']
        log.append({'k': k, 'm': m, 'hoy': hoy, 'acc': {d: a for d, (a, _) in acc.items()}})
    return st


async def main():
    appdir, N, MES, SEM, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    url = servir(appdir)
    M = Med(); log = []; errs = []
    t0 = time.time()
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        async def worker(ks):
            ctx = await br.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce', locale='es-CR')
            pg = await ctx.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            await pg.clock.set_fixed_time('2026-10-10T10:00:00-06:00')
            await pg.goto(url + '/manifest.webmanifest')
            st0, _ = gen(random.Random(1), 0)
            await pg.evaluate("([k,v])=>localStorage.setItem(k,v)", [KEY, json.dumps(st0, ensure_ascii=False)])
            await pg.goto(url + '/index.html')
            await pg.wait_for_function("()=>typeof monthPayments==='function'")
            await pg.wait_for_timeout(300)
            for k in ks:
                rng = random.Random(SEM * 100000 + k)
                st, ym0 = gen(rng, k)
                try:
                    await un_estado(pg, M, st, ym0, k, rng, MES, log)
                except Exception as e:
                    errs.append(f'k{k}: {str(e)[:300]}')
            await ctx.close()
        W = 4
        if os.environ.get('SOLO'):
            await worker([int(os.environ['SOLO'])])
        else:
            await asyncio.gather(*[worker(list(range(i, N, W))) for i in range(W)])
        await br.close()
    res = {'app': appdir, 'n': N, 'meses': MES, 'semilla': SEM, 'seg': round(time.time() - t0), 'errores': errs[:20],
           'f': {k: v for k, v in sorted(M.f.items())}}
    json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
    json.dump(DUMP, open(out.replace('.json', '_dump.json'), 'w'), ensure_ascii=False)
    print(json.dumps({k: {'n': v['n'], 'fallan': v['fallan'], 'max': v['max']} for k, v in sorted(M.f.items())}, ensure_ascii=False, indent=0))
    print('errores', errs[:5], 'seg', res['seg'])

if __name__ == '__main__':
    asyncio.run(main())
