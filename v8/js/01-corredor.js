/* Homecoming v8 · maquetas «Corredor» y «Vidrio» · ronda 2 · marcado mínimo. No escribe frases ni cifras: mueve nodos que la
   app ya dibujó (el dato que gana sube a la franja, lo demás queda en la hoja), agrega la ficha o barrita de color de cada
   deuda (decorativa, aria-hidden), dos iconos de línea para los accesos de «Vidrio», pone la altura del resplandor y ajusta
   el tamaño de las cifras para que quepan. Sin personaje esta ronda. */
(function(){
  document.documentElement.classList.add('mq-corredor');
  const SVG = {
    month: '<svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h3M8 17h6"/></svg>',
    extra: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 8v8M8 12h8"/></svg>'
  };
  const css = k => getComputedStyle(document.documentElement).getPropertyValue(k).trim();
  // 6v8.105 (K182, 6l G «Sin saltos al soltar»): una cifra ya medida, con el mismo texto, ancho, tope y letras, no se vuelve a medir.
  // Volver a ponerla en 68 px para bajarla otra vez movía la página 10 px al cerrar el recorrido de Deudas (390 × 664).
  // 6v8.105 punto 5: mientras las letras cargan, la cifra no guarda llave (se mide cada vez); al terminar de cargar (ready o loadingdone,
  // lo que llegue: Safari puede no avisar loadingdone) la llave cambia y las cifras se miden una vez más. __v8K182Letra=false lo apaga.
  let letras=0; const letraLista=aviso=>{ const nuevo=window.__v8K182Letra!==false; if(!aviso && !nuevo) return; letras++; if(nuevo) requestAnimationFrame(()=>run()); };
  try{ document.fonts && document.fonts.addEventListener('loadingdone',()=>letraLista(true)); }catch(e){}
  try{ document.fonts && document.fonts.ready && document.fonts.ready.then(()=>letraLista(false)); }catch(e){}
  // 6v8.105 punto 5 c (K188): una cara pedida después de que ready se cumplió trae otro ready, y Safari no avisa loadingdone;
  // la cifra medida con la letra cargando escucha el ready de ese momento (una vez) y vuelve a medir. __k188b=false lo apaga.
  let reArmada=false; const cargando = () => { const c = window.__v8K182Letra !== false && !!document.fonts && document.fonts.status !== 'loaded'; if (c && !reArmada && window.__k188b !== false) { reArmada = true; try { document.fonts.ready.then(() => { reArmada = false; letraLista(false); }); } catch (e) { reArmada = false; } } return c; };
  const llave = (el, max, min) => window.__v8K182 === false || cargando() ? '' : [max, min, el.clientWidth, letras, el.textContent].join('|');
  function encoger(el, max, min){ if(!el) return; const k=llave(el,max,min); if(k && el.dataset.fitK===k && el.style.fontSize) return;
    el.style.fontSize=max+'px'; el.style.lineHeight=(max+4)+'px'; let s=max; while(el.scrollWidth>el.clientWidth+0.5 && s>min){ s-=2; el.style.fontSize=s+'px'; el.style.lineHeight=(s+4)+'px'; } el.dataset.fit=s;
    const k2=llave(el,max,min); if(k2) el.dataset.fitK=k2; else delete el.dataset.fitK; }
  function ico(btn, k){ if(btn && !btn.querySelector('.cr-ico')){ const i=document.createElement('span'); i.className='cr-ico'; i.setAttribute('aria-hidden','true'); i.innerHTML=SVG[k]; btn.prepend(i); } }
  const deuda = id => (typeof S==='object' && S.debts || []).find(x=>x.id===id);
  const color = d => (d && typeof ringColor==='function') ? ringColor(d) : '';
  function barrita(el, id){ if(!el || el.querySelector(':scope>.cr-barra')) return; const c=color(deuda(id)); if(!c) return; const b=document.createElement('i'); b.className='cr-barra'; b.setAttribute('aria-hidden','true'); b.style.background=c; el.prepend(b); }
  // el dato que gana en cada pestaña (ya existe en la 7.114): Hoy, el próximo pago; Deudas, lo que debés en total;
  // Tu plata, lo que te queda; Progreso, las horas a casa.
  function heroe(v){ return v.querySelector(':scope>.pila') || v.querySelector('#totalCard') || v.querySelector('#moneyCard') || v.querySelector('#jarHero'); }
  function pantalla(){
    const v=document.getElementById('view'); if(!v) return;
    if(v.querySelector('.cr-franja')) { filas(v); fit(); return; }
    const h1=v.querySelector(':scope>h1'), lead=v.querySelector(':scope>.lead'), hz=heroe(v);
    if(!h1) return;
    const F=document.createElement('div'); F.className='cr-franja';
    const H=document.createElement('div'); H.className='cr-hoja';
    if(hz){ hz.classList.add('cr-heroe'); F.dataset.dato=hz.id||'pila'; }
    const rest=[...v.childNodes].filter(n=>n!==h1&&n!==lead&&n!==hz);
    v.prepend(F); [h1,lead,hz].forEach(n=>n&&F.appendChild(n));
    F.after(H); rest.forEach(n=>H.appendChild(n));
    // Hoy: «Corredor» deja «Ver los 3 pagos del mes» bajo el botón y baja «Anotar un pago extra» al final;
    // «Vidrio» (--cr-accesos: si) los pone como dos accesos redondos centrados.
    const pila=F.querySelector('.pila');
    if(pila){
      const month=pila.querySelector('.door[data-action=month]'), extra=v.querySelector('#extraCard .door');
      const acc=[month&&[month,'month'],extra&&[extra,'extra']].filter(Boolean);
      if(css('--cr-accesos')!=='si'){ const ex=v.querySelector('#extraCard'), how=v.querySelector('.door.how'); if(ex&&how) how.before(ex); }
      else if(acc.length>=2){ const A=document.createElement('div'); A.className='cr-accesos';
        // el acceso de «Anotar un pago extra» se va con su caja #extraCard (display:contents), así lo que busca #extraCard lo sigue hallando
        acc.forEach(([b,k])=>{ ico(b,k); const ex=k==='extra'&&b.closest('#extraCard'); if(ex&&ex.children.length===1){ ex.classList.add('cr-dentro'); A.appendChild(ex); } else A.appendChild(b); }); H.prepend(A);
        const ex=v.querySelector('#extraCard'); if(ex&&!ex.children.length) ex.remove(); }
    }
    filas(v); fit();
  }
  function filas(v){ v.querySelectorAll('.wz-row[data-id]').forEach(r=>barrita(r, r.dataset.id)); }
  // altura del resplandor = donde termina la franja; en «Vidrio», solo los bloques que quedan sobre el resplandor llevan desenfoque
  function brillo(){
    // medido contra el borde de arriba de .app (que lleva el fondo), no con scrollY: con el candado de las hojas y del recorrido
    // (body fijo con top:−Y) scrollY vale 0 y el resplandor se encogía Y px (a 320×568 el recorrido de Progreso dejaba la letra
    // blanca de la franja sobre crema: 1,4:1)
    const F=document.querySelector('#view .cr-franja'); if(!F) return; const A=document.querySelector('.app')||document.body, top0=A.getBoundingClientRect().top;
    const h=Math.round(F.getBoundingClientRect().bottom-top0);
    document.documentElement.style.setProperty('--cr-glow-h',h+'px');
    const lim=h+parseInt(css('--vd-vidrio-hasta')||'0',10);
    document.querySelectorAll('#view .cr-hoja .card:not(#stepsCard),#view #debtsBlk,#view #mnTop,#view #hoyCajitas,#view #stepsCard .step-row').forEach(b=>{
      const t=b.getBoundingClientRect().top-top0; b.classList.toggle('cr-vid', t<lim);
    });
  }
  function fit(){
    const v=document.getElementById('view'); if(!v) return;
    encoger(v.querySelector('.cr-heroe .big'),68,36);
    v.querySelectorAll('.cr-hoja .card>.big,.cr-hoja #planHead>.big,.cr-hoja #fundTop>.big').forEach(n=>encoger(n,28,20));
    v.querySelectorAll('.cr-hoja #hoyCajitas .cajita .num:not(.txt)').forEach(n=>encoger(n,28,20)); v.querySelectorAll('.cr-hoja .cajitas:not(#hoyCajitas) .cajita .num:not(.txt)').forEach(n=>encoger(n,20,17));
    brillo();
  }
  function hoja(){
    const b=document.getElementById('sheetBody'); if(!b) return;
    if(b.querySelector('.yp-hero')){
      const n=b.querySelector('.yp-n'), btn=b.querySelector('[data-action=pay-confirm]');
      if(n && btn && !n.querySelector('.cr-ficha')){ const c=color(deuda(btn.dataset.id)); if(c){ const f=document.createElement('span'); f.className='cr-ficha'; f.setAttribute('aria-hidden','true'); f.style.background=c; n.prepend(f); } }
      const inp=b.querySelector('.yp-amt input'); if(inp) encogerInput(inp);
      return;
    }
    // hoja de una deuda: datos en un bloque; el historial (cifra, segmentos, filas) en otro
    const hero=b.querySelector('#dhHero'), sec=b.querySelector('.mx-sec:not(#dvMesT)'); // #dvMesT: el título «Este mes» de 6v8.80 (74-fila-sin-suma.js), que va antes del historial
    if(hero && sec && !b.querySelector('.cr-bloque')){
      const B=document.createElement('div'); B.className='cr-bloque';
      const rest=[]; let n=sec.nextSibling; while(n){ rest.push(n); n=n.nextSibling; }
      sec.after(B); rest.forEach(x=>B.appendChild(x));
    }
  }
  // el monto que la persona escribe: 68 px si cabe, baja de 4 en 4 hasta 36
  function encogerInput(inp){
    const ctx=(encogerInput.c=encogerInput.c||document.createElement('canvas').getContext('2d'));
    const cs=getComputedStyle(inp); let s=68; const w=inp.clientWidth-2;
    const medir=px=>{ ctx.font=cs.fontWeight+' '+px+'px '+cs.fontFamily; return ctx.measureText(inp.value||inp.placeholder||'').width; };
    while(s>36 && medir(s)>w) s-=4;
    inp.style.fontSize=s+'px'; inp.dataset.fit=s;
  }
  let lock=false;
  addEventListener('resize',()=>brillo());
  addEventListener('input',e=>{ if(e.target && e.target.closest && e.target.closest('.yp-amt')) encogerInput(e.target); });
  // pantallas sin franja (Ajustes, bienvenida, Armá tu plan: todavía sin diseño v8, PASE §7): sin resplandor detrás del contenido
  function sinFranja(){ const v=document.getElementById('view'); const no=!!v && !v.querySelector('.cr-franja, :scope>section.onb:not(.onb-barrio), :scope>section.wiz'); /* la bienvenida (menos la casa) y Armá tu plan ya tienen diseño (filas 16 y 18) */ const r=document.documentElement;
    if(r.classList.contains('cr-sin-franja')!==no) r.classList.toggle('cr-sin-franja', no); }
  const run=()=>{ if(lock) return; lock=true; try{ pantalla(); hoja(); sinFranja(); } finally { lock=false; } };
  new MutationObserver(()=>{ if(!lock) requestAnimationFrame(run); }).observe(document.body,{childList:true,subtree:true});
  (window.__v8runs=window.__v8runs||[]).push(run); // 06-render-al-momento.js lo corre al terminar render()
  run();
})();
