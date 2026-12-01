/* spec 6v8.10 · Términos y privacidad (Wil, tarjeta 14 nov 07:54:25Z, «Aprobar, operador: mi nombre»). Texto aprobado en
   /mnt/project-files/legal/ (terminos-privacidad.html, la tabla «Textos dentro de la app»; maqueta.js dice dónde va cada cosa).
   · siete frases nuevas ES/EN (regla 7; lg_onb es una sola frase con los dos enlaces adentro);
   · la línea lg_onb debajo de ob_privacy en la primera pantalla de la bienvenida;
   · la fila «Privacidad y términos ›» primera en Ajustes › «Tus datos», que abre una hoja con las tres frases, dos botones que abren
     las páginas aparte (target _blank: en el iPhone instalada salen en la ventana de Safari con «OK» para volver) y el pie con la fecha;
   · el texto de las frases no lleva nada del usuario (no hace falta esc()). */
(function(){
  if (typeof render !== 'function' || typeof openSheet !== 'function') return;
  const LEGAL_FECHA = '[fecha]';   // la pone Wil el día que se publica (spec 6v8.10); hasta entonces va marcada
  const LEGAL_DIA = null;   // P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»): ese día, «AAAA-MM-DD» con herramientas/fecha_legal.py
  const legalFecha = () => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(LEGAL_DIA || ''); return m ? t('date_long', { day: +m[3], month: monthName(+m[2] - 1), year: m[1] }) : LEGAL_FECHA; };   // escrita según el idioma de la app
  const LINK = (h, x) => `<a href="${h}" target="_blank" rel="noopener">${x}</a>`;
  // spec 6v8.51 (Wil, 21 nov 07:02:25Z): la política sigue al idioma de la app; en inglés, privacy.html.
  const POLITICA = () => (typeof S === 'object' && S && S.lang === 'en') ? 'privacy.html' : 'privacidad.html';
  // spec 6v8.59 (P195, Wil 23 nov 21:03:02Z): los términos también siguen al idioma; en inglés, terms.html.
  const TERMINOS = () => (typeof S === 'object' && S && S.lang === 'en') ? 'terms.html' : 'terminos.html';
  try {
    Object.assign(I18N.es, {
      lg_onb: `Al empezar, aceptás los ${LINK('terminos.html', 'Términos de uso')} y la ${LINK('privacidad.html', 'Política de privacidad')}.`,
      lg_row: 'Privacidad y términos',
      lg_p1: 'Lo que anotás se queda en tu teléfono. No hay cuentas.', /* 6v8.10 punto 8 (P139, Wil 30 nov 18:00:35Z): sin el respaldo mientras esté apagado */
      lg_p2: 'Lo que anotás solo sale del teléfono si encendés los recordatorios del calendario, o si nos escribís por WhatsApp.',
      lg_p3: 'Homecoming no es un banco ni da asesoría. Los números son estimaciones y las decisiones son tuyas.',
      lg_read_priv: 'Leer la política de privacidad', lg_read_terms: 'Leer los términos', lg_ver: 'Versión del {date}' });
    Object.assign(I18N.en, {
      lg_onb: `By starting, you agree to the ${LINK('terms.html', 'Terms of Use')} and the ${LINK('privacy.html', 'Privacy Policy')}.`,
      lg_row: 'Privacy and terms',
      lg_p1: 'What you enter stays on your phone. There are no accounts.',
      lg_p2: 'What you enter only leaves your phone if you turn on calendar reminders, or write to us on WhatsApp.',
      lg_p3: 'Homecoming is not a bank and does not give advice. The numbers are estimates and the decisions are yours.',
      lg_read_priv: 'Read the privacy policy', lg_read_terms: 'Read the terms', lg_ver: 'Version of {date}' });
  } catch (e) {}

  const q = (s, r) => (r || document).querySelector(s);

  // bienvenida, primera pantalla: la línea debajo de la frase de la privacidad
  function bienvenida(){
    const pv = q('#view section.onb-barrio .onb-priv'); if (!pv) return;
    let ln = pv.parentNode.querySelector('.lg-onb');
    if (!ln) { ln = document.createElement('p'); ln.className = 'hint onb-priv lg-onb'; pv.after(ln); }
    const h = t('lg_onb'); if (ln.dataset.h !== h) { ln.innerHTML = h; ln.dataset.h = h; }
  }

  // Ajustes › «Tus datos»: la fila, primera del grupo
  function fila(){
    const f = q('#view .aj-grupo[data-g="datos"] .aj-filas'); if (!f) return;
    let b = f.querySelector('[data-action="lg-legal"]');
    if (!b) { b = document.createElement('button'); b.type = 'button'; b.className = 'door'; b.dataset.action = 'lg-legal';
      b.innerHTML = '<span class="dl"></span><span class="chev" aria-hidden="true">›</span>'; }
    if (f.firstElementChild !== b) f.insertBefore(b, f.firstElementChild);
    const dl = b.querySelector('.dl'); if (dl.textContent !== t('lg_row')) dl.textContent = t('lg_row');
  }

  function hoja(){
    openSheet(`<h3>${t('lg_row')}</h3><p class="body lg-p">${t('lg_p1')}</p><p class="body lg-p">${t('lg_p2')}</p><p class="body lg-p">${t('lg_p3')}</p>
      <div class="btnrow lg-leer"><a class="btn wide" style="text-decoration:none" href="${POLITICA()}" target="_blank" rel="noopener">${t('lg_read_priv')}</a></div>
      <div class="btnrow lg-leer"><a class="btn soft wide" style="text-decoration:none" href="${TERMINOS()}" target="_blank" rel="noopener">${t('lg_read_terms')}</a></div>
      <p class="hint lg-ver">${t('lg_ver', { date: legalFecha() })}</p>
      <div class="btnrow set-back"><button class="btn soft wide" data-action="sheet-back">${t('ob_back')}</button></div>`, { k: 'legal', f: hoja });
  }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-action="lg-legal"]'); if (b) hoja(); });

  const correr = () => { try { bienvenida(); fila(); } catch (e) { setTimeout(() => { throw e; }); } };
  (window.__v8runs = window.__v8runs || []).push(correr);   // 06-render-al-momento.js lo corre al terminar render()
  new MutationObserver(() => { if (q('#view section.onb-barrio .onb-priv:not(.lg-onb)') && !q('#view .lg-onb')) correr();
    else if (q('#view .aj-grupo[data-g="datos"] .aj-filas') && !q('#view [data-action="lg-legal"]')) correr(); }).observe(document.body, { childList: true, subtree: true });
  correr();
})();
