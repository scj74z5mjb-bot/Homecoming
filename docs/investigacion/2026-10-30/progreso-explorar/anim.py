import asyncio
from playwright.async_api import async_playwright
from maqp import *
from PIL import Image
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    HOY100=[('Tarjeta BAC','g','feb. 2027','febrero 2027',100)]+HOY[1:]
    await shot(br,'D-sefue',D(HOY,(),gone=True),'light','D · el momento en que se va la Tarjeta BAC')
    await shot(br,'B-sefue',B(HOY100,()),'light','B · el momento en que se va la Tarjeta BAC')
    await br.close()
asyncio.run(main())
def gif(k):
  fr=[Image.open(f'fotos/{k}-{s}-dia.png').convert('RGB').resize((440,956)) for s in ('hoy','sefue','despues')]
  dur=[1600,1400,2200]
  fr[0].save(f'fotos/{k}-anim.gif',save_all=True,append_images=fr[1:],duration=dur,loop=0,optimize=True)
gif('D'); gif('B')
