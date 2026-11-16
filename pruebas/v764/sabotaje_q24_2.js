// sabotaje de q24 (v8): un color nuevo en :root sin voto. q24 tiene que fallar en ok_raiz_sin_colores_nuevos.
document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = ':root{--cr-nuevo:#123456}'; document.head.appendChild(s); });
