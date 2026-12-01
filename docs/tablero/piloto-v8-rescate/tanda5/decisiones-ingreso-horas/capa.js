/* Tanda 5 · decisiones 1B (ingreso por semana, quincena o mes; deudas sin cuota fija) y 2B (las horas salen de lo que la persona trabaja).
   Maqueta del 14 nov 2026. Se inyecta con Playwright encima de la v8 real; no cambia ninguna cuenta ni guarda nada.
   TODO lo de aquí es un retoque para la captura; no hay cuenta detrás (salvo las dos de 2B, que están escritas abajo y en las notas).
   Los controles son los de la v8: .seg (el de «Tipo» en Armá tu plan), <select> (el de «Mes» de un gasto del año), .wz-check (el de «No la sé»).
   Textos nuevos, sin aprobar (español / inglés): */
(function(){
  const NUEVO={
    q_w:['¿Cuánto te llega por semana?','How much reaches you each week?'],
    q_q:['¿Cuánto te llega por quincena?','How much reaches you each paycheck?'],
    seg_w:['Semana','Weekly'], seg_q:['Quincena','Twice a month'], seg_m:['Mes','Monthly'],
    n_w:['Si cambia, poné una semana floja.','If it changes, use a slow week.'],
    n_q:['Si cambia, poné una quincena floja.','If it changes, use a slow paycheck.'], // la frase «Usamos el 15 y el último día del mes» salió del dibujo: es una regla sin decidir (revisión, 14 nov)
    n_m:['Si cambia, poné un mes flojo.','If it changes, use a slow month.'],
    sin:['Sin cuota fija','No fixed payment'],
    sinf:['Sin fecha de pago.','No due date.']
  };
  const en=()=>typeof S!=='undefined'&&S.lang==='en', tx=k=>NUEVO[k][en()?1:0];
  const q=(s,r)=>(r||document).querySelector(s);
  const D={NUEVO};
  /* 1B (i) · bienvenida, «Paso 3 de 4». modo: 'w' semana, 'q' quincena, 'm' mes (como hoy). dia: 0 lunes … 6 domingo (solo 'w'). */
  D.ingreso=function(modo,dia){
    const s=q('#view section.onb'), bl=q('.bv-bloque',s), two=q('.onb-two',bl), nota=q('.onb-note3',bl), err=q('#onbErr',bl); if(!two) return;
    q('h1.onb-q',s).textContent=modo==='m'?t('ob_q3'):tx('q_'+modo);
    let seg=q('.dih-seg',bl);
    if(!seg){ seg=document.createElement('div'); seg.className='seg dih-seg'; seg.setAttribute('role','group'); seg.setAttribute('aria-label',t('pp_q_ask')); bl.prepend(seg);
      seg.addEventListener('click',e=>{ const b=e.target.closest('button'); if(b) D.ingreso(b.dataset.v); }); }
    seg.innerHTML=[['w','seg_w'],['q','seg_q'],['m','seg_m']].map(([v,k])=>`<button type="button" class="${v===modo?'on':''}" aria-pressed="${v===modo}" data-v="${v}">${tx(k)}</button>`).join('');
    const caja=two.children[1], inp=q('#onbDay',caja); let sel=q('#dihDia',caja);
    if(!sel){ sel=document.createElement('select'); sel.id='dihDia';
      // los nombres de los días ya están en el diccionario: t('days') = «lunes,martes,…,domingo» (el que usa «Hoy es miércoles 11 de noviembre»)
      t('days').split(',').forEach((d,i)=>{ const o=document.createElement('option'); o.value=i; o.textContent=d; sel.appendChild(o); });
      // mismo alto, letra, borde y fondo que el campo «Día de pago» que reemplaza (se copian del campo ya pintado)
      const cs=getComputedStyle(inp); ['height','fontFamily','fontWeight','color','backgroundColor','borderRadius','borderTopWidth','borderRightWidth','borderBottomWidth','borderLeftWidth','borderTopStyle','borderRightStyle','borderBottomStyle','borderLeftStyle','borderTopColor','borderRightColor','borderBottomColor','borderLeftColor','paddingLeft'].forEach(k=>sel.style[k]=cs[k]);
      caja.appendChild(sel); }
    // la letra del día: 20 (la del campo) si cabe el día más largo («miércoles»), si no 17, si no 15 (los tamaños del sistema; igual que ajustarCampo de la bienvenida)
    D._dia=function(){ const cv=document.createElement('canvas').getContext('2d'), cs=getComputedStyle(sel), libre=sel.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-24; /* 24: la flecha del selector en Chromium; en iPhone no está comprobado */ let px=20, ancho=0;
      for(const p of [20,17,15]){ px=p; cv.font=cs.fontWeight+' '+p+'px '+cs.fontFamily; ancho=Math.max(...[...sel.options].map(o=>cv.measureText(o.textContent).width)); if(ancho<=libre) break; }
      sel.style.fontSize=px+'px'; return {px,ancho:Math.round(ancho),libre:Math.round(libre),cabe:ancho<=libre}; };
    if(dia!=null) sel.value=dia;
    two.classList.toggle('dih-uno',modo==='q'); two.classList.toggle('dih-sem',modo==='w'); caja.hidden=modo==='q';
    inp.hidden=modo!=='m'; sel.hidden=modo!=='w'; q('label',caja).htmlFor=modo==='w'?'dihDia':'onbDay';
    nota.textContent=tx('n_'+modo); if(err) err.textContent='';
    return modo==='w'?D._dia():null;
  };
  /* 1B (ii) · formulario de deuda de Armá tu plan: la casilla «Sin cuota fija» va debajo de «Tipo» (donde la app ya pone la nota de «Compra a cuotas»),
     antes de todos los campos y lejos de la tasa; solo en «Préstamo». Marcada, esconde cuota, día y pólizas. */
  D.casilla=function(on){
    const fila=q('#wMin')&&q('#wMin').closest('.two'), h=q('#wMinH'), tipo=q('#wCuoNote'); if(!fila||!tipo) return;
    let c=q('#dihSinW');
    if(!c){ c=document.createElement('label'); c.className='wz-check'; c.id='dihSinW'; c.innerHTML='<input type="checkbox" id="dihSin"><span></span>'; q('span',c).textContent=tx('sin');
      tipo.after(c); q('input',c).addEventListener('change',e=>D.casilla(e.target.checked));
      q('#wType').addEventListener('click',()=>setTimeout(()=>D.casilla(q('#dihSin').checked),0)); }
    const prest=(q('#wType .on')||{dataset:{}}).dataset.v==='loan';
    c.style.display=prest?'':'none'; q('#dihSin').checked=!!on&&prest; const si=!!on&&prest;
    fila.style.display=si?'none':''; h.style.display=si?'none':''; q('#wInsWrap').style.display=si||!prest?'none':'';
    const e=q('#wErr'); if(e&&si) e.textContent='';
  };
  /* 1B (iii) · Deudas con «El camino a casa»: la línea chica de una deuda sin cuota no dice «cuota ₡0 + …» ni «toca pagar el …». */
  D.camino=function(id){
    const f=q('#view .rc-ruta [data-id="'+id+'"]'); if(!f) return false;
    const sm=q('small.rc-linea-chica',f)||q('.name small:not(.rc-fuera)',f); if(!sm) return false;
    [...sm.querySelectorAll('.pt:not(.rc-este-mes)')].forEach(n=>n.remove());
    [...sm.childNodes].filter(n=>n.nodeType===3).forEach(n=>n.remove());
    const baja=x=>x.charAt(0).toLocaleLowerCase()+x.slice(1); // a media línea, en minúscula (como hace la app con las metas)
    const sp=document.createElement('span'); sp.className='pt'; const s=tx('sin'); sp.textContent=q('.rc-este-mes',sm)?baja(s):s;
    if(q('.rc-este-mes',sm)){ // la plata de este mes es lo de más: se dice con la frase que ya existe (row_more «Lo de más»), en el lugar donde las otras filas dicen «cuota»
      const mas=document.createElement('span'); mas.className='pt'; mas.textContent=baja(t('row_more'))+'\u00a0·'; sm.append(' ',mas,' ',sp); }
    else sm.append(sp);
    sm.classList.remove('rc-dos'); sm.removeAttribute('data-pt'); return true;
  };
  /* 1B (iii) · Hoy: «Toca pagar el 30 de noviembre.» no sale en una deuda sin fecha. */
  D.hoy=function(){
    const p=q('#view .focus-card p.linea'); if(!p) return false;
    const n=[...p.childNodes].filter(x=>x.nodeType===3).pop(); if(!n) return false; n.nodeValue=tx('sinf'); return true;
  };
  /* 2B · las dos cuentas (únicas de la capa): el mes de trabajo = S.hours (la app ya lo guarda: round(horas por semana × 52 ÷ 12));
     la semana de trabajo = hoursW() (la función de Ajustes: round(S.hours × 12 ÷ 52)). Las frases salen del diccionario (h_months, jar_left, jar_left_one, ms_40). */
  D.meses=function(){
    const c=q('#view #hoursCard'), sub=c&&q('.sub',c), r=c&&q('[data-roll]',c); if(!sub||!r) return null;
    const pintado=sub.textContent.trim(), n=(pintado.match(/\d+/)||[])[0], th=+r.dataset.roll, m=Math.round(th/S.hours); // «Como está»: el texto y el número que pintó la app, sin recalcular
    if(m>=2) sub.textContent=t('h_months',{m}); return {th,mes:S.hours,pintado,hoy:n==null?null:+n,propuesta:m,pintadoDespues:sub.textContent.trim()};
  };
  D.semana=function(){
    const h=hoursFloor(), sem=hoursW(), falta=sem-h;
    const cand=[...document.querySelectorAll('#view p')].find(x=>x.textContent.includes(t('ms_40').slice(1))); if(!cand||!(falta>0)) return null;
    const pintado=cand.textContent.trim(), n=(pintado.match(/\d+/)||[])[0]; // «Como está»: lo que pintó la app
    cand.textContent=t(falta===1?'jar_left_one':'jar_left',{n:hrs(falta),name:(m=>m.charAt(0).toLocaleLowerCase()+m.slice(1))(t('ms_40'))}); return {h,semana:sem,pintado,hoy:n==null?null:+n,propuesta:falta,pintadoDespues:cand.textContent.trim()};
  };
  /* 2B · el orden recomendado (Armá tu plan, paso 4). La regla de la app es recA = dh >= 40 (una semana de trabajo de 40 h). Para VER qué pasaría si la semana
     fuera la de la persona, se toman las dos funciones de la app que usan ese 40 (renderWiz, que elige, y wizWhy, que escribe el porqué), se cambia solo el 40 por hoursW() y se vuelve a pintar. Todo lo demás
     (simulate, los intereses, las frases) es la app. Solo en la página de la captura; la app no se toca. Devuelve cuántas veces halló la regla (tiene que ser 1). */
  D.reglaOrden=function(){
    const src=renderWiz.toString(), n=src.split('dh>=40').length-1, w=wizWhy.toString(), k=w.split('dh<40').length-1; if(n!==1||k<1) return {halladas:n,enLaFrase:k};
    window.renderWiz=(0,eval)('('+src.replace('dh>=40','dh>=hoursW()')+')');
    window.wizWhy=(0,eval)('('+w.split('dh<40').join('dh<hoursW()')+')'); // la frase «menos de una semana de tu trabajo» usa el mismo 40 (wizWhy)
    render(); return {halladas:n,enLaFrase:k,semana:hoursW()};
  };
  window.DIH=D;
})();
