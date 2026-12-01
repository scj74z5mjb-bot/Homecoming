/* BOCETO (14 nov 2026) · opción «Cada compra, una parada»: <html data-reac-cuo="sub"> con data-reac="camino".
   Mueve debajo de «Tus cuotas» las filas de cada compra que la app ya dibujó en «Cuánto va a cada deuda este mes». No escribe cifras ni frases nuevas. */
(function(){
  const H=document.documentElement, q=(s,r)=>(r||document).querySelector(s), qa=(s,r)=>[...(r||document).querySelectorAll(s)];
  function sub(){
    if(H.dataset.reac!=='camino'||H.dataset.reacCuo!=='sub') return;
    const ruta=q('#view .rc-ruta'), cuo=ruta&&q('.cuo-blk',ruta), sp=q('#view #splitCard'); if(!cuo||!sp||q('.rc-sub',ruta)) return;
    const enCamino=new Set(qa('.rc-parada [data-id], .rc-parada[data-id]',ruta).map(x=>x.dataset.id));
    const filas=qa('.wz-row[data-id]',sp).filter(f=>!enCamino.has(f.dataset.id)); if(!filas.length) return;
    const c=document.createElement('div'); c.className='rc-sub';
    filas.forEach(f=>{ const sm=q('small',f), st=q('strong',f);
      if(sm&&st){ sm.removeAttribute('style'); const s=document.createElement('span'); s.className='pt rc-este-mes'; const pt=document.createElement('span'); pt.textContent=' ·'; s.append(t('wz5_month_l')+' ',st,pt); sm.prepend(s,' '); }
      c.appendChild(f); });
    cuo.after(c);
  }
  (window.__v8runs=window.__v8runs||[]).push(sub);
  new MutationObserver(()=>sub()).observe(document.body,{childList:true,subtree:true});
})();
