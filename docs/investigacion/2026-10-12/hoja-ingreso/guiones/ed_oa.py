#!/usr/bin/env python3
# La hoja del ingreso A («cajitas y Cambiar») sobre la O cerrada (12 oct). Wilmer, 12 oct: «Hoja del ingreso: A (cajitas y Cambiar) /
# Textos que salen: salen los dos»; «twice a month» para la quincena; «3 dale» a aplicar A sobre la O de prueba.
# Parte de ed_ing.py (las tres variantes sobre la O del 9 oct, md5 5dd3fea8) y deja solo A: sin selector INGV, sin B, sin C y sin la hoja de hoy
# (el código de la hoja de hoy, shSetField con salExtra y setSave, queda en el archivo porque la cuenta no se toca, pero 'sal' ya no llega a él).
#   SP=$SP/oa python ed_oa.py      (lee $SP/maq-O, la O cerrada, md5 cbee521a sin WEBP; escribe $SP/maq-OA; se puede repetir)
# Reglas: ediciones exactas (cada texto a reemplazar aparece una sola vez), nada de (?<, colores solo con tokens, toda frase en el
# diccionario en español y en inglés. No imprime nunca la línea const WEBP= (solo su md5).
import os, shutil, hashlib
SP = os.environ['SP']
SRC = f'{SP}/maq-O'; DST = f'{SP}/maq-OA'
t = open(f'{SRC}/index.sinwebp.html', encoding='utf-8').read()
assert 'const WEBP=' not in t, 'la copia sin WEBP trae la línea'
assert hashlib.md5(t.encode()).hexdigest().startswith('cbee521a'), 'la base no es la O cerrada (md5 cbee521a)'
def ed(old, new):
    global t
    n = t.count(old)
    assert n == 1, f'aparece {n} veces: {old[:70]}'
    t = t.replace(old, new)

# ---------------------------------------------------------------- 1. CSS (solo tokens de la app; solo lo de A)
CSS = r'''
/* Hoja del ingreso A (12 oct): cuatro cajitas 2 × 2 y «Cambiar» abre los campos. Solo tokens. */
.ing-h{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.ing-h h3{margin:0;min-width:0}
#sheet .ing-h .rc-edit{display:inline-flex;align-items:center;min-height:44px;margin:-4px 0 0;flex:none}
#sheet .ing-q{margin:8px 0 0;font-size:var(--t-rotulo);line-height:1.45;color:var(--muted)}
#sheet .e1-duo.ing-duo{margin:14px 0 0}
#sheet .ing-duo+.ing-q{margin-top:10px}
#sheet .result.ing-sug{margin-top:14px;padding:12px 16px}
.ing-sh{font-size:var(--t-rotulo);font-weight:650;line-height:1.4;margin:0 0 4px}
.ing-r{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:3px 0;font-size:var(--t-lectura);line-height:1.4}
.ing-r span{min-width:0;overflow-wrap:anywhere}.ing-r strong{flex:none;max-width:70%;text-align:right;overflow-wrap:anywhere;font-variant-numeric:tabular-nums} /* revisión (12 oct): un monto de 15 cifras o más parte dentro de su fila y le deja al rótulo el 30 %; antes no partía y el rótulo quedaba letra por letra */
'''
ed('#sheet .dvy+.e1-duo{margin-top:6px}', '#sheet .dvy+.e1-duo{margin-top:6px}' + CSS.rstrip('\n'))

# ---------------------------------------------------------------- 2. textos (aprobados por Wilmer el 12 oct; mismos {marcadores})
ES = {'ing_quin': 'Si te pagan por quincena, sumá las dos.', 'ing_month': 'Cada mes', 'ing_agui': 'Aguinaldo', 'ing_esc': 'Salario escolar',
      'ing_agui_when': 'llega en diciembre', 'ing_esc_when': 'llega en enero', 'ing_sug_h': 'Con tu aguinaldo, te sugiero',
      'ing_sug_fund': 'A tu ahorro', 'ing_sug_debt': 'A {name}', 'ing_sug_you': 'Para vos'}
EN = {'ing_quin': 'If you are paid twice a month, add both.', 'ing_month': 'Each month', 'ing_agui': 'Aguinaldo', 'ing_esc': 'Salario escolar',
      'ing_agui_when': 'arrives in December', 'ing_esc_when': 'arrives in January', 'ing_sug_h': 'With your aguinaldo, I suggest',
      'ing_sug_fund': 'To your savings', 'ing_sug_debt': 'To {name}', 'ing_sug_you': 'For you'}
assert set(ES) == set(EN)
kv = lambda D: ''.join(f'{k}:"{v}", ' for k, v in D.items())
ed('px_esc_l:"Salario escolar (llega en enero)", ', 'px_esc_l:"Salario escolar (llega en enero)", ' + kv(ES))
ed('px_esc_l:"Salario escolar (January bonus)", ', 'px_esc_l:"Salario escolar (January bonus)", ' + kv(EN))
# la quincena son 24 pagos al año; «every two weeks» son 26 (ESTADO §7b, 12 oct). Solo el inglés de ob_h3note, como pidió la coordinación.
ed('ob_h3note:"If you are paid every two weeks, add both. If it changes, use a slow month.",',
   'ob_h3note:"If you are paid twice a month, add both. If it changes, use a slow month.",')
# la bienvenida de la O (body.menos-texto) muestra px_ob_h3note, no ob_h3note: la misma corrección ahí (la coordinación, 12 oct, dentro de «twice a month» que aprobó Wilmer). Solo el inglés.
ed('px_ob_h3note:"Paid every two weeks: add both. If it changes, use a slow month.",',
   'px_ob_h3note:"Paid twice a month: add both. If it changes, use a slow month.",')

# ---------------------------------------------------------------- 3. la hoja A
JS = r'''/* Hoja del ingreso A (12 oct, Wilmer: «Hoja del ingreso: A (cajitas y Cambiar)»): cuatro cajitas (cada mes, día de pago, aguinaldo, salario escolar), la quincena
   en una línea y la sugerencia del aguinaldo en filas; «Cambiar» abre los cuatro campos. Cuentas iguales: aguiParts() es la cuenta de aguiPlan(), en filas;
   ingSave() son las mismas líneas de setSave() para el ingreso y el día de pago. Lo que escribe el usuario (el nombre de la deuda) va con esc(). */
let ingEdit=false;
function aguiParts(){const {f,goal}=fundGoal(),ag=S.aguinaldo;if(!(ag>0))return null;const toFund=Math.min(Math.max(0,goal-f),Math.round(ag*.5)),tg=targetDebt(),toDebt=tg?Math.min(tg.balance,Math.round((ag-toFund)*.7)):0,you=ag-toFund-toDebt;return {ag,toFund,toDebt,you,tg};}
function ingSug(){const p=aguiParts();if(!p)return '';const r=(l,v,c)=>`<div class="ing-r ${c}"><span>${l}</span><strong>${money(v)}</strong></div>`;
  return `<div class="result ing-sug" id="ingSug"><div class="ing-sh">${t('ing_sug_h')}</div>${r(t('ing_sug_fund'),p.toFund,'ing-rf')}${p.tg?r(t('ing_sug_debt',{name:esc(p.tg.name)}),p.toDebt,'ing-rd'):''}${r(t('ing_sug_you'),p.you,'ing-ry')}</div>`;}
function ingV(k){return k==='agui'?(S.aguinaldo>0?money(S.aguinaldo):'—'):k==='esc'?(S.escolar>0?money(S.escolar):'—'):setVal(k);}
const ingAguiIn=()=>`<input inputmode="numeric" id="sAgui" value="${esc(S.aguinaldo?fmtIn(S.aguinaldo):'')}">`,ingEscIn=()=>`<input inputmode="numeric" id="sEsc" value="${esc(S.escolar?fmtIn(S.escolar):'')}">`; /* como salExtra() */
function ingFit(){const ns=[...document.querySelectorAll('#sheet .ing-duo .num')],R=['lg','xl','xx'],rk=n=>R.findIndex(c=>n.classList.contains(c));if(!ns.length)return;
  ns.forEach(n=>{if(n.dataset.b==null)n.dataset.b=n.className;n.className=n.dataset.b;for(let k=rk(n)+1;k<R.length&&n.scrollWidth>n.clientWidth+.5;k++){n.classList.remove('lg','xl','xx');n.classList.add(R[k]);}});
  const mx=Math.max(...ns.map(rk));ns.forEach(n=>{if(rk(n)<mx){n.classList.remove('lg','xl','xx');if(mx>=0)n.classList.add(R[mx]);}});} /* las cajitas de la hoja llevan el número del mismo tamaño: baja un escalón el que no cabe y los demás lo siguen */
try{addEventListener('resize',ingFit);}catch(e){}
function shIng(){const RE={k:'set:ing',f:()=>shIng()};if(!SHPOP&&!(SHCUR&&SHCUR.k==='set:ing'))ingEdit=false; /* abrirla de nuevo: sin campos abiertos */
  const H=t('f_salary'),q=`<p class="hint ing-q">${t('ing_quin')}</p>`;
  if(ingEdit){openSheet(`<h3>${H}</h3>${field('sSal',H,S.salary).replace('<label for=','<label class="sr" for=')}${q}<div class="two">${field('sPay',t('f_payday'),S.payday)}<div><label for="sAgui">${t('agui_amount')}</label>${ingAguiIn()}</div></div><div><label for="sEsc">${t('px_esc_l')}</label>${ingEscIn()}</div><div class="btnrow"><button class="btn wide" data-action="ing-save" data-k="sal">${t('save')}</button></div><div class="btnrow set-back"><button class="btn soft wide" data-action="ing-back">${t('ob_back')}</button></div>`,RE);return;}
  openSheet(`<div class="ing-h"><h3>${H}</h3><button class="rc-edit" id="ingChg" data-action="ing-edit">${t('r_change')}</button></div><div class="e1-duo ing-duo" id="ingDuo">${kMini(t('ing_month'),ingV('sal'),'')}${kMini(t('f_payday'),ingV('pay'),'')}${kMini(t('ing_agui'),ingV('agui'),t('ing_agui_when'))}${kMini(t('ing_esc'),ingV('esc'),t('ing_esc_when'))}</div>${q}${ingSug()}<div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">${t('ob_back')}</button></div>`,RE);ingFit();}
function ingDirty(){return ['sSal','sPay','sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue));}
function ingBack(){const go=()=>{if(ingEdit&&SHCUR&&SHCUR.k==='set:ing'){ingEdit=false;shIng();return;}closeSheet();};if(!ingDirty()){go();return;}ask(t('set_leave_q'),t('set_leave'),false,t('set_stay')).then(y=>{if(y)go();});}
function ingSave(){if(edited('sPay'))S.payday=Math.min(31,Math.max(1,Math.round(num('sPay'))||1)); /* las mismas líneas de setSave('pay') y setSave('sal') */
  if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}if(edited('sAgui')){S.aguinaldo=num('sAgui');S.aguiYear=today().getFullYear();}if(edited('sEsc'))S.escolar=Math.max(0,num('sEsc'))||0;
  save();ingEdit=false;shIng();render(true);}
'''
ed('function vSavings(){', JS + 'function vSavings(){')

# ---------------------------------------------------------------- 4. por dónde se entra: todas pasan por shSetField('sal') (la cajita «Hasta que te paguen» de Tu plata,
# la fila «Te llega al mes» de Tu mes, Ajustes, la hoja de Ajustes en la bienvenida y en Armá tu plan, y el paso «Tu aguinaldo» de Hoy, que llama shSettings('sSal'))
ed("function shSetField(k){const F=SET_F[k];if(!F)return;", "function shSetField(k){const F=SET_F[k];if(!F)return;if(k==='sal'){shIng();return;} /* hoja del ingreso A */")
ed("case 'set-save':setSave(b.dataset.k);break;",
   "case 'ing-edit':ingEdit=true;shIng();break;case 'ing-save':ingSave();break;case 'ing-back':ingBack();break;"
   "case 'set-save':setSave(b.dataset.k);break;")

assert '(?<' not in t and 'INGV' not in t and 'every two weeks, add both. If it changes' not in t and 'every two weeks: add both' not in t
# ---------------------------------------------------------------- escribir y rearmar (la app entera de O; index.html con la línea WEBP en su lugar)
if os.path.isdir(f'{DST}/app'): shutil.rmtree(f'{DST}/app')
shutil.copytree(f'{SRC}/app', f'{DST}/app')
shutil.copy(f'{SRC}/webp.line.txt', f'{DST}/webp.line.txt')
open(f'{DST}/index.sinwebp.html', 'w', encoding='utf-8').write(t)
L = t.split('\n'); w = open(f'{DST}/webp.line.txt', encoding='utf-8').read()
ia = [k for k, l in enumerate(L) if l.startswith('const ART={')]
assert len(ia) == 1 and w.startswith('const WEBP=') and w.endswith('\n')
L.insert(ia[0] + 1, w[:-1])
open(f'{DST}/app/index.html', 'w', encoding='utf-8').write('\n'.join(L))
# la línea WEBP sale igual que en O (se compara el md5, nunca el contenido)
o = [l for l in open(f'{SRC}/app/index.html', encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')]
n = [l for l in open(f'{DST}/app/index.html', encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')]
assert len(o) == len(n) == 1 and hashlib.md5(o[0].encode()).hexdigest() == hashlib.md5(n[0].encode()).hexdigest()
print('maq-OA listo:', len(t.encode()), 'bytes sin WEBP, md5', hashlib.md5(t.encode()).hexdigest()[:8], ';', os.path.getsize(f'{DST}/app/index.html'), 'con WEBP; md5 WEBP', hashlib.md5((n[0] + '\n').encode()).hexdigest()[:8], '(igual a O)')
