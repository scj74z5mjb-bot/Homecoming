/* Tanda 5 · reacomodo de «Deudas» · maqueta (14 nov 2026). Se inyecta encima de la v8 real. No escribe cifras: mueve nodos que la
   app ya dibujó. Las únicas frases que pone salen del diccionario (t('plan_split_h'), t('wz5_month_l')).
   <html data-reac="orden">  → «Una lista, un plan»
   <html data-reac="camino"> → «El camino a casa»
   Sin data-reac: la v8 de hoy, intacta. */
(function(){
  const H=document.documentElement;
  const q=(s,r)=> (r||document).querySelector(s), qa=(s,r)=>[...(r||document).querySelectorAll(s)];
  const fuera=n=>{ if(n) n.classList.add('rc-fuera'); };
  let tabAntes=null;

  // «Pagás ₡520,000 al mes: ₡84,500 más que tus pagos…» (plan_budget y sus variantes con lo de más): sale solo cuando hay recibo
  // (#planSum: plan que termina) y lo de más es mayor que 0. Los avisos (plan_under, plan_eq, plan_budget_short) se quedan.
  function sinRepetidos(pc){
    const sum=q('#planSum',pc); if(!sum) return;
    fuera(q('.brk-row.tot',sum));
    const extra=Math.round(S.budget-mins());
    const p=q('#planHead>p.body',pc); if(p && extra>0 && !q('.warn',p)) fuera(p);
  }

  function orden(v){
    const pc=q('#planCard',v); if(!pc||pc.dataset.rc) return; pc.dataset.rc='orden';
    sinRepetidos(pc);
    const sp=q('#splitCard',v);
    if(sp){
      fuera(sp);
      const col=q('.btnrow.col',pc);
      if(col){ const b=document.createElement('button'); b.className='btn soft rc-mes'; b.dataset.action='month'; b.textContent=t('plan_split_h'); col.prepend(b); }
    }
  }

  // El orden del camino: wiOrder() de la app (el de ¿Y si…? «Pongo un pago extra»: primero la que nombra «Lo de más va a»,
  // después el orden del mes 1 del motor, al final las compras a cuotas). Las deudas ya en ₡0 (que wiOrder deja fuera) van arriba: ya se caminaron.
  function camino(v){
    const pc=q('#planCard',v), dl=q('#dList',v), blk=q('#debtsBlk',v); if(!pc||!dl||!blk||pc.dataset.rc) return;
    if(!dl.children.length){ pc.dataset.rc='vacio'; return; } // sin deudas: se queda como hoy (encargo, punto 9)
    pc.dataset.rc='camino';
    pc.classList.add('rc-camino');
    sinRepetidos(pc);
    // 1 · las paradas, en el orden del plan
    const filas=[...dl.children], porId={}; filas.forEach(f=>{ const id=f.dataset.id||(q('[data-id]',f)||{}).dataset?.id; if(id) porId[id]=f; });
    const hayFin=!!q('#planOrder',pc); // sin plan que termine la app no nombra un orden: las deudas quedan como hoy y no se dibuja la línea (revisión, 14 nov)
    // variante por votar (14 nov): <html data-reac-orden="lista"> usa el orden de «Tu lista» de Progreso (tlData: la que termina antes, primero)
    const comoLista=H.dataset.reacOrden==='lista';
    let ord=[]; if(hayFin){ try{ ord=comoLista?tlData().live.map(x=>x.d.id):wiOrder().map(i=>S.debts[i].id); }catch(e){} }
    const ceros=S.debts.filter(d=>!(d.balance>.005)).map(d=>d.id);
    const ids=[...ceros,...ord,...Object.keys(porId)].filter((id,i,a)=>porId[id]&&a.indexOf(id)===i);
    ids.forEach(id=>dl.appendChild(porId[id]));
    // 2 · lo que va este mes a cada una (las filas de «Cuánto va a cada deuda este mes», movidas)
    const sp=q('#splitCard',v);
    ids.forEach(id=>{
      const f=porId[id], rb=f.matches('.row-btn')?f:q('.row-btn',f); if(!rb) return;
      const x=sp&&q('.wz-row[data-id="'+CSS.escape(id)+'"]',sp);
      if(x){
        const nm=q('.name',rb), sm=q('small',nm), sm2=q('small',x), st=q('strong',x), amt=q('.amt',rb);
        if(sm&&sm2){ fuera(sm); sm2.removeAttribute('style'); sm2.classList.add('rc-linea-chica'); nm.appendChild(sm2); }
        // «Este mes ₡140,000 ·» va primero en la línea chica (rótulo wz5_month_l + la cifra de la fila de «Cuánto va», movida)
        if(st&&sm2){ const s=document.createElement('span'); s.className='pt rc-este-mes'; const pt=document.createElement('span'); pt.className='rc-pt'; pt.textContent='\u00a0·'; s.append(t('wz5_month_l')+' ',st,pt); sm2.prepend(s,' '); }
        const d=S.debts.find(z=>z.id===id); if(d&&!q('.sw-pay',f)&&d.balance>.005) rb.classList.add('rc-pagada'); // pagada este mes: «pagado el …» en su línea
      }
      const d=S.debts.find(z=>z.id===id); if(d&&!(d.balance>.005)) rb.classList.add('rc-cero');
      const nm0=q('.name',rb); if(nm0&&!q('.rc-nombre',nm0)){ const w=document.createElement('span'); w.className='rc-nombre'; [...nm0.childNodes].filter(n=>n.nodeType===3).forEach(n=>w.appendChild(n)); nm0.prepend(w); }
      const dot=q('.ring-dot',rb); if(dot&&d) dot.style.setProperty('--rc-c',ringColor(d));
    });
    if(sp) fuera(sp);
    // 3 · la parada que recibe lo de más: las mismas que nombra «Lo de más va a» (moreTo, la función de esa frase)
    const po=q('#planOrder',pc);
    let va=[]; if(po&&q('strong',po)){ try{ va=moreTo(S.debts,S.budget,S.method).map(i=>S.debts[i].id); }catch(e){} }
    let ultima=-1; ids.forEach((id,k)=>{ if(va.includes(id)){ ultima=k; const f=porId[id]; (f.matches('.row-btn')?f:q('.row-btn',f)).classList.add('rc-va'); } });
    ids.forEach((id,k)=>{ const f=porId[id]; f.classList.add('rc-parada'); f.style.setProperty('--i',k); if(comoLista?ceros.includes(id):k<ultima) f.classList.add('rc-llena'); });
    plegar(dl,ids,ceros,ultima,hayFin);
    // 4 · el bloque: encabezado, camino, fin
    const ruta=document.createElement('div'); ruta.className='rc-ruta'; ruta.style.setProperty('--n',ids.length);
    q('#planHead',pc).after(ruta); ruta.appendChild(dl);
    const cuo=q('.cuo-blk',blk); if(cuo) ruta.appendChild(cuo);
    const hint=q('#swHint',blk); if(hint) ruta.before(hint);
    // «Lo de más va a X.» sale (lo dice la parada resaltada); «Terminás todo en unos N meses.» se queda al final, junto a la marca
    if(po){
      const st=q('strong',po);
      if(st){ let n=po.firstChild; const ocultos=[]; while(n&&n!==st){ ocultos.push(n); n=n.nextSibling; } ocultos.push(st);
        const sig=st.nextSibling;
        if(sig&&sig.nodeType===3){ const m=sig.nodeValue.match(/^\.\s*/); if(m){ const resto=sig.splitText(m[0].length); ocultos.push(sig); } }
        const w=document.createElement('span'); w.className='rc-fuera rc-va-a'; po.insertBefore(w,po.firstChild); ocultos.forEach(o=>w.appendChild(o)); }
      const fin=document.createElement('div'); fin.className='rc-fin'; const m=document.createElement('i'); m.className='rc-marca'; m.setAttribute('aria-hidden','true');
      fin.append(m,po); ruta.appendChild(fin);
    } else ruta.classList.add('rc-sin-fin');
    // 5 · debajo del bloque: las acciones y «+ Agregar una deuda»
    const acc=document.createElement('section'); acc.className='card rc-acciones';
    qa(':scope>.btnrow',pc).forEach(b=>acc.appendChild(b));
    const add=q('.add',blk); if(add){ const r=document.createElement('div'); r.className='btnrow rc-add'; r.appendChild(add); acc.appendChild(r); }
    pc.after(acc);
    fuera(blk);
    apilar();
    // 6 · movimiento: solo al entrar a la pestaña
    if(tabAntes!=='debts') ruta.classList.add('rc-anima');
  }

  // variante por votar (14 nov): <html data-reac-plegar="1">. Con más de 5 deudas vivas, el camino muestra hasta la parada resaltada y las dos
  // que siguen (mínimo tres); el resto queda detrás de una fila que lo abre en el mismo lugar. Con una sola por esconder, no se pliega.
  // FRASE NUEVA, sin aprobar: «Ver las otras {n}» / «See the other {n}» (en la app iría en el diccionario).
  let abierto=false;
  function plegar(dl,ids,ceros,ultima,hayFin){
    if(H.dataset.reacPlegar!=='1'||!hayFin||abierto) return;
    const vivas=ids.filter(id=>!ceros.includes(id)); if(vivas.length<=5) return;
    const k0=ids.indexOf(vivas[0]), hasta=Math.max(k0+2,ultima+2), ocultas=ids.slice(hasta+1); if(ocultas.length<2) return;
    ocultas.forEach(id=>{ const f=qa('.rc-parada',dl).find(x=>(x.dataset.id||(q('[data-id]',x)||{dataset:{}}).dataset.id)===id); if(f) f.classList.add('rc-plegada'); });
    const b=document.createElement('button'); b.type='button'; b.className='rc-parada rc-pliegue';
    const en=(typeof S!=='undefined'&&S.lang==='en');
    const tx=document.createElement('span'); tx.textContent=(en?'See the other {n}':'Ver las otras {n}').replace('{n}',ocultas.length);
    const pts=document.createElement('i'); pts.className='rc-puntos'; pts.setAttribute('aria-hidden','true');
    const ch=document.createElement('i'); ch.className='rc-abajo'; ch.setAttribute('aria-hidden','true');
    b.append(pts,tx,ch); b.addEventListener('click',()=>{ abierto=true; qa('.rc-plegada',dl).forEach(f=>f.classList.remove('rc-plegada')); b.remove(); apilar(); });
    dl.appendChild(b);
  }
  // un nombre con una palabra más ancha que su columna, o de más de 3 renglones: el saldo baja (no se parte la palabra)
  // la línea chica que no cabe en un renglón: «Este mes ₡X» queda solo arriba, sin el «·» colgando, y lo demás baja entero
  function renglones(){ qa('#view .rc-ruta small.rc-linea-chica').forEach(sm=>{ sm.classList.remove('rc-dos'); if(q('.rc-este-mes',sm)&&sm.getBoundingClientRect().height>18+1) sm.classList.add('rc-dos'); }); }
  function apilar(){ renglones(); qa('#view .rc-ruta .row-btn').forEach(rb=>{ rb.classList.remove('rc-apilada'); const n=q('.rc-nombre',rb); if(n&&(n.scrollWidth>n.clientWidth+1||n.getBoundingClientRect().height>3*24+1)) rb.classList.add('rc-apilada'); }); }
  addEventListener('resize',()=>{ if(H.dataset.reac==='camino') apilar(); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{ if(H.dataset.reac==='camino') apilar(); });
  function run(){
    const modo=H.dataset.reac, v=q('#view'), t0=typeof tab!=='undefined'?tab:null;
    if(v&&modo&&t0==='debts'){ try{ if(modo==='orden') orden(v); else if(modo==='camino') camino(v); }catch(e){ setTimeout(()=>{ throw e; }); } }
    if(t0!=='debts') abierto=false;
    tabAntes=t0;
  }
  (window.__v8runs=window.__v8runs||[]).push(run);
  new MutationObserver(()=>{ const pc=q('#view #planCard'); if(pc&&!pc.dataset.rc&&H.dataset.reac) run(); }).observe(document.body,{childList:true,subtree:true});
  new MutationObserver(()=>{ if(typeof render==='function') render(); }).observe(H,{attributes:true,attributeFilter:['data-reac','data-reac-orden','data-reac-plegar']});
  run();
})();
