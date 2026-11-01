"""c12-textos · 6u.3 y 6u.5 (regla 7): los textos nuevos, los que cambian y los que salen, en español y en inglés.

  nuevos      las 29 claves de 6u.5 (bg_*, incluidas bg_over_row y bg_de de 29 oct; g_casa, g_familia, c_*) están en I18N.es y en I18N.en con EXACTAMENTE el texto de la tabla del spec
  cambian     pp_off_1, pp_ct_mn1_b y pf_a_hint dicen lo nuevo de 6u.3, en los dos idiomas (pp_off_1, desde la v7.87, el texto de 6ad.5)
  6ad         6ad.5 (v7.87): pf_row, pp_off_price y la clave nueva bg_all_row dicen lo de la tabla, en los dos idiomas; pp_off_t sigue igual
  existen     «Ya existen y se usan igual»: f_ess, pf_g_com, pf_g_pas, pf_g_gus siguen con su texto en español; Listo y Guardar existen
  salen       pp_s2a_n, pf_g_rec y bg_all_one (1A, 29 oct) ya no están en ninguno de los dos idiomas; ningún texto del diccionario es «Sin grupo», «Esta semana» ni «Por semana»
              (ni sus pares en inglés), y esas frases no se ven en Tu plata, Hoy ni en las hojas con el PRO prendido
  paridad     las mismas claves en español y en inglés (paridad 1:1, regla 7); las claves nuevas con los mismos {marcadores} en los dos
  pantalla    nada de «undefined», «NaN», «{marcador}» o una clave suelta en Tu plata, Hoy y las hojas, en español e inglés; sin errores «i18n missing»;
              el idioma de la pantalla es el del estado (ninguna frase del otro idioma de 6u.5)
  nombres     el nombre de fábrica de cada grupo en la tarjeta es el del idioma (Casa / Home, Comida, Pasajes o gasolina, Familia y salud / Family and health, Gustitos)
Con la v7.70.4 falla: faltan las claves bg_*.
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado  # noqa: E402
from _ui780 import hoja, cerrar_todo, tocar_caja  # noqa: E402
import _textos780 as TT  # noqa: E402

MARCADOR = re.compile(r'\{[a-zA-Z_]+\}')
MALOS = re.compile(r'undefined|NaN|\[object|\{[a-zA-Z_]+\}|\bnull\b')

SECCIONES = [('savings', None), ('today', None)]


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        # aun sin bgState se miden los textos: falla clara por clave
    # ---------------- nuevos
    for lang, tabla in (('es', TT.NUEVOS_ES), ('en', TT.NUEVOS_EN)):
        faltan = [k for k in tabla if k not in D[lang]]
        distintos = {k: D[lang][k] for k, v in tabla.items() if k in D[lang] and D[lang][k] != v}
        R[f'ok_nuevos_{lang}_estan_las_{len(tabla)}_claves'] = not faltan
        if faltan:
            R[f'info_nuevos_{lang}_faltan'] = faltan
        R[f'ok_nuevos_{lang}_dicen_lo_del_spec'] = not faltan and not distintos
        if distintos:
            R[f'info_nuevos_{lang}_distintos'] = {k: [TT.NUEVOS_ES[k] if lang == 'es' else TT.NUEVOS_EN[k], v] for k, v in list(distintos.items())[:6]}
    # ---------------- cambian
    for lang, tabla in (('es', TT.CAMBIAN_ES), ('en', TT.CAMBIAN_EN)):
        distintos = {k: D[lang].get(k) for k, v in tabla.items() if D[lang].get(k) != v}
        R[f'ok_cambian_{lang}_dicen_lo_nuevo'] = not distintos
        if distintos:
            R[f'info_cambian_{lang}_distintos'] = {k: v for k, v in distintos.items()}
    # ---------------- 6ad.5 (v7.87): los textos que cambian y el nuevo, en ES y EN, exactos
    for lang, tabla in (('es', {**TT.CAMBIAN_6AD_ES, **TT.NUEVOS_6AD_ES}), ('en', {**TT.CAMBIAN_6AD_EN, **TT.NUEVOS_6AD_EN})):
        distintos = {k: D[lang].get(k) for k, v in tabla.items() if D[lang].get(k) != v}
        R[f'ok_6ad_{lang}_dicen_lo_de_6ad5'] = not distintos
        if distintos:
            R[f'info_6ad_{lang}_distintos'] = distintos
    # ---------------- existen
    R['ok_existen_los_cuatro_siguen_igual_en_es'] = all(D['es'].get(k) == v for k, v in TT.EXISTEN_ES.items())
    R['ok_existen_Listo_y_Guardar'] = any(v == 'Listo' for v in D['es'].values()) and any(v == 'Guardar' for v in D['es'].values())
    R['ok_existen_en_ingles_los_cuatro_no_estan_vacios'] = all(D['en'].get(k) for k in TT.EXISTEN_ES)
    # ---------------- salen
    for lang in ('es', 'en'):
        R[f'ok_salen_{lang}_claves'] = all(k not in D[lang] for k in TT.SALEN_CLAVES)
    frases = {'es': TT.SALEN_FRASES_ES, 'en': TT.SALEN_FRASES_EN}
    for lang in ('es', 'en'):
        iguales = {k: v for k, v in D[lang].items() if isinstance(v, str) and v.strip() in frases[lang]}
        R[f'ok_salen_{lang}_ningun_texto_es_{"_".join(f.replace(" ", "") for f in frases[lang])}'] = not iguales
        if iguales:
            R[f'info_salen_{lang}_quedan'] = iguales
    # ---------------- paridad
    solo_es = sorted(set(D['es']) - set(D['en']))
    solo_en = sorted(set(D['en']) - set(D['es']))
    R['ok_paridad_las_mismas_claves'] = not solo_es and not solo_en
    if solo_es or solo_en:
        R['info_paridad_solo_es'] = solo_es[:10]
        R['info_paridad_solo_en'] = solo_en[:10]
    malos = [k for k in TT.NUEVOS_ES if k in D['es'] and k in D['en'] and sorted(MARCADOR.findall(D['es'][k])) != sorted(MARCADOR.findall(D['en'][k]))]
    R['ok_paridad_los_marcadores_de_las_claves_nuevas_son_los_mismos'] = not malos
    if malos:
        R['info_paridad_marcadores_distintos'] = malos
    vacios = [k for k in TT.NUEVOS_ES if not D['es'].get(k) or not D['en'].get(k)]
    R['ok_paridad_ninguna_vacia'] = not vacios

    # ---------------- pantalla: Tu plata, Hoy y las hojas, en los dos idiomas, con los casos que hacen salir cada frase
    g = gastos_de({'casa': 50000, 'comida': 30000, 'gustos': 120000}, '2026-10-26') + [gasto(80, '2026-10-27', 25000, OTROS, 'cafe')]
    estados = {
        'activo': lambda: est_base(grp=grp_de(MAQUETA_A), gastos=g),
        'B0': lambda: est_base(grp=None, gastos=g),
        'apagado': lambda: {**est_base(grp=grp_de(MAQUETA_A), gastos=g), 'pro': {**est_base(grp=grp_de(MAQUETA_A), gastos=g)['pro'], 'on': False}},
        'sin_salario': lambda: est_base(grp=grp_de(MAQUETA_A), gastos=g, salary=0),
    }
    malas, vistas, otro_idioma, retiradas = [], 0, [], []
    HOJAS = ["()=>shEss()", "()=>shPro()", "()=>shHand()", "()=>shSettings()", "()=>{try{pfToggle}catch(_){}}"]
    for lang in ('es', 'en'):
        otro = 'en' if lang == 'es' else 'es'
        ajenas = [v for k, v in (TT.NUEVOS_EN if lang == 'es' else TT.NUEVOS_ES).items() if len(v) > 12 and v != (TT.NUEVOS_ES if lang == 'es' else TT.NUEVOS_EN).get(k)]
        for nombre, mk in estados.items():
            est = mk(); est['lang'] = lang
            await aplicar_estado(pg, est, RELOJ)
            for tab_ in ('savings', 'today', 'debts', 'progress'):
                await pg.evaluate("(t)=>{try{closeSheet(true)}catch(_){}tab=t;render(true)}", tab_); await esperar(pg, 120)
                txt = await pg.evaluate("()=>(document.getElementById('view')||{}).innerText||''")
                vistas += 1
                for m in MALOS.finditer(txt):
                    malas.append(f'{lang} {nombre} {tab_}: {txt[max(0, m.start() - 20):m.end() + 20]!r}')
                for a in ajenas:
                    if a in txt:
                        otro_idioma.append(f'{lang} {nombre} {tab_}: {a!r}')
                retiradas.extend(f'{lang} {nombre} {tab_}: {f!r}' for f in frases[lang] if f in txt)
            await aplicar_estado(pg, est, RELOJ)
            for js in HOJAS[:4]:
                await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await esperar(pg, 100)
                try:
                    await pg.evaluate(js); await esperar(pg, 350)
                except Exception as e:                                  # noqa: BLE001
                    continue
                h = await hoja(pg)
                if h.get('abierta'):
                    vistas += 1
                    for m in MALOS.finditer(h['texto']):
                        malas.append(f'{lang} {nombre} hoja {js[8:20]}: {h["texto"][max(0, m.start() - 20):m.end() + 20]!r}')
                    for a in ajenas:
                        if a in h['texto']:
                            otro_idioma.append(f'{lang} {nombre} hoja: {a!r}')
                    retiradas.extend(f'{lang} {nombre} hoja: {f!r}' for f in frases[lang] if f in h['texto'])
            await cerrar_todo(pg)
        # los textos de la tarjeta en su idioma
        est = estados['activo'](); est['lang'] = lang
        await aplicar_estado(pg, est, RELOJ)
        card = await pg.evaluate("()=>(document.getElementById('bgCard')||{}).innerText||''")
        R[f'ok_pantalla_{lang}_la_tarjeta_dice_el_titulo_y_la_frase'] = hay(TT.NUEVOS_ES['bg_title'] if lang == 'es' else TT.NUEVOS_EN['bg_title'], card) and \
            hay(TT.NUEVOS_ES['bg_hint'] if lang == 'es' else TT.NUEVOS_EN['bg_hint'], card)
        # nombres de fábrica
        nombres = {'es': ['Casa', 'Comida', 'Pasajes o gasolina', 'Familia y salud', 'Gustitos'], 'en': [D['en'].get(NOMBRE_CLAVE[i], NOMBRE_CLAVE[i]) for i in IDS]}[lang]
        cajas = await pg.evaluate("()=>[...document.querySelectorAll('#bgCard [data-g]')].map(c=>c.innerText)")
        R[f'ok_nombres_{lang}_de_fabrica_en_la_tarjeta'] = len(cajas) == 5 and all(hay(n, c) for n, c in zip(nombres, cajas))
        try:
            # 6u.5 `bg_de` «de {amount}» / «of {amount}» en la cajita (con r ≥ 0 y monto)
            TL = TT.NUEVOS_ES if lang == 'es' else TT.NUEVOS_EN
            bs = await pg.evaluate("()=>bgState()")
            sin_pasar = [(x['id'], x['a']) for x in bs['grp'] if x['a'] > 0 and x['r'] >= 0]
            cj = await pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#bgCard [data-g]')].map(c=>[c.getAttribute('data-g'),c.innerText]))")
            R[f'ok_bg_de_{lang}_la_cajita_dice_de_el_monto'] = bool(sin_pasar) and all(hay(TL['bg_de'].replace('{amount}', din(a)), cj.get(i, '')) for i, a in sin_pasar)
            # 6u.1, última línea de «Decidido» y 6u.4 2 (1A, 29 oct 08:14:42Z): `bg_all_one` ya no existe; con 1 o 2 gastos en la hoja de un grupo
            # no sale ningún «Ver…gastos ›»; con 3 sale `bg_all` «Ver los 3 gastos ›» / «See all 3 expenses ›»
            for n_ in (1, 2, 3):
                gs_ = [gasto(90 + j, '2026-10-26', 10000 * (j + 1), 'comida') for j in range(n_)]
                e4 = est_base(grp=grp_de(MAQUETA_A), gastos=gs_); e4['lang'] = lang
                await aplicar_estado(pg, e4, RELOJ)
                await tocar_caja(pg, 'comida')
                hh = await hoja(pg)
                hay_ver = [b_['texto'] for b_ in hh.get('botones', []) if '›' in b_['texto'] and re.search(r'gastos|expenses|el gasto|the expense', b_['texto'], re.I)]
                if n_ < 3:
                    R[f'ok_1A_{lang}_con_{n_}_gasto_la_hoja_no_trae_Ver_gastos'] = not hay_ver
                    if hay_ver:
                        R[f'info_1A_{lang}_{n_}_botones'] = hay_ver
                else:
                    R[f'ok_1A_{lang}_con_3_gastos_dice_{TL["bg_all"].replace("{n}", "3").replace(" ", "_")}'] = any(hay(TL['bg_all'].replace('{n}', '3'), t_) for t_ in hay_ver)
                await cerrar_todo(pg)
            # 6u.2 B7 (3B): el nombre de la fila #bgMore según lo que trae, en el idioma de la app
            for nom_, gs_, clave_ in (
                    ('solo_otros', gastos_de({'casa': 50000}, '2026-10-26') + [gasto(81, '2026-10-27', 25000, OTROS, 'cafe')], 'bg_other'),
                    ('solo_pasado', gastos_de({'casa': 850000}, '2026-10-26'), 'bg_over_row'),
                    ('ambos', gastos_de({'casa': 850000}, '2026-10-26') + [gasto(82, '2026-10-27', 25000, OTROS, 'cafe')], 'bg_more_row')):
                e3 = est_base(grp=grp_de(MAQUETA_A), gastos=gs_); e3['lang'] = lang
                await aplicar_estado(pg, e3, RELOJ)
                nombre_fila = await pg.evaluate("""()=>{const b=document.getElementById('bgMore');if(!b)return null;const t=(b.innerText||'').replace(/\\s+/g,' ').trim();return t.split(/[−-]?[₡$]/)[0].trim()}""")
                R[f'ok_3B_{lang}_{nom_}_la_fila_se_llama_{TL[clave_].replace(" ", "_")}'] = nombre_fila == TL[clave_]
                if nombre_fila != TL[clave_]:
                    R[f'info_3B_{lang}_{nom_}'] = nombre_fila
        except Exception as ex:                      # noqa: BLE001  (con la v7.70.4 no hay bgState ni tarjeta: falla clara, no una excepción)
            R[f'ok_bg_nuevos_{lang}_se_pudieron_medir'] = False
            R[f'info_bg_nuevos_{lang}_error'] = str(ex)[:160]
    R['info_pantallas_y_hojas_revisadas'] = vistas
    R['ok_pantalla_nada_de_undefined_NaN_o_marcadores'] = not malas
    if malas:
        R['info_pantalla_malas'] = malas[:6]
    R['ok_salen_las_frases_no_se_ven_en_ninguna_pantalla'] = not retiradas
    if retiradas:
        R['info_salen_se_ven'] = retiradas[:6]
    R['ok_pantalla_ninguna_frase_del_otro_idioma'] = not otro_idioma
    if otro_idioma:
        R['info_pantalla_otro_idioma'] = otro_idioma[:6]
    falta_clave = [e for e in errs if 'i18n' in e.lower() or 'missing' in e.lower()]
    R['ok_pantalla_sin_errores_de_i18n'] = not falta_clave
    if falta_clave:
        R['info_pantalla_errores_i18n'] = falta_clave[:4]
    R['errores'] = [e for e in errs if e not in falta_clave]
    return R


if __name__ == '__main__':
    solo_este('c12-textos', caso)
