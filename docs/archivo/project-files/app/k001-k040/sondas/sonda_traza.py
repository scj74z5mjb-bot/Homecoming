import asyncio, sys, traceback
sys.path.insert(0, '/tmp/claude-0/wbeta/pruebas/v7113')
import k001_quincena as K
from _k import async_playwright, CHROME
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        try:
            await K.c_alquiler3(b)
        except Exception:
            traceback.print_exc()
        await b.close()
asyncio.run(main())
