/* Tanda 5 · reacomodo de «Progreso» · maqueta (14 nov 2026). Se inyecta encima de la v8 real. No escribe cifras ni fechas:
   mueve nodos que la app ya dibujó o pinta filas con las mismas funciones que usan sus hojas (payRow, fmtLong, money, stickerFR).
   <html data-reac="lo-que-llevas">    → «Lo que llevás» (ordenada)
   <html data-reac="camino-recorrido"> → «El camino recorrido» (arriesgada)
        data-reac-resto="otras"        → variante por votar: «Ver las otras {n}» abre el resto de las paradas ahí mismo
   <html data-reac="todo-un-camino">   → «Todo un camino» (la atrevida, ronda 3): UN bloque, un camino con «Hoy» en medio: lo hecho arriba, lo que falta abajo, la casa al final
        data-reac-futuro="lista"       → la versión simple: sin línea; los totales, «Tu lista» tal como está hoy y lo último anotado
   <html data-reac-lista="queda">      → variante por votar (las dos propuestas): «Tu lista» se queda en Progreso, al final, tal como está hoy
   Sin data-reac: la v8 de hoy, intacta.
   Frases que pone: todas del diccionario (t()). «Ver las otras {n}» es la aprobada para Deudas (PASE fila 31), todavía no está en I18N. */
(function(){
  const H=document.documentElement, VISIBLES=5;
  const q=(s,r)=>(r||document).querySelector(s), qa=(s,r)=>[...(r||document).querySelectorAll(s)];
  const el=(tag,cls)=>{ const e=document.createElement(tag); if(cls) e.className=cls; return e; };
  // sale de la vista y sigue en la página (lo que sea botón, además, sale del orden del teclado y del lector de pantalla)
  const fuera=n=>{ if(!n) return; n.classList.add('rp-fuera'); n.setAttribute('aria-hidden','true'); (n.matches('button')?[n]:qa('button',n)).forEach(b=>b.tabIndex=-1); };
  let tabAntes=null, abierto=false;

  // el sticker con el marcado del álbum (achievementsHTML): la cajita y el arte que la app ya trae (stickerFR), con el mismo giro
  const slot=a=>`<span class="ach-slot on rp-slot"><span class="ach-stk" style="--r:${((a.i*37)%13)-6}deg">${stickerFR(a,a.i,'rp')}</span></span>`;

  // lo común: «Tu lista» sale (es el camino de Deudas) y «Agregué» y «Usé» salen del bloque (quedan en «Anotar», que los toca aquí mismo)
  function comun(hoja){
    const tl=q('#tuLista',hoja);
    if(tl&&H.dataset.reacLista==='queda') hoja.appendChild(tl); // variante: se queda, al final de la hoja
    else if(tl){ fuera(tl); tl.dataset.rpEra='tuLista'; tl.removeAttribute('id'); } // sin id: el recorrido de Progreso ya no la ilumina (como cuando no hay deudas)
    fuera(q('#fundBtns',hoja));
  }
  // «Tus logros · 8 de 26» con los últimos tres stickers ganados (achEarnedOrder: el orden en que se ganaron; el más nuevo primero).
  // En el camino, un sticker que ya va en una parada a la vista no se repite en la cabeza (yaPuestos)
  function logros(hoja,yaPuestos){
    const sc=q('#stkCard',hoja), d=sc&&q('.door[data-action=album]',sc); if(!d) return null;
    const ult=achEarnedOrder().filter(a=>!(yaPuestos&&yaPuestos.has(a.id))).slice(-3).reverse();
    if(ult.length){ const tira=el('span','rp-tira'); tira.setAttribute('aria-hidden','true'); tira.innerHTML=ult.map(slot).join(''); d.appendChild(tira); }
    return sc;
  }

  // ===================== «Lo que llevás» =====================
  function ordenada(hoja){
    comun(hoja);
    const sc=logros(hoja), ic=q('#intCard',hoja), fp=q('#fundProg',hoja), pr=q('#paysRow',hoja);
    if(sc){ sc.classList.add('card','rp-logros'); hoja.prepend(sc); }                 // 1 · logros arriba, como bloque
    if(pr&&ic) ic.appendChild(pr);                                                     // 2 · «Historial de pagos», última fila de «Tus intereses»
    if(fp&&ic) ic.after(fp);                                                           // 3 · el ahorro al final
    // el ahorro queda con UNA entrada debajo de «Siguiente paso»: «Entradas y salidas». «¿Querés ahorrar? Acá te ayudo» pasa a la hoja
    // «Siguiente paso» (hojaSig). Si no hay «Entradas y salidas» (ahorro en ₡0 y nada anotado) o no hay «Siguiente paso» (sin lo básico), se queda donde está
    const fl=q('#flOpen',hoja), sn=q('#savNext',hoja), cd=q('#cahDoor',hoja);
    if(fl&&sn&&cd) fuera(cd);
  }
  // la hoja «Siguiente paso» lleva al final la fila «¿Querés ahorrar? Acá te ayudo»: cierra la hoja del todo y toca la fila de siempre (como «Anotar»)
  function hojaSig(){
    if((H.dataset.reac!=='lo-que-llevas'&&H.dataset.reac!=='todo-un-camino')||typeof sheetOpen!=='function'||!sheetOpen()) return;
    const b=q('#sheetBody'); if(!b||typeof SHCUR==='undefined'||!SHCUR||SHCUR.k!=='savnext'||q('.rp-cah',b)) return;
    if(!q('#view #cahDoor.rp-fuera')) return;
    const d=el('button','rp-cah'); d.type='button'; const l=el('span','dl'); l.textContent=t('cah_h'); const c=el('span','chev'); c.setAttribute('aria-hidden','true'); c.textContent='›'; d.append(l,c);
    d.addEventListener('click',async()=>{ closeSheet(true); await new Promise(r=>setTimeout(r,260)); const x=q('#view #cahDoor'); if(x) x.click(); });
    b.appendChild(d);
  }

  // ===================== «El camino recorrido» =====================
  function punto(btn,c){ const p=el('i','rp-punto'); p.setAttribute('aria-hidden','true'); if(c) p.style.setProperty('--rp-c',c); btn.prepend(p); }
  function camino(hoja){
    comun(hoja);
    const ic=q('#intCard',hoja), fp=q('#fundProg',hoja), pr=q('#paysRow',hoja), fl=q('#flOpen',hoja);
    const sec=el('section','card rp-camino'); sec.id='rpCamino';
    const ruta=el('div','rp-ruta'); sec.appendChild(ruta);
    // las paradas: los pagos (paysSorted y payRow, lo mismo que la hoja «Historial de pagos») y las entradas y salidas del ahorro
    // (fundLog, con el orden y el texto de la hoja «Entradas y salidas»), juntas por fecha, la más nueva arriba. El mismo día: primero los pagos
    const PH=payHours(), AL=achievements(), tiene=new Set(AL.filter(a=>a.ok).map(a=>a.id));
    const pagos=paysSorted().map(p=>({k:'p',f:String(p.date),r:p}));
    const mov=fundLog().map((x,i)=>({x,i})).sort((a,b)=>b.x.date.localeCompare(a.x.date)||b.i-a.i).map(o=>({k:'a',f:String(o.x.date),r:o.x}));
    const todo=[...pagos,...mov].map((o,i)=>({o,i})).sort((a,b)=>b.o.f.localeCompare(a.o.f)||a.i-b.i).map(z=>z.o);
    const plegar=todo.length>VISIBLES&&!(H.dataset.reacResto==='otras'&&abierto);
    todo.forEach((o,k)=>{
      const c=el('div','rp-parada'); c.style.setProperty('--i',k+1);
      if(o.k==='p'){ c.innerHTML=payRow(o.r,PH); const d=S.debts.find(z=>z.id===o.r.debt); punto(c.firstElementChild,d?ringColor(d):'var(--cr-muted)'); }
      else { const x=o.r, mas=x.amount>=0;
        c.innerHTML=`<button class="row-btn" data-action="fund-log"><div class="name">${t(mas?'sav_add':'sav_use')}<small>${fmtLong(x.date)}</small></div><div class="amt">${mas?'+':'−'}${money(Math.abs(x.amount))}</div><span class="chev">›</span></button>`;
        c.classList.add(mas?'rp-entra':'rp-sale'); punto(c.firstElementChild,mas?'var(--cr-green)':'var(--cr-muted)'); }
      // el sticker que trajo esta parada: lo guarda la app en el pago o en la entrada (.gave), y solo si sigue ganado
      const g=(Array.isArray(o.r.gave)?o.r.gave:[]).filter(id=>tiene.has(id));
      if(g.length){ const w=el('div','rp-gano'); w.innerHTML=g.map(id=>{ const a=AL.find(z=>z.id===id), n=t('ach_'+id);
        return `<button type="button" class="rp-stk" data-action="stk-zoom" data-id="${esc(id)}" aria-label="${esc(t('ach_zoom_aria',{name:n}))}">${slot(a)}<span class="rp-stk-n" aria-hidden="true">${esc(n)}</span></button>`; }).join(''); c.appendChild(w); }
      if(plegar&&k>=VISIBLES) c.classList.add('rp-plegada');
      ruta.appendChild(c);
    });
    // la cabeza: «Tus logros · 8 de 26» y los últimos stickers (sin fecha: la app guarda el orden en que se ganaron, no el día)
    const puestos=new Set(qa('.rp-parada:not(.rp-plegada) .rp-stk',ruta).map(b=>b.dataset.id));
    const sc=logros(hoja,puestos);
    if(sc){ const c=el('div','rp-parada rp-cabeza'); c.style.setProperty('--i',0); punto(q('.door',sc)); c.appendChild(sc); ruta.prepend(c); }
    const ocultas=plegar?todo.length-VISIBLES:0, vis=qa('.rp-parada:not(.rp-plegada)',ruta);
    ruta.style.setProperty('--n',Math.max(1,vis.length));
    const ult=vis[vis.length-1]; if(ult) ult.classList.add(ocultas?'rp-sigue':'rp-ultima');
    // sin ningún pago ni movimiento: la frase que ya trae el diccionario (history_empty; hoy no sale en ninguna pantalla)
    if(!todo.length){ const p=el('p','rp-vacio'); p.textContent=t('history_empty'); sec.appendChild(p); }
    // lo demás: por defecto, tres puntos y las dos puertas de hoy («Historial de pagos · N», «Entradas y salidas · N»), que abren las hojas enteras.
    // Variante: «Ver las otras {n}» abre el resto ahí mismo, y las dos puertas quedan debajo (los totales y «Deshacer» viven en esas hojas)
    const pie=el('div','rp-pie');
    if(ocultas&&H.dataset.reacResto==='otras'){
      const b=el('button','rp-pliegue'); b.type='button';
      const pts=el('i','rp-puntos'); pts.setAttribute('aria-hidden','true'); const tx=el('span'); tx.textContent=(S.lang==='en'?'See the other {n}':'Ver las otras {n}').replace('{n}',ocultas);
      const ch=el('i','rp-abajo'); ch.setAttribute('aria-hidden','true'); b.append(pts,tx,ch);
      b.addEventListener('click',()=>{ abierto=true; qa('.rp-plegada',ruta).forEach(f=>f.classList.remove('rp-plegada')); if(ult) ult.classList.remove('rp-sigue'); const v2=qa('.rp-parada',ruta), u2=v2[v2.length-1]; if(u2) u2.classList.add('rp-ultima'); b.remove(); pie.classList.add('rp-raya'); apilar(); });
      ruta.appendChild(b);
    } else if(ocultas) pie.classList.add('rp-mas');
    if(pr) pie.appendChild(pr);
    if(fl) pie.appendChild(fl);
    if(pie.children.length){ if(!ocultas&&todo.length) pie.classList.add('rp-raya'); sec.appendChild(pie); }
    hoja.prepend(sec);
    if(fp&&ic) ic.after(fp);
    apilar();
    if(tabAntes!=='progress') ruta.classList.add('rp-anima'); // solo al entrar a la pestaña
  }

  // ===================== «Todo un camino» (data-reac=todo-un-camino) · ronda 3 =====================
  // La pestaña entera es UN bloque y un solo camino, de arriba hacia abajo, como «El camino a casa» de Deudas:
  //   lo hecho (los últimos T_VIS pagos y movimientos del ahorro, el más viejo arriba) · la marca «Hoy» con lo que tenés hoy (tus intereses, tu ahorro,
  //   tus logros) · lo que falta (las deudas de «Tu lista», en su orden, con su fecha; línea punteada) · la casa («Terminás todo en unos N meses.»).
  // Cada fila de lo hecho dice qué fue y cuándo, con frases del diccionario: «Pagado» (paid_done) y la fecha entera (dateWords, la de la hoja
  // «Historial de pagos»); «Agregué a mi ahorro» y «Usé mi ahorro» (sh_fund_add, sh_fund_use, las de «Anotar»). Las horas de cada pago quedan en su hoja.
  // Formas: punto lleno = hecho · aro hueco = falta · pastilla = hoy · la casa = el final. Los totales no llevan punto (no son un suceso).
  // No hay movimiento propio: la línea está puesta desde el primer cuadro.
  // data-reac-futuro="lista": la versión simple. Sin línea ni «Hoy»: los totales, «Tu lista» tal como está hoy (el nodo de la app) y lo último anotado.
  const T_VIS=3;
  const sp=(cls,txt)=>{ const s=el('span',cls); s.textContent=txt; return s; };
  const flecha=()=>{ const c=el('span','chev'); c.setAttribute('aria-hidden','true'); c.textContent='›'; return c; };
  const marca=(cls,c)=>{ const p=el('i',cls); p.setAttribute('aria-hidden','true'); if(c) p.style.setProperty('--rt-c',c); return p; };
  const tx=(s,r)=>{ const e=q(s,r); return e?e.textContent.replace(/\s+/g,' ').trim():''; };
  // un nodo de la app que sale de la vista: además de esconderse, sus botones dejan de responder a data-action (no queda una puerta escondida con el mismo nombre)
  const apaga=n=>{ if(!n) return; fuera(n); (n.matches('[data-action]')?[n]:[]).concat(qa('[data-action]',n)).forEach(b=>{ if(b.id==='cahDoor') return; b.dataset.rpAct=b.dataset.action; b.removeAttribute('data-action'); }); };
  // una fila de lo hecho: punto · nombre · cifra · flecha, y debajo qué fue y cuándo
  function hecha(o,PH){ const c=el('div','rt-parada rt-hecha'); c.dataset.f=o.f; let col;
    if(o.k==='p'){ c.innerHTML=payRow(o.r,PH); const d=S.debts.find(z=>z.id===o.r.debt); col=d?ringColor(d):'var(--cr-muted)'; c.classList.add('rt-pago'); }
    else { const x=o.r, mas=x.amount>=0;
      c.innerHTML=`<button class="row-btn" data-action="fund-log"><div class="name">${t(mas?'sh_fund_add':'sh_fund_use')}<small>${dateWords(x.date)}</small></div><div class="amt">${mas?'+':'−'}${money(Math.abs(x.amount))}</div><span class="chev">›</span></button>`;
      col=mas?'var(--cr-green)':'var(--cr-muted)'; c.classList.add(mas?'rt-entra':'rt-sale'); }
    const rb=c.firstElementChild, nm=q('.name',rb), sm=q('small',nm), am=q('.amt',rb), ch=q('.chev',rb);
    const n=el('span','rt-n'); [...nm.childNodes].filter(z=>z!==sm).forEach(z=>n.appendChild(z)); nm.prepend(n);
    if(sm){ const f=el('span','rt-fecha'), w=el('span','rt-cdi'); [...sm.childNodes].forEach(z=>f.appendChild(z)); if(o.k==='p') w.appendChild(sp('rt-ok',t('paid_done'))); w.appendChild(f); sm.appendChild(w); sm.classList.add('rt-cuando'); rb.appendChild(sm); }
    const hs=am&&q('small',am); if(hs) hs.remove(); // las horas del pago se quedan en la hoja de su deuda
    if(ch) ch.setAttribute('aria-hidden','true');
    rb.prepend(marca('rt-punto',col)); return c; }
  // «Terminás todo en unos N meses.»: la misma cuenta y las mismas condiciones con que la escribe Deudas (vDebts: P.ok, lo de más ≥ 0, el pago cubre los intereses)
  function finPlan(){ const P=plan(), live=S.debts.filter(d=>d.balance>.005).length, extra=S.budget-mins(), under=S.debts.some(d=>d.balance>.005)&&S.budget<=monthCost();
    if(!(P.ok&&extra>=0&&!under&&live>0)) return ''; const Q=planEndQ(S.debts,S.budget,S.method,P,monthPayments()), n=calN(Q.m,Q.sh);
    return t(n===0?'plan_end_now':n===1?'plan_end_one':'plan_end_about',{n}); }
  function total(idn,act){ const b=el('button','rt-total'); b.type='button'; b.id=idn; b.dataset.action=act; return b; }
  function todo(hoja){
    const simple=H.dataset.reacFuturo==='lista';
    const tl=q('#tuLista',hoja), ic=q('#intCard',hoja), fp=q('#fundProg',hoja), pr=q('#paysRow',hoja);
    fuera(q('#fundBtns',hoja));
    const sec=el('section','card rt-todo'+(simple?' rt-simple':'')); sec.id='rpCamino';
    const ruta=el('div','rt-ruta'); sec.appendChild(ruta);
    // ---- lo hecho: paysSorted y fundLog (los datos de las hojas «Historial de pagos» y «Entradas y salidas»), juntos por fecha; a la vista, los últimos T_VIS
    const PH=payHours();
    const pagos=paysSorted().map(p=>({k:'p',f:String(p.date),r:p}));
    const mov=fundLog().map((x,i)=>({x,i})).sort((a,b)=>b.x.date.localeCompare(a.x.date)||b.i-a.i).map(o=>({k:'a',f:String(o.x.date),r:o.x}));
    const lista=[...pagos,...mov].map((o,i)=>({o,i})).sort((a,b)=>b.o.f.localeCompare(a.o.f)||a.i-b.i).map(z=>z.o);
    const vis=lista.slice(0,T_VIS); if(!simple) vis.reverse(); // en el camino el tiempo baja: la más vieja arriba y la más nueva pegada a «Hoy»
    const hechas=vis.map(o=>hecha(o,PH));
    // ---- hoy: lo que tenés hoy. Cada total es UN botón entero (rótulo, cifra, línea chica y lo que mira hacia adelante); los nodos de la app salen
    const hoy=el('div','rt-hoy'); if(!simple){ const p=el('p','rt-pill'); p.textContent=t('tab_today'); hoy.appendChild(p); }
    const grupo=el('div','rt-grupo'); hoy.appendChild(grupo);
    if(ic){ const b=total('intCard','intereses'); b.append(sp('eyebrow',tx('.eyebrow',ic)),sp('rt-big',tx('.big',ic)),sp('rt-sub',tx('.hint',ic)));
      const rw=q('.runway',ic); if(rw){ const st=q('strong',rw); if(st) rw.insertBefore(document.createTextNode(' '),st); b.appendChild(rw); } // «Con tu plan te ahorrás ₡…»: el nodo de la app, dentro del botón
      b.appendChild(flecha()); apaga(ic); ic.dataset.rpEra='intCard'; ic.removeAttribute('id'); grupo.appendChild(b); }
    if(fp){ const ft=q('#fundTop',fp), sn=q('#savNext',fp), cd=q('#cahDoor',fp), fl=q('#flOpen',fp);
      const g=el('div','rt-ahorro'); g.id='fundProg';
      // la parada del ahorro abre «Entradas y salidas» (su «Tenés hoy» es la cifra de la parada); sin nada anotado ni saldo, «¿Querés ahorrar? Acá te ayudo» (trae «Agregué»)
      const b=total('fundTop',fl?'fund-log':'ahorrar'); b.append(sp('eyebrow',tx('.eyebrow',ft)),sp('rt-big',tx('.big',ft)),sp('rt-sub',tx('p.money',ft)));
      qa('.fundbar,.fundmarks',ft).forEach(n=>b.appendChild(n)); b.appendChild(flecha()); g.appendChild(b);
      qa('p.body,button[data-action=ess]',ft).forEach(n=>g.appendChild(n)); // sin lo básico: la frase y «Anotar lo básico» de hoy
      if(sn) g.appendChild(sn);                                             // «Siguiente paso · faltan ₡…»: el nodo de la app, a un toque
      if(cd&&fl&&!sn) g.appendChild(cd);                                    // «¿Querés ahorrar?» se queda solo si no hay otra entrada a su hoja
      else if(cd) fuera(cd);                                                // si no, pasa a la hoja «Siguiente paso» (hojaSig) o la abre la parada misma
      fp.dataset.rpEra='fundProg'; fp.removeAttribute('id'); if(ft) ft.removeAttribute('id'); apaga(fp); grupo.appendChild(g); }
    // «Tus logros · 8 de 26» con los tres últimos stickers ganados (achEarnedOrder: el orden en que se ganaron), más chicos; el botón entero abre el álbum
    const sc=logros(hoja); if(sc){ sc.classList.add('rt-logros'); grupo.appendChild(sc); }
    // ---- lo que falta: las deudas de «Tu lista» (tlData, tlIn y monthShort: las funciones de la app), en su orden, y la casa
    const T=typeof tlData==='function'?tlData():null, fut=el('div','rt-futuro'); let casa=null, tach=null;
    if(T&&!simple){
      const k=T.paid.length;
      if(k){ const tmp=el('div'); tmp.innerHTML=tlCardHTML(); tach=el('div','rt-tach'); const cn=q('.tl-count',tmp), dn=q('.tl-done',tmp); if(cn) tach.appendChild(cn); if(dn) tach.appendChild(dn); }
      T.live.forEach((x,j)=>{ const c=el('div','rt-parada rt-falta'+(j?'':' rt-prox')), nm=el('div','name');
        if(!j) nm.appendChild(sp('eyebrow',t('tl_next'))); nm.appendChild(sp('rt-n',x.d.name));
        if(x.m>0){ const sm=el('small','rt-cuando'), w=el('span','rt-cdi'), b=el('b'); b.textContent=tlIn(x.left); w.append(b,sp('rt-mo',monthShort(x.m,x.sh))); sm.appendChild(w); nm.appendChild(sm); }
        c.append(marca('rt-punto rt-hueco',x.c),nm); fut.appendChild(c); });
      const frase=T.live.length?finPlan():'';
      if(frase||(!T.live.length&&k)){ casa=el('div','rt-parada rt-fin'); const w=el('div','name'); casa.append(marca('rt-marca'),w);
        if(frase){ const p=el('p','rt-fin-t'); p.textContent=frase; w.appendChild(p); } else { w.appendChild(tach); tach=null; } // todo pagado: «Ya se fueron 3 de 3» y las tachadas, junto a la casa
        fut.appendChild(casa); }
      if(tach) grupo.appendChild(tach); // con algunas ya pagadas: la cuenta y las tachadas, en lo de hoy
      if(tl){ fuera(tl); tl.dataset.rpEra='tuLista'; tl.removeAttribute('id'); } if(fut.children.length) fut.id='tuLista'; // el paso «Tu lista» del recorrido ilumina lo que falta
    }
    if(simple&&tl){ tl.classList.add('rt-lista'); grupo.insertBefore(tl,sc||null); }
    // ---- la puerta a todo lo anotado: «Historial de pagos · N» (el nodo de la app), con los tres puntos dentro del botón
    const puerta=pr?el('div','rt-parada rt-puerta'):null; if(puerta){ puerta.appendChild(pr); const d=q('.door',pr); if(d) d.prepend(marca('rt-puntos')); }
    const vacio=lista.length?null:el('p','rt-vacio'); if(vacio) vacio.textContent=t('history_empty');
    // ---- el orden
    const orden=simple?[hoy,...hechas,vacio,puerta]:[puerta,...hechas,vacio,hoy,fut.children.length?fut:null];
    orden.filter(Boolean).forEach(n=>ruta.appendChild(n));
    if(!simple){ // la línea: un tramo por parada, del final de su marca al principio de la que sigue. Entera hasta «Hoy»; punteada lo que falta
      const INI=n=>n.matches('.rt-puerta')?14:n.matches('.rt-hoy')?8:n.matches('.rt-prox')?36:n.matches('.rt-fin')?12:18;
      const P=[puerta,...hechas,hoy,...fut.children].filter(Boolean);
      P.forEach((n,i)=>{ const sig=P[i+1]; if(sig) n.style.setProperty('--np',INI(sig)+'px'); else n.classList.add('rt-ultima'); });
      [puerta,...hechas].filter(Boolean).forEach(n=>n.classList.add('rt-pasado'));
      if(T&&!T.live.length) hoy.classList.add('rt-pasado'); // todo pagado: de «Hoy» a la casa ya está caminado
    }
    hoja.prepend(sec);
    apilaT();
  }
  // una sola regla por pantalla: si el nombre de alguna fila de lo hecho no cabe al lado de su cifra (una palabra más ancha que la columna, o más de 2 renglones),
  // la cifra baja en TODAS las filas de lo hecho
  function apilaT(){ const r=q('#view .rt-ruta'); if(!r) return; r.classList.remove('rt-apila');
    qa('.rt-big',r).forEach(b=>{ b.classList.remove('rt-big-ch'); if(b.scrollWidth>b.clientWidth+1) b.classList.add('rt-big-ch'); }); // una cifra de 10 dígitos a 320: baja a 22 px antes que cortarse
    if(qa('.rt-hecha .rt-n',r).some(n=>n.checkVisibility()&&(n.scrollWidth>n.clientWidth+1||n.getBoundingClientRect().height>2*24+1))) r.classList.add('rt-apila'); }
  addEventListener('resize',()=>{ if(H.dataset.reac==='todo-un-camino') apilaT(); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{ if(H.dataset.reac==='todo-un-camino') apilaT(); });
  // un nombre con una palabra más ancha que su columna, o de más de 3 renglones: la cifra baja (no se parte la palabra)
  function apilar(){ qa('#view .rp-ruta .row-btn').forEach(rb=>{ rb.classList.remove('rp-apilada'); const n=q('.name',rb); if(!n||!rb.checkVisibility()) return;
    if(n.scrollWidth>n.clientWidth+1||qa('.rp-lab',n).some(l=>l.scrollWidth>n.clientWidth+1||l.getBoundingClientRect().height>24+1)||n.getBoundingClientRect().height>3*24+20+1) rb.classList.add('rp-apilada'); }); }
  addEventListener('resize',()=>{ if(H.dataset.reac==='camino-recorrido'||H.dataset.reac==='todo-un-camino') apilar(); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(()=>{ if(H.dataset.reac==='camino-recorrido'||H.dataset.reac==='todo-un-camino') apilar(); });

  function run(){
    const modo=H.dataset.reac, t0=typeof tab!=='undefined'?tab:null, hoja=q('#view .cr-hoja');
    if(hoja&&t0==='progress'&&q('#view #jarHero')&&!hoja.dataset.rp&&(modo==='lo-que-llevas'||modo==='camino-recorrido'||modo==='todo-un-camino')){
      hoja.dataset.rp=modo;
      try{ if(modo==='lo-que-llevas') ordenada(hoja); else if(modo==='todo-un-camino') todo(hoja); else camino(hoja); }catch(e){ setTimeout(()=>{ throw e; }); }
    }
    if(t0!=='progress') abierto=false;
    tabAntes=t0;
  }
  (window.__v8runs=window.__v8runs||[]).push(run);
  new MutationObserver(()=>{ const hj=q('#view .cr-hoja'); if(hj&&!hj.dataset.rp&&H.dataset.reac) run(); hojaSig(); }).observe(document.body,{childList:true,subtree:true});
  new MutationObserver(()=>{ if(typeof render==='function') render(); }).observe(H,{attributes:true,attributeFilter:['data-reac','data-reac-resto','data-reac-lista','data-reac-futuro']});
  run();
})();
