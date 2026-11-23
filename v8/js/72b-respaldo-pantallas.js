/* Pantallas del respaldo de un solo teléfono (spec 6v8.49 punto 3). Sin texto nuevo. Va antes de la capa 73, que envuelve syncJoin y syncConfirm.
   - Sin «Conectar otro teléfono»: la fila no sale y syncPair no hace nada (en la beta el servidor no tiene códigos, 2 e).
   - «Tengo una clave de rescate» y «Ya uso Homecoming en otro teléfono» llevan a «Traer tus datos», que acepta solo la clave de rescate (32 caracteres);
     un código de 10 da sy_err_fmt.
   - ui-01 (hallazgo 9): sin internet o con un error del servidor dice sy_err_net; sy_err_key solo si el servidor dice que no hay datos con esa clave
     (404 de la bóveda o 401) o si lo que llega no se abre con esa clave.
   - ui-08 (33): dos toques en «Seguir» no muestran un error: mientras busca, el botón queda apagado (disabled, aria-busy) y un segundo toque no hace nada.
   - ui-09 (34): al activar sin internet, el aviso dice sy_st_off, igual que el estado.
   - ui-15 (31) ya se cumple en la base (la pila de hojas de 6e8 vuelve a la hoja del respaldo); no se toca. Lo mide pant49.cjs p6, como control.
   - ui-06 (29): «Respaldado hoy a las 1:19 a. m.» sin doble punto.
   Solo se ve con el respaldo encendido (SW_RESPALDO). window.__v8Pant49 = false deja la base como estaba (solo pruebas). */
(function () {
  if (window.__v8Pant49 === false || typeof syncJoin !== 'function') return;

  const fila = () => `<div class="btnrow"><button class="btn soft wide" data-action="sync-pair">${t('sy_pair_btn')}</button></div>`;
  const block0 = syncBlock;
  syncBlock = function () { return block0.apply(this, arguments).replace(fila(), ''); };
  syncPair = async function () {};

  const st0 = syncStatus;
  syncStatus = function () { return String(st0.apply(this, arguments)).replace(/\.\.$/, '.'); };

  let buscando = false;
  syncJoin = async function () {
    if (buscando) return;
    const btn = document.querySelector('#sheet [data-action="sync-join-go"]');
    buscando = true; if (btn) { btn.disabled = true; btn.setAttribute('aria-busy', 'true'); }
    try { await traer(); }
    finally { buscando = false; if (btn && btn.isConnected) { btn.disabled = false; btn.removeAttribute('aria-busy'); } }
  };
  async function traer() {
    const v = normKey(($('syIn') || {}).value); syErr('');
    if (!/^[0-9A-HJKMNP-TV-Z]{32}$/.test(v)) { syErr('sy_err_fmt'); return; }
    let K, g;
    try { K = await syncKeys(v); g = await syncReq('GET', '/v/' + K.vid, null, K.tok); } catch (e) { syErr('sy_err_net'); return; }
    if (g.s === 401 || (g.s === 404 && g.d && g.d.error === 'no')) { syErr('sy_err_key'); return; }
    if (g.s !== 200 || !g.d) { syErr('sy_err_net'); return; }
    let R;
    try { R = await unseal(K.key, g.d, K.vid); } catch (e) { syErr('sy_err_key'); return; }
    if (!okShared(cleanPays(cleanPro(R)))) { syErr('sy_err_key'); return; }
    normPlan(R);   // como en la base (v7.51 · V750-6): la copia común queda igual que S
    const own = !onb() && !S.demo && (S.debts.length || S.payments.length);
    if (own && !(await ask(t('sy_join_replace'), t('sy_go')))) return;
    keepPro(R, shared()); applyShared(R); debtNextCuo = false; S.onboarded = true;
    SY = { r: v, ver: g.d.ver, base: SJ(R), at: Date.now() }; syncMsg = ''; syncSave(); save(true);
    try { localStorage.removeItem(KEY + '.wiz'); } catch (e) {}
    wiz = null; tab = 'today'; closeSheet(true); setScr = null; applyTheme(); render(); toast(t('sy_joined'));
  }

  const conf0 = syncConfirm;
  syncConfirm = async function () {
    const r = await conf0.apply(this, arguments);
    if (SY && !SY.ver && syncMsg === 'off') toast(t('sy_st_off'));
    return r;
  };

})();
