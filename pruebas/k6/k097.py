"""K097 · El botón lleno del paso 4 conserva el camino elegido."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
APP=os.environ.get('APP',str(ROOT/'app/index.html'))

def principal():
    bien=total=0;fallas=[]
    def ok(cond,nombre,detalle):
        nonlocal bien,total
        total+=1
        if cond:bien+=1
        else:fallas.append((nombre,detalle))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=os.environ['CHROME'])
        for demo in ('base','cards'):
            for lang in ('es','en'):
                for width in (390,320):
                    pg=br.new_page(viewport=dict(width=width,height=844))
                    pg.goto('file://'+APP);pg.wait_for_function('()=>typeof wizOpen==="function"')
                    pg.evaluate('''([demo,lang])=>{loadDemo(demo);S.lang=lang;S.planDone=false;S.toured=true;save(true);wizOpen();wiz.step=4;render()}''',[demo,lang])
                    sug=pg.locator('.wz-sug').get_attribute('data-sug')
                    lleno=pg.locator('.wz-two .btn:not(.soft)').get_attribute('data-m')
                    ok(lleno==sug,f'{demo}/{lang}/{width}: control sugerido',dict(sug=sug,lleno=lleno))
                    otro='avalanche' if sug=='snowball' else 'snowball'
                    boton=pg.locator(f'.wz-two [data-m="{otro}"]')
                    if boton.count()!=1:
                        ok(pg.locator('.wz-two .btn').count()==1 and lleno==sug,f'{demo}/{lang}/{width}: un solo botón cuando el orden coincide',sug)
                        pg.close();continue
                    ok(True,f'{demo}/{lang}/{width}: hay otro camino',sug)
                    boton.click();pg.wait_for_timeout(50)
                    pg.evaluate('()=>{wiz.step=4;render()}')
                    vuelve=pg.locator('.wz-two .btn:not(.soft)').get_attribute('data-m')
                    ok(vuelve==otro,f'{demo}/{lang}/{width}: al volver queda el elegido',dict(otro=otro,vuelve=vuelve))
                    pg.evaluate('()=>wizDraft()');pg.reload();pg.wait_for_function('()=>typeof wizOpen==="function"&&typeof wiz!=="undefined"')
                    recarga=pg.locator('.wz-two .btn:not(.soft)').get_attribute('data-m') if pg.locator('.wz-two .btn:not(.soft)').count() else None
                    ok(recarga==otro,f'{demo}/{lang}/{width}: recarga conserva elección',dict(otro=otro,recarga=recarga))
                    pg.close()
        br.close()
    for f in fallas:print('FALLA',f)
    print(f'K097: {bien} de {total} · control, elegir, volver y recargar')
    assert bien==total

if __name__=='__main__':principal()
