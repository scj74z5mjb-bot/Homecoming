// sabotaje de q24 (v8): un token de la maqueta con otro valor (--cr-hoja de día #F6F1E7 → #F6F1E8). q24 tiene que fallar en ok_raiz_sin_colores_nuevos.
document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = ':root.light{--cr-hoja:#F6F1E8}'; document.head.appendChild(s); });
