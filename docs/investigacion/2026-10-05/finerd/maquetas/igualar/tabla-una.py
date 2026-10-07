import json,sys
d=json.load(open('medidas-igual.json'))['medidas']
PANT=['390x844','375x667','375x647','390x664','320x568']
def sn(m,pant,W,k):
    x=d[f'{m} {pant} {W}']
    if x.get(k[:-7]) is None: return '—'
    return 'sí' if x[k] else 'no'
def una(m):
    hoy=[('La frase de las horas','horas_entero'),('El próximo pago','pago_entero'),('«Ya pagué» del pago','ya_pague_entero'),('Caja «Hasta que te paguen»','caja_hasta_entero'),('Caja «Debés en total»','caja_debes_entero'),('«¿Te cayó plata extra?»','extra_entero')]
    if m=='F1': deu=[('«Debés en total» (cabecera)','total_entero'),('Fila 1 entera','item1_entero'),('Saldo de la fila 1','saldo1_entero'),('Fila 2 entera','item2_entero'),('Fila 3 entera','item3_entero'),('«+ Agregar una deuda»','agregar_entero')]
    else: deu=[('«Debés en total» (cabecera)','total_entero'),('Sobre 1 entero','item1_entero'),('Saldo del sobre 1','saldo1_entero'),('«Ya pagué» del sobre 1','ya_pague1_entero'),('Puntitos y «1 de 3»','puntitos_entero'),('«Ver todas en lista»','lista_entero'),('«+ Agregar una deuda»','agregar_entero')]
    L=['| Entero sin bajar | '+' | '.join(PANT)+' |','|---|'+'|'.join(['---']*5)+'|','| *Pestañas empiezan en (y)* | '+' | '.join(str(d[f'{m} hoy {W}']['tabsTop']) for W in PANT)+' |','| **Hoy** | | | | | |']
    for r,k in hoy: L.append(f'| {r} | '+' | '.join(sn(m,'hoy',W,k) for W in PANT)+' |')
    L.append('| **Deudas** | | | | | |')
    for r,k in deu: L.append(f'| {r} | '+' | '.join(sn(m,'deudas',W,k) for W in PANT)+' |')
    return '\n'.join(L)
if __name__=='__main__': print(una(sys.argv[1]))
