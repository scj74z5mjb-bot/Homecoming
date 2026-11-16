// sabotaje de q24 (v8): un rótulo en 12,5 px, fuera del sistema de letra (12 y 13). q24 tiene que fallar en ok_medidas_…_letra_14_o_mas.
document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = '.cr-rot,#view .eyebrow{font-size:12.5px!important}'; document.head.appendChild(s); });
