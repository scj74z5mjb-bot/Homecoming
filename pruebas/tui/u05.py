"""u05 · T4b y T4a: en «Más» y en «Tu respaldo» hay «Atrás»; en «Más» va antes de «Borrar todo», que sigue de último (6l A F5, B.4).
«Atrás» y los botones secundarios («Descargar respaldo», «Exportar CSV», «Restaurar», «Ver el recorrido otra vez»; en «Tu respaldo», «Conectar…»)
van en --text (Wilmer, 6 oct: «que esté en blanco también»), de día y de noche. Sin cambios, «Atrás» vuelve a Ajustes.
CONTROL: «Borrar todo» es el último botón de «Más» y va en rojo (pasa con 1ab6204).
Falla con 1ab6204: no hay «Atrás» en esas hojas y .btn.soft va en --cta (azul)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

BOTONES = """()=>{const vis=e=>{const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>1&&r.height>1&&cs.visibility!=='hidden'&&cs.display!=='none'};
  const txt=e=>e.innerText.replace(/[\\u2039\\u203a]/g,'').replace(/\\s+/g,' ').trim();
  const sh=document.getElementById('sheet');const box=sh&&sh.classList.contains('open')?sh:document.getElementById('view');
  const L=[...box.querySelectorAll('button')].filter(b=>vis(b)&&!b.closest('#confirm'));
  return L.map(b=>({t:txt(b).slice(0,40),cls:b.className,color:getComputedStyle(b).color,act:b.dataset.action||null,top:Math.round(b.getBoundingClientRect().top)}))}"""


async def caso(nueva, motor):
    R = {}
    for tema in ('dark', 'light'):
        ctx, pg, errs = await nueva(oscuro=(tema == 'dark'), init='window.HC_RESPALDO=true')   # v7.62 · U1: «Tu respaldo ›» está apagado en la beta; la prueba es de su «Atrás»
        await inyectar(pg, estado(tres_deudas(), theme=tema))
        TXT, RED = await token(pg, '--text'), (await token(pg, '--red-text') or await token(pg, '--red'))  # v7.81.1 · spec 6x.1 (K007): las palabras rojas, también «Borrar todo», usan --red-text (de noche #F47C7C)
        for puerta, k in (('mas', 'set_more'), ('respaldo', 'set_sync_door')):
            await ajustes_abrir(pg)
            await tocar_fila_ajuste(pg, await pg.evaluate("(k)=>I18N.es[k]", k))
            B = await pg.evaluate(BOTONES); R[f'{tema}_{puerta}'] = B
            ia = max([i for i, b in enumerate(B) if b['t'] in ('Atrás', 'Back')], default=None)   # el de abajo (si la pantalla trae otro «‹ Atrás» arriba, no cuenta)
            ir_ = next((i for i, b in enumerate(B) if b['act'] == 'reset'), None)
            sec = [b for b in B if 'soft' in (b['cls'] or '').split()]
            if puerta == 'mas':
                R[f'ok_{tema}_control_borrar_todo_ultimo_y_rojo'] = ir_ is not None and ir_ == len(B) - 1 and B[ir_]['color'] == RED
                R[f'ok_{tema}_mas_atras_justo_antes_de_borrar_todo'] = ia is not None and ir_ is not None and ia == ir_ - 1 and B[ia]['top'] < B[ir_]['top']
            else:
                R[f'ok_{tema}_respaldo_atras_de_ultimo'] = ia is not None and ia == len(B) - 1   # con el respaldo apagado no hay «Borrar…» en esta hoja
            R[f'ok_{tema}_{puerta}_atras_en_text'] = ia is not None and B[ia]['color'] == TXT
            R[f'ok_{tema}_{puerta}_secundarios_en_text'] = len(sec) >= 1 and all(b['color'] == TXT for b in sec)
            if ia is not None:
                await pg.evaluate("""(i)=>{const sh=document.getElementById('sheet');const box=sh&&sh.classList.contains('open')?sh:document.getElementById('view');
                  const L=[...box.querySelectorAll('button')].filter(b=>{const r=b.getBoundingClientRect(),cs=getComputedStyle(b);return r.width>1&&r.height>1&&cs.visibility!=='hidden'&&cs.display!=='none'&&!b.closest('#confirm')});
                  L[i].setAttribute('data-tui','1')}""", ia)
                await pg.click('[data-tui="1"]'); await esperar(pg, 600)
                mas = await fila_ajuste(pg, await pg.evaluate("I18N.es.set_more"))
                R[f'ok_{tema}_{puerta}_atras_vuelve_a_ajustes'] = bool(mas) and not await confirm_abierta(pg)
            else:
                R[f'ok_{tema}_{puerta}_atras_vuelve_a_ajustes'] = False
            await limpiar(pg)
            if await boton_por_texto(pg, r'^(Atrás|Back)$', '#view'):
                await pg.click('[data-tui="1"]'); await esperar(pg, 500)
        # CONTROL (crítica): el cambio a --text es solo en Ajustes y sus pantallas (T4a); fuera de Ajustes los botones secundarios siguen como hoy.
        # «Cambiar mi pago» (Deudas, .btn.soft) en --cta. Atrapa el cambio global de .btn.soft (pasa con 1ab6204).
        await limpiar(pg)
        await ir(pg, 'debts')
        fuera = await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=budget]');return b?getComputedStyle(b).color:null}")
        CTA = await token(pg, '--cta')
        R[f'{tema}_fuera_de_ajustes'] = [fuera, CTA]
        R[f'ok_{tema}_control_fuera_de_ajustes_sigue_en_cta'] = fuera is not None and fuera == CTA
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u05', caso)
