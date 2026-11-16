# Lo mínimo que pide 6ad.2 y 6ad.4 (1 A) en la cuenta, para buscar contraejemplos antes de que App construya. No es el código de App ni un commit.
# Uso: python minima_6ad.py <ruta a app/index.html>  (cambia el archivo en su lugar; cada texto aparece una sola vez)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
CAMBIOS = [
    # 6ad.2 · card = inc > 0 y ess > 0; G con card, no con ok
    ("G:ok?Math.max(0,Sg-M)+O:0,grp:", "card:p.inc>0&&p.ess>0,G:p.inc>0&&p.ess>0?Math.max(0,Sg-M)+O:0,grp:"),
    # 6ad.4 (1 A) · la quincena sin el PRO (y sin S.pro no revienta)
    ("function proQuin(){const P=S.pro,p=monthParts(),inc=p.inc;if(!proOn()||!P.q||", "function proQuin(){const P=S.pro,p=monthParts(),inc=p.inc;if(!P||typeof P!=='object'||!P.q||"),
    # 6ad.2 · Gh siempre que haya tarjeta y quincena
    ("Gh=bgState().ok?Math.max(0,Bh-eh)+Qh:0", "Gh=bgState().card?Math.max(0,Bh-eh)+Qh:0"),
    # 6ad.2 · «Tu mes» suma la fila −G con tarjeta, con el PRO o sin él
    ("const pro=pfReady(),BS=pro?bgState():null;", "const pro=pfReady(),BS=bgState().card?bgState():null;"),
    # 6ad.4 (1 A) · las cajitas de la quincena en «Tu mes» para todos
    ("${pro?pfMonthExtra():''}</section>", "${pfMonthExtra()}</section>"),
]
for viejo, nuevo in CAMBIOS:
    assert s.count(viejo) == 1, (viejo, s.count(viejo))
    s = s.replace(viejo, nuevo)
open(p, 'w', encoding='utf-8').write(s)
print('listo')
