/* L · parte L del encargo JKL (maqueta, 7 oct) · helpers: clase menos-texto (pt), cajitas sin toque (pxMini, pxDuo) y las tres bienvenidas (bienv-1, bienv-2, bienv-3) */
function MT(){return document.body.classList.contains('menos-texto');}
function pt(k,v){return MT()&&I18N[S.lang]['px_'+k]!==undefined?t('px_'+k,v):t(k,v);} /* con menos-texto, px_<clave> reemplaza a <clave> si existe */
function pxMini(lab,num,sub){const L=String(num).replace(/<[^>]*>/g,'').length,cl=L>=13?' xl':L>=11?' lg':'';return `<section class="card mini"><span class="eyebrow">${lab}</span><span class="num${cl}">${num}</span>${sub?`<span class="sub">${sub}</span>`:''}</section>`;}
function pxDuo(a,cls){return `<div class="e1-duo px-duo${a.length===1?' one':''}${cls?' '+cls:''}">${a.join('')}</div>`;}
function pxPlain(el,html){if(!el)return;el.classList.toggle('px-plain',html.indexOf('px-duo')>=0);}
function bvOpt(){const c=document.body.classList;return c.contains('bienv-1')?1:c.contains('bienv-2')?2:c.contains('bienv-3')?3:0;}
function bvBtns(){return `<button class="btn wide" data-action="onb-next">${t('ob_start')}</button><button class="btn soft wide onb-2nd" data-action="onb-demo">${t('ob_demo')}</button>${/^https?:/.test(API)?`<button class="linkbtn" data-action="sync-join">${t('ob_join')}</button>`:''}`;}
function bvHtml(n){const d=`data-dir="${onbDir}"`;
  if(n===1)return `<section class="onb bv bv1" ${d}><div class="onb-art bv-art">${houseArt()}</div><h1>${t('ob_h1')}</h1>${bvBtns()}<p class="hint onb-priv">${t('px_priv')}</p></section>`;
  if(n===2)return `<section class="onb bv bv2" ${d}><div class="onb-art bv-strip">${houseArt()}</div><h1>${t('ob_h1')}</h1>${pxDuo(['a','b','c','d'].map(x=>pxMini(t('px_b2_'+x+'_l'),t('px_b2_'+x+'_n'))),'bv-duo')}${bvBtns()}</section>`;
  return `<section class="onb bv bv3" ${d}><h1>${t('px_b3_h')}</h1><p class="lead">${t('px_b3_b')}</p>${bvBtns()}<p class="hint onb-priv">${t('px_priv')}</p><div class="onb-art bv-art">${houseArt()}</div></section>`;}
/* ¿Y si… un pago extra? con menos-texto: qué deuda queda pagada (una línea) y los números en cajitas */
function pxExtra(c,nx,rest,names,dm,di,mo,how,tg){let line,A=[];
  if(c&&nx==null)return `<p class="body">${t('px_wi_all')}${rest>=1?' '+t('px_wi_all_rest',{rest:money(rest)}):''}</p>${how}`;
  if(c)line=t(c>1?'px_wi_paidn':'px_wi_paid1',{name:names,names})+(rest>=1&&nx!=null?' '+t('px_wi_spill',{rest:money(rest),next:esc(S.debts[nx].name)}):'');
  else line=t('px_wi_goes',{name:tg?esc(tg.name):'—'});
  if(dm>0)A.push(pxMini(t('px_wi_sooner'),mo));A.push(pxMini(t('px_wi_int'),money(di)));
  return `<p class="body">${line}</p>${pxDuo(A)}${dm>0?'':`<p class="hint">${t('px_wi_same')}</p>`}${how}`;}
