/* Tanda 5 · reacomodo de «Hoy» · maqueta (14 nov 2026). Se inyecta encima de la v8 real. No calcula nada: cada cifra, fecha, nombre y ✓
   sale de un nodo que la app ya dibujó o de la función que la app usa para esa misma cifra (ver «De dónde sale cada cosa», abajo).
   <html data-reac="hoy-ordenado">      → «Lo de hoy primero»: el acceso redondo pasa a ser la primera fila del bloque (tres filas parejas).
   <html data-reac="mes-en-el-camino">  → «El mes en el camino»: la franja es la parada de hoy (el próximo pago). Debajo, UN bloque: la línea sigue con los
                                          pagos que faltan después de ese y termina en el día de pago; al pie del mismo bloque, las horas. Los ya pagados
                                          no se repiten: los cuenta el encabezado («N ya pagados») y están a un toque.
   <html data-reac-paradas="todas">     → primera versión, para comparar: TODAS las paradas (las pagadas con ✓ y la próxima resaltada, que repite la franja)
                                          y las horas en su bloque aparte.
   <html data-reac-plegar="1">          → solo con «todas»: con más de 5 pagos en el mes, los ya pagados se juntan en una parada.
   <html data-reac="camino-desde-arriba"> → «Todo el mes en un camino»: el camino nace en la franja azul. El próximo pago (el número grande, su deuda y
                                          «Ya pagué») es la primera parada, con su marca y su línea en blanco (--cr-on-franja); la línea entra al bloque y sigue
                                          por los pagos que faltan hasta el día de pago. El bloque es el de «El mes en el camino» (encabezado, paradas, horas al pie).
                                          Sin próximo pago (todo pagado), la franja queda como en la v8 y el bloque como en «El mes en el camino».
   Sin data-reac: la v8 de hoy, intacta.

   De dónde sale cada cosa en «El mes en el camino» (las mismas expresiones de shMonth(), la hoja «Pagos de este mes»):
     paradas y su orden ........ monthPayments() (ya vienen por día de pago)
     nombre .................... esc(x.d.name)
     monto ..................... money(x.paid ? x.paidTotal : x.amount)
     «toca pagar el N» ......... t('due_on', {day: ordDay(dueThisMonth(x.d))})
     «pagado el N» ............. t('paid_on', {day: ordDay(new Date(x.paid.date+'T12:00').getDate())})
     ✓ ......................... x.paid (el mismo <span class="ok">✓</span> de la hoja)
     color del punto ........... ringColor(x.d) (el de Deudas)
     el pago de la franja ...... monthPayments().filter(x => !x.paid)[0] (vToday: next). El camino muestra los pendientes que siguen
                                 (los demás de esa misma lista); con «todas», esa parada va resaltada
     «Pagos de este mes» ....... t('this_month'), el título de la hoja que abre
     «N ya pagados» ............ el <small> del acceso «Ver los N pagos del mes» (focus_list_paid1 / focus_list_paid), movido
     el día de pago ............ el botón #untilCard de la app, movido entero (rótulo, «hasta el N», monto y lo que abre)
   Qué abre cada cosa: una parada, data-action="dhist" con el id de la deuda (lo mismo que «›» en la fila de la hoja); el encabezado toca el
   acceso «Ver los N pagos del mes», que sigue en la página, escondido (mecanismo de v8/js/11-anotar.js). */
(function(){
  const H=document.documentElement;
  const q=(s,r)=>(r||document).querySelector(s), qa=(s,r)=>[...(r||document).querySelectorAll(s)];
  const fuera=n=>{ if(!n) return; n.classList.add('rc-fuera'); };
  let tabAntes=null, abierto=false;

  // ===================== «Lo de hoy primero» =====================
  // El acceso «Ver los N pagos del mes» (el mismo botón, con su data-action) pasa a ser la primera fila de #hoyCajitas.
  function ordenado(v){
    const caj=q('#hoyCajitas',v); if(!caj||caj.dataset.rc) return; caj.dataset.rc='ordenado';
    const A=q('.cr-accesos',v), door=A&&q('.door[data-action=month]',A);
    if(!door) return;                                  // con una sola deuda la app no pone ese acceso: el bloque queda con sus dos filas
    const dl=q('.dl',door);
    if(dl&&!q('.rc-t',dl)){ const w=document.createElement('span'); w.className='rc-t'; [...dl.childNodes].filter(n=>n.nodeType===3).forEach(n=>w.appendChild(n)); dl.prepend(w); }
    door.classList.add('rc-mes-fila'); caj.prepend(door); fuera(A);
  }

  // ===================== «El mes en el camino» =====================
  function camino(v){
    const caj=q('#hoyCajitas',v), hoja=q('.cr-hoja',v); if(!caj||!hoja||caj.dataset.rc) return; caj.dataset.rc='camino';
    let mp=[]; try{ mp=monthPayments(); }catch(e){}
    if(!mp.length) return;                             // sin pagos en el mes (sin deudas): Hoy queda como la v8 de hoy
    const A=q('.cr-accesos',v), door=A&&q('.door[data-action=month]',A), until=q('#untilCard',caj);
    const arr=H.dataset.reac==='camino-desde-arriba', todas=!arr&&H.dataset.reacParadas==='todas';
    const pend=mp.filter(x=>!x.paid), next=pend[0]||null, iNext=next?mp.indexOf(next):mp.length;
    const lista=todas?mp:pend.slice(1);                // sin «todas»: solo lo que falta después del pago de la franja
    // «desde arriba»: el camino nace en la franja. Con próximo pago, esa es la primera parada (resaltada). Con todo el mes pagado, la franja
    // («Todo lo de este mes está pagado») también es la primera parada: punto sin aro y línea llena, como lo ya caminado en Deudas.
    const hecho=arr&&!pend.length&&!!q('.cr-franja .cr-heroe .fr-body .focus-title',v);
    const inicio=hecho||(arr&&!!q('.cr-franja .cr-heroe .pila-body [data-action=pay]',v)&&!!q('.cr-franja .cr-heroe .pila-body .big',v));
    const sec=document.createElement('section'); sec.className='card rc-mes'; sec.id='rcMes';
    // encabezado: «Pagos de este mes» (título de la hoja que abre) y, si los hay, «N ya pagados» (el <small> del acceso, movido)
    const cab=document.createElement(door?'button':'div'); cab.className='rc-cab'; if(door) cab.type='button';
    const eb=document.createElement('span'); eb.className='eyebrow'; eb.textContent=t('this_month'); cab.appendChild(eb);
    const sm=door&&q('small',door); if(sm){ sm.classList.add('rc-van'); cab.appendChild(sm); }
    if(door){ const ch=document.createElement('span'); ch.className='chev'; ch.setAttribute('aria-hidden','true'); ch.textContent='›'; cab.appendChild(ch);
      cab.addEventListener('click',()=>door.click()); }
    if(door||lista.length) sec.appendChild(cab); else sec.classList.add('rc-sin-cab');   // una sola deuda (la de la franja): nada que titular ni que abrir
    // las paradas
    const ruta=document.createElement('div'); ruta.className='rc-ruta'+(todas?'':' rc-sigue')+(inicio?' rc-arriba':'')+(hecho?' rc-todo':''); if(inicio) sec.classList.add('rc-arriba');
    lista.forEach(x=>{ const i=mp.indexOf(x);
      const b=document.createElement('button'); b.type='button'; b.className='rc-parada'+(x.paid?' rc-pagada':'')+(todas&&x===next?' rc-va':'')+(todas&&i<iNext?' rc-llena':'');
      b.dataset.action='dhist'; b.dataset.id=x.d.id;
      let c=''; try{ c=ringColor(x.d)||''; }catch(e){}
      const dia=x.paid?t('paid_on',{day:ordDay(new Date(x.paid.date+'T12:00').getDate())}):t('due_on',{day:ordDay(dueThisMonth(x.d))});
      b.innerHTML=(x.paid?'<span class="ok rc-ok">✓</span>':`<i class="rc-punto" aria-hidden="true"${c?` style="--rc-c:${esc(c)}"`:''}></i>`)
        +`<span class="rc-nombre">${esc(x.d.name)}</span><span class="amt">${money(x.paid?x.paidTotal:x.amount)}</span><span class="chev" aria-hidden="true">›</span><small>${dia}</small>`;
      ruta.appendChild(b);
    });
    // la última parada: el día de pago (el botón #untilCard de la app, movido entero)
    if(until){ until.classList.add('rc-parada','rc-dia');
      const m=document.createElement('i'); m.className='rc-tope'; m.setAttribute('aria-hidden','true'); until.prepend(m); ruta.appendChild(until); }
    sec.appendChild(ruta);
    if(todas) plegar(ruta,mp,sm);
    tramos(ruta);
    hoja.prepend(sec); fuera(A);
    if(!todas){ caj.classList.add('rc-pie'); sec.appendChild(caj); }   // las horas, al pie del mismo bloque: un bloque menos
    apilar();
    if(tabAntes!=='today') ruta.classList.add('rc-anima');   // movimiento: solo al entrar a la pestaña
    if(inicio) arriba(v,ruta);
  }

  // ===================== «Todo el mes en un camino»: la primera parada es la franja =====================
  // Pone en la franja la marca (resaltada, como en Deudas) y la línea que baja hasta el bloque. No toca ningún texto ni botón de la franja:
  // solo los alinea a la izquierda, en la columna de los nombres del camino (reac.css). Las medidas salen de la pantalla (el eje es el del bloque).
  function arriba(v,ruta){
    const F=q('.cr-franja',v), body=F&&(q('.cr-heroe .pila-body',F)||q('.cr-heroe .fr-body',F)); if(!F||!body) return;
    F.classList.add('rc-inicio'); F.classList.toggle('rc-hecha',ruta.classList.contains('rc-todo'));
    if(!q(':scope>.rc-marca',F)){   // van colgadas de la franja (no del bloque del pago, que recorta lo que sale de él)
      const m=document.createElement('i'); m.className='rc-marca'; m.setAttribute('aria-hidden','true');
      const l=document.createElement('i'); l.className='rc-baja'; l.setAttribute('aria-hidden','true'); if(ruta.classList.contains('rc-anima')) l.classList.add('rc-anima');
      F.append(m,l);
      if(typeof ResizeObserver==='function'){ const ro=new ResizeObserver(()=>medirArriba()); ro.observe(body); const sec=q('#rcMes',v); if(sec) ro.observe(sec); }
    }
    medirArriba();
  }
  function medirArriba(){
    const body=q('#view .cr-franja.rc-inicio .cr-heroe .pila-body')||q('#view .cr-franja.rc-inicio .cr-heroe .fr-body'), sec=q('#view #rcMes'), ruta=sec&&q('.rc-ruta',sec); if(!body||!ruta) return;
    const F=body.closest('.cr-franja'), m=q(':scope>.rc-marca',F), l=q(':scope>.rc-baja',F), big=q('.big',body)||q('.focus-title',body); if(!m||!l||!big) return;
    const hecha=F.classList.contains('rc-hecha'), rm=hecha?6:8, r=hecha?6:13;   // punto de 12 sin aro (lo ya pagado) o resaltado de 16 con aro
    const B=body.getBoundingClientRect(), R=ruta.getBoundingClientRect(), S=sec.getBoundingClientRect(), FR=F.getBoundingClientRect();
    const eje=Math.round((R.left+14-B.left)*2)/2;                         // el eje de la línea del bloque, visto desde la franja
    if(body.style.getPropertyValue('--rc-eje')!==eje+'px') body.style.setProperty('--rc-eje',eje+'px');
    const G=big.getBoundingClientRect(), lh=Math.min(G.height,parseFloat(getComputedStyle(big).lineHeight)||G.height);
    const cy=G.top+lh/2-FR.top, x=R.left+14-FR.left;                      // la marca, a la altura del primer renglón (el número grande o el título) y en el eje
    m.style.left=(x-rm)+'px'; m.style.top=(cy-rm)+'px';
    l.style.left=(x-1)+'px'; l.style.top=(cy+r+4)+'px';                   // 4 px libres debajo de la marca
    l.style.height=Math.max(0,S.top-4-(FR.top+cy+r+4))+'px';              // hasta 4 px antes del borde del bloque
    l.style.setProperty('--n',ruta.style.getPropertyValue('--n')||'1');
    ruta.style.setProperty('--rc-sube',Math.max(0,R.top-S.top-4)+'px');   // dentro del bloque, la línea arranca 4 px debajo del borde
  }

  // Variante por votar: con más de 5 pagos en el mes y 2 o más ya pagados, los pagados se juntan en una parada que dice «N ya pagados»
  // (la frase del acceso, focus_list_paid; sin texto nuevo) y se abre en el mismo lugar.
  function plegar(ruta,mp,sm){
    if(H.dataset.reacPlegar!=='1'||abierto) return;
    const pag=qa('.rc-parada.rc-pagada',ruta); if(mp.length<=5||pag.length<2) return;
    pag.forEach(p=>p.classList.add('rc-plegada'));
    const b=document.createElement('button'); b.type='button'; b.className='rc-parada rc-pliegue rc-llena'; b.setAttribute('aria-expanded','false');
    b.innerHTML='<span class="ok rc-ok">✓</span><span class="rc-nombre"></span><i class="rc-abajo" aria-hidden="true"></i>';
    q('.rc-nombre',b).textContent=t('focus_list_paid',{n:pag.length});
    if(sm) sm.classList.add('rc-fuera');               // plegado, la frase vive en la parada; al abrir vuelve al encabezado
    b.addEventListener('click',()=>{ abierto=true; pag.forEach(p=>p.classList.remove('rc-plegada')); if(sm) sm.classList.remove('rc-fuera'); b.remove(); tramos(ruta); apilar(); });
    ruta.prepend(b);
  }
  // la línea: cada parada a la vista sabe el radio de su marca (--r) y el de la que sigue (--rn); la última no lleva tramo. --i y --n reparten el movimiento
  function tramos(ruta){
    const L=qa('.rc-parada:not(.rc-plegada)',ruta), r=p=>p.classList.contains('rc-dia')?2:p.classList.contains('rc-va')?13:q('.rc-ok',p)?8:6;
    const arr=ruta.classList.contains('rc-arriba')?1:0;   // «desde arriba»: otro tramo antes, el de la franja
    const sigue=(ruta.classList.contains('rc-sigue')?1:0)+arr;  // «sigue»: un tramo más, el que entra desde arriba (viene de la franja)
    ruta.style.setProperty('--n',Math.max(1,L.length-1+sigue)); ruta.style.setProperty('--r0',(L[0]?r(L[0]):6)+'px'); ruta.style.setProperty('--i0',arr);
    L.forEach((p,i)=>{ p.style.setProperty('--i',i+sigue); p.style.setProperty('--r',r(p)+'px'); p.style.setProperty('--rn',(L[i+1]?r(L[i+1]):6)+'px'); p.classList.toggle('rc-ultima',i===L.length-1); });
  }
  // un nombre con una palabra más ancha que su columna, o de más de 3 renglones: el monto baja a su renglón (no se parte la palabra)
  function apilar(){ qa('#view .rc-ruta .rc-parada').forEach(p=>{ p.classList.remove('rc-apilada'); const n=q('.rc-nombre',p)||q('.eyebrow',p); if(n&&(n.scrollWidth>n.clientWidth+1||n.getBoundingClientRect().height>3*24+1)) p.classList.add('rc-apilada'); }); }
  // Ya venía así en la v8 de hoy: a 320 px, con un monto de diez cifras, el rótulo de la fila queda en una columna de una letra de ancho
  // («H / A / S / T / A…», la fila mide más de 400 px). En las dos propuestas, si el rótulo pasa de 3 renglones el número baja a su renglón.
  function apilarFilas(){ qa('#view #hoyCajitas>.cajita').forEach(c=>{ c.classList.remove('rc-fila-apilada'); const e=q('.eyebrow',c); if(e&&q('.num',c)&&e.getBoundingClientRect().height>3*16+1) c.classList.add('rc-fila-apilada'); }); }
  const esCamino=()=>H.dataset.reac==='mes-en-el-camino'||H.dataset.reac==='camino-desde-arriba';
  const ajustar=()=>{ if(!H.dataset.reac) return; apilarFilas(); if(esCamino()){ apilar(); medirArriba(); } };
  addEventListener('resize',ajustar);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(ajustar);

  function run(){
    const modo=H.dataset.reac, v=q('#view'), t0=typeof tab!=='undefined'?tab:null;
    const enHoy=t0==='today'&&v&&q('.cr-franja',v)&&!q(':scope>section.onb,:scope>section.wiz',v);
    if(modo&&enHoy){ try{ if(modo==='hoy-ordenado') ordenado(v); else if(esCamino()) camino(v); apilarFilas(); if(modo==='camino-desde-arriba') medirArriba(); }catch(e){ setTimeout(()=>{ throw e; }); } }
    if(t0!=='today') abierto=false;
    if(q('#hoyCajitas',v||document)||t0!=='today') tabAntes=t0;
  }
  (window.__v8runs=window.__v8runs||[]).push(run);
  new MutationObserver(()=>{ const c=q('#view #hoyCajitas'); if(c&&!c.dataset.rc&&H.dataset.reac) run(); }).observe(document.body,{childList:true,subtree:true});
  new MutationObserver(()=>{ if(typeof render==='function') render(); }).observe(H,{attributes:true,attributeFilter:['data-reac','data-reac-plegar','data-reac-paradas']});
  run();
})();
