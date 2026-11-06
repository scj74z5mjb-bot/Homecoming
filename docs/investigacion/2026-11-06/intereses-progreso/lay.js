/* Maquetas de acomodo de Progreso (Diseño, 6 nov). Solo fotos. Textos nuevos esperan a Wil. */
window.LAY=function(k){const v=document.getElementById('view');const jar=document.getElementById('jarHero');const Y=yearInt(),M=minVsPlan();
 const st=document.createElement('style');st.textContent=`
 #intCard .eyebrow{margin:0 0 6px}
 #intCard .big{margin:0}
 #intCard .hint{margin:4px 0 0}
 #intCard .runway{display:flex;justify-content:space-between;align-items:baseline;padding:12px 0 0;margin-top:14px;border-top:1px solid var(--hair);font-weight:600}
 #intCard .runway strong{color:var(--green,inherit)}
 #intCard .door{margin-top:6px}
 .lay-x #jarHero{display:grid;grid-template-columns:110px 1fr;column-gap:18px;align-items:center;text-align:left;padding-top:18px;padding-bottom:18px}
 .lay-x #jarHero .jar-r{zoom:.55;grid-row:1/span 4;margin:0}
 .lay-x #jarHero>*:not(.jar-r){grid-column:2}
 .lay-x #jarHero .big{justify-content:flex-start}
 .lay-y #jarHero .jar-r{display:none}
 .lay-y #jarHero{padding-top:20px}
 `;document.head.appendChild(st);
 document.body.classList.add(k==='X'?'lay-x':'lay-y');
 const sav=M&&!M.never.length&&M.save>0?`<div class="runway"><span>Con tu plan te ahorrás</span><strong>${money(M.save)}</strong></div>`:'';
 const card=`<section class="card" id="intCard"><p class="eyebrow">Tus intereses</p><div class="big">${money(Y.T)}</div><p class="hint">pagaste este año</p>${sav}<button class="door" data-action="noop"><span>Ver tus intereses</span><span class="chev">›</span></button></section>`;
 jar.insertAdjacentHTML('afterend',card);document.getElementById('intRow')?.remove();
 if(k!=='X'){const pc=document.getElementById('paysCard');if(pc){const r=document.getElementById('stkCard').cloneNode(true);r.id='paysRow';r.querySelector('span')&&(r.querySelector('span').textContent='Historial de pagos');const n=r.querySelectorAll('span');if(n[1])n[1].textContent=S.payments.length+' pagos';pc.replaceWith(r);}}
 if(k==='Z')document.getElementById('stkCard')?.remove();
};
/* Y2: Y más lo que pidió Fable para el equilibrio (6 nov 17:01Z): un solo número grande (las horas), Ahorro más compacto. */
window.LAY2=function(){LAY('Y');const st=document.createElement('style');st.textContent=`
 #intCard .big,#fundProg #fundTop .big{font-size:1.625rem}
 #fundProg .y2-row{display:flex;align-items:center;justify-content:space-between;width:100%;min-height:44px;padding:10px 0;border:0;border-top:1px solid var(--hair);background:none;font:inherit;color:var(--text);text-align:left}
 #fundProg .y2-row strong{margin-left:auto;margin-right:10px;font-variant-numeric:tabular-nums}
 #fundProg .y2-row .chev{color:var(--accent);font-weight:700}
 #fundProg #fundBtns{margin-bottom:6px}`;document.head.appendChild(st);
 const c=document.getElementById('fundCajitas');const sn=document.getElementById('savNext'),fl=document.getElementById('flOpen');
 const txt=(b)=>[b.querySelector('.eyebrow').textContent.trim(),b.querySelector('.num').textContent.trim()];
 const [a1]=txt(sn),[a2,b2]=txt(fl);const b1=(sn.querySelector('.sub')?.innerText||'').split('\n')[0].trim()||txt(sn)[1];
 c.outerHTML=`<div id="y2Rows"><button class="y2-row"><span>${a1}</span><strong>${b1}</strong><span class="chev">›</span></button><button class="y2-row"><span>${a2}</span><strong>${b2}</strong><span class="chev">›</span></button></div>`;
};
