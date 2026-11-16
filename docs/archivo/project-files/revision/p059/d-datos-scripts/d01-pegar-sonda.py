# d01 · «Pegar lo del banco» (6q.2 R2, 6x.3): monto y comercio de avisos variados, leídos con las funciones de la app (proParse/proMerchant)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _d import *
CASOS = [
 ('BAC compra', 'BAC Credomatic: Compra aprobada en AUTOMERCADO LOS YOSES por CRC 15,250.00 el 02/11/2026 13:45. Tarjeta ****1234', 15250),
 ('BCR ₡ coma decimal', 'BCR informa: compra por ₡12.500,00 en WALMART SAN SEBASTIAN el 01/11/2026', 12500),
 ('Popular espacios', 'Banco Popular: Compra por CRC 12 500,00 en FARMACIA FISCHEL', 12500),
 ('espacio duro', 'Compra ₡ 12 500 en SODA', 12500),
 ('espacio fino U+2009', 'Compra ₡12 500 en SODA', 12500),
 ('espacio angosto U+202F', 'Compra ₡12 500 en SODA', 12500),
 ('USD solo', 'BAC: Compra por USD 15.00 en AMAZON', 0),
 ('dos montos', 'Compra por ₡8.500,00 en SUPER. Saldo disponible ₡250.000,00', 8500),
 ('sin monto', 'BCR: su tarjeta fue bloqueada', 0),
 ('emoji', '💳 Compra ₡3.200 en ☕ CAFE BRITT 🎉', 3200),
 ('CRC dos puntos', 'Monto CRC: 15,250.00 Comercio: AUTOMERCADO', 15250),
 ('Monto: ₡', 'Monto: ₡ 15.250,00', 15250),
 ('colones después', 'Retiro de 20.000 colones en CAJERO BN', 20000),
 ('colón NFD', 'Pago de 5000 colón en PULPERIA', 5000),
 ('CRC₡ pegado a letra', 'TotalCRC 5,000.00', 5000),
 ('BN débito', 'BN informa SODA LA ESQUINA Debito a su cuenta XX111-1 por 8,500.00 col el 02/10/2026 a las 13:05', 8500),
 ('SINPE recibido', 'Ha recibido 5.000 colones de JUAN PEREZ por SINPE Movil', 5000),
 ('monto con 3 cifras después', 'Compra ₡2.500 300 puntos ganados', 2500),
 ('signo ₡ al final', 'Compra 7.500,50₡ en TIENDA', 7501),
 ('decimales sin miles', 'Compra ₡7500,5 en TIENDA', 7501),
 ('¢ centavo', 'Pago ¢1.000 en BUS', 1000),
 ('mayúsculas CRC tras fecha', '02/11/2026 CRC 4.000,00 TIENDA', 4000),
 ('negativo', 'Reversión -₡4.000,00 en TIENDA', 4000),
 ('árabe-índico', 'Compra ₡١٢٥٠٠ en TIENDA', 0),
 ('ancho completo', 'Compra ₡１２５００ en TIENDA', 0),
 ('millón', 'Compra ₡1.234.567,89 en CARROS', 1234568),
 ('menos de 1', 'Compra ₡0,40 en TIENDA', 0),
 ('10^12', 'Compra ₡1.000.000.000.000 en X', 0),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME); nueva = hacer_nueva(b)
        ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)))
        for nom, txt, esp in CASOS:
            r = await pg.evaluate("(s)=>({a:proParse(s),m:proMerchant(s)})", txt)
            out(caso=nom, txt=txt, monto=r['a'], esperado=esp, ok=r['a'] == esp, comercio=r['m'])
        # 10 000 caracteres
        for nom, txt in [('10k ₡ repetido', '₡' * 10000), ('10k ₡ y espacios', '₡ ' * 5000), ('10k colon', 'colon ' * 1700),
                         ('10k dígitos', '₡' + '1' * 10000), ('10k aviso + basura', 'x' * 9980 + ' ₡5.000'), ('10k "1 " ', '1 ' * 5000 + '₡'),
                         ('10k en en', ' en' * 3333)]:
            r = await pg.evaluate("(s)=>{const t0=performance.now();const a=proParse(s);const m=proMerchant(s);return {a,ml:m.length,ms:performance.now()-t0}}", txt)
            out(caso=nom, largo=len(txt), monto=r['a'], ms=round(r['ms'], 1), comercio_largo=r['ml'])
        out(errores=errs)
        await ctx.close(); await b.close()
asyncio.run(main())
