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
     8. si lo iluminado cabe entero con el marco más ceñido (hasta 2 px), no se corta.
   Envuelve tourGeo y tourLay de la base (regla: solo v8/) y vuelve a llamar a tourFrame con la caja nueva. Cuando la página viaja más de 40 px, el
   marco del viaje es el de la app y al llegar pasa al ajustado: con «Siguiente» el viaje va apagado (6l T5, E02), así que no se ve.
   Las pruebas apagan una regla a la vez con <html data-rec39off="borde|corte|barra|asoma|globo"> (pruebas/v8/rec39/auditar.cjs, SAB=). Sin colores nuevos. */
(function(){
  if(typeof tourGeo!=='function'||typeof tourLay!=='function'||typeof tourFrame!=='function'||typeof tourRect!=='function') return;
  const on=()=>window.__v8Rec39!==false;
  const $i=id=>document.getElementById(id), GAP=12, PAD=9, MIN=8, MINCAJA=50;
  const apagado=()=>document.documentElement.dataset.rec39off||'';   // para las pruebas: apaga UN arreglo y se ve fallar su regla (auditar.cjs, SAB=)
  const vis=e=>!!e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';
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
  tourGeo=function(){ const g=geo0.apply(this,arguments); if(!on()) return g; const n=document.querySelector('.tabs'); if(n&&g.tbh){ g.bot0=Math.min(g.bot0,n.getBoundingClientRect().top-4)-2; } g.top0+=2; return g; };

  // ---------------------------------------------------------------- la caja del marco
  function cajaPagina(el,side,corte){
    const r=tourRect(el), vw=document.documentElement.clientWidth, t=tinta(el)||r; let x0,x1,y0,y1,modo;
    if(r.width>=vw-2*MIN){ modo='franja'; x0=MIN; x1=vw-MIN; y0=t.top-PAD; y1=t.bottom+PAD; }
    else if(esTarjeta(el)){ modo='tarjeta'; x0=r.left-PAD; x1=r.right+PAD; y0=r.top-PAD; y1=r.bottom+PAD; }
    else{ modo='fila'; x0=r.left-PAD; x1=r.right+PAD; y0=t.top-PAD; y1=t.bottom+PAD; const A=tarjetaDe(el);
      if(A){ const a=A.getBoundingClientRect(); let pegada=false; if(t.top-a.top<=32){ y0=a.top-PAD; pegada=true; } if(a.bottom-t.bottom<=32){ y1=a.bottom+PAD; pegada=true; } if(pegada){ modo='fila-borde'; x0=a.left-PAD; x1=a.right+PAD; } } }
    // el corte de lo que no cabe. Primero: si con el marco más ceñido cabe entero sobre la tarjeta, no se corta.
    // Si no: el corte cae entre dos bandas de tinta (renglones, barritas y dibujos que van a menos de 11 px se cuentan como una sola fila),
    // a 8 px o más de la tinta de arriba y a 3 px o más de la de abajo
    if(side==='tall'&&corte!=null){ let y=corte; if(apagado()!=='corte'){
        const ch=$i('tour').offsetHeight, n=document.querySelector('.tabs'), piso=(n?n.getBoundingClientRect().top:innerHeight)-4-ch-GAP;
        if(y1-PAD+2<=piso){ y=Math.min(y1,piso); }
        else{ // las cajitas (filas con caja propia, una pegada a la otra) son filas enteras: no se unen entre sí y el corte puede caer en su raya
          const C=[...el.querySelectorAll('.cajita')].filter(vis).map(e=>e.getBoundingClientRect()), enCaja=q=>C.some(b=>q.top>=b.top-1&&q.bottom<=b.bottom+1), R=C.map(b=>[b.top,b.bottom,1]);
          lineas(el).forEach(q=>{ if(!enCaja(q)) R.push([q.top,q.bottom,0]); }); el.querySelectorAll('img,svg,canvas,.tp-q,.btn').forEach(e=>{ if(vis(e)){ const b=e.getBoundingClientRect(); if(b.height>1&&!enCaja(b)) R.push([b.top,b.bottom,0]); } });
          R.sort((a,b)=>a[0]-b[0]); const B=[]; R.forEach(q=>{ const u=B[B.length-1]; if(u&&!u[2]&&!q[2]&&q[0]-u[1]<11) u[1]=Math.max(u[1],q[1]); else B.push([q[0],q[1],q[2]]); });
          let mejor=null; const tope=Math.max(corte,piso); B.forEach((u,k)=>{ const sig=B[k+1], lim=sig?(u[2]||sig[2]?sig[0]:sig[0]-3):1e9, c=Math.min(u[1]+PAD,lim,tope); if(c>=u[1]+(u[2]?0:8)-.01&&c-y0>=MINCAJA) mejor=c; }); if(mejor!=null) y=mejor; } }
      y1=Math.min(y1,y); }
    return clamp({x0,y0,x1,y1,modo},vw);
  }
  let DY=0;
  function clamp(F,vw){ let {x0,y0,x1,y1}=F; x0=Math.round(x0); x1=Math.round(x1); y0=Math.round(y0); y1=Math.round(y1);
    if(x1-x0<MINCAJA){ const m=Math.ceil((MINCAJA-(x1-x0))/2); x0-=m; x1+=m; } if(y1-y0<MINCAJA){ const m=Math.ceil((MINCAJA-(y1-y0))/2); y0-=m; y1+=m; }
    if(apagado()!=='borde'){ x0=Math.max(MIN,x0); x1=Math.min(vw-MIN,x1); y0=Math.max(MIN+DY,y0); }   // DY: en un acomodo corto, el borde de arriba de la pantalla del final
    return Object.assign(F,{x0,y0,x1,y1}); }
  // en la barra: ceñido al botón, a 8 px o más de la palabra vecina y sin pisar la píldora de la pestaña marcada
  function cajaBarra(el){ const r=el.getBoundingClientRect(), nav=el.closest('.tabs').getBoundingClientRect(), vw=document.documentElement.clientWidth, vh=innerHeight;
    let izq=MIN, der=vw-MIN; if(apagado()!=='barra') [...el.closest('.tabs').querySelectorAll('.tab')].forEach(b=>{ if(b===el) return; const br=b.getBoundingClientRect(), ls=lineas(b), on=b.classList.contains('on');
      ls.forEach(q=>{ if(q.right<=r.left+1) izq=Math.max(izq,q.right+MIN); if(q.left>=r.right-1) der=Math.min(der,q.left-MIN); });
      if(on){ if(br.right<=r.left+1) izq=Math.max(izq,br.right+2); if(br.left>=r.right-1) der=Math.min(der,br.left-2); } });
    let x0=Math.max(r.left-PAD,izq), x1=Math.min(r.right+PAD,der), y0=Math.max(r.top-PAD,nav.top+2), y1=Math.min(r.bottom+PAD,nav.bottom-2,vh-MIN);
    if(apagado()==='barra'){ y0=r.top-PAD; y1=Math.min(vh,r.bottom+PAD); }
    return {x0:Math.round(x0),y0:Math.round(y0),x1:Math.round(x1),y1:Math.round(y1),modo:'barra'}; }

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
    const vuela=fx&&!enBarra, dy=vuela&&sy!=null?sy-pgY():0; if(vuela&&(sy==null||Math.abs(dy)>40||c.dataset.side==='tall')) return; DY=dy;
    const lr=L.getBoundingClientRect(), b=h._b, side=c.dataset.side, W=document.documentElement.clientWidth, HL=parseFloat(L.style.height)||document.documentElement.clientHeight;
    const A={x0:b.x+lr.left,y0:b.y+lr.top,x1:b.x+b.w+lr.left,y1:b.y+b.h+lr.top};   // la caja de la app, en la pantalla de ahora
    const ch=c.getBoundingClientRect().height, g=tourGeo(), cfx=c.classList.contains('fx');
    let gap=GAP; const pone=F=>{ let want=null; if(side==='below'||side==='tall') want=F.y1+gap; else if(side==='above'||side==='tab') want=F.y0-gap-ch; return want; };
    const franja=()=>side==='below'?[F.y1,want]:[want+ch,F.y0];   // la franja de verdad entre el marco y la tarjeta
    let F=enBarra?cajaBarra(el):cajaPagina(el,side,side==='tall'?A.y1:null), want=pone(F);
    // si la tarjeta ya no cabe con la caja nueva, vuelve la caja de la app (solo con los bordes de la pantalla respetados)
    const cabe=w=>w==null||enBarra||((side==='below')?w+ch<=g.bot0+2.5:(side==='above')?w>=g.top0-2.5:true);
    if(!cabe(want)){ F=clamp({x0:A.x0,y0:A.y0,x1:A.x1,y1:A.y1,modo:'app'},W); want=pone(F); }
    // la franja entre el marco y la tarjeta, limpia: si asoma algo, el marco se acerca a la tinta (hasta 4 px) y la tarjeta lo sigue
    if(!enBarra&&want!=null&&(side==='below'||side==='above')&&apagado()!=='asoma'){ const t=tinta(el), r=tourRect(el), A2=tarjetaDe(el), a2=A2?A2.getBoundingClientRect():null;
      // hasta dónde puede acercarse: 4 px de la tinta si el marco va por la tinta; al ras de la caja si va por la caja de una tarjeta
      const porCaja=F.modo==='tarjeta'||F.modo==='fila-borde', caja=F.modo==='tarjeta'?r:a2, yb=porCaja&&caja&&F.y1>=caja.bottom?caja.bottom:(t?t.bottom+4:F.y1), ya=porCaja&&caja&&F.y0<=caja.top?caja.top:(t?t.top-4:F.y0);
      for(let k=0;k<12;k++){ const s=franja(); if(!sucio(el,s[0],s[1],Math.min(F.x0,14),Math.max(F.x1,W-14))) break;
        if(side==='below'){ if(F.y1-1<yb||F.y1-1-F.y0<MINCAJA) break; F.y1-=1; } else { if(F.y0+1>ya||F.y1-F.y0-1<MINCAJA) break; F.y0+=1; } want=pone(F); }
      // último recurso: dos tarjetas de la página a 10 px una de otra no dejan una franja de 12 limpia. La tarjeta del recorrido se acerca a 8 px
      // (el mínimo) y tapa el borde vecino entero, en vez de dejarlo asomando
      const limpia=()=>{ const s=franja(); return !sucio(el,s[0],s[1],Math.min(F.x0,14),Math.max(F.x1,W-14)); };
      if(!limpia()){ gap=MIN; want=pone(F); if(!limpia()){ gap=GAP; want=pone(F); } } }
    document.documentElement.dataset.rec39modo=F.modo;
    if(vuela){ F.y0-=dy; F.y1-=dy; if(want!=null) want-=dy; }
    frame0(F.x0-lr.left,F.y0-lr.top,F.x1-lr.left,F.y1-lr.top,W,HL,vuela?{dy:0}:null);
    if(want!=null) c.style.top=(cfx?want:vuela?want+sy:want-lr.top)+'px';
  }
})();
