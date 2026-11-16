import csv,json
P='/tmp/claude-0/-home-user/74ec13ee-952a-5a87-8c78-b2c0c13ea488/scratchpad/peso/'
sel=list(csv.DictReader(open(P+'inv/seleccion.csv')));inv={ (r['clave'],r['variante']):r for r in csv.DictReader(open(P+'inv/inventario.csv'))}
disp=json.load(open(P+'inv/mostrado.json'))
rows=[]
for r in sel:
    k,v=r['clave'],r['variante'];i=inv[(k,v)];cm=disp[k]['css_max']
    wa=i['ancho']+'x'+i['alto'];wn=r['ancho_nuevo'] or i['ancho']
    antes=int(r['bytes_antes']);des=int(r['bytes_despues'])
    acc={'sin cambio':'sin cambio','recomprimida':'recomprimida','reescalada':'reescalada'}[r['accion']]
    rows.append(f"| {k}.{v} | {cm if cm else '—'} | {wa} → {wn} px | {acc} {r['config']} | {antes:,} → {des:,} | {(des/antes-1)*100:+.0f} % | {r['ssim_decision'] or '—'} |")
tabla='\n'.join(rows)
open(P+'inv/tabla_piezas.md','w').write(tabla)
print(len(rows))
