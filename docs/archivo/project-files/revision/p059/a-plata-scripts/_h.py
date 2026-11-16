"""Ayudas de la ronda P059 agente A (no es prueba del repo). Usa las de pruebas/v780/_v780.py."""
import asyncio, json, os, sys, re
W = os.environ.get('W059', '/tmp/claude-0/w059a')
sys.argv = [sys.argv[0], os.path.join(W, 'app')]
sys.path.insert(0, os.path.join(W, 'pruebas', 'v780'))
from _v780 import *  # noqa
from playwright.async_api import async_playwright

LEER = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const $=id=>document.getElementById(id);
const o={};const u=$('untilCard');o.hoy_until=u?N(u.querySelector('.num')?u.querySelector('.num').textContent:u.textContent):null;return o}"""

LEERP = r"""()=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const $=id=>document.getElementById(id);const o={};
const mc=$('moneyCard');o.big=mc?N((mc.querySelector('.big')||{}).textContent):null;o.big_eb=mc?N((mc.querySelector('.eyebrow')||{}).textContent):null;
const d=$('mnDay');o.pordia=d?N((d.querySelector('.num')||{}).textContent):null;const ds=$('mnDays');o.dias=ds?N(ds.textContent):null;
const po=$('payOrder');o.filas=po?[...po.querySelectorAll('.row-btn')].map(b=>({n:N((b.querySelector('.name')||{}).textContent),a:N((b.querySelector('.amt')||{}).textContent)})):[];
const tot=$('mnTot');o.tot=tot?{n:N((tot.querySelector('.name')||{}).textContent),a:N((tot.querySelector('.amt')||{}).textContent)}:null;
const q1=$('pfQ1'),q2=$('pfQ2');o.q1=q1?N((q1.querySelector('.num')||{}).textContent):null;o.q2=q2?N((q2.querySelector('.num')||{}).textContent):null;
const ph=$('pfQPh');o.frase=ph?N(ph.textContent):null;const bc=$('bgCard');o.card=bc?N(bc.innerText):null;o.cardbig=bc?N((bc.querySelector('.big')||{}).textContent):null;
return o}"""

def num(s):
    """'₡1,234' → 1234; '−₡5' → -5; 'No alcanza por ₡5' → -5"""
    if s is None: return None
    s = s.replace('−', '-')
    m = re.search(r'(-?)\s*(?:₡|\$|US\$)\s*([\d,]+(?:\.\d+)?)', s)
    if not m: return None
    v = float(m.group(2).replace(',', ''))
    if m.group(1) or re.search(r'No alcanza|Short by', s): v = -v
    return v

async def leer_todo(pg, hojas=True):
    o = {}
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){};tab='today';render(true)}"); await esperar(pg, 150)
    o.update(await pg.evaluate(LEER))
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 150)
    o.update(await pg.evaluate(LEERP))
    o['js'] = await pg.evaluate("()=>{const p=monthParts(),b=bgState(),q=proQuin();return {p,free:freeCash(),LN:leftNow(),G:b.G,day:dayAmount(),pd:{l:localISO(paydays().last),n:localISO(paydays().next),days:paydays().days},q,mp:monthPayments().map(x=>({n:x.d.name,amount:x.amount,paid:!!x.paid,paidTotal:x.paidTotal,part:x.part,plan:x.plan,all:x.all,rest:x.rest}))}}")
    if hojas:
        o['hoja_mes'] = await pg.evaluate("()=>{try{shMonth()}catch(e){return 'err '+e}const s=document.getElementById('sheet');const r=s?[...s.querySelectorAll('.mp-row')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):null;try{closeSheet(true)}catch(_){};return r}")
        o['hoja_q'] = await pg.evaluate("()=>{try{shQuin()}catch(e){return 'err '+e}const s=document.getElementById('sheet');const r=s&&document.getElementById('pfQB1')?[1,2].map(k=>[...document.querySelectorAll('#pfQB'+k+' .runway')].map(x=>x.innerText.replace(/\\s+/g,' ').trim())).concat([[(s.querySelector('p.body')||{}).textContent||'']]):null;try{closeSheet(true)}catch(_){};return r}")
        o['hoja_dia'] = await pg.evaluate("()=>{try{shPerDay()}catch(e){return 'err '+e}const s=document.getElementById('dayRows');const r=s?[...s.querySelectorAll('.runway')].map(x=>x.innerText.replace(/\\s+/g,' ').trim()):null;try{closeSheet(true)}catch(_){};return r}")
    return o

async def con_nav(fn):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        try:
            return await fn(hacer_nueva(b))
        finally:
            await b.close()
