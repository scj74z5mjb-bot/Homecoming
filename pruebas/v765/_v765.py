"""_v765.py · lo que comparten las pruebas de la v7.65 «Textos» (spec «6n, v7.65 · Textos»). No es una prueba.

Se apoya en v764/_v764.py (Playwright, reloj fijo, el estado escrito a mano y puesto en localStorage desde una página del mismo origen que no es
la app, un JSON por caso, claves «ok_*» que deben ser verdaderas, «ok_control_*» que demuestran que el caso mide algo, «info_*» que solo se leen,
«errores*» vacíos, assert al final).
Los textos esperados se copian aquí del spec 6n (tablas T1, T1b y el anexo A): la prueba no los toma de la app. Para llegar a cada pantalla se
usa lo que ya existía en la v7.64 (pestañas, Ajustes, data-action de las hojas, #sheet).

Ojo (regla 12): estas pruebas las escribió el mismo que construye la v7.65 (no había otro agente a mano en esta sesión). Los textos salen del
spec, no de la pantalla; cada prueba se vio fallar con la v7.64 (salvo t65-p32, que es solo de regresión) y con un mutante de la app nueva.
"""
import os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v764'))
from _v764 import *  # noqa: E402,F401,F403
from _v764 import correr_casos, solo_este, js, t, con_estado, a_pestana, abrir_ajustes, texto_hoja, titulo_hoja, tocar_marcado, tocar_texto, cargar_ejemplo, EST, EST_PAGOS, estado, deuda, pago, esperar, cerrar_hoja, ir, ANCHOS, RELOJ  # noqa: E402,F401


def limpio(s):
    """Un texto del diccionario como se ve: sin etiquetas y con los espacios duros como espacios."""
    return re.sub(r'<[^>]+>', '', s or '').replace(' ', ' ').replace(' ', ' ')


async def diccionario(pg):
    return await pg.evaluate("()=>{try{return {es:I18N.es,en:I18N.en}}catch(e){return null}}")


async def poner_idioma(pg, lang):
    """Cambia el idioma como lo guarda la app (S.lang) y vuelve a dibujar."""
    await pg.evaluate("(l)=>{S.lang=l;save(true);render(true)}", lang); await esperar(pg, 400)
# ---------------------------------------------------------------- renglones de un texto (para «un renglón» y «dos renglones»)
# renglones(e): cuántos renglones ocupa el texto de e (los tops distintos de los rectángulos de cada letra, con 3 px de tolerancia)
RENGLONES_JS = r"""
const renglones=(e)=>{if(!e)return null;const tops=[];const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let tn;
  while(tn=w.nextNode()){const s=tn.textContent;for(let i=0;i<s.length;i++){if(!s[i].trim())continue;const rg=document.createRange();rg.setStart(tn,i);rg.setEnd(tn,i+1);
    for(const q of rg.getClientRects()){if(q.width<=0)continue;if(!tops.some(t=>Math.abs(t-q.top)<3))tops.push(q.top)}}}return tops.length};
"""
