# A3b con cuenta regresiva (Wil 30 oct 04:10:27Z). Solo fotos.
import asyncio, json, sys
from playwright.async_api import async_playwright
import maqp, maqv3
from maqp import shot, HOY, DESP, FUE, CINCO
from maqv3 import head, card, falta, hoy_de, DESP5, FUE5

def A3bc(L,fue=()):
  hoy=hoy_de(fue); k=len(fue); n,c,ms,ml,p=L[0]
  cd=lambda m,big=False: f'<span style="display:block;margin-top:3px;font-size:{"1.0625rem" if big else ".9375rem"};font-family:inherit"><b style="display:inline;font-family:inherit;font-size:inherit">{falta(hoy,m)}</b><span style="color:var(--muted)"> · {m}</span></span>'
  rows=f'<div class="r3-row r3-next" style="--c:var(--d{c})"><i class="r3-num" style="--c:var(--d{c})">{k+1}</i><span class="n"><small>LA PRÓXIMA</small><b>{n}</b>{cd(ms,True)}</span></div>'
  rows+=''.join(f'<div class="r3-row"><i class="r3-num" style="--c:var(--d{c2})">{k+i+2}</i><span class="n">{n2}{cd(ms2)}</span></div>' for i,(n2,c2,ms2,ml2,p2) in enumerate(L[1:]))
  tach=''
  if fue:
    chips=''.join(f'<span class="r3-chip">✓ <span class="r3-stk">{n2}</span></span>' for n2,c2,ms2 in fue)
    tach=f'<div style="border-top:1px solid var(--hair);margin-top:4px;padding-top:12px"><div class="eyebrow">Tachadas</div>{chips}</div>'
  return card(head(fue,L,'Tu lista'),f'<div style="margin-top:8px">{rows}</div>{tach}<p class="hint" style="margin:12px 0 0">Cuánto falta para que se tache cada una, si seguís así.</p>')

async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    T='A3b con cuenta regresiva'
    for name,L,fue,lab,themes in (('hoy',HOY,(),'hoy',('light','dark')),('despues',DESP,FUE,'cuando ya se fue la Tarjeta BAC',('light','dark')),('cinco',DESP5,FUE5,'5 deudas, 2 ya se fueron',('light',))):
      for th in themes:
        r=await shot(br,'r4-'+name,A3bc(L,fue),th,f'{T} · {lab}')
        bad=[x for x in r['fuera'] if not x.startswith(('FIGURE','BUTTON.ach','SPAN.ach','IMG.stk','FIGCAPTION'))]
        print(name,th,bad)
    orig=br.new_context
    async def nc(**kw):
      kw['viewport']={'width':320,'height':900}; return await orig(**kw)
    br.new_context=nc
    r=await shot(br,'r4-cinco-320',A3bc(DESP5,FUE5),'light',f'{T} a 320 px · 5 deudas')
    bad=[x for x in r['fuera'] if not x.startswith(('FIGURE','BUTTON.ach','SPAN.ach','IMG.stk','FIGCAPTION'))]
    print('320',bad)
    await br.close()
asyncio.run(main())
