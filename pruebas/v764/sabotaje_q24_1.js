// sabotaje de q24 (v8): un token de la v7 que apunta a otro de la maqueta (--accent: var(--cr-indigo) → var(--cr-celeste)). q24 tiene que fallar en ok_raiz_igual_a_la_v763.
document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = ':root{--accent:var(--cr-celeste)}'; document.head.appendChild(s); });
