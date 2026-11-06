/* G2: el tarrito chico (44 px) dentro del aviso, a la izquierda. El aviso del logro dura 4 s. */
window.LOGRO2=function(){const e=document.getElementById('toast');const a=achievements().find(x=>x.ok);
 const jr=document.querySelector('#jarHero .jar-r').cloneNode(true);
 e.style.display='';e.innerHTML='';const w=document.createElement('span');w.className='g2-jar';w.appendChild(jr);e.appendChild(w);e.appendChild(document.createTextNode(t('ach_new',{name:t('ach_'+a.id)})));
 const st=document.createElement('style');st.textContent=`#toast.g2{display:flex!important;align-items:center;gap:10px;padding-left:10px}#toast .g2-jar{flex:none;width:26px;height:36px;overflow:visible}#toast .g2-jar .jar-r{display:block!important;zoom:.13;margin:0}`;document.head.appendChild(st);
 e.classList.add('on','g2');clearTimeout(e._t);};
