# terminas_k97.py · K242 · cuenta aparte de «Terminás todo en unos N meses» para los casos fijos de k97 (D0 tarjeta ₡500,000 al 32.96 %, mínimo ₡26,000;
# D1 tarjeta ₡465,000 al 36 %, mínimo ₡24,000; cuotas ₡114,000 de ₡57,000; bola de nieve). La escribió el revisor independiente (xhigh, 1 dic,
# meses_aparte.py), sin usar la app ni ref242: el mes 1 con lo que se paga de verdad según la regla, después bola de nieve con el plan.
def c2(x): return round(x+1e-9,2)
def fin_mes1(d0_paga):
    d0=c2(500000+c2(500000*32.96/1200)-d0_paga); d1=465000.0; d2=114000-57000   # D1: el saldo anotado ya tiene restado el pago (6v8.108)
    return [['d0',d0,32.96,26000,'card'],['d1',d1,36,24000,'card'],['d2',float(d2),0,57000,'cuotas']]
def meses(ds,bud):
    m=1
    while any(d[1]>.005 for d in ds):
        m+=1; pot=bud
        for d in ds: d[1]=c2(d[1]+c2(d[1]*d[2]/1200))
        for d in ds:
            p=min(d[1],d[3],pot); d[1]=c2(d[1]-p); pot=c2(pot-p)
        for d in sorted([d for d in ds if d[4]!='cuotas' and d[1]>.005],key=lambda d:d[1]):
            p=min(d[1],pot); d[1]=c2(d[1]-p); pot=c2(pot-p)
        if m>600: return None
    return m
def d0_mes1(bud,P,k242,regular):
    # D1 no recibe lo de más en estos casos (su base de inicio pasa la de D0); su parte es su mínimo ₡24,000; cuotas ₡57,000
    if regular or not k242 or P<=24000: return bud-24000-57000
    return max(26000,bud-P-57000)   # puntos 3 y 4 (voto de Wil 01:37:28Z: «Piden su mínimo»)
def esperado(bud,P,k242,regular=False):
    """El N de «unos N meses» (el mes del fin menos el mes de hoy)."""
    return meses(fin_mes1(d0_mes1(bud,P,k242,regular)),bud)-1
