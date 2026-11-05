/* maqueta/pro.js · SOLO para probar la prueba: sobre la v7.99, al tocar «Guardar» en «Cuánto va a cada grupo» por primera vez (sin montos
   guardados antes), abre un recorrido de 4 pasos con los textos de 6az.4 (cambiando TIPS.savings un momento) y pone un .tour-tap en la
   cajita de Comida en el paso 2. No es la v7.100; solo muestra que pro-* puede pasar. Uso: V7100_INIT=v7100/maqueta/pro.js */
addEventListener('DOMContentLoaded',()=>{try{
  Object.assign(I18N.es,{pro_t1_t:'Tus grupos',pro_t1_b:'Cada cajita con punto de color es un grupo. El número es lo que te queda hasta tu día de pago.',
    pro_t2_t:'Anotá un gasto',pro_t2_b:'Tocá el grupo y escribí cuánto gastaste. Se resta solo.',pro_t3_t:'Cambiá los montos',pro_t3_b:'Acá decidís cuánto va a cada grupo y de qué color.',
    pro_t4_t:'Pegá lo del banco',pro_t4_b:'Cuando pagás con tarjeta, el banco te manda un mensaje o un correo. Copialo, tocá acá y pegalo en el cuadro. La app saca el monto y el comercio.'});
  Object.assign(I18N.en,{pro_t1_t:'Your groups',pro_t1_b:'Each box with a colored dot is a group. The number is what you have left until payday.',
    pro_t2_t:'Log a purchase',pro_t2_b:"Tap the group and type what you spent. It's subtracted for you.",pro_t3_t:'Change the amounts',pro_t3_b:'Here you choose how much goes to each group and its color.',
    pro_t4_t:'Paste from your bank',pro_t4_b:'When you pay by card, your bank sends you a text or an email. Copy it, tap here and paste it in the box. The app picks out the amount and the store.'});
  const PASOS=()=>{const c=document.querySelector('#bgCard [data-g=comida]');return [{sel:'#bgCard',t:'pro_t1_t',b:'pro_t1_b'},{sel:'#bgCard [data-g=comida]',t:'pro_t2_t',b:'pro_t2_b'},
    {sel:'#view [data-action=bg-split]',t:'pro_t3_t',b:'pro_t3_b'},{sel:'#view [data-action=pf-paste]',t:'pro_t4_t',b:'pro_t4_b'}];};
  window.__maqPro=()=>{const v=TIPS.savings;TIPS.savings=PASOS;try{startTour('savings',0,true);}finally{TIPS.savings=v;}};
  document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-action=bg-save]');if(!b)return;
    const antes=!!(S.pro&&Array.isArray(S.pro.grp)&&S.pro.grp.some(g=>g.a>0));let visto=false;try{visto=localStorage.getItem('maq_pro')==='1';}catch(x){}
    if(antes||visto)return;try{localStorage.setItem('maq_pro','1');}catch(x){}setTimeout(()=>{if(tab==='savings'&&tourI<0)__maqPro();},900);},true);
  new MutationObserver(()=>{const tt=document.getElementById('tourT'),on=tourI>=0&&tt&&tt.textContent===t('pro_t2_t'),c=document.querySelector('#bgCard [data-g=comida]');
    document.querySelectorAll('.maq-tap').forEach(x=>{if(!on||x.parentElement!==c)x.remove();});
    if(on&&c&&!c.querySelector('.maq-tap')){c.classList.add('tap-host');c.insertAdjacentHTML('beforeend','<span class="tour-tap maq-tap" aria-hidden="true"></span>');}
  }).observe(document.body,{childList:true,subtree:true,characterData:true});
}catch(e){console.warn('maqueta',e)}});
