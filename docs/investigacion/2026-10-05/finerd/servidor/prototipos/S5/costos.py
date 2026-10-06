#!/usr/bin/env python3
"""Modelo de costos S5 (6 oct 2026). Todo en USD y créditos de Netlify. Parámetros arriba, sin magia.
Cada tarifa lleva su marca: [V] leída hoy en la fuente, [R] resumen del buscador, [I] supuesto mío."""
import math, sys, json

# --- Tarifas ---------------------------------------------------------------
NETLIFY = dict(
    bw_credits_per_GB=20,          # [R] ancho de banda web
    req_credits_per_10k=2,         # [R] peticiones web
    compute_credits_per_GBh=10,    # [R] funciones (también programadas y de fondo)
    deploy_credits=15,             # [R] cada deploy de producción
    plans={                         # [R] (base USD, créditos incluidos)
        'Free':     (0, 300),       # tope duro: se pausan los sitios
        'Personal': (9, 1000),
        'Pro':      (20, 3000),
    },
    packs={'Personal': (500, 5), 'Pro': (1500, 10)},  # [R] (créditos, USD)
)
CF = dict(base=5.0, req_incl=10e6, req_extra_per_M=0.30, cpu_incl_ms=30e6, cpu_extra_per_M_ms=0.02)  # [V pricing.mdx hoy]

def cf_workers_paid(req, cpu_ms_per_req):
    """Workers Standard (pago): fórmula de la doc de Cloudflare."""
    r = max(0, req - CF['req_incl']) / 1e6 * CF['req_extra_per_M']
    c = max(0, req * cpu_ms_per_req - CF['cpu_incl_ms']) / 1e6 * CF['cpu_extra_per_M_ms']
    return CF['base'] + r + c

# --- Prueba del modelo: tiene que reproducir los ejemplos de la doc y poder fallar ---
def validar():
    ej1 = cf_workers_paid(15e6, 7)      # doc: $8.00
    ej4 = cf_workers_paid(100e6, 7)     # doc: $45.40
    assert abs(ej1 - 8.00) < 1e-9, ej1
    assert abs(ej4 - 45.40) < 1e-9, ej4
    # el caso que falla: una fórmula equivocada (sin restar lo incluido) NO da los ejemplos
    malo = CF['base'] + 15e6/1e6*CF['req_extra_per_M'] + 7*15e6/1e6*CF['cpu_extra_per_M_ms']
    assert abs(malo - 8.00) > 1, malo
    return ej1, ej4

# --- Supuestos por persona y por mes (todos [I], se cambian aquí) ----------------
S = dict(
    app_gzip_MB=3.769647,   # [V medido hoy: gzip -9 de app/index.html; Netlify puede comprimir distinto]
    app_brotli_MB=3.102892, # [V medido hoy con brotli calidad 11]
    sync_calls=60,          # respaldo 6j: ~2 por día
    sync_ms=40,
    dep_calls=60,           # avisos depositados por mes (S1: BAC mandó 41 correos reales)
    dep_ms=80,              # sellar + escribir
    rec_calls=60,           # la app recoge al abrir
    rec_ms=60,
    del_calls=20,
    del_ms=40,
    push_per_person=20,     # avisos push al mes si la persona los acepta
    push_ms=40,             # fetch a APNs/FCM
    push_optin=1.0,         # 1.0 = todos aceptan (techo)
    mem_GB=1.0,             # [I] memoria de la función; si es menor, baja el cómputo
    blob_ops_per_person=600,# [I] lecturas/escrituras/listados/borrados de Blobs
    blob_credit_if_like_web=True,  # [I] techo: cada operación cobrada como una petición web
    cron_runs=720,          # push por hora
    cron_ms=2000,
)

def creditos(N, releases, S=S, bw_MB=None):
    bw_MB = bw_MB or S['app_gzip_MB']
    N_ = N
    bw = N_ * releases * bw_MB / 1000 * NETLIFY['bw_credits_per_GB']
    calls = N_ * (S['sync_calls'] + S['dep_calls'] + S['rec_calls'] + S['del_calls'] + S['push_per_person']*S['push_optin'])
    opens = N_ * 60   # aperturas: petición condicional (304) de la app, cuenta como petición web
    req = (calls + opens) / 1e4 * NETLIFY['req_credits_per_10k']
    sec = N_ * (S['sync_calls']*S['sync_ms'] + S['dep_calls']*S['dep_ms'] + S['rec_calls']*S['rec_ms']
                + S['del_calls']*S['del_ms'] + S['push_per_person']*S['push_optin']*S['push_ms']) / 1000
    sec += S['cron_runs'] * S['cron_ms'] / 1000
    comp = sec * S['mem_GB'] / 3600 * NETLIFY['compute_credits_per_GBh']
    blobs = (N_ * S['blob_ops_per_person'] / 1e4 * NETLIFY['req_credits_per_10k']) if S['blob_credit_if_like_web'] else 0
    dep = releases * NETLIFY['deploy_credits']
    return dict(bw=bw, req=req, comp=comp, blobs=blobs, deploy=dep, total=bw+req+comp+blobs+dep)

def plan_barato(cred):
    """Plan más barato que cubre `cred` créditos, comprando paquetes si hace falta (Free no admite paquetes)."""
    opciones = []
    for p, (base, inc) in NETLIFY['plans'].items():
        if cred <= inc:
            opciones.append((base, p, 0))
        elif p in NETLIFY['packs']:
            n, usd = NETLIFY['packs'][p]
            k = math.ceil((cred - inc) / n)
            opciones.append((base + k*usd, p, k))
    return min(opciones)

def foto(modelo):
    """USD por estado de cuenta leído. Tokens de imagen = ceil(w/28)*ceil(h/28), tope 1568 [V doc de visión hoy]."""
    w, h = 725, 1568                      # captura de iPhone 1170x2532 reducida a 1568 de largo
    img = math.ceil(w/28) * math.ceil(h/28)
    entrada = img + 300                   # + instrucciones [I]
    salida = 400                          # [I]
    pin, pout = {'chico': (1, 5), 'mediano': (2, 10)}[modelo]   # USD por millón de tokens [V tabla de precios hoy]
    return (entrada*pin + salida*pout) / 1e6, img

if __name__ == '__main__':
    e1, e4 = validar()
    print(f"VALIDACION OK: ejemplo 1 de Cloudflare = ${e1:.2f} (doc $8.00), ejemplo 4 = ${e4:.2f} (doc $45.40); la fórmula mala falla.")
    print()
    for rel in (4, 12):
        print(f"== {rel} versiones al mes (la app completa se baja una vez por versión y por teléfono) ==")
        for N in (100, 1000, 10000):
            c = creditos(N, rel)
            usd, plan, k = plan_barato(c['total'])
            print(f"N={N:>6}: bw={c['bw']:.0f} req={c['req']:.1f} cómputo={c['comp']:.1f} blobs(techo)={c['blobs']:.1f} deploys={c['deploy']} -> {c['total']:.0f} créditos ; plan {plan}{' +%d paquete(s)'%k if k else ''} = ${usd}")
    print()
    print("== Mismo caso con brotli (3,10 MB) en vez de gzip ==")
    for N in (1000, 10000):
        c = creditos(N, 12, bw_MB=S['app_brotli_MB']); usd, plan, k = plan_barato(c['total'])
        print(f"N={N:>6}, 12 versiones: {c['total']:.0f} créditos ; {plan} +{k} paquete(s) = ${usd}")
    print()
    print("== Sin el peso de la app (solo servidor: sync + buzón + push) ==")
    for N in (100, 1000, 10000):
        c = creditos(N, 0); print(f"N={N:>6}: {c['total']-c['bw']:.1f} créditos (solo req+cómputo+blobs techo)")
    print()
    print("== Correo reenviado: Cloudflare Workers ==")
    for N in (100, 1000, 10000):
        m = N * S['dep_calls']; d = m/30
        print(f"N={N:>6}: {m:,} correos/mes = {d:,.0f}/día (tope Free 100.000/día) ; Paid ${cf_workers_paid(m, 5):.2f} con 5 ms de CPU por correo [I]")
    print()
    print("== Estado de cuenta leído en servidor (1 por persona al mes) ==")
    for mod in ('chico', 'mediano'):
        usd, img = foto(mod)
        print(f"{mod}: {img} tokens de imagen ; ${usd:.4f} por foto ; 100={usd*100:.2f} 1000={usd*1000:.2f} 10000={usd*10000:.2f} USD/mes ; con lote -50%: {usd*5000:.2f} a 10000")
    usd,_ = foto('chico'); print(f"Si fueran 30 comprobantes por persona al mes (modelo chico): 100={usd*3000:.0f} 1000={usd*30000:.0f} 10000={usd*300000:.0f} USD/mes")
