/* 6v8.1 fila 19: una sola hoja abierta a la vez. Una hoja no abre otra hoja; si tiene que abrir algo, pasa a ser pantalla.
   Pasan a pantalla: un gasto del año (yv), «¿Querés ahorrar? Acá te ayudo» (ahorrar) y un grupo del PRO (bg). PANT: 17 → 20. */
(function(){ try{ ['yv','ahorrar','bg'].forEach(x=>{ if(!PANT.includes(x)) PANT.push(x); }); }catch(e){} })();
