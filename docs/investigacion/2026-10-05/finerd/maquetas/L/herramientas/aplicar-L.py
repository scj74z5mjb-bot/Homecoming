# Aplica la parte L sobre maq-L/app/index.html (copia de v7.57). Reemplazos exactos: cada texto aparece una sola vez o se para. Nunca imprime el archivo.
import sys, json
sys.path.insert(0, '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-L/tools')
from keysL import K
SP = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad'
DST = SP + '/maq-L/app/index.html'
ORI = SP + '/maq-v757/app/index.html'
src = open(ORI, encoding='utf-8').read()
bj = open(SP + '/maq-L/tools/bloque.js', encoding='utf-8').read()
bc = open(SP + '/maq-L/tools/bloque.css', encoding='utf-8').read()
def lineas(i):
    return ''.join('  %s:%s,\n' % (k, json.dumps(v[i], ensure_ascii=False)) for k, v in K.items())
R = []
def r(old, new): R.append((old, new))
# diccionario (es y en)
r('  ob_eyebrow:"Tu compañero financiero",\n', lineas(0) + '  ob_eyebrow:"Tu compañero financiero",\n')
r('  ob_eyebrow:"Your financial companion",\n', lineas(1) + '  ob_eyebrow:"Your financial companion",\n')
# CSS y helpers
r('input,select{padding:11px 12px}\n</style>', 'input,select{padding:11px 12px}\n' + bc + '</style>')
r('function renderOnb(){document.documentElement.lang=', bj + 'function renderOnb(){document.documentElement.lang=')
# bienvenida: las tres opciones
r("  if(onbStep===0){v.innerHTML=", "  if(onbStep===0&&bvOpt()){v.innerHTML=bvHtml(bvOpt());}\n  else if(onbStep===0){v.innerHTML=")
# primeras preguntas
r("<h1 class=\"onb-q\">${t('ob_name_q')}</h1><p class=\"lead\">${t('ob_name_hint')}</p>", "<h1 class=\"onb-q\">${pt('ob_name_q')}</h1><p class=\"lead\">${pt('ob_name_hint')}</p>")
r("<h1 class=\"onb-q\">${q?t(q):''}</h1><p class=\"lead\">${t(hint)}</p>", "<h1 class=\"onb-q\">${q?pt(q):''}</h1><p class=\"lead\">${pt(hint)}</p>")
r("<p class=\"onb-note3\">${t('ob_h3note')}</p>", "<p class=\"onb-note3\">${pt('ob_h3note')}</p>")
r("<p class=\"lead\">${t('ob_reveal_body',{debt:money(onbData.debt),hourly:money(hr)})}</p><p class=\"body\">${onbData.name?t('ob_reveal_worth_name',{name:esc(onbData.name)}):t('ob_reveal_worth')}</p><p class=\"hint onb-note\">${t('ob_reveal_hint')}</p>",
  "${pxDuo([pxMini(t('eb_total'),money(onbData.debt)),pxMini(t('px_rev_hour'),money(hr))])}<p class=\"body\">${onbData.name?pt('ob_reveal_worth_name',{name:esc(onbData.name)}):pt('ob_reveal_worth')}</p><p class=\"hint onb-note\">${pt('ob_reveal_hint')}</p>")
# Armá tu plan
r("<p class=\"lead\">${t('wz0_b')}</p><p class=\"body\">${t('wz0_need')}</p><p class=\"hint\">${t('wz0_safe')}</p>", "<p class=\"lead\">${pt('wz0_b')}</p><p class=\"body\">${pt('wz0_need')}</p><p class=\"hint\">${pt('wz0_safe')}</p>")
r("<p class=\"lead\">${t('wz1_sub')}</p>", "<p class=\"lead\">${pt('wz1_sub')}</p>")
r("<p class=\"hint\" style=\"margin:4px 0 2px\">${t('wz_list_edit_h')}</p>", "<p class=\"hint\" style=\"margin:4px 0 2px\">${pt('wz_list_edit_h')}</p>")
r("<p class=\"hint\" id=\"wTypeH\">${t('wz_type_h')}</p>", "<p class=\"hint\" id=\"wTypeH\">${pt('wz_type_h')}</p>")
r("<p class=\"hint\">${t('wz_bal_h')}</p>", "<p class=\"hint\">${pt('wz_bal_h')}</p>")
r("<p class=\"hint\" id=\"wMinH\">${t('wz_min_card_h')}</p>", "<p class=\"hint\" id=\"wMinH\">${pt('wz_min_card_h')}</p>")
r("$('wTypeH').textContent=t(C?'wz_type_cuo_h':'wz_type_h')", "$('wTypeH').textContent=pt(C?'wz_type_cuo_h':'wz_type_h')")
r("$('wMinH').textContent=t(C?'wz_cuo_h':L?'wz_min_loan_h':'wz_min_card_h')", "$('wMinH').textContent=pt(C?'wz_cuo_h':L?'wz_min_loan_h':'wz_min_card_h')")
r("<p class=\"lead\">${(o=>t(wizLive(W)>1||isOnbDebt(o)?'wz2_fact':payKey('wz2_fact_one',o),{mins:M2}))(W.find(d=>d.balance>.005)||W[0])}</p><h1 class=\"onb-q\">${t('wz2_h',{mins:M2})}</h1><p class=\"hint\">${t((wizLive(W)>1?'wz2_b':'wz2_b_one')+(z?'_nz':''))}</p>",
  "${(o=>pxDuo([pxMini(t(wizLive(W)>1||isOnbDebt(o)?'wz5_row_mins':payKey('row_mins',o)),M2,t('px_wz2_counted'))]))(W.find(d=>d.balance>.005)||W[0])}<h1 class=\"onb-q\">${pt('wz2_h',{mins:M2})}</h1><p class=\"hint\">${pt((wizLive(W)>1?'wz2_b':'wz2_b_one')+(z?'_nz':''))}</p>")
r("<h1 class=\"onb-q\">${t('wz3_h')}</h1><p class=\"lead\">${t('wz3_b')}</p>", "<h1 class=\"onb-q\">${t('wz3_h')}</h1><p class=\"lead\">${pt('wz3_b')}</p>")
r("if(free>=0)x+=`<p class=\"brk-note\">${t('wz3_free',{free:money(free)})}</p>`;", "if(free>=0)x+=pxDuo([pxMini(t('mn_left_eb'),money(free),t('per_mo_short'))]);")
r("else x=t('wz3_no_ess');$('wFundR').innerHTML=x;}", "else x=t('wz3_no_ess');$('wFundR').innerHTML=x;pxPlain($('wFundR'),x);}")
r("function wizWhy(pick,me,R,diff,dh,same,nx,prev,plain,gen,cuo,vago){const H=hourly()>0,", "function wizWhy(pick,me,R,diff,dh,same,nx,prev,plain,gen,cuo,vago){const t=pt,H=hourly()>0,")
r("<p class=\"hint\">${t('wz5_change')}</p>", "<p class=\"hint\">${pt('wz5_change')}</p>")
# ¿Cuál me conviene?
r("<p class=\"body\">${t('why_aval_a')}</p>", "<p class=\"body\">${pt('why_aval_a')}</p>")
# ¿Y si…?
r("<p class=\"hint\">${t('sh_whatif_sub')}</p>", "<p class=\"hint\">${pt('sh_whatif_sub')}</p>")
r("<p class=\"hint\" style=\"margin:10px 0 0\">${t('wi_extra_how',{parts:lst(parts)})}</p>", "<p class=\"hint\" style=\"margin:10px 0 0\">${pt('wi_extra_how',{parts:lst(parts)})}</p>")
r("else out=dm>0?t('wi_extra_r',{name:tg?esc(tg.name):'—',months:mo,interest:money(di)}):t('wi_extra_none',{name:tg?esc(tg.name):'—',interest:money(di)});}}",
  "else out=dm>0?t('wi_extra_r',{name:tg?esc(tg.name):'—',months:mo,interest:money(di)}):t('wi_extra_none',{name:tg?esc(tg.name):'—',interest:money(di)});if(MT())out=pxExtra(clr.length,nx,rest,names,dm,di,mo,how,tg);}}")
r("t('wi_raise_r',{pct:v,amount:money(amt),half:money(half),months:Math.max(0,P.months-R.months)});}",
  "MT()?pxDuo([pxMini(t('px_wi_more'),money(amt)),pxMini(t('px_wi_plan'),money(half)),pxMini(t('px_wi_yours'),money(half)),pxMini(t('px_wi_sooner'),t('wi_months',{n:Math.max(0,P.months-R.months)}))]):t('wi_raise_r',{pct:v,amount:money(amt),half:money(half),months:Math.max(0,P.months-R.months)});}")
r("if(f>=v)out=S.essentials>0?t('wi_surprise_cover',{left:money(f-v),months:monthsText((f-v)/S.essentials)}):t('until_need_ess');",
  "if(f>=v)out=S.essentials>0?(MT()?`<p class=\"body\">${t('px_wi_cover_t')}</p>`+pxDuo([pxMini(t('px_wi_left'),money(f-v)),pxMini(t('px_wi_lasts'),monthsText((f-v)/S.essentials),t('px_wi_of_ess'))]):t('wi_surprise_cover',{left:money(f-v),months:monthsText((f-v)/S.essentials)})):t('until_need_ess');")
r("out=!R.ok?t('wi_no_plan'):dm>0?t('wi_surprise_part',{cover:money(f),rest:money(rest),months:dm}):t('wi_surprise_same',{cover:money(f),rest:money(rest)});",
  "out=!R.ok?t('wi_no_plan'):MT()?pxDuo([pxMini(t('px_wi_cover'),money(f)),pxMini(t('px_wi_rest'),money(rest))].concat(dm>0?[pxMini(t('px_wi_later'),t('wi_months',{n:dm}))]:[]))+(dm>0?'':`<p class=\"hint\">${t('px_wi_same')}</p>`):dm>0?t('wi_surprise_part',{cover:money(f),rest:money(rest),months:dm}):t('wi_surprise_same',{cover:money(f),rest:money(rest)});")
r("S.fund.balance>0?t('wi_job_r',{months:monthsText(S.fund.balance/need)}):t('wi_job_zero');",
  "S.fund.balance>0?(MT()?pxDuo([pxMini(t('px_wi_cover'),monthsText(S.fund.balance/need),t('px_wi_job_sub'))])+`<p class=\"body\">${t('px_wi_job_t')}</p>`:t('wi_job_r',{months:monthsText(S.fund.balance/need)})):t('wi_job_zero');")
r("$('wRes').innerHTML=out;};", "$('wRes').innerHTML=out;pxPlain($('wRes'),out);};")
s = src
for old, new in R:
    n = s.count(old)
    if n != 1:
        print('PARO: aparece %d veces:' % n, old[:70].replace('\n', '\\n')); sys.exit(1)
    s = s.replace(old, new)
open(DST, 'w', encoding='utf-8').write(s)
print('ok', len(R), 'reemplazos;', len(s) - len(src), 'bytes más')
