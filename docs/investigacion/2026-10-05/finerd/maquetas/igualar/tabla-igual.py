import json
d=json.load(open('medidas-igual.json'))['medidas']
PANT=['390x844','375x667','375x647','390x664','320x568']
def v(m,pant,W,k,none='—'):
    x=d.get(f'{m} {pant} {W}')
    if x is None or k not in x: return none
    if k.endswith('_entero') and x.get(k[:-7]) is None: return none
    return 'sí' if x[k] else 'no'
def fila(rot,pant,claves):
    celdas=[]
    for W in PANT:
        celdas.append(' / '.join(v(m,pant,W,claves[m]) if claves[m] else '—' for m in ('F1','F2','F3')))
    return f'| {rot} | '+' | '.join(celdas)+' |'
out=[]
out.append('| Elemento (entero, sin bajar) · F1 / F2 / F3 | '+' | '.join(PANT)+' |')
out.append('|---|'+'|'.join(['---']*len(PANT))+'|')
out.append('| *Las pestañas empiezan en (y)* | '+' | '.join(str(d[f'F1 hoy {W}']['tabsTop']) for W in PANT)+' |')
out.append('| **HOY** | | | | | |')
out.append(fila('La frase de las horas con su cifra','hoy',{'F1':'horas_entero','F2':'horas_entero','F3':'horas_entero'}))
out.append(fila('El próximo pago (fila o tarjeta)','hoy',{'F1':'pago_entero','F2':'pago_entero','F3':'pago_entero'}))
out.append(fila('«Ya pagué» del pago','hoy',{'F1':'ya_pague_entero','F2':'ya_pague_entero','F3':'ya_pague_entero'}))
out.append(fila('Caja «Hasta que te paguen»','hoy',{'F1':'caja_hasta_entero','F2':'caja_hasta_entero','F3':'caja_hasta_entero'}))
out.append(fila('Caja «Debés en total»','hoy',{'F1':'caja_debes_entero','F2':'caja_debes_entero','F3':'caja_debes_entero'}))
out.append(fila('«¿Te cayó plata extra?»','hoy',{'F1':'extra_entero','F2':'extra_entero','F3':'extra_entero'}))
# cuántos de los 6
cel=[]
for W in PANT:
    c=[]
    for m in ('F1','F2','F3'):
        x=d[f'{m} hoy {W}']; c.append(str(sum(1 for k in ('horas','pago','ya_pague','caja_hasta','caja_debes','extra') if x[k+'_entero'])))
    cel.append(' / '.join(c)+' de 6')
out.append('| *Cuántos de esos 6 se ven enteros* | '+' | '.join(cel)+' |')
out.append('| **DEUDAS** | | | | | |')
out.append(fila('«Debés en total» (cabecera)','deudas',{'F1':'total_entero','F2':'total_entero','F3':'total_entero'}))
out.append(fila('La primera deuda entera (F1: fila; F2 y F3: sobre)','deudas',{'F1':'item1_entero','F2':'item1_entero','F3':'item1_entero'}))
out.append(fila('El saldo de la primera deuda','deudas',{'F1':'saldo1_entero','F2':'saldo1_entero','F3':'saldo1_entero'}))
out.append(fila('«Ya pagué» de la primera deuda (F1 no tiene botón a la vista: se desliza la fila)','deudas',{'F1':None,'F2':'ya_pague1_entero','F3':'ya_pague1_entero'}))
cel=[]
for W in PANT:
    x=d[f'F1 deudas {W}']; f1=x['filas_enteras']
    f2=1 if d[f'F2 deudas {W}']['item1_entero'] else 0; f3=1 if d[f'F3 deudas {W}']['item1_entero'] else 0
    cel.append(f'{f1} / {f2} / {f3} de 3')
out.append('| Deudas enteras de 3 (F1: filas; F2 y F3: el 2.º sobre solo asoma) | '+' | '.join(cel)+' |')
out.append(fila('Los puntitos y «1 de 3»','deudas',{'F1':None,'F2':'puntitos_entero','F3':'puntitos_entero'}))
out.append(fila('«Ver todas en lista»','deudas',{'F1':None,'F2':'lista_entero','F3':'lista_entero'}))
out.append(fila('«+ Agregar una deuda»','deudas',{'F1':'agregar_entero','F2':'agregar_entero','F3':'agregar_entero'}))
print('\n'.join(out))
print()
# dónde terminan (px) algunas cosas, para quien quiera ver los márgenes
print('| Dónde termina (y) · F1 / F2 / F3 | '+' | '.join(PANT)+' |'); print('|---|'+'|'.join(['---']*len(PANT))+'|')
def fin(pant,kF):
    r=[]
    for W in PANT:
        c=[]
        for m in ('F1','F2','F3'):
            k=kF[m]; x=d[f'{m} {pant} {W}'].get(k) if k else None; c.append(str(x[1]) if x else '—')
        r.append(' / '.join(c))
    return r
for rot,pant,kF in (('Hoy · caja «Debés en total»','hoy',{'F1':'caja_debes','F2':'caja_debes','F3':'caja_debes'}),('Hoy · «Ya pagué»','hoy',{'F1':'ya_pague','F2':'ya_pague','F3':'ya_pague'}),('Deudas · saldo de la 1.ª deuda','deudas',{'F1':'saldo1','F2':'saldo1','F3':'saldo1'}),('Deudas · «Ya pagué» del 1.er sobre','deudas',{'F1':None,'F2':'ya_pague1','F3':'ya_pague1'})):
    print(f'| {rot} | '+' | '.join(fin(pant,kF))+' |')
