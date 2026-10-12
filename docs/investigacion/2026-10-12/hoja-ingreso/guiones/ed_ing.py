#!/usr/bin/env python3
# Hoja «Lo que te llega al mes»: tres variantes (A, B, C) sobre la maqueta O, en una sola copia con selector.
# Parte de $SP/ingreso/maq-O/index.sinwebp.html (la maqueta O tal cual, sin tocar) y escribe $SP/ingreso/maq-Oing/
# (index.sinwebp.html y app/index.html con la línea WEBP otra vez en su lugar). Se puede repetir: siempre parte de O.
#   SP=... python ed_ing.py
# Selector: la variable INGV ('hoy', 'a', 'b' o 'c'); por defecto 'hoy' (la hoja de hoy, igual que en O). También ?ingv=a en la dirección.
# Reglas: ediciones exactas (cada texto a reemplazar aparece una sola vez), nada de (?<, colores solo con tokens,
# toda frase nueva en el diccionario en español y en inglés. No imprime nunca la línea const WEBP=.
# La cuenta no cambia: no se tocan simulate, freeCash, paydays ni aguiPlan; los campos se guardan con las mismas líneas de setSave.
import os, sys, shutil, hashlib
SP = os.environ['SP']; ING = f'{SP}/ingreso'
SRC = f'{ING}/maq-O'; DST = f'{ING}/maq-Oing'
t = open(f'{SRC}/index.sinwebp.html', encoding='utf-8').read()
assert 'const WEBP=' not in t, 'la copia sin WEBP trae la línea'
def ed(old, new):
    global t
    n = t.count(old)
    assert n == 1, f'aparece {n} veces: {old[:70]}'
    t = t.replace(old, new)

# ---------------------------------------------------------------- 1. CSS (solo tokens de la app)
CSS = r'''
/* Hoja del ingreso (maqueta del 12 oct): tres variantes. A: cajitas 2 × 2 y «Cambiar» abre los campos. B: el monto grande se cambia ahí mismo y tres cajitas que se tocan. C: filas con «›», sin párrafos. Solo tokens. */
.ing-h{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.ing-h h3{margin:0;min-width:0}
#sheet .ing-h .rc-edit{display:inline-flex;align-items:center;min-height:44px;margin:-4px 0 0;flex:none}
#sheet .ing-q{margin:8px 0 0;font-size:var(--t-rotulo);line-height:1.45;color:var(--muted)}
#sheet .e1-duo.ing-duo{margin:14px 0 0}
#sheet .ing-duo+.ing-q{margin-top:10px}
.ing-duo>.card:last-child:nth-child(odd){grid-column:1/-1}
#sheet .result.ing-sug{margin-top:14px;padding:12px 16px}
.ing-sh{font-size:var(--t-rotulo);font-weight:650;line-height:1.4;margin:0 0 4px}
.ing-r{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:3px 0;font-size:var(--t-lectura);line-height:1.4}
.ing-r span{min-width:0;overflow-wrap:anywhere}.ing-r strong{flex:none;white-space:nowrap;font-variant-numeric:tabular-nums}
.ing-hero{margin:12px 0 0}
#sheet .ing-list{margin-top:14px}
#sheet .ing-list .door{padding-right:20px;align-items:center}
.ing-list .door .dl{min-width:0}
.ing-list .door small{display:block;font-weight:400;color:var(--muted);line-height:1.35;margin-top:2px}
'''
ed('#sheet .dvy+.e1-duo{margin-top:6px}', '#sheet .dvy+.e1-duo{margin-top:6px}' + CSS.rstrip('\n'))

# ---------------------------------------------------------------- 2. textos nuevos (español e inglés, mismos {marcadores})
ES = {'ing_quin': 'Si te pagan por quincena, sumá las dos.', 'ing_month': 'Cada mes', 'ing_agui': 'Aguinaldo', 'ing_esc': 'Salario escolar',
      'ing_agui_when': 'llega en diciembre', 'ing_esc_when': 'llega en enero', 'ing_sug_h': 'Con tu aguinaldo, te sugiero',
      'ing_sug_fund': 'A tu ahorro', 'ing_sug_debt': 'A {name}', 'ing_sug_you': 'Para vos'}
EN = {'ing_quin': 'If you are paid every two weeks, add both.', 'ing_month': 'Each month', 'ing_agui': 'Aguinaldo', 'ing_esc': 'Salario escolar',
      'ing_agui_when': 'arrives in December', 'ing_esc_when': 'arrives in January', 'ing_sug_h': 'With your aguinaldo, I suggest',
      'ing_sug_fund': 'To your savings', 'ing_sug_debt': 'To {name}', 'ing_sug_you': 'For you'}
assert set(ES) == set(EN)
kv = lambda D: ''.join(f'{k}:"{v}", ' for k, v in D.items())
ed('px_esc_l:"Salario escolar (llega en enero)", ', 'px_esc_l:"Salario escolar (llega en enero)", ' + kv(ES))
ed('px_esc_l:"Salario escolar (January bonus)", ', 'px_esc_l:"Salario escolar (January bonus)", ' + kv(EN))

# ---------------------------------------------------------------- 3. las hojas
JS = r'''/* Hoja del ingreso (maqueta del 12 oct): INGV elige la variante ('hoy' es la hoja de siempre). Cuentas iguales: aguiParts() es la cuenta de aguiPlan(), en filas;
   ingSave() son las mismas líneas de setSave() para el ingreso y el día de pago. Lo que escribe el usuario (el nombre de la deuda) va con esc(). */
let INGV=(/[?&]ingv=([abc])/.exec(location.search)||[])[1]||'hoy',ingEdit=false,ingDraft=null;
function aguiParts(){const {f,goal}=fundGoal(),ag=S.aguinaldo;if(!(ag>0))return null;const toFund=Math.min(Math.max(0,goal-f),Math.round(ag*.5)),tg=targetDebt(),toDebt=tg?Math.min(tg.balance,Math.round((ag-toFund)*.7)):0,you=ag-toFund-toDebt;return {ag,toFund,toDebt,you,tg};}
function ingSug(){const p=aguiParts();if(!p)return '';const r=(l,v,c)=>`<div class="ing-r ${c}"><span>${l}</span><strong>${money(v)}</strong></div>`;
  return `<div class="result ing-sug" id="ingSug"><div class="ing-sh">${t('ing_sug_h')}</div>${r(t('ing_sug_fund'),p.toFund,'ing-rf')}${p.tg?r(t('ing_sug_debt',{name:esc(p.tg.name)}),p.toDebt,'ing-rd'):''}${r(t('ing_sug_you'),p.you,'ing-ry')}</div>`;}
function ingV(k){return k==='agui'?(S.aguinaldo>0?money(S.aguinaldo):'—'):k==='esc'?(S.escolar>0?money(S.escolar):'—'):setVal(k);}
const ingAguiIn=()=>`<input inputmode="numeric" id="sAgui" value="${esc(S.aguinaldo?fmtIn(S.aguinaldo):'')}">`,ingEscIn=()=>`<input inputmode="numeric" id="sEsc" value="${esc(S.escolar?fmtIn(S.escolar):'')}">`; /* como salExtra() */
const ingBtns=(save)=>`<div class="btnrow"><button class="btn wide" data-action="${save}" data-k="sal">${t('save')}</button></div><div class="btnrow set-back"><button class="btn soft wide" data-action="ing-back">${t('ob_back')}</button></div>`;
function ingFit(){const ns=[...document.querySelectorAll('#sheet .ing-duo .num')],R=['lg','xl','xx'],rk=n=>R.findIndex(c=>n.classList.contains(c));if(!ns.length)return;
  ns.forEach(n=>{if(n.dataset.b==null)n.dataset.b=n.className;n.className=n.dataset.b;for(let k=rk(n)+1;k<R.length&&n.scrollWidth>n.clientWidth+.5;k++){n.classList.remove('lg','xl','xx');n.classList.add(R[k]);}});
  const mx=Math.max(...ns.map(rk));ns.forEach(n=>{if(rk(n)<mx){n.classList.remove('lg','xl','xx');if(mx>=0)n.classList.add(R[mx]);}});} /* las cajitas de la hoja llevan el número del mismo tamaño: baja un escalón el que no cabe y los demás lo siguen */
try{addEventListener('resize',ingFit);}catch(e){}
function shIng(){const RE={k:'set:ing',f:()=>shIng()};if(!SHPOP&&!(SHCUR&&SHCUR.k==='set:ing')){ingEdit=false;ingDraft=null;} /* abrirla de nuevo: sin campos abiertos ni borrador */
  const H=t('f_salary'),q=`<p class="hint ing-q">${t('ing_quin')}</p>`;
  if(INGV==='a'){
    if(ingEdit){openSheet(`<h3>${H}</h3>${field('sSal',H,S.salary).replace('<label for=','<label class="sr" for=')}${q}<div class="two">${field('sPay',t('f_payday'),S.payday)}<div><label for="sAgui">${t('agui_amount')}</label>${ingAguiIn()}</div></div><div><label for="sEsc">${t('px_esc_l')}</label>${ingEscIn()}</div>${ingBtns('ing-save')}`,RE);return;}
    openSheet(`<div class="ing-h"><h3>${H}</h3><button class="rc-edit" id="ingChg" data-action="ing-edit">${t('r_change')}</button></div><div class="e1-duo ing-duo" id="ingDuo">${kMini(t('ing_month'),ingV('sal'),'')}${kMini(t('f_payday'),ingV('pay'),'')}${kMini(t('ing_agui'),ingV('agui'),t('ing_agui_when'))}${kMini(t('ing_esc'),ingV('esc'),t('ing_esc_when'))}</div>${q}${ingSug()}<div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">${t('ob_back')}</button></div>`,RE);ingFit();return;}
  if(INGV==='b'){
    openSheet(`<h3>${H}</h3><div class="yp-hero ing-hero"><label class="sr" for="sSal">${H}</label><div class="yp-amt"><span aria-hidden="true">${esc(S.cur||'₡')}</span><input id="sSal" inputmode="decimal" value="${esc(plainIn(S.salary))}"></div></div>${q}
      <div class="e1-duo ing-duo" id="ingDuo">${pxMiniO('ingPay','ing-f',t('f_payday'),ingV('pay'),'',' data-k="pay"')}${pxMiniO('ingAgui','ing-f',t('ing_agui'),ingV('agui'),t('ing_agui_when'),' data-k="agui"')}${pxMiniO('ingEsc','ing-f',t('ing_esc'),ingV('esc'),t('ing_esc_when'),' data-k="esc"')}</div>${ingBtns('ing-save')}`,RE,'.ing-nofoco'); /* sin foco al abrir: el teclado no tapa las cajitas */
    if(ingDraft!=null&&$('sSal'))$('sSal').value=ingDraft;ingFit();return;}
  const row=(k,lab,sm)=>`<button class="door wrapv" id="ingR-${k}" data-action="ing-f" data-k="${k}"><span class="dl">${lab}${sm?`<small>${sm}</small>`:''}</span><span class="val">${ingV(k)}</span><span class="chev" aria-hidden="true">›</span></button>`;
  openSheet(`<h3>${H}</h3><div class="doors ing-list">${row('sal',t('ing_month'),t('ing_quin'))}${row('pay',t('f_payday'))}${row('agui',t('ing_agui'),t('ing_agui_when'))}${row('esc',t('ing_esc'),t('ing_esc_when'))}</div><div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">${t('ob_back')}</button></div>`,RE);}
/* B y C: cada dato en su hoja chica, encima de la del ingreso (al guardar o volver, regresa a ella). El día de pago es la hoja de Ajustes de siempre. */
function shIngF(k){if(k==='pay'){shSetField('pay');return;}const RE={k:'set:ing-'+k,f:()=>shIngF(k)};
  if(k==='sal')openSheet(`<h3>${t('f_salary')}</h3>${field('sSal',t('f_salary'),S.salary).replace('<label for=','<label class="sr" for=')}<p class="hint ing-q">${t('ing_quin')}</p>${ingBtns('set-save')}`,RE);
  else if(k==='agui')openSheet(`<h3>${t('agui_t')}</h3><div><label class="sr" for="sAgui">${t('agui_amount')}</label>${ingAguiIn()}</div><p class="hint ing-q">${t('agui_sub')}</p>${ingSug()}${ingBtns('set-save')}`,RE);
  else if(k==='esc')openSheet(`<h3>${t('ing_esc')}</h3><div><label for="sEsc">${t('px_esc_l')}</label>${ingEscIn()}</div>${ingBtns('set-save')}`,RE);}
function ingDirty(){return ['sSal','sPay','sAgui','sEsc'].some(i=>edited(i)&&numS($(i).value)!==numS($(i).defaultValue));}
function ingBack(){const go=()=>{if(SHCUR&&SHCUR.k==='set:ing'){ingDraft=null;if(INGV==='a'&&ingEdit){ingEdit=false;shIng();return;}}closeSheet();};if(!ingDirty()){go();return;}ask(t('set_leave_q'),t('set_leave'),false,t('set_stay')).then(y=>{if(y)go();});}
function ingSave(){if(edited('sPay'))S.payday=Math.min(31,Math.max(1,Math.round(num('sPay'))||1)); /* las mismas líneas de setSave('pay') y setSave('sal') */
  if(edited('sSal')){const v=num('sSal');if(v>0)S.salary=v;}if(edited('sAgui')){S.aguinaldo=num('sAgui');S.aguiYear=today().getFullYear();}if(edited('sEsc'))S.escolar=Math.max(0,num('sEsc'))||0;
  save();ingDraft=null;if(INGV==='a'){ingEdit=false;shIng();render(true);return;}closeSheet();render(true);}
'''
ed('function vSavings(){', JS + 'function vSavings(){')

# ---------------------------------------------------------------- 4. por dónde se entra (Tu plata, Tu mes, Ajustes y el paso «Tu aguinaldo» de Hoy pasan por shSetField('sal'))
ed("function shSetField(k){const F=SET_F[k];if(!F)return;", "function shSetField(k){const F=SET_F[k];if(!F)return;if(k==='sal'&&INGV!=='hoy'){shIng();return;} /* hoja del ingreso, variantes */")
ed("case 'set-save':setSave(b.dataset.k);break;",
   "case 'ing-edit':ingEdit=true;shIng();break;case 'ing-save':ingSave();break;case 'ing-back':ingBack();break;"
   "case 'ing-f':if(SHCUR&&SHCUR.k==='set:ing'&&$('sSal')&&edited('sSal'))ingDraft=$('sSal').value;shIngF(b.dataset.k);break; /* B: lo que escribiste en el monto se guarda mientras vas a otra hoja */"
   "case 'set-save':setSave(b.dataset.k);break;")
ed("case 'agui-open':if(S.aguinaldo>0){S.aguiYear=today().getFullYear();save();}shSettings('sSal');break;",
   "case 'agui-open':if(S.aguinaldo>0){S.aguiYear=today().getFullYear();save();}if(INGV==='b'||INGV==='c'){shIng();shIngF('agui');}else shSettings('sSal');break; /* B y C: el paso de Hoy abre el aguinaldo encima de la hoja del ingreso */")

assert '(?<' not in t
# ---------------------------------------------------------------- escribir y rearmar
os.makedirs(f'{DST}/app', exist_ok=True)
for d in ('stk', 'icons'):
    if os.path.isdir(f'{DST}/app/{d}'): shutil.rmtree(f'{DST}/app/{d}')
    shutil.copytree(f'{SRC}/app/{d}', f'{DST}/app/{d}')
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
print('maq-Oing listo:', len(t), 'bytes sin WEBP;', os.path.getsize(f'{DST}/app/index.html'), 'con WEBP; md5 WEBP', hashlib.md5(n[0].encode()).hexdigest()[:8], '(igual a O)')
