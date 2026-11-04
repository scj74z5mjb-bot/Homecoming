/* maqueta/progreso.js · SOLO para probar la prueba: sobre la v7.99, cambia TIPS.progress por los 4 pasos de 6az.3 y agrega las frases
   nuevas al diccionario. No es la v7.100 ni la imita por dentro; solo muestra que prog-* puede pasar. Uso: V7100_INIT=v7100/maqueta/progreso.js */
addEventListener('DOMContentLoaded',()=>{try{
  Object.assign(I18N.es,{ct_prog_tl_t:'Tu lista',ct_prog_tl_b:'Tus deudas en el orden de tu plan, y cuándo terminás cada una.',ct_prog_fd_t:'Tu ahorro de emergencia',
    ct_prog_fd_b:'Cuando metás o saqués plata del ahorro, anotalo aquí. Las marcas son 1, 2 y 3 meses de lo básico.',ct_prog_fdn_b:'Cuando metás o saqués plata del ahorro, anotalo aquí.'});
  Object.assign(I18N.en,{ct_prog_tl_t:'Your list',ct_prog_tl_b:"Your debts in your plan's order, and when you finish each one.",ct_prog_fd_t:'Your emergency savings',
    ct_prog_fd_b:'When you add or take money from your savings, record it here. The marks are 1, 2 and 3 months of your essentials.',ct_prog_fdn_b:'When you add or take money from your savings, record it here.'});
  TIPS.progress=()=>{const q=s=>document.querySelector(s),L=[{sel:'#jarHero',t:'ct_prog1_t',b:'ct_prog1_b'}];
    if(q('#tuLista'))L.push({sel:'#tuLista',t:'ct_prog_tl_t',b:'ct_prog_tl_b'});
    L.push({sel:'#fundProg',t:'ct_prog_fd_t',b:S.essentials>0?'ct_prog_fd_b':'ct_prog_fdn_b'});
    L.push(q('#view [data-action=undo-pay]')?{sel:'#view [data-action=undo-pay]',t:'ct_prog2_t',b:'ct_prog2_b'}:{sel:'#stkCard',t:'ct_prog2b_t',b:'ct_prog2b_b'});return L;};
}catch(e){console.warn('maqueta',e)}});
