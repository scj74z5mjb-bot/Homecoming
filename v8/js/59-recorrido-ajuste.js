/* spec 6v8.29 (fila 39, voto a; Wil 16 nov 23:06:29Z): el ajuste del marco y la tarjeta del recorrido. Copiado de la maqueta de Diseño
   (semana-16nov/recorrido/maqueta/ajuste.js, 16 nov), con tres cambios: no se inyecta (es una capa), la regla del globo sale (la capa 58 lo quita
   siempre, voto b) y window.__v8Rec39 = false la apaga. Las 8 reglas:
     1. el marco queda a 8 px o más de los bordes de la pantalla;
     2. la tarjeta va a 12 px del marco (antes 10); a 8 px solo cuando dos tarjetas de la página están tan cerca que una franja de 12 dejaría asomando
        el borde de la vecina;
     3. el marco no deja asomando el borde de una tarjeta: una fila pegada al borde de su tarjeta hace que el marco abrace ese borde (con el ancho de la
        tarjeta); una fila del medio, por su tinta (9 px); lo que va de borde a borde (la franja), por lo que tiene adentro;
     4. si lo iluminado no cabe, el corte cae entre dos filas enteras;
     5. en un paso de la barra el marco va ceñido al botón, a 8 px o más de la palabra vecina, sin pisar la píldora de la pestaña marcada;
     6. (el globo: capa 58);
     7. la tarjeta queda a 4 px o más de la barra;
     8. si lo iluminado cabe entero con el marco más ceñido (hasta 2 px), no se corta;
     9. (arreglo del 17 nov) el marco y la tarjeta quedan debajo de la barra de estado del iPhone, y el marco a 8 px o más de ella. El alto de la barra
        sale de la variable --rec39-barra (55-recorrido.css; vale env(safe-area-inset-top,0px)) y se suma en tres lugares: al tope de la tarjeta (top0),
        al lugar a donde viaja la página y al borde de arriba del marco. No comprobado en iPhone: en las pruebas la barra es simulada;
     10. (arreglo del 17 nov) un paso puede decir qué parte suya no se puede cortar (keep, un selector; lo pone la capa 58). Si lo iluminado no cabe y
        esa parte está al final, la página viaja hasta dejar el final de lo iluminado sobre la tarjeta y el marco se corta por ARRIBA, entre dos filas
        enteras (la regla 4 al revés). Si la parte no cabe ni así, el paso se corta por abajo, como siempre. El corte nunca sube el marco sobre el aire del
        encabezado (6p.1 c: 48 px en la app instalada o con barra de estado) ni deja asomando el borde de la tarjeta (regla 3). El paso también puede
        decir cuál es su monto (monto): el corte lo deja adentro cuando cabe, y la tarjeta pasa a la compacta si la de siempre no deja lo iluminado entero
        debajo del aire (Wil, 17 nov 20:33:57Z: el monto no queda fuera del marco).
   Envuelve tourGeo y tourLay de la base (regla: solo v8/) y vuelve a llamar a tourFrame con la caja nueva. Cuando la página viaja más de 40 px, el
   marco del viaje es el de la app y al llegar pasa al ajustado: con «Siguiente» el viaje va apagado (6l T5, E02), así que no se ve.
   Al abrir con «?» desde otro punto de la página el marco sí se ve subir: va en la página y lleva la caja ajustada desde el primer cuadro (tourtest, tarrito).
   Las pruebas apagan una regla a la vez con <html data-rec39off="borde|corte|barra|asoma|globo|iphone|parte|aire|pegada|monto|compacta|cenido"> (pruebas/v8/rec39/auditar.cjs, SAB=). Sin colores nuevos. */
(function(){
  if(typeof tourGeo!=='function'||typeof tourLay!=='function'||typeof tourFrame!=='function'||typeof tourRect!=='function') return;
  const on=()=>window.__v8Rec39!==false;
  const $i=id=>document.getElementById(id), GAP=12, PAD=9, MIN=8, MINCAJA=50, MONTO=4;
  const apagado=()=>document.documentElement.dataset.rec39off||'';   // para las pruebas: apaga UN arreglo y se ve fallar su regla (auditar.cjs, SAB=)
  const vis=e=>!!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';
  // regla 9 · el alto de la barra de estado del iPhone, en px: lo que mide una sonda con height:var(--rec39-barra) (55-recorrido.css). Se mide un elemento
  // y no se lee la variable: así env() llega resuelto en cualquier navegador, y una prueba cambia la variable (:root{--rec39-barra:62px})
  let sonda=null;
  const barra=()=>{ if(apagado()==='iphone') return 0; try{ if(!sonda||!sonda.isConnected){ sonda=document.createElement('i'); sonda.className='rec39-sonda'; sonda.setAttribute('aria-hidden','true'); document.body.appendChild(sonda); }
    return Math.max(0,Math.round(sonda.getBoundingClientRect().height))||0; }catch(e){ return 0; } };
  const alfa=c=>{ const m=/rgba?\(([^)]+)\)/.exec(c||''); if(!m) return 0; const p=m[1].split(',').map(parseFloat); return p.length>3?p[3]:1; };
  const conCaja=e=>{ const s=getComputedStyle(e); return (parseFloat(s.borderTopWidth)>0&&alfa(s.borderTopColor)>.04)||alfa(s.backgroundColor)>.04||s.backgroundImage!=='none'||(s.boxShadow&&s.boxShadow!=='none'); };
  const esTarjeta=e=>{ const s=getComputedStyle(e); return (parseFloat(s.borderTopLeftRadius)||0)>=12&&conCaja(e); };
  const tarjetaDe=el=>{ for(let e=el.parentElement;e&&e.id!=='view'&&e!==document.body;e=e.parentElement) if(esTarjeta(e)) return e; return null; };
  // solo lo que se ve: lo que un overflow esconde no cuenta (los carretes de las cifras llevan números escondidos debajo)
  function clipDe(p){ let q=null; for(let e=p;e&&e!==document.body;e=e.parentElement){ const s=getComputedStyle(e); if(s.overflowY!=='visible'||s.overflowX!=='visible'){ const r=e.getBoundingClientRect(); q=q?[Math.max(q[0],r.left),Math.max(q[1],r.top),Math.min(q[2],r.right),Math.min(q[3],r.bottom)]:[r.left,r.top,r.right,r.bottom]; } } return q; }
  function lineas(raiz,fuera){ const o=[],w=document.createTreeWalker(raiz,NodeFilter.SHOW_TEXT),M=new Map(); for(let n=w.nextNode();n;n=w.nextNode()){ if(!n.nodeValue.trim()) continue; const p=n.parentElement; if(!p||(fuera&&fuera(p))||!vis(p)) continue; if(!M.has(p)) M.set(p,clipDe(p)); const c=M.get(p), g=document.createRange(); g.selectNodeContents(n);
      for(const q of g.getClientRects()){ let l=q.left,t=q.top,r=q.right,b=q.bottom; if(c){ l=Math.max(l,c[0]); t=Math.max(t,c[1]); r=Math.min(r,c[2]); b=Math.min(b,c[3]); } if(r-l>1&&b-t>1) o.push({left:l,top:t,right:r,bottom:b,width:r-l,height:b-t}); } } return o; }
  // la tinta de lo iluminado: sus renglones de texto y sus dibujos, botones y barritas
  function tinta(el){ let t=1e9,b=-1e9,n=0; const mete=q=>{ if(q.width>1&&q.height>1){ t=Math.min(t,q.top); b=Math.max(b,q.bottom); n++; } };
    lineas(el).forEach(mete); el.querySelectorAll('img,svg,canvas,button,input,.btn,.tp-q,.cajita').forEach(e=>{ if(vis(e)) mete(e.getBoundingClientRect()); });
    return n?{top:t,bottom:b}:null; }
  // ¿queda algo a medias en la franja entre el marco y la tarjeta? (lo que no es de lo iluminado)
  function sucio(el,y0,y1,x0,x1){ const v=$i('view'); y0+=.5; y1-=.5; if(y1-y0<1) return false;
    for(const q of lineas(v,p=>el.contains(p))){ if(q.right<x0||q.left>x1) continue; if(Math.min(q.bottom,y1)-Math.max(q.top,y0)>2) return true; }
    for(const e of v.querySelectorAll('*')){ if(e===el||el.contains(e)||!vis(e)) continue; const b=e.getBoundingClientRect(); if(b.width<24||b.height<12||b.right<x0+16||b.left>x1-16||!conCaja(e)) continue; if((b.top>y0&&b.top<y1)||(b.bottom>y0&&b.bottom<y1)) return true; }
    return false; }

  // ---------------------------------------------------------------- la cuenta de la app, con un poco más de aire
  const geo0=tourGeo, lay0=tourLay, frame0=tourFrame;
  // la tarjeta va a 12 px del marco (la app cuenta con 10) y a 8 px o más de la barra (la app la dejaba pisarla 2 px)
  tourGeo=function(){ const g=geo0.apply(this,arguments); if(!on()) return g; const n=document.querySelector('.tabs'); if(n&&g.tbh){ g.bot0=Math.min(g.bot0,n.getBoundingClientRect().top-4)-2; } g.top0=Math.max(g.top0,barra()+MIN)+2; return g; };   // regla 9 (a): con el encabezado fuera de la pantalla, el tope cuenta desde la barra de estado, no desde 0

  // ---------------------------------------------------------------- la caja del marco
  function cajaEntera(el){
    const r=tourRect(el), vw=document.documentElement.clientWidth, t=tinta(el)||r; let x0,x1,y0,y1,modo;
    if(r.width>=vw-2*MIN){ modo='franja'; x0=MIN; x1=vw-MIN; y0=t.top-PAD; y1=t.bottom+PAD; }
    else if(esTarjeta(el)){ modo='tarjeta'; x0=r.left-PAD; x1=r.right+PAD; y0=r.top-PAD; y1=r.bottom+PAD; }
    else{ modo='fila'; x0=r.left-PAD; x1=r.right+PAD; y0=t.top-PAD; y1=t.bottom+PAD; const A=tarjetaDe(el);
      if(A){ const a=A.getBoundingClientRect(); let pegada=false; if(t.top-a.top<=32){ y0=a.top-PAD; pegada=true; } if(a.bottom-t.bottom<=32){ y1=a.bottom+PAD; pegada=true; } if(pegada){ modo='fila-borde'; x0=a.left-PAD; x1=a.right+PAD; } } }
    return {x0,y0,x1,y1,modo}; }
  // las filas enteras de lo iluminado: bandas de tinta [arriba, abajo, es cajita]. Renglones, barritas y dibujos que van a menos de 11 px se cuentan como
  // una sola fila; las cajitas (filas con caja propia, una pegada a la otra) son filas enteras: no se unen entre sí y el corte puede caer en su raya
  function bandas(el,mas){
    const C=[...el.querySelectorAll('.cajita')].filter(vis).map(e=>e.getBoundingClientRect()), enCaja=q=>C.some(b=>q.top>=b.top-1&&q.bottom<=b.bottom+1), R=C.map(b=>[b.top,b.bottom,1]);
    lineas(el).forEach(q=>{ if(!enCaja(q)) R.push([q.top,q.bottom,0]); }); el.querySelectorAll('img,svg,canvas,.tp-q,.btn').forEach(e=>{ if(vis(e)){ const b=e.getBoundingClientRect(); if(b.height>1&&!enCaja(b)) R.push([b.top,b.bottom,0]); } });
    (mas||[]).forEach(b=>{ if(b.height>1&&!enCaja(b)) R.push([b.top,b.bottom,0]); });   // regla 10: lo que no se puede cortar cuenta como filas (una barrita no es tinta para el corte de abajo)
    R.sort((a,b)=>a[0]-b[0]); const B=[]; R.forEach(q=>{ const u=B[B.length-1]; if(u&&!u[2]&&!q[2]&&q[0]-u[1]<11) u[1]=Math.max(u[1],q[1]); else B.push([q[0],q[1],q[2]]); });
    return B; }
  // regla 10 · la parte del paso que no se puede cortar (keep): su caja, en la pantalla de ahora
  function parteDe(el){ const x=typeof tourL==='object'&&tourL?tourL[tourI]:null, s=x&&x.keep; if(!s||apagado()==='parte') return null; let t=1e9,b=-1e9; const R=[];
    try{ el.querySelectorAll(s).forEach(e=>{ if(vis(e)){ const q=e.getBoundingClientRect(); R.push(q); t=Math.min(t,q.top); b=Math.max(b,q.bottom); } }); }catch(e){ return null; }
    if(!(b>t)) return null;
    // el monto del paso (monto, un selector; lo pone la capa 58): m, dónde empieza su tinta; mAnt, dónde termina la tinta que tiene encima
    let m=null, mAnt=-1e9; if(x.monto&&apagado()!=='monto') try{ const e=el.querySelector(x.monto), Lm=e&&vis(e)?lineas(e):[];
      if(Lm.length){ m=Math.min.apply(null,Lm.map(q=>q.top)); lineas(el,p=>e.contains(p)).forEach(q=>{ if(q.bottom<=m+.5) mAnt=Math.max(mAnt,q.bottom); }); } }catch(e){ m=null; }
    return {top:t,bottom:b,R,m,mAnt}; }
  // regla 10 · el corte por arriba (la regla 4 al revés): el marco empieza entre dos filas enteras, a 8 px o más de la tinta que deja adentro y a 3 px o
  // más de la que deja afuera, nunca más arriba que techo, y con la parte que no se puede cortar entera adentro. De los cortes que sirven, el más alto.
  // Regla 3: el corte no deja asomando el borde de arriba de la tarjeta. Una fila pegada a ese borde (a 32 px o menos, la cuenta de cajaEntera) no puede ser
  // la primera de adentro: el marco tendría que abrazar el borde y no cabe. El corte baja a la primera fila que no va pegada
  function corteArriba(el,y0,y1,techo,K){ if(y0>=techo-.5) return y0;   // cabe entero: no se corta
    let mejor=null; const B=bandas(el,K.R), kTop=K.top, A=apagado()==='pegada'?null:(esTarjeta(el)?el:tarjetaDe(el)), aT=A?A.getBoundingClientRect().top:-1e9;
    B.forEach((u,k)=>{ const ant=B[k-1], lim=ant?(u[2]||ant[2]?ant[1]:ant[1]+3):-1e9, c=Math.max(u[0]-PAD,lim,techo);
      if(u[0]-aT>32+.01&&c<=u[0]-(u[2]?0:8)+.01&&c<=kTop-8+.01&&y1-c>=MINCAJA&&(mejor==null||c<mejor)) mejor=c; });
    // el monto adentro (Wil, 17 nov 20:33:57Z): un corte más, justo encima del monto, aunque el rótulo le quede a menos de 11 px (son dos filas enteras
    // que la cuenta de bandas junta). El marco empieza a MONTO px o más de la tinta del monto y a 3 px o más de la tinta que deja afuera
    if(K.m!=null){ const c=Math.max(K.m-PAD,K.mAnt+3,techo); if(K.m-aT>32+.01&&c<=K.m-MONTO+.01&&c<=kTop-8+.01&&y1-c>=MINCAJA&&(mejor==null||c<mejor)) mejor=c; }
    return mejor; }
  function cajaPagina(el,side,corte){
    const vw=document.documentElement.clientWidth; let {x0,y0,x1,y1,modo}=cajaEntera(el), entero=false;
    // el corte de lo que no cabe. Primero: si con el marco más ceñido cabe entero sobre la tarjeta, no se corta.
    // Si no: el corte cae entre dos bandas de tinta (renglones, barritas y dibujos que van a menos de 11 px se cuentan como una sola fila),
    // a 8 px o más de la tinta de arriba y a 3 px o más de la de abajo
    if(side==='tall'&&corte!=null){ let y=corte; if(apagado()!=='corte'){
        const ch=$i('tour').offsetHeight, n=document.querySelector('.tabs'), piso=(n?n.getBoundingClientRect().top:innerHeight)-4-ch-GAP+DY;   // DY: en la pantalla del final
        if(y1-PAD+2<=piso){ y=Math.min(y1,piso); entero=true; }
        else{ const B=bandas(el);
          let mejor=null; const tope=Math.max(corte,piso); B.forEach((u,k)=>{ const sig=B[k+1], lim=sig?(u[2]||sig[2]?sig[0]:sig[0]-3):1e9, c=Math.min(u[1]+PAD,lim,tope); if(c>=u[1]+(u[2]?0:8)-.01&&c-y0>=MINCAJA) mejor=c; }); if(mejor!=null) y=mejor; } }
      y1=Math.min(y1,y); }
    return clamp({x0,y0,x1,y1,modo,entero},vw);
  }
  let DY=0;
  function clamp(F,vw){ let {x0,y0,x1,y1}=F; x0=Math.round(x0); x1=Math.round(x1); y0=Math.round(y0); y1=Math.round(y1);
    if(x1-x0<MINCAJA){ const m=Math.ceil((MINCAJA-(x1-x0))/2); x0-=m; x1+=m; } if(y1-y0<MINCAJA){ const m=Math.ceil((MINCAJA-(y1-y0))/2); y0-=m; y1+=m; }
    if(apagado()!=='borde'){ x0=Math.max(MIN,x0); x1=Math.min(vw-MIN,x1); y0=Math.max(MIN+DY+barra(),y0);   // DY: en un acomodo corto, el borde de arriba de la pantalla del final. Regla 9 (c): debajo de la barra de estado
      // el marco de un paso de la página no baja sobre la barra de abajo: si el abrazo a la tarjeta lo llevaba más allá, llega hasta el borde de la barra
      const n=document.querySelector('.tabs'); if(n&&n.getClientRects().length) y1=Math.max(y0+MINCAJA,Math.min(y1,Math.floor(n.getBoundingClientRect().top)+DY)); }
    return Object.assign(F,{x0,y0,x1,y1}); }
  // en la barra: ceñido al botón, a 8 px o más de la palabra vecina y sin pisar la píldora de la pestaña marcada
  function cajaBarra(el){ const r=el.getBoundingClientRect(), nav=el.closest('.tabs').getBoundingClientRect(), vw=document.documentElement.clientWidth, vh=innerHeight;
    let izq=MIN, der=vw-MIN; if(apagado()!=='barra') [...el.closest('.tabs').querySelectorAll('.tab')].forEach(b=>{ if(b===el) return; const br=b.getBoundingClientRect(), ls=lineas(b), on=b.classList.contains('on');
      ls.forEach(q=>{ if(q.right<=r.left+1) izq=Math.max(izq,q.right+MIN); if(q.left>=r.right-1) der=Math.min(der,q.left-MIN); });
      if(on){ if(br.right<=r.left+1) izq=Math.max(izq,br.right+2); if(br.left>=r.right-1) der=Math.min(der,br.left-2); } });
    let x0=Math.max(r.left-PAD,izq), x1=Math.min(r.right+PAD,der), y0=Math.max(r.top-PAD,nav.top+2), y1=Math.min(r.bottom+PAD,nav.bottom-2,vh-MIN);
    if(apagado()==='barra'){ y0=r.top-PAD; y1=Math.min(vh,r.bottom+PAD); }
    return {x0:Math.round(x0),y0:Math.round(y0),x1:Math.round(x1),y1:Math.round(y1),modo:'barra'}; }

  // ---------------------------------------------------------------- a dónde viaja la página
  // Regla 9 (b): tourFit deja lo iluminado debajo de la barra de estado solo si el relleno del body la trae (6p.1 c). Aquí se asegura: lo iluminado llega
  // a 17 px o más de la barra (8 del marco a la barra y 9 del marco a lo iluminado). Solo cuando la página viaja; si lo iluminado ya se veía, no se mueve.
  // Regla 10: si lo iluminado no cabe y el paso trae keep, la página viaja hasta dejar el final de lo iluminado sobre la tarjeta (CONS lo recuerda para ajusta)
  let CONS=null;
  // regla 10 y 6p.1 c · el aire del encabezado (48 px en la app instalada): cuando la página viaja, lo iluminado queda debajo de ese aire y el marco, PAD más
  // arriba. Es la cuenta de tourFit de la base: el relleno de arriba de .brand-bar (14 px o más) más el relleno del body. Sin barra de estado (inset 0) y sin la app
  // instalada da 14 y no cambia nada. Con barra de estado (inset mayor que 0) la base también deja los 48 px (su línea 43): ahí da 48 más la barra
  const aire=()=>{ if(apagado()==='aire') return 0; const hb=document.querySelector('.brand-bar'); return Math.max(14,hb?parseFloat(getComputedStyle(hb).paddingTop)||0:0)+(parseFloat(getComputedStyle(document.body).paddingTop)||0); };
  // regla 10 y 6l G · la tarjeta compacta. La base la pone cuando la de siempre no cabe con lo iluminado entero, pero su cuenta no sabe del aire del
  // encabezado ni de la barra de estado. En un paso con keep se cuenta otra vez con ese techo: si la tarjeta de siempre no deja lo iluminado entero
  // debajo del aire, va la compacta. Con inset 0 y sin la app instalada esta cuenta pide menos que la de la base y no cambia nada
  if(typeof tourCmp==='function'){ const cmp0=tourCmp;
    tourCmp=function(el){ const h=cmp0.apply(this,arguments), c=$i('tour'); if(!on()||!el||!c||el.closest('.tabs')||c.classList.contains('cmp')||apagado()==='compacta'||!parteDe(el)) return h;
      const n=document.querySelector('.tabs'), piso=(n?n.getBoundingClientRect().top:innerHeight)-4, techo=Math.max(barra()+MIN,aire()-PAD);
      if(tourRect(el).height+2*PAD+GAP+c.offsetHeight<=piso-techo) return h;
      c.classList.add('cmp'); if(c.clientWidth>=440) c.classList.add('cmp1'); return c.offsetHeight; }; }
  const pisoDe=()=>{ const n=document.querySelector('.tabs'); return (n?n.getBoundingClientRect().top:innerHeight)-4-$i('tour').offsetHeight-GAP; };
  if(typeof tourFit==='function'&&typeof pgY==='function'&&typeof pgH==='function'){ const fit0=tourFit;
    tourFit=function(el){ CONS=null; let sy=fit0.apply(this,arguments); if(!on()||!el||el.closest('.tabs')) return sy;
      const B=barra(), y=pgY();
      if(B>0&&sy>0){ const tf=tourRect(el).top+y-sy, falta=B+MIN+PAD-tf; if(falta>.5&&tf<tourGeo(sy).top0-.5) sy=Math.max(0,Math.round(sy-falta)); }
      const K=parteDe(el); if(!K) return sy;
      // ¿la app lo va a dar por «muy alto» después del viaje de siempre? (la misma cuenta de tourLay: ni debajo ni encima cabe la tarjeta)
      const E=cajaEntera(el), piso=pisoDe(), d=y-sy, r=tourRect(el), g=tourGeo(sy), ch=$i('tour').offsetHeight, v0=r.top-9+d, v1=r.bottom+9+d;
      const alta=!(v1+10+ch<=g.bot0)&&!(v0-10-ch>=g.top0)&&!(innerWidth>innerHeight&&v1+10+ch<=g.bot1);
      // 6p.1 c: después del viaje la base ya no lo da por «muy alto» (la tarjeta cabe debajo), pero lo iluminado quedó sobre el aire del encabezado (app
      // instalada, o barra de estado con inset: 48 px). Ahí sigue la regla 10 y el marco se corta por arriba. Con inset 0 y sin la app instalada no cambia nada
      const tA=aire()-PAD, sobre=tA>g.top0-2+.5&&E.y0+d<tA-.5;
      if(((!alta||E.y1+d-PAD+2<=piso)&&!sobre)||K.bottom>E.y1+.5) return sy;   // no es muy alto, o cabe con el marco ceñido (regla 8), o la parte no está dentro de la caja
      let want=Math.max(0,Math.round(y+E.y1-piso)), ce=0; const techo=Math.max(tourGeo(want).top0-2,aire()-PAD), sube=E.y1-piso, c0=corteArriba(el,E.y0,E.y1,techo+sube,K); if(c0==null) return sy;   // la parte no cabe ni cortando por arriba
      // el monto adentro: si con el marco de siempre el monto queda afuera, se prueba el marco ceñido (regla 8: hasta 2 px del último botón) y la tarjeta
      // a MIN px del marco (el mínimo de la franja, como en el último recurso de ajusta). Solo se usa si así el monto entra
      if(K.m!=null&&c0>K.m-MONTO+.01&&apagado()!=='cenido'){ const y1t=K.bottom+2, pisoT=piso+GAP-MIN, wantT=Math.max(0,Math.round(y+y1t-pisoT)), cT=corteArriba(el,E.y0,y1t,Math.max(tourGeo(wantT).top0-2,aire()-PAD)+y1t-pisoT,K);
        if(cT!=null&&cT<=K.m-MONTO+.01){ want=wantT; ce=1; } }
      const v=$i('view'), max=pgH()-innerHeight; if(want>max&&v){ const pb=parseFloat(getComputedStyle(v).paddingBottom)||0; if(!v.style.paddingBottom) v.dataset.padBase=pb; v.style.paddingBottom=Math.ceil(pb+want-max)+'px'; }   // el relleno de abajo del recorrido, como tourFit
      CONS={i:tourI,el,ce}; return want; }; }

  tourLay=function(sy,anim,vuelo){
    const r=lay0.apply(this,arguments);
    if(on()) try{ ajusta(typeof sy==='number'?sy:null); }catch(e){ setTimeout(()=>{ throw e; }); }
    return r;
  };
  function ajusta(sy){
    if(typeof tourI!=='number'||tourI<0) return; const el=tourEl(), L=$i('tourLayer'), h=$i('tourHole'), c=$i('tour'); document.documentElement.dataset.rec39modo='';
    if(!el||L.hidden||h.hidden||L.classList.contains('nf')||!h._b) return;
    const enBarra=!!el.closest('.tabs'), fx=L.classList.contains('fx'); // la página va de camino a sy y la capa va fija en la pantalla. Viaje largo: el marco es el de la app y al llegar la app lo vuelve a colocar (ahí entra la
    // caja ajustada). Acomodo corto (40 px o menos: el que hace la app cuando algo de arriba cambia de alto, un segundo después de llegar): la caja
    // ajustada viaja con la página, en las coordenadas de la pantalla del final, como hace tourLay
    // falta: lo que a la página le falta por viajar. Al abrir desde otro punto de la página (el «?» de abajo) la capa va en la página, no fija, y el marco
    // sube con ella: ahí la caja también se cuenta contra la pantalla del final (si no, «no cabe», quedaba la caja de la app y al llegar saltaba)
    const vuela=fx&&!enBarra, falta=!enBarra&&sy!=null?sy-pgY():0, dy=vuela?falta:0, cons=!enBarra&&!!CONS&&CONS.i===tourI&&CONS.el===el; if(vuela&&(sy==null||Math.abs(dy)>40||c.dataset.side==='tall'||cons)) return; DY=falta;
    const lr=L.getBoundingClientRect(), b=h._b, W=document.documentElement.clientWidth, HL=parseFloat(L.style.height)||document.documentElement.clientHeight;
    const A={x0:b.x+lr.left,y0:b.y+lr.top,x1:b.x+b.w+lr.left,y1:b.y+b.h+lr.top};   // la caja de la app, en la pantalla de ahora
    const ch=c.getBoundingClientRect().height, g=falta?tourGeo(sy):tourGeo(), cfx=c.classList.contains('fx');   // g: la pantalla del final
    const ce=cons&&CONS.ce?1:0, gap0=ce?MIN:GAP; let gap=gap0; const pone=F=>{ let want=null; if(side==='below'||side==='tall') want=F.y1+gap; else if(side==='above'||side==='tab') want=F.y0-gap-ch; return want; };
    const franja=()=>side==='below'?[F.y1,want]:[want+ch,F.y0];   // la franja de verdad entre el marco y la tarjeta
    let F=null, side=c.dataset.side, want;
    // regla 10: el marco llega hasta el final de lo iluminado y empieza en el corte de arriba; la tarjeta va debajo, a 4 px o más de la barra
    if(cons){ const E=cajaEntera(el), K=parteDe(el), y1m=K&&ce?K.bottom+2:E.y1, cut=K?corteArriba(el,E.y0,y1m,Math.max(g.top0-2,aire()-PAD)+falta,K):null;
      if(cut!=null){ F=clamp(Object.assign(E,{y1:Math.min(y1m,Math.floor(pisoDe()+falta)+GAP-gap0),cons:1,arriba:cut>E.y0+.5,y0:cut}),W); side='below'; } }
    if(!F) F=enBarra?cajaBarra(el):cajaPagina(el,side,side==='tall'?A.y1:null);
    // regla 9: con la barra de estado hay menos alto y pasa más que la app dé por «muy alto» un paso que con el marco ceñido cabe entero (regla 8). Ahí la franja
    // entre el marco y la tarjeta se limpia como en cualquier paso con la tarjeta debajo (regla 3). Sin barra no cambia nada
    if(side==='tall'&&F.entero&&barra()>0) side='below';
    want=pone(F);
    // si la tarjeta ya no cabe con la caja nueva, vuelve la caja de la app (solo con los bordes de la pantalla respetados)
    const cabe=w=>w==null||enBarra||((side==='below')?w-falta+ch<=g.bot0+2.5:(side==='above')?w-falta>=g.top0-2.5:true);   // w va en la pantalla de ahora; g, en la del final
    if(!F.cons&&!cabe(want)){ F=clamp({x0:A.x0,y0:A.y0,x1:A.x1,y1:A.y1,modo:'app'},W); want=pone(F); }
    // la franja entre el marco y la tarjeta, limpia: si asoma algo, el marco se acerca a la tinta (hasta 4 px) y la tarjeta lo sigue
    if(!enBarra&&want!=null&&(side==='below'||side==='above')&&apagado()!=='asoma'){ const t=tinta(el), r=tourRect(el), A2=tarjetaDe(el), a2=A2?A2.getBoundingClientRect():null;
      // hasta dónde puede acercarse: 4 px de la tinta si el marco va por la tinta; al ras de la caja si va por la caja de una tarjeta
      const porCaja=F.modo==='tarjeta'||F.modo==='fila-borde', caja=F.modo==='tarjeta'?r:a2, yb=porCaja&&caja&&F.y1>=caja.bottom?caja.bottom:(t?t.bottom+4:F.y1), ya=porCaja&&caja&&F.y0<=caja.top?caja.top:(t?t.top-4:F.y0);
      for(let k=0;k<12;k++){ const s=franja(); if(!sucio(el,s[0],s[1],Math.min(F.x0,14),Math.max(F.x1,W-14))) break;
        if(side==='below'){ if(F.y1-1<yb||F.y1-1-F.y0<MINCAJA) break; F.y1-=1; } else { if(F.y0+1>ya||F.y1-F.y0-1<MINCAJA) break; F.y0+=1; } want=pone(F); }
      // último recurso: dos tarjetas de la página a 10 px una de otra no dejan una franja de 12 limpia. La tarjeta del recorrido se acerca a 8 px
      // (el mínimo) y tapa el borde vecino entero, en vez de dejarlo asomando
      const limpia=()=>{ const s=franja(); return !sucio(el,s[0],s[1],Math.min(F.x0,14),Math.max(F.x1,W-14)); };
      if(!limpia()){ gap=MIN; want=pone(F); if(!limpia()){ gap=gap0; want=pone(F); } } }
    document.documentElement.dataset.rec39modo=F.modo+(F.arriba?' arriba':'');
    if(vuela){ F.y0-=dy; F.y1-=dy; if(want!=null) want-=dy; }
    frame0(F.x0-lr.left,F.y0-lr.top,F.x1-lr.left,F.y1-lr.top,W,HL,vuela?{dy:0}:null);
    if(want!=null) c.style.top=(cfx?want:vuela?want+sy:want-lr.top)+'px';
  }
})();
