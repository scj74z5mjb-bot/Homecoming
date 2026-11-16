"""mutantes_n3.py · Revisión (matemática), 12 nov · arma copias de la app nueva con UNA línea cambiada (cada reemplazo tiene que aparecer una sola vez).
python3 mutantes_n3.py <carpeta app nueva> <carpeta salida>  → <salida>/<nombre>/app/ (index.html cambiado; lo demás, copia)."""
import os, shutil, sys

MUT = {
    # cuoPlan: lo que falta del mes a medias sin tope de saldo
    'm01_f_sin_tope': ('const x=cents(Math.min(c-p,rest));', 'const x=cents(c-p);'),
    # cuoPlan: «cerrado» con lo que pide la fila (⌈c⌉) en vez de c (vuelve N4)
    'm02_cerrado_con_fila': ("if(!(p>0)||p>=c-.005||(!i&&monthDone(d,mp)))return;", "if(!(p>0)||p>=Math.ceil(c-.005)||(!i&&monthDone(d,mp)))return;"),
    # cuoPlan: N como antes (⌈saldo ÷ cuota⌉) aunque haya mes a medias (vuelve N3)
    'm03_n_de_antes': ('return{n:a?a+(rest>.005?Math.max(0,Math.ceil(rest/c-1e-9)):0):Math.max(0,Math.ceil(bal/d.min-1e-9)),a,', 'return{n:Math.max(0,Math.ceil(bal/d.min-1e-9)),a,'),
    # cuoPlan: solo mira el mes de hoy también para «faltan» (no el adelanto a medias)
    'm04_solo_hoy': ('(r9?[ym]:[ym,ymAdd(ym,1)])', '([ym])'),
    # cuoShut sin monthDone («Sí, era todo» no cierra el mes)
    'm05_shut_sin_done': ('cuoPaid(d,localISO().slice(0,7))>=cents(d.min)-.005||monthDone(d,mp);', 'cuoPaid(d,localISO().slice(0,7))>=cents(d.min)-.005;'),
    # cuoEndOf sin la regla 9 (con el saldo de hoy y el adelanto a medias)
    'm06_termina_sin_r9': ('cuoLeft(d,1,mp) /* v7.114', 'cuoLeft(d,0,mp) /* v7.114'),
    # cuoEndOf con la ✓ de la fila (vuelve N4 en «termina en»)
    'm07_termina_con_fila': (',cuoShut(d,mp) /* v7.114 · spec 6bs.2 (N4) · cerrado con la tienda, no la ✓ de la fila */);return e.y*12+e.m;}', ',monthDone(d,mp));return e.y*12+e.m;}'),
    # cuoSched: el mes a medias se avisa por una cuota entera
    'm08_medias_cuota_entera': ('const x=P.f[k]>0?P.f[k]:Math.min(c,rest);', 'const x=Math.min(c,rest);'),
    # el monto aparte redondeado al colón más cercano en vez de hacia arriba
    'm09_monto_redondeo': ('amt=x=>x>=c-.005?full:money(Math.ceil(x-.005))', 'amt=x=>x>=c-.005?full:money(Math.round(x))'),
    # sin el aviso aparte de 6bs.9 en la suscripción
    'm10_sin_6bs9': ('if(T>1&&H.length&&H[0].k===0&&k1>1){', 'if(false){'),
    # sin el último pago más corto aparte
    'm11_sin_ultimo_corto': ('if(Q.n>0&&Q.last>.005&&amt(Q.last)!==full){', 'if(false){'),
    # 6l B5 olvidado: avisa el pago de este mes aunque su día ya pasó
    'm12_sin_b5': ('H=past&&!paidM?Q.head.filter(e=>e.k>0):Q.head;', 'H=Q.head;'),
    # 6bs.9 con COUNT de más
    'm13_6bs9_count': ('ev(0,null,full);ev(k1,T-1,full);', 'ev(0,null,full);ev(k1,T,full);'),
    # avisos aparte sin el mes en el UID (UID repetidos)
    'm14_uid_sin_mes': ("'UID:homecoming-'+d.id+(cnt==null?'-'+ym:'')+'@homecoming.app'", "'UID:homecoming-'+d.id+'@homecoming.app'"),
    # 6bs.4: el saldo al editar, cuota × N' como antes
    'm15_campo_de_antes': ('function cuoBal(P,q,n){return P&&P.a>0&&n>=P.a?cents(P.F+q*(n-P.a)):q*n;}', 'function cuoBal(P,q,n){return q*n;}'),
    # 6bs.4: sin restar a
    'm16_campo_sin_a': ('cents(P.F+q*(n-P.a))', 'cents(P.F+q*n)'),
    # 6bs.8: la línea del formulario cuenta desde el campo, como antes
    'm17_linea_de_antes': ('k=N0>=1?cuoEndOf(o)+n-N0:null,', 'k=null,'),
    # 6bs.1 punto 6: «última cuota» con la regla de antes (saldo ≤ cuota)
    'm18_ultima_de_antes': ('if(cuoLeft(d,0,mp)===1)return true;', 'if(cents(d.balance)<=d.min+.005)return true;'),
    # la etiqueta del campo con la ✓ de la fila (vuelve N4 en la etiqueta)
    'm19_etiqueta_con_fila': ("if($('wLeftL'))$('wLeftL').textContent=t(o&&cuoShut(o) /* v7.114 · spec 6bs.2 (N4) */?", "if($('wLeftL'))$('wLeftL').textContent=t(o&&monthDone(o)?"),
    # cuoSched: no se salta el mes siguiente cerrado
    'm20_no_salta_m1': ('if(k&&cuoPaid(d,ymAdd(ym,k))>=c-.005)continue;', ''),
}


def main(app, out):
    src = open(os.path.join(app, 'index.html'), encoding='utf-8').read()
    for n, (a, b) in MUT.items():
        k = src.count(a)
        if k != 1:
            print('NO SE APLICA', n, k); continue
        d = os.path.join(out, n, 'app')
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(app, d)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(src.replace(a, b))
        print('ok', n)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
