"""v780mutantes_app.py · la prueba de la prueba contra la app construida (no contra la maqueta).

Arma copias de una app de la v7.80 (una carpeta app/) con UN cambio a propósito cada una, corre contra cada copia los casos de v780test.py que ese
cambio tiene que romper y dice cuál falló y con qué mensaje. Un mutante «vivo» (ningún caso lo ve) es un hueco de la prueba.
Los cambios son de la app de proto/v780-wip (ba2b7033, la v7.80.1; los de las rondas anteriores se ajustaron a ese texto); cada uno reemplaza un texto que aparece UNA vez en index.html (si no, el mutante se salta y
lo dice: la app cambió y hay que ajustar el texto). Los mutantes q*, b3_*, d5_*, a1_*, a3_* y bg_de son de las decisiones 80-Q y de 2B y 3B (29 oct).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium
  python v780mutantes_app.py <carpeta app> [mutante ...]       (PARALELO=3 corre tres a la vez; LISTAR=1 solo los nombra)
Las copias quedan en una carpeta temporal que se borra al final.
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import os, re, shutil, subprocess, sys, tempfile, concurrent.futures

AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(AQUI, '..', 'app')
ELEGIDOS = sys.argv[2:]

# nombre: (texto viejo, texto nuevo, casos que lo tienen que ver)
M = {
    # ---- 80-Q1 · el total de «Tu mes»
    'queda_sin_G': ("function leftNow(){return freeCash()-bgState().G;}", "function leftNow(){return freeCash();}", ['c03']),
    # ---- 3B · el nombre de la fila #bgMore
    'b3_nombre_siempre_Otros_y_lo_que_te_pasaste': ("t(BS.O>.004&&BS.G-BS.O>.004?'bg_more_row':BS.O>.004?'bg_other':'bg_over_row')", "t('bg_more_row')", ['c03', 'c12']),
    'b3_sin_Lo_que_te_pasaste': ("BS.O>.004?'bg_other':'bg_over_row')", "BS.O>.004?'bg_other':'bg_other')", ['c03', 'c12']),
    'b3_texto_es_de_bg_over_row': ('bg_over_row:"Lo que te pasaste"', 'bg_over_row:"Lo pasado"', ['c12']),
    # ---- 2B / D5 · la barrita rayada
    'd5_sin_rayas': ("repeating-linear-gradient(135deg,var(--c) 0 6px,transparent 6px 10px)", "linear-gradient(var(--c),var(--c))", ['c03']),
    'd5_rayas_a_45': ("repeating-linear-gradient(135deg,var(--c) 0 6px,transparent 6px 10px)", "repeating-linear-gradient(45deg,var(--c) 0 6px,transparent 6px 10px)", ['c03']),
    'd5_rayas_de_3_px': ("repeating-linear-gradient(135deg,var(--c) 0 6px,transparent 6px 10px)", "repeating-linear-gradient(135deg,var(--c) 0 3px,transparent 3px 7px)", ['c03']),
    'd5_sin_borde': (".bg-b.over{box-shadow:inset 0 0 0 1.5px var(--c)}", ".bg-b.over{}", ['c03']),
    'd5_borde_de_3_px': (".bg-b.over{box-shadow:inset 0 0 0 1.5px var(--c)}", ".bg-b.over{box-shadow:inset 0 0 0 3px var(--c)}", ['c03']),
    'd5_borde_rojo': (".bg-b.over{box-shadow:inset 0 0 0 1.5px var(--c)}", ".bg-b.over{box-shadow:inset 0 0 0 1.5px var(--red)}", ['c03']),
    'd5_rayada_tambien_en_cero': ("sub+bgB(g.c,g.a>0?bgPct(g.s,g.a):g.s>0?100:0,g.s>g.a)", "sub+bgB(g.c,g.a>0?bgPct(g.s,g.a):g.s>0?100:0,g.s>=g.a)", ['c03']),
    # ---- 80-Q8 · la cajita que se pasó no dice «de {a}»
    'q8_cajita_con_de': ("g.a>0?(g.r<0?`<b>${t('bg_over')}</b>`:t('bg_de',{amount:money(g.a)})):g.s>0?t('bg_none'):''",
                         "g.a>0?(g.r<0?`<b>${t('bg_over')}</b> `+t('bg_de',{amount:money(g.a)}):t('bg_de',{amount:money(g.a)})):g.s>0?t('bg_none'):''", ['c03']),
    'bg_de_sin_la_palabra': ("(g.r<0?`<b>${t('bg_over')}</b>`:t('bg_de',{amount:money(g.a)}))", "(g.r<0?`<b>${t('bg_over')}</b>`:money(g.a))", ['c03', 'c12']),
    # ---- 80-Q2 · la hoja del grupo que se pasó
    'q2_hoja_dice_Te_quedan_con_menos': ("(g.r>=0?t('bg_left_of'", "(true?t('bg_left_of'", ['c11']),
    # ---- 80-Q11 · «Quitar» vuelve a la hoja de donde se abrió
    'q11_quitar_cierra_todo': ("S.pro.g=S.pro.g.filter(z=>!(z&&z.id===id));save();closeSheet();render(true);", "S.pro.g=S.pro.g.filter(z=>!(z&&z.id===id));save();closeSheet(true);render(true);", ['c11']),
    # ---- bg_all_one
    # ---- 80-Q9 · «Cuánto va a cada grupo»
    'q9_sin_placeholder': ('placeholder="${t(BG_NK[g.id])}" maxlength="30"', 'maxlength="30"', ['c11']),
    'q9_sin_foco_en_el_monto': ("{k:'bgsplit',f:()=>shBgSplit(true)},'input[id^=bgA_]');", "{k:'bgsplit',f:()=>shBgSplit(true)});", ['c11']),  # v7.99: el ancla ya no termina en «}» (6aw.2 d mide los nombres después de abrir); edición del hilo de App, solo el ancla
    'q9_nombre_de_fabrica_como_valor': ('value="${esc(g.n)}" placeholder', 'value="${esc(g.n||t(BG_NK[g.id]))}" placeholder', ['c11']),
    # ---- 80-Q10 · botones de color
    'q10_boton_de_color_cuadrado': (".bg-cbtn{flex:none;width:48px;height:48px;border-radius:50%", ".bg-cbtn{flex:none;width:48px;height:48px;border-radius:8px", ['c11']),
    'q10_los_otros_sin_borde': (".bg-ci{display:block;box-sizing:border-box;width:48px;height:48px;border-radius:50%;background:var(--c);border:3px solid transparent}.bg-c.on .bg-ci{border-color:var(--text)}",
                                ".bg-ci{display:block;box-sizing:border-box;width:48px;height:48px;border-radius:50%;background:var(--c);border:0}.bg-c.on .bg-ci{border:3px solid var(--text)}", ['c11']),
    'q10_borde_de_2_px': (".bg-c.on .bg-ci{border-color:var(--text)}", ".bg-c.on .bg-ci{border-color:var(--text);border-width:2px}", ['c11']),
    'q10_borde_en_el_azul': (".bg-c.on .bg-ci{border-color:var(--text)}", ".bg-c.on .bg-ci{border-color:var(--cta)}", ['c11']),
    # ---- 80-Q1 (4A, 29 oct 08:14:42Z) · el total de «Tu mes»: con free − G < 0 dice «No alcanza por {G − free}» también cuando free ≥ 0
    'q1_4A_rotulo_mira_free_y_no_free_menos_G': ("<span class=\"name\">${t(LN>=0?'mn_left_eb':'mn_short')}</span>", "<span class=\"name\">${t(free>=0?'mn_left_eb':'mn_short')}</span>", ['c03']),
    'q1_4A_monto_vuelve_al_menos_con_free_positivo': ("<span class=\"amt\">${LN>=0?pfSigned(LN):money(-LN)}</span><span class=\"chev\"", "<span class=\"amt\">${free>=0?pfSigned(LN):money(-LN)}</span><span class=\"chev\"", ['c03']),
    'q1_4A_rotulo_nunca_dice_No_alcanza': ("<span class=\"name\">${t(LN>=0?'mn_left_eb':'mn_short')}</span>", "<span class=\"name\">${t('mn_left_eb')}</span>", ['c03']),
    # ---- 1A (29 oct 08:14:42Z) · «Ver los {n} gastos ›» solo con más de 2 gastos (6u.4 2)
    'a1_ver_los_siempre_que_hay_gastos': ("${L.length>2?`<div class=\"doors\">", "${L.length>0?`<div class=\"doors\">", ['c11']),
    'a1_ver_los_con_2_o_mas': ("${L.length>2?`<div class=\"doors\">", "${L.length>1?`<div class=\"doors\">", ['c11']),
    'a1_ver_los_solo_con_4_o_mas': ("${L.length>2?`<div class=\"doors\">", "${L.length>3?`<div class=\"doors\">", ['c11']),
    # ---- 3A (29 oct 08:14:42Z; 80-Q9) · el nombre del grupo con el borde y el fondo de los otros campos
    'a3_nombre_sin_borde': (".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text)}", ".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text);border:0}", ['c11']),
    'a3_nombre_sin_fondo': (".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text)}", ".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text);background:transparent}", ['c11']),
    'a3_nombre_con_otro_color_de_borde': (".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text)}", ".bg-name{display:block;width:100%;box-sizing:border-box;margin:0 0 8px;font:600 1rem/1.4 var(--ui);color:var(--text);border-color:var(--red)}", ['c11']),
    # ---- 80-Q3 · «<» y «>» en los nombres
    'q3_al_teclear_si_entran': ("g.n=c.slice(0,30);}else g.v=el.value;", "g.n=v.slice(0,30);}else g.v=el.value;", ['c11']),
    'q3_archivo_descarta_los_grupos': ("const n=typeof g.n==='string'&&!/[<>]/.test(g.n)?cleanName(g.n).slice(0,30):'';", "if(typeof g.n==='string'&&/[<>]/.test(g.n))return null;const n=typeof g.n==='string'?cleanName(g.n).slice(0,30):'';", ['c07']),
    'q3_archivo_deja_el_nombre': ("const n=typeof g.n==='string'&&!/[<>]/.test(g.n)?cleanName(g.n).slice(0,30):'';", "const n=typeof g.n==='string'?cleanName(g.n).slice(0,30):'';", ['c07']),
    # ---- 80-Q4 · montos en 0 guardados
    'q4_ceros_guardados_se_descartan': ("return sum>0||zero?BG_IDS", "return sum>0?BG_IDS", ['c07']),
    'q4_archivo_con_suma_cero_entra': ("return sum>0||zero?BG_IDS", "return BG_IDS", ['c07']),
    # ---- 80-Q5 · las puertas «Lo básico»
    'q5_la_fila_de_Tu_mes_abre_la_hoja_vieja': ("case 'ess':if(pfReady())bgGo();else shEss();break;", "case 'ess':shEss();break;", ['c11']),
    # ---- 80-Q6 · B0: título + puerta, «Pegar lo del banco» debajo
    'q6_B0_pegar_arriba': ("if(!B.ok)return `<section class=\"card\" id=\"bgCard\"><div class=\"eyebrow\">${t('bg_title')}</div><div class=\"doors\">${door('bg-split',t('bg_start'))}</div></section>${paste}`;",
                           "if(!B.ok)return `${paste}<section class=\"card\" id=\"bgCard\"><div class=\"eyebrow\">${t('bg_title')}</div><div class=\"doors\">${door('bg-split',t('bg_start'))}</div></section>`;", ['c06']),
    'q6_B0_sin_titulo': ("if(!B.ok)return `<section class=\"card\" id=\"bgCard\"><div class=\"eyebrow\">${t('bg_title')}</div><div", "if(!B.ok)return `<section class=\"card\" id=\"bgCard\"><div", ['c06']),
}


def correr(nombre, base, tmp):
    viejo, nuevo, casos = M[nombre]
    d = os.path.join(tmp, nombre)
    shutil.copytree(base, d)
    p = os.path.join(d, 'index.html')
    s = open(p, encoding='utf-8').read()
    n = s.count(viejo)
    if n != 1:
        return nombre, 'SALTADO', f'el texto aparece {n} veces, no 1 (la app cambió: ajustar el mutante)', casos
    open(p, 'w', encoding='utf-8').write(s.replace(viejo, nuevo))
    env = dict(os.environ, SOLO=','.join(casos))
    r = subprocess.run([sys.executable, os.path.join(AQUI, 'v780test.py'), d], capture_output=True, text=True, env=env, cwd=AQUI)
    fallas = re.findall(r'"caso": "([^"]+)"[\s\S]*?"_resultado": "(PASA|FALLA[^"]*)"', r.stdout)
    vistos = [f'{c}: {res[7:] if res.startswith("FALLA") else res}' for c, res in fallas if res.startswith('FALLA')]
    shutil.rmtree(d, ignore_errors=True)
    return nombre, ('MUERTO' if vistos else 'VIVO'), ' | '.join(vistos)[:600], casos


def main():
    if os.environ.get('LISTAR'):
        for k, (_, _, c) in M.items():
            print(k, c)
        return
    nombres = ELEGIDOS or list(M)
    tmp = tempfile.mkdtemp(prefix='v780mut_')
    vivos = []
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.environ.get('PARALELO', '3'))) as ex:
            for nombre, estado, detalle, casos in ex.map(lambda n: correr(n, APP, tmp), nombres):
                print(f'{estado:8} {nombre}  [{",".join(casos)}]  {detalle}', flush=True)
                if estado != 'MUERTO':
                    vivos.append(nombre)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'\n{len(nombres) - len(vivos)} de {len(nombres)} mutantes los ve la prueba' + (f'; vivos o saltados: {vivos}' if vivos else ''))
    sys.exit(1 if vivos else 0)


if __name__ == '__main__':
    main()
