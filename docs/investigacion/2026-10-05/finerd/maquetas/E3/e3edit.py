# Ediciones exactas de la maqueta E3 (regla 4: cada texto a reemplazar aparece una sola vez).
import sys
P = '/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3/app/index.html'
s = open(P, encoding='utf-8').read()
def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        sys.exit(f'PARAR: aparece {n} veces: {old[:90]!r}')
    s = s.replace(old, new)

# 1) Hoy · tarjeta «Tu próximo pago» con el arte de fondo (las dos ramas)
rep("const focus=next?`<div class=\"focus-card\"><span class=\"card-art\">${art('sunrise')}</span><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"big\">${money(next.amount)}</div>",
    "const focus=next?`<div class=\"focus-card e3-hero\"><span class=\"e3-art\" aria-hidden=\"true\">${art('sunrise')}</span><div class=\"e3-body\"><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"big${money(next.amount).length>9?' e3-long':''}\">${money(next.amount)}</div>")
rep("${t('paid_btn')}</button>${listDoor}</div>`\n",
    "${t('paid_btn')}</button>${listDoor}</div></div>`\n")
rep(":`<div class=\"focus-card\"><span class=\"card-art\">${art('sunrise')}</span><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"focus-title\">",
    ":`<div class=\"focus-card e3-hero\"><span class=\"e3-art\" aria-hidden=\"true\">${art('sunrise')}</span><div class=\"e3-body\"><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"focus-title\">")
rep("payday:ordDay(paydays().next.getDate())})}</p>${listDoor}</div>`;",
    "payday:ordDay(paydays().next.getDate())})}</p>${listDoor}</div></div>`;")

# 2) Tu plata · «Lo que te queda» con la mesa de fondo
rep("<section class=\"card\" id=\"moneyCard\"><span class=\"card-art\">${art('wallet')}</span><div class=\"eyebrow\">${free>=0?t('mn_left_eb'):t('mn_short')}</div><div class=\"big\">${money(Math.abs(free))}</div>",
    "<section class=\"card e3-hero e3-mesa\" id=\"moneyCard\"><span class=\"e3-art\" aria-hidden=\"true\">${art('wallet')}</span><div class=\"e3-body\"><div class=\"eyebrow\">${free>=0?t('mn_left_eb'):t('mn_short')}</div><div class=\"big${money(Math.abs(free)).length>9?' e3-long':''}\">${money(Math.abs(free))}</div>")
rep("${door('until',t('mn_see'))}</section>`; /* v7.34",
    "${door('until',t('mn_see'))}</div></section>`; /* v7.34")

# 3) Deudas · carrusel de tarjetas (una por deuda) entre «Debés en total» y «Tu plan»; sale la tarjeta «Tus deudas»
a = s.index("  <section class=\"card\"><span class=\"card-art\">${art('cards')}</span><h2>${t('your_debts')}</h2>")
end_mark = "<button class=\"add\" data-action=\"edit\" data-id=\"\">+ ${t('add_debt')}</button></section>`;"
b = s.index(end_mark) + len(end_mark)
assert s.count("  <section class=\"card\"><span class=\"card-art\">${art('cards')}</span><h2>${t('your_debts')}</h2>") == 1 and s.count(end_mark) == 1 and a < b
old_list = s[a:b]
s = s[:a] + "`;" + s[b:]
# el carrusel se arma antes del return de vDebts
rep("  return `<h1>${t('tab_debts')}</h1><p class=\"lead\">${t('debts_lead')}</p>",
    "  /* E3 (maqueta) · carrusel: una tarjeta por deuda, franja del color de su anillo (el mismo puesto que en «Debés en total»), saldo, día y barra del capital pagado */\n"
    "  const rk=S.debts.filter(d=>d.balance>.005).sort((a,b)=>b.balance-a.balance),rc=d=>{const i=rk.indexOf(d);return i>=0&&(i<5||rk.length<=6)?'var(--ring-'+(i+1)+')':'var(--line)';};\n"
    "  const pp=d=>{if(!(d.balance>.005))return 100;const p=S.payments.filter(x=>x.debt===d.id).reduce((a,x)=>a+principalOf(x),0),tt=p+d.balance;return tt>0?Math.min(99,Math.floor(p/tt*100)):0;};\n"
    "  const ord=S.debts.filter(d=>d.type!=='cuotas').concat(S.debts.filter(d=>d.type==='cuotas'));\n"
    "  const car=`<section class=\"e3-deudas\" aria-labelledby=\"dcarH\"><h2 id=\"dcarH\">${t('your_debts')}</h2>${ord.length?`<div class=\"dcar\" id=\"dcar\">${ord.map(d=>{const pc=pp(d),m=money(d.balance);return `<button class=\"dcar-card\" data-action=\"dhist\" data-id=\"${esc(d.id)}\" style=\"--rc:${rc(d)}\"><span class=\"dcar-n\">${esc(d.name)}</span><span class=\"dcar-amt${m.length>11?' e3-long':''}\">${m}</span><span class=\"dcar-sub\">${d.balance>.005?(d.type==='cuotas'?`${t('cuo_row',{cuota:money(d.min),n:cuoLeft(d)})} · ${t('due_day',{day:ordDay(d.due)})}`:t('due_day',{day:ordDay(d.due)})):t(d.type==='cuotas'?'cuo_done':'dh_zero')}</span><span class=\"dcar-bar\" aria-hidden=\"true\"><i style=\"width:${pc}%\"></i></span><span class=\"dcar-pct\">${t('way_pct',{pct:pc})}</span></button>`;}).join('')}</div>${ord.length>1?`<div class=\"dcar-dots\" id=\"dcarDots\" aria-hidden=\"true\">${ord.map((d,i)=>`<i${i?'':' class=\"on\"'}></i>`).join('')}</div>`:''}`:''}<button class=\"add\" data-action=\"edit\" data-id=\"\">+ ${t('add_debt')}</button></section>`;\n"
    "  return `<h1>${t('tab_debts')}</h1><p class=\"lead\">${t('debts_lead')}</p>")
rep("${total>.005?door('total',t('tot_open')):''}</section>",
    "${total>.005?door('total',t('tot_open')):''}</section>\n  ${car}")

# 4) render: la pestaña queda marcada en #view para que el CSS de la maqueta sepa dónde está
rep("v.innerHTML=({today:vToday", "v.dataset.tab=tab;v.innerHTML=({today:vToday")

# 5) parallax del arte y puntitos del carrusel (un solo oyente, pasivo; con reducir movimiento, sin parallax)
rep("function vToday(){",
    "/* E3 (maqueta) · al bajar, el arte de fondo se queda hasta 10 px atrás de la tarjeta; los puntitos siguen al carrusel. Con reducir movimiento, sin parallax */\n"
    "(function(){let q=0;const rm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;\n"
    "  const par=()=>{q=0;const y=rm()?0:Math.min(10,Math.max(0,(window.scrollY||0)*.1));document.querySelectorAll('#view .e3-art').forEach(el=>{el.style.transform=y?'translate3d(0,'+y.toFixed(1)+'px,0)':'';});};\n"
    "  const dots=c=>{const f=c.firstElementChild;if(!f)return;const w=f.getBoundingClientRect().width+12,i=Math.round(c.scrollLeft/w);document.querySelectorAll('#dcarDots i').forEach((d,k)=>d.classList.toggle('on',k===i));};\n"
    "  document.addEventListener('scroll',e=>{const tg=e.target;if(tg&&tg.id==='dcar'){dots(tg);return;}if(!q)q=requestAnimationFrame(par);},{capture:true,passive:true});})();\n"
    "function vToday(){")

# 6) CSS al final del <style>
css = open('/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E3/tools/e3.css', encoding='utf-8').read()
rep("</style>", css + "</style>")
open(P, 'w', encoding='utf-8').write(s)
print('ok; lista vieja quitada:', len(old_list), 'caracteres')
