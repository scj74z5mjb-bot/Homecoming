# tablas.py · arma MEDIDAS-reacomodo-progreso.md con los números de datos/*.json (cada cifra del documento sale de un script).
# Uso: python3 tablas.py   (después de medir.js --resumen, los sabotajes, toques.js, medidas.js, cuadros.js y armar.js)
import json, os, sys
D=os.path.dirname(os.path.abspath(__file__))+'/'; J=lambda n: json.load(open(D+'datos/'+n))
M=J('medir.json'); T=J('toques-440.json'); T3=J('toques-320.json'); TF=J('toques-440-falla.json'); MD=J('medidas.json'); C=J('cuadros.json'); CF=J('cuadros-falla.json'); A=J('armar.json')
MA=J('medir-antes-tercera.json'); C3=J('cuadros-todo-un-camino.json'); CF3=J('cuadros-todo-un-camino-falla.json'); K3='todo-un-camino'
P=['v8','lo-que-llevas','camino-recorrido']; P4=P+['todo-un-camino']; EST=['base','nueva','muchos','sin-ahorro','ahorro-3m','sin-deudas','pagadas','largo','pro']
o=[]; w=o.append
INICIO=os.environ.get('INICIO','07:21:13Z'); FIN=os.environ.get('FIN','(ver informe)')
w(f'''# MEDIDAS · reacomodo de «Progreso» (tanda 5 · 14 nov 2026)

Maqueta sobre la v8 real (`$HC_SCRATCH/wv8/app`, puerto 8161; el «antes» es la 7.114, puerto 8162). Capa: `reac.css` y `reac.js`.
`<html data-reac="lo-que-llevas">` es la propuesta ordenada; `data-reac="camino-recorrido">`, la arriesgada; `data-reac="todo-un-camino">`, la tercera, la atrevida (sección 0). Sin `data-reac`, la v8 de hoy, intacta.
Variantes por votar: `data-reac-resto="otras"` (el camino abre el resto ahí mismo con «Ver las otras {{n}}») y `data-reac-lista="queda"` («Tu lista» se queda en Progreso, al final).
Reloj fijo en 2026-11-11T10:00:00-06:00. Inicio {INICIO} · fin de las dos primeras Sat Nov 14 08:44:19 UTC 2026 · la tercera: de Sat Nov 14 08:47:33 UTC 2026 a {FIN}.

**Sin marcas:** el ejemplo «base» trae «Préstamo Popular»; `h.js` lo renombra a «Préstamo personal» antes de cada captura y de cada medida. El estado «muchos» usa el ejemplo «Muchas deudas pequeñas» de la app, que trae «Mueblería» y «Crédito en la tienda» (no son marcas).

**Estados** (`h.js`): base · nueva (ningún pago, ahorro en ₡0 sin movimientos; quedan 2 logros que la app da sola por tener plan y lo básico: con deudas y lo básico anotados no existe «0 logros») · muchos (22 pagos: el ejemplo de 20 más dos pagos extra anotados por la hoja real) · sin-ahorro · ahorro-3m (lo que falta se agrega con «Agregué», por la hoja real) · sin-deudas (quitadas con «Quitar») · pagadas (un pago extra por el saldo de cada deuda, por la hoja real) · largo (₡1,116,220,000 y ₡11,162,200; nombres de 50 letras) · pro (PRO encendido; Progreso no cambia con el PRO).
Los estados se arman una vez por los caminos reales y después se reponen como datos (`h.guardarEstados`, `h.reponer`).
''')
# ------------------------------------------------------------------ sección 0: la tercera propuesta
m3=MD['440'][K3]; m3b=m3['base']; v8b=MD['440']['v8']['base']; X=T['tercera']
w(f'''
## 0 · La tercera propuesta: «Todo un camino» (`data-reac="todo-un-camino"`; pedida a las 08:47Z, después del mensaje de Wil «simplificar, innovar, tomar riesgos y rediseñar todo»)

**Qué es.** La pestaña entera pasa de {v8b['bloques']} bloques y {v8b['filasSueltas']} filas sueltas a **{m3b['bloques']} bloque y {m3b['filasSueltas']} filas sueltas**. Arriba, la franja de las horas, igual. Debajo, un solo camino:
1. **Cabeza:** «Tus logros · 8 de 26» con los 3 últimos stickers (abre el álbum).
2. **Dos paradas fijas, de una fila:** «Tus intereses · ₡331,949» con «pagaste este año» (abre la hoja de intereses) y «Ahorro de emergencia · ₡1,800,000» con «2.2 meses de lo básico» y la barra de 1, 2 y 3 meses con sus marcas (abre la hoja del siguiente paso). El rótulo, el número y la línea chica se leen del nodo que la app ya pintó; la barra y las marcas son los nodos de hoy, movidos.
3. **Lo anotado, por mes:** un rótulo por mes («setiembre de 2026», la frase `date_my` del diccionario) y, en cada parada, el día como número, el nombre y la cifra. Las 5 más nuevas; después, tres puntos.
4. **Al pie:** «Historial de pagos · 5» y «Entradas y salidas · 4», las puertas de hoy.

**Largo («base», 440): {m3b['alto']} px**, contra {v8b['alto']} de la v8 de hoy y {MD['440']['camino-recorrido']['base']['alto']} de «El camino recorrido». La meta era menos de 1609 y cerca de 1300. A 320: {MD['320'][K3]['base']['alto']} px (v8 de hoy: {MD['320']['v8']['base']['alto']}).

| Estado | 440 · v8 de hoy | 440 · El camino recorrido | 440 · Todo un camino | 320 · v8 de hoy | 320 · El camino recorrido | 320 · Todo un camino |
|---|---|---|---|---|---|---|''')
for st in EST:
    w(f"| {st} | "+' | '.join(str(MD[an][k][st]['alto']) for an in ['440','320'] for k in ['v8','camino-recorrido',K3])+' |')
mas=[st for st in EST if MD['440'][K3][st]['alto']>MD['440']['v8'][st]['alto']]; mas3=[st for st in EST if MD['320'][K3][st]['alto']>MD['320']['v8'][st]['alto']]
w(f'''
Más larga que la v8 de hoy a 440 en: {', '.join(mas) or 'ningún estado'}. A 320 en: {', '.join(mas3) or 'ningún estado'}. (Sin deudas y con todo pagado, la v8 de hoy es corta porque no pinta «Tu lista» o «Tus intereses» queda en una fila; el camino sigue enseñando las 5 paradas.)
Cosas que se tocan en la hoja («base», 440): {v8b['filasQueSeTocan']} en la v8 de hoy, {m3b['filasQueSeTocan']} en «Todo un camino» ({MD['440']['camino-recorrido']['base']['filasQueSeTocan']} en «El camino recorrido»).

### Exactamente qué deja de verse en la pestaña y a cuántos toques queda
| Qué | Hoy | En «Todo un camino» | Comprobado con |
|---|---|---|---|
| «Con tu plan te ahorrás ₡2,340,015» | a la vista (0 toques) | **1 toque:** dentro de la hoja que abre la parada «Tus intereses» (ahí dice «Con tu plan te ahorrás en intereses») | `toques.js`: la cifra {X['ahorroEnLaHojaDeIntereses']['cifra']} está en la hoja: {'sí' if X['ahorroEnLaHojaDeIntereses']['pasa'] else 'NO'} |
| «Ver tus intereses» (el rótulo de la puerta) | a la vista | **deja de verse:** la parada entera es la puerta (misma hoja, 1 toque) | `toques.js`, misma huella |
| «Siguiente paso · faltan ₡600,000» (rótulo y cifra) | a la vista (0 toques) | **1 toque:** la parada «Ahorro de emergencia» abre esa misma hoja, que dice «Te faltan ₡600,000». El rótulo «Siguiente paso» deja de verse (la hoja se titula «Siguiente paso: tres meses») | `toques.js`: la cifra {X['faltanEnLaHojaDelAhorro']['cifra']} está en la hoja: {'sí' if X['faltanEnLaHojaDelAhorro']['pasa'] else 'NO'} |
| «¿Querés ahorrar? Acá te ayudo» | 1 toque | **2 toques:** última fila de la hoja que abre la parada del ahorro (cierra la hoja y abre la otra, como «Anotar») | `toques.js`, misma huella |
| «Entradas y salidas · 4» | 1 toque | 1 toque (al pie del camino) | `toques.js` |
| «Agregué» y «Usé» | 1 toque | **2 toques** («Anotar»). Cambia la fila 25 del PASE y deja falsa la frase del recorrido `ct_prog_fd_b` («anotalo aquí») | `toques.js` |
| «Tu lista» entera (orden, «en 4 meses», «mar. 2027», tachadas) | a la vista (0 toques) | **1 toque:** pasa entera al final de la hoja «Cuánto del camino llevás» (la pinta la misma función de la app, `tlCardHTML`). **No se pierde ningún mes:** {X['mesesEnLaHojaDelCamino']['estan']} de {X['mesesEnLaHojaDelCamino']['meses']} | `toques.js`: mismo texto que hoy: {'sí' if X['tuListaEnteraEnLaHoja']['pasa'] else 'NO'}; nada fuera de la hoja: {'sí' if X['tuListaNoSeSaleDeLaHoja']['pasa'] else 'NO'} |
| La fecha de cada parada («15 de setiembre») | — (hoy no hay paradas) | el mes en su rótulo y el día como número. La fecha entera va en la etiqueta del día para el lector de pantalla | `medir.js` (`nada-nuevo`) |
| El nombre debajo de cada sticker de una parada | — | no va: sale al tocar el sticker (1 toque) | — |
| Los stickers de una parada después del tercero | — | en el álbum (1 toque) y, si son de los últimos, en la cabeza | `medir.js` (`orden-y-tope`) |

Lo que sigue a la vista: ₡331,949 y «pagaste este año»; ₡1,800,000, «2.2 meses de lo básico», la barra y sus tres marcas; «8 de 26»; las 5 paradas; los dos contadores del pie.
Lo que queda más cerca que hoy: un sticker de cerca (2 → 1 toque) y el historial de una deuda desde un pago (2 → 1).

### Reglas nuevas que trae (van a voto)
1. **Tope de stickers por parada: 3.** Los últimos tres que trajo ese pago o ese movimiento, en una fila, sin el nombre debajo. Los demás quedan en el álbum; la cabeza ya dice cuántos llevás. Sin marca de «hay más» (sería texto o cifra nueva). En «pagadas» se ven 8 de los 11 que trajeron los tres pagos, y la pantalla baja de {MD['440']['camino-recorrido']['pagadas']['alto']} a {m3['pagadas']['alto']} px.
2. **Un solo formato de fecha: el mes en un rótulo y el día como número.** El rótulo usa `date_my` («setiembre de 2026» / «September 2026»), que ya está en el diccionario. Ya no salen «15 de setiembre» y «24 de setiembre de 2026» mezclados. El día solo, como número, **no está probado con personas**.
3. **«Tu lista» vive en la hoja «Cuánto del camino llevás»** (lo recorrido arriba, lo que falta debajo).
4. La parada «Ahorro de emergencia» abre la hoja del siguiente paso; sin lo básico anotado (no hay siguiente paso) abre «¿Querés ahorrar? Acá te ayudo» y debajo quedan la frase y el botón «Anotar lo básico» de hoy. **Ese caso (sin lo básico) no está en mis estados: no comprobado.**

Texto nuevo: **ninguno.** Usos nuevos de frases que ya existen: `date_my` como rótulo de mes y `history_empty` para la persona nueva (igual que en «El camino recorrido»).

### Toques de la tercera (`toques.js`)
| Función (estado) | v8 de hoy | Todo un camino | ¿Abre lo mismo? |
|---|---|---|---|''')
for f in T['filas']: w(f"| {f['funcion']} ({f['estado']}) | {f['antes']} | {f['tercera']} | {f['mismaTercera']} |")
w(f'''
A 440: **{T['resumenTercera']['bien']} de {T['resumenTercera']['comprobaciones']}** (15 caminos con la misma huella y 5 comprobaciones de lo que pasa a una hoja). A 320: **{T3['resumenTercera']['bien']} de {T3['resumenTercera']['comprobaciones']}**. Sabotaje (`FALLA=1`): {TF['resumenTercera']['bien']} de {TF['resumenTercera']['comprobaciones']}, sale con 1.
El recorrido de Progreso con la tercera: {' → '.join(x['t'] for x in T['recorrido'][K3] if x['sale'])}; los cuatro pasos iluminan algo que se ve. El de intereses dice «Tocá para ver cuánto te ahorrás», que aquí es literal. El del ahorro sigue diciendo «anotalo aquí» (falso sin los botones).

### Movimiento de la tercera (`PROP=todo-un-camino node cuadros.js`; cuadros en `cuadros/todo-un-camino-440-dia-NNNms.png`)
La misma idea: la línea se dibuja una vez al entrar. Termina a los **{C3['duracion']['finMs']} ms** ({C3['duracion']['animaciones']} animaciones, {C3['duracion']['veces']} vez); con otro `render()`, {C3['unaVez']['animacionesConOtroRender']}; al cerrar una hoja, {C3['unaVez']['animacionesAlCerrarUnaHoja']}; con «reducir movimiento», {C3['reducir']['animaciones']}. **{sum(1 for x in C3.values() if x['pasa'])} de {len(C3)}.** Sabotaje: {sum(1 for x in CF3.values() if x['pasa'])} de {len(CF3)}, sale con 1 (`finMs: {CF3['duracion']['finMs']}`, `animacionesConOtroRender: {CF3['unaVez']['animacionesConOtroRender']}`, con reducir movimiento `animaciones: {CF3['reducir']['animaciones']}`).

### Pruebas de la tercera (`medir.js`, corrida completa de las tres; la tercera es la diferencia con la corrida de las dos primeras)
| Regla | Antes (dos propuestas y variantes) | Ahora (las tres) | La tercera |
|---|---|---|---|''')
for k,v in M['cuenta'].items():
    a=MA['cuenta'].get(k,{'si':0,'total':0}); w(f"| `{k}` | {a['si']} de {a['total']} | {v['si']} de {v['total']} | {v['si']-a['si']} de {v['total']-a['total']} |")
w(f"| **Total** | **{MA['total']['si']} de {MA['total']['tot']}** | **{M['total']['si']} de {M['total']['tot']}** | **{M['total']['si']-MA['total']['si']} de {M['total']['tot']-MA['total']['tot']}** |")
w('''
Las dos primeras siguen igual si la columna «Ahora» no tiene fallas y la diferencia es solo lo que suma la tercera (162 casos por regla: 9 anchos × día y noche × 9 estados; `espacio-8px` y `orden-y-tope` suman 162 cada una; el contraste de gráficos, uno por punto y por tramo de línea).
Cómo cuenta la tercera «no se pierde» y «nada nuevo»: un mismo texto puede salir por un lado y entrar por otro (el nombre de una deuda sale con «Tu lista» y entra con su pago), así que se compara la pantalla entera: lo de hoy − lo que la lista de permitidos deja salir + lo que tiene que entrar = lo que hay, texto por texto y con su cuenta.

Permitidos que agrega la tercera (`PERMITIDOS_SALEN`, `solo: 'todo-un-camino'`): de `#intCard .runway`, «Con tu plan te ahorrás» y su monto; de `#intCard .door`, «Ver tus intereses»; de `#savNext`, «Siguiente paso» (o «Tres meses: listo») y «faltan ₡…» (o el monto); de `#cahDoor`, «¿Querés ahorrar? Acá te ayudo».

Sabotajes de la tercera (`FALLA=<x> SUF=-t3 PROPS=todo-un-camino ANCHO=440 node medir.js`; todos salieron con 1):
| Sabotaje | Qué rompe | Regla que falló | Qué imprimió (la primera falla) |
|---|---|---|---|''')
for k,que,regla in [('tope','un cuarto sticker en una parada (estados ahorro-3m y pagadas)','orden-y-tope'),('mes','el rótulo del mes cambia a «octubre de 2026»','nada-nuevo'),('fuera','la cifra de las paradas fijas corrida 90 px','fuera-cortado'),('perdido','se esconde «pagaste este año» y la línea chica del ahorro','no-se-pierde'),('cifra','₡331,949 cambia a ₡165,001','nada-nuevo'),('orden','las paradas al revés','orden-y-tope'),('toque','las puertas a 30 px de alto','toques-44')]:
    try:
        d=J(f'medir-falla-{k}-t3.json'); c=d['cuenta'].get(regla,{'si':'?','total':'?'}); pr=next((x for x in d['fallas'] if x.startswith(regla)),'(ninguna)')
        w(f"| `{k}` | {que} | `{regla}`: {c['si']} de {c['total']} | {pr[:260].replace('|','/')} |")
    except FileNotFoundError: w(f"| `{k}` | {que} | `{regla}` | NO SE CORRIÓ |")
w('''
### Lo que se ve mal o queda por decidir en la tercera
- **El día solo, como número**, depende de que la persona lea el rótulo del mes de arriba. No probado con personas.
- **Stickers escondidos sin aviso** cuando una parada trajo más de 3 (regla 1).
- **A 320 las dos paradas fijas se apilan** (rótulo, línea chica y la cifra debajo) y los stickers de la cabeza miden unos 45 px.
- **Las filas de pagos son más altas que las del ahorro** porque llevan las horas («8 h») debajo de la cifra.
- **La hoja del ahorro se llama «Siguiente paso: tres meses»**, no «Ahorro de emergencia»: la parada abre una hoja con otro título. Y «¿Querés ahorrar? Acá te ayudo» queda a 2 toques, dentro de una hoja que abre otra (fila 19 del PASE).
- **«Tu lista» dentro de la hoja «Cuánto del camino llevás»** se ve bien a 440 y 320 de día (capturas `todo-un-camino-hoja-cuanto-del-camino-…`); **no medí su contraste ni la miré de noche**.
- **Los puntos de las paradas fijas son índigo**, parecidos al azul de una deuda (la Tarjeta del ejemplo): se distinguen por el lugar, no por el color.
- La cajita «Se va primero» de Hoy lleva a Progreso y busca «Tu lista» para bajar hasta ella; con las tres propuestas ya no la encuentra y se queda arriba (leído en el código, no probado con clic).

## 1 · «Lo que veo mal»: lo que comprobé en la app
''')
tl=T['tuLista']['lo-que-llevas']; b=MD['440']['v8']['base']
w(f'''| # | Lo que dice el encargo | ¿Es cierto? | Con qué lo comprobé |
|---|---|---|---|
| 1 | «Tu lista» dice lo mismo que el camino de Deudas (orden y cuándo termina cada deuda) | **A medias.** El orden sí: es el mismo ({' → '.join(tl['ordenTuLista'])} en «Tu lista»; {' → '.join(tl['ordenDeudasConElCamino'])} en el camino de la fila 31). **El mes en que termina cada deuda no:** de los {len(tl['meses'])} meses que pinta «Tu lista» ({', '.join(tl['meses'])}), en Deudas de hoy salen {tl['enDeudasDeHoy']} y con la capa del camino de la fila 31 salen {tl['enDeudasConElCamino']}. Hoy esa fecha solo vive en «Tu lista» (en el código, `debtEndDate` solo se usa en el paso 5 de Armá tu plan). Si «Tu lista» sale sin más, la app deja de decir cuándo termina cada deuda. | `toques.js` (`datos/toques-440.json`, `tuLista`) |
| 2 | El bloque del ahorro tiene cinco filas y «Agregué» y «Usé» ya están en «Anotar» | **Cierto.** Con dos avisos: la fila 25 del PASE dice «“Agregué” y “Usé” de Progreso se quedan» (sacarlos cambia esa decisión), y el recorrido de Progreso ilumina ese bloque con «Cuando metás o saqués plata del ahorro, anotalo aquí» (`ct_prog_fd_b`): sin los botones, la frase miente. | `toques.js`: la hoja «Agregué a mi ahorro» se abre igual desde «Anotar» (2 toques) |
| 3 | Lo ya hecho está al final, en filas vacías y en tres lugares | **Cierto.** «Tus logros» e «Historial de pagos» son las dos últimas cosas de la pantalla; «Entradas y salidas» es la cuarta fila del ahorro. | `medidas.js`, capturas `v8-hoy-…` |
| 4 | Tres bloques y dos filas sueltas | **Cierto:** {b['bloques']} bloques y {b['filasSueltas']} filas sueltas en la v8 de hoy («base», 440). | `medidas.js` |

Otra cosa que no estaba en el encargo: **los logros no guardan fecha** (`S.earned` es la lista de logros en el orden en que se ganaron, sin día). Lo que sí guarda la app es qué logros trajo cada pago y cada movimiento del ahorro anotado en ella (`.gave`, que usa «Deshacer»). Ver la sección 6.

## 2 · Las dos propuestas

**«Lo que llevás»** (ordenada): tres bloques y ninguna fila suelta. (1) «Tus logros · 8 de 26» con los tres últimos stickers ganados; todo el bloque abre el álbum. (2) «Tus intereses», igual que hoy, con «Historial de pagos · 5» como última fila. (3) «Ahorro de emergencia»: el monto, la barra, «Siguiente paso» y una sola entrada más, «Entradas y salidas».
Por qué ese orden: la franja ya habla de horas y el recorrido la presenta con «Cada logro trae un sticker», así que los stickers van pegados a las horas; después lo que se pagó (intereses e historial salen de los mismos pagos); el ahorro es otro tema y cierra con su siguiente paso.

**«El camino recorrido»** (arriesgada): debajo de la franja, un bloque con una línea entera (lo ya caminado; en Deudas lo que falta va punteado) y paradas, la más nueva arriba. La cabeza es «Tus logros · 8 de 26» con los últimos stickers. Cada parada es un pago (punto del color de su deuda) o un movimiento del ahorro (punto verde si entró, hueco si salió). Si una parada trajo un logro, su sticker va debajo de ella. Se ven 5 paradas; al pie, tres puntos chicos y las dos puertas a las hojas enteras. Después, «Tus intereses» y el ahorro (con «Siguiente paso» y «¿Querés ahorrar? Acá te ayudo»).

## 3 · Qué se quita y qué se mueve

### «Lo que llevás»
| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| Bloque «Tu lista» entero: «Tu lista», «La próxima», los números, cada nombre, «en 4 meses», «mar. 2027», «Ya se fue 1 de 5», «Tachadas» y «✓ nombre» | Progreso, segundo bloque | sale de Progreso (queda en la página, escondido y sin `id`) | El orden: pestaña Deudas, 1 toque. **El mes de cada deuda: a ningún lado** (sección 1, punto 1) |
| Botones «Agregué» y «Usé» | bloque del ahorro | salen de la vista (siguen en la página, escondidos: «Anotar» los toca) | «Anotar» → «Agregué a mi ahorro» o «Usé mi ahorro»: 2 toques (antes 1) |
| Fila «¿Querés ahorrar? Acá te ayudo» | bloque del ahorro, última fila | última fila de la hoja «Siguiente paso» (cierra la hoja y toca la fila de siempre, como «Anotar») | 2 toques (antes 1). Se queda en el bloque, a 1 toque, si no hay «Entradas y salidas» (ahorro en ₡0 sin movimientos) o no hay «Siguiente paso» (sin lo básico) |
| Fila «Tus logros · 8 de 26» | fila suelta, penúltima | primer bloque, con los tres últimos stickers ganados | 1 toque, la misma hoja |
| Fila «Historial de pagos · 5» | fila suelta, última | última fila del bloque «Tus intereses» | 1 toque, la misma hoja |
| Bloque «Tus intereses» | primer bloque | segundo bloque, igual | igual |
| Fila «Entradas y salidas · 4» | bloque del ahorro, cuarta fila | bloque del ahorro, segunda fila | 1 toque, la misma hoja |

### «El camino recorrido»
| Qué | De dónde | A dónde | Cómo llega la persona ahora |
|---|---|---|---|
| «Tu lista», «Agregué» y «Usé» | — | igual que en «Lo que llevás» | igual |
| Fila «Tus logros · 8 de 26» | fila suelta | cabeza del camino, con los últimos stickers | 1 toque, la misma hoja |
| Las 5 paradas más nuevas (texto nuevo en la pantalla, copiado de las hojas) | hojas «Historial de pagos» y «Entradas y salidas» | el camino | 0 toques para verlas; tocar un pago abre el historial de su deuda con ese pago resaltado (antes 2 toques); tocar un movimiento del ahorro abre «Entradas y salidas» |
| El sticker que trajo una parada, con su nombre | álbum | debajo de su parada | tocarlo lo abre de cerca: 1 toque (antes 2) |
| Fila «Historial de pagos · 5» | fila suelta, última | pie del camino | 1 toque, la misma hoja (ahí siguen «Pagaste en total» y «Deshacer el último pago») |
| Fila «Entradas y salidas · 4» | bloque del ahorro | pie del camino | 1 toque, la misma hoja (ahí siguen «Lo que ya tenías» y «Deshacer el último») |
| Fila «¿Querés ahorrar? Acá te ayudo» | bloque del ahorro | se queda: es la única entrada del bloque además de «Siguiente paso» | 1 toque |

Regla del camino cuando hay más de 5 paradas: se ven las 5 más nuevas, tres puntos chicos siguen la línea y las dos puertas llevan a todo lo demás. Con 5 o menos, la línea termina en la última parada. Variante: «Ver las otras {{n}}» (la frase aprobada para Deudas) abre el resto ahí mismo; las dos puertas quedan debajo porque los totales y «Deshacer» viven en esas hojas.
Orden de las paradas: por fecha, la más nueva arriba; el mismo día, los pagos antes que el ahorro y, dentro de cada uno, el último anotado primero (el orden de sus hojas). La app no guarda la hora, así que entre un pago y un movimiento del mismo día el orden es una convención.

## 4 · Toques (clics reales desde Progreso; `toques.js`)

| Función (estado) | v8 de hoy | Lo que llevás | El camino recorrido | ¿Abre lo mismo? (huella: llave de la hoja, título y texto) |
|---|---|---|---|---|''')
for f in T['filas']:
    g=lambda v: '—' if v is None else str(v)
    w(f"| {f['funcion']} ({f['estado']}) | {f['antes']} | {g(f['ordenada'])} | {g(f['camino'])} | ordenada: {f['mismaOrdenada']} · camino: {f['mismaCamino']} |")
rec=lambda k: ' → '.join(x['t'] for x in T['recorrido'][k] if x['sale'])
w(f'''
A 440: **{T['resumen']['bien']} de {T['resumen']['comprobaciones']}** abren lo mismo. A 320: **{T3['resumen']['bien']} de {T3['resumen']['comprobaciones']}**. Sabotaje (`FALLA=1`: «Entradas y salidas» abre otra hoja): {TF['resumen']['bien']} de {TF['resumen']['comprobaciones']}, sale con 1; imprimió «ordenada: NO · camino: NO» en «Entradas y salidas» y «no se pudo tocar #sheet [data-action=fund-undo]».

«Cuándo termina cada deuda»: en la v8 de hoy, 0 toques (está en Progreso, {T['tuLista']['v8']['enProgreso']} de {len(tl['meses'])} meses a la vista). Después: el orden, 1 toque (pestaña Deudas); el mes de cada deuda, {tl['enDeudasConElCamino']} de {len(tl['meses'])} en Deudas con el camino: no se llega.

El recorrido de Progreso (los pasos que salen): v8 de hoy: {rec('v8')}. Las dos propuestas: {rec('lo-que-llevas')}. El paso «Tu lista» deja de salir (como hoy cuando no hay deudas). Dos cosas quedan mal y no se arreglan sin tocar la app: el paso del ahorro dice «anotalo aquí» y ahí ya no hay botones; y los pasos siguen el orden de hoy (el álbum es el último paso y en las propuestas es lo primero de la pantalla).

## 5 · Cifras repetidas y largo (`medidas.js`, día)

### Cada monto visible en Progreso, cuántas veces sale («base», 440; a 320 da lo mismo salvo donde se dice)
| Monto | v8 de hoy | Lo que llevás | El camino recorrido | Todo un camino |
|---|---|---|---|---|''')
todos=[]
for k in P4:
    for m in MD['440'][k]['base']['montos']:
        if m not in todos: todos.append(m)
for m in todos:
    c=[MD['440'][k]['base']['montos'].get(m,0) for k in P4]; c3=[MD['320'][k]['base']['montos'].get(m,0) for k in P4]
    w(f"| {m} | {c[0]} | {c[1]} | {c[2]} | {c[3]} |"+('' if c==c3 else f" a 320: {c3[0]} / {c3[1]} / {c3[2]} / {c3[3]}"))
rep=lambda k: ', '.join(f"{m} × {n}" for m,n in MD['440'][k]['base']['montos'].items() if n>1) or 'ninguno'
w(f'''
Montos que salen más de una vez: v8 de hoy: {rep('v8')} · Lo que llevás: {rep('lo-que-llevas')} · El camino recorrido: {rep('camino-recorrido')} · Todo un camino: {rep('todo-un-camino')}.
En el camino, «₡60,000» sale dos veces porque son dos entradas distintas al ahorro (24 de setiembre y 24 de agosto), no la misma cifra repetida. Los montos de las paradas son nuevos EN LA PANTALLA (hoy viven en sus hojas); ninguno es una cifra nueva.

### Largo («base»)
| Ancho | Qué | 7.114 | v8 de hoy | Lo que llevás | El camino recorrido | Todo un camino |
|---|---|---|---|---|---|---|''')
for an in ['440','320']:
    r=MD[an]
    for q,key in [('alto de la pantalla (px)','alto'),('alto de la hoja, sin la franja (px)','altoHoja'),('bloques','bloques'),('filas sueltas','filasSueltas'),('cosas que se tocan en la hoja','filasQueSeTocan')]:
        a=r['a114']['base'].get(key); a='—' if key!='alto' else a
        w(f"| {an} | {q} | {a} | {' | '.join(str(r[k]['base'][key]) for k in P4)} |")
w('''
(En la 7.114 solo se mide el alto de la pantalla: no tiene la hoja ni los bloques de la v8.)

### Alto de la pantalla en cada estado (px)
| Estado | 440 · v8 de hoy | 440 · Lo que llevás | 440 · El camino recorrido | 320 · v8 de hoy | 320 · Lo que llevás | 320 · El camino recorrido |
|---|---|---|---|---|---|---|''')
for st in EST:
    w(f"| {st} | "+' | '.join(str(MD[an][k][st]['alto']) for an in ['440','320'] for k in P)+' |')
mx=lambda k,an: max(MD[an][k][st]['alto'] for st in EST)
w(f'''
«Lo que llevás» es más corta que la v8 de hoy en todos los estados. «El camino recorrido» es más larga que la v8 de hoy en varios: el peor caso es «pagadas» ({MD['440']['camino-recorrido']['pagadas']['alto']} px a 440 y {MD['320']['camino-recorrido']['pagadas']['alto']} px a 320, contra {MD['440']['v8']['pagadas']['alto']} y {MD['320']['v8']['pagadas']['alto']}), porque tres pagos del mismo día trajeron 11 stickers y van todos a la vista.

## 6 · Qué guarda fecha y de dónde sale cada cifra del camino

| Estado | Pagos con fecha | Movimientos del ahorro con fecha | Logros ganados con fecha (los trajo un pago o un movimiento anotado en la app) |
|---|---|---|---|''')
for st in EST:
    f=MD['440']['v8'][st]['fechas']; w(f"| {st} | {f['pagosConFecha']} de {f['pagos']} | {f['movimientosConFecha']} de {f['movimientos']} | {f['logrosConFecha']} de {f['logros']} |")
w('''
- **Pagos:** guardan fecha (`p.date`). **Movimientos del ahorro:** guardan fecha (`x.date`). **Logros: no guardan fecha.** `S.earned` es una lista de logros en el orden en que se ganaron.
- Lo que la app sí guarda: cada pago y cada movimiento del ahorro anotado en ella lleva la lista de logros que trajo (`p.gave`, `x.gave`; existe para que «Deshacer» los quite). Con eso, un logro tiene fecha solo si lo trajo un pago o un movimiento. Los datos de ejemplo no traen `gave`, y los logros que no salen de un pago ni del ahorro («Tu plan armado», «Tus gastos en orden») nunca lo tienen.
- Cómo queda sin inventar fechas: el sticker va debajo de la parada que lo trajo (su fecha es la de esa parada). Los que no tienen parada no van en la línea: van en la cabeza, «Tus logros», en el orden en que se ganaron (ese orden sí está guardado), y en el álbum. Un sticker que ya está a la vista en una parada no se repite en la cabeza.
- Para que TODO logro sea una parada con su día, la app tendría que guardar la fecha al ganarlo. Es un cambio de datos (spec primero, respaldo y fusión entre teléfonos): no se hizo en la maqueta.

| En el camino | De dónde sale (la misma función o el mismo nodo que hoy) |
|---|---|
| Parada de un pago: nombre, fecha, monto, horas | `payRow(p, payHours())`: la función que pinta cada fila de la hoja «Historial de pagos» (`dateWords(p.date)`, `money(p.total)`, `hrs(...)`). Cuáles y en qué orden: `paysSorted()` |
| Parada del ahorro: «Agregué» o «Usé», fecha, monto | `t('sav_add')` / `t('sav_use')`, `fmtLong(x.date)`, `money(Math.abs(x.amount))` con «+» o «−»: lo que pinta cada fila de la hoja «Entradas y salidas» (`shFundLog`). En la app esa fila no es una función: la capa repite su plantilla; al construir, sacarla a una función que usen la hoja y el camino |
| Sticker de una parada y su nombre | `stickerFR(a, a.i)` (el arte que la app ya trae, con el marcado de la cajita del álbum) y `t('ach_' + id)`; cuáles: `p.gave` o `x.gave`, solo si el logro sigue ganado |
| «Tus logros · 8 de 26» | el nodo de hoy (`door('album', …)` de `vProgress`), movido; los stickers: `achEarnedOrder()` |
| «Historial de pagos · 5», «Entradas y salidas · 4» | los nodos de hoy (`#paysRow`, `#flOpen`), movidos |
| Color de cada punto | `ringColor(d)`, el color de la deuda (el del camino de Deudas); ahorro: `--cr-green`; deuda ya quitada y «Usé»: `--cr-muted` |

`medir.js` (regla «nada-nuevo») abre las dos hojas en la v8 de hoy, lee el texto de cada fila y exige que lo que entra a Progreso sea exactamente eso, en el orden que arma la prueba con los datos (no con la capa).

Las dos hojas escriben la fecha distinto y en el camino se ve: «15 de setiembre» en los pagos (`dateWords`) y «24 de setiembre de 2026» en el ahorro (`fmtLong`). Viene de la app; no lo cambié porque sería cambiar texto.
''')
w(f'''## 7 · Movimiento (`cuadros.js`; cuadros en `cuadros/`, cada 100 ms, 440 de día)

Al entrar a la pestaña, la línea se dibuja de arriba hacia abajo una sola vez (450 ms repartidos entre las paradas a la vista) y los tres puntos del pie llegan al final (450 a 600 ms). No se mueve nada más de la capa.
- duración: la última animación termina a los **{C['duracion']['finMs']} ms**, {C['duracion']['animaciones']} animaciones, {C['duracion']['veces']} vez cada una: {'pasa' if C['duracion']['pasa'] else 'NO PASA'}.
- una sola vez: otro `render()` sin cambiar de pestaña, {C['unaVez']['animacionesConOtroRender']} animaciones; al cerrar una hoja, {C['unaVez']['animacionesAlCerrarUnaHoja']}; al entrar otra vez a la pestaña, {C['unaVez']['animacionesAlEntrarOtraVez']}: {'pasa' if C['unaVez']['pasa'] else 'NO PASA'}.
- «reducir movimiento»: {C['reducir']['animaciones']} animaciones, la línea entera y los puntos con opacidad {C['reducir']['puntosOpacidad']}: {'pasa' if C['reducir']['pasa'] else 'NO PASA'}.
**Movimiento: {sum(1 for x in C.values() if x['pasa'])} de {len(C)}.** Sabotaje (`FALLA=1`: 900 ms y anima en cada render): {sum(1 for x in CF.values() if x['pasa'])} de {len(CF)}, sale con 1; imprimió `finMs: {CF['duracion']['finMs']}`, `animacionesConOtroRender: {CF['unaVez']['animacionesConOtroRender']}` y, con reducir movimiento, `animaciones: {CF['reducir']['animaciones']}`.
«Lo que llevás» no tiene movimiento propio.

## 8 · Pruebas (`medir.js`)

9 anchos (320, 360, 375, 390, 393, 402, 414, 430, 440) × día y noche × 9 estados × 3 propuestas (la tercera, «Todo un camino», está desglosada en la sección 0), más las variantes de las dos primeras: «Ver las otras {{n}}» (base y muchos) y «Tu lista se queda» (base, muchos, pagadas y largo, en las dos propuestas). Contra la v8 de hoy en el mismo ancho y estado, con «reducir movimiento».

| Regla | Resultado |
|---|---|''')
NOM={'fuera-cortado':'nada fuera de pantalla ni cortado','espacio-8px':'todo con su espacio (8 px; 4 dentro de un mismo control; nada encimado), con `espacio-lib.js`','toques-44':'toques de 44 × 44 o más','no-se-pierde':'no se pierde nada (lo que sale es exactamente la lista de permitidos)','nada-nuevo':'nada nuevo (lo que entra es exactamente el texto de las filas de las dos hojas, el sticker de la parada o la frase de vacío)','reducir-movimiento':'con «reducir movimiento» no hay animaciones','consola':'consola sin errores','orden-y-tope':'el camino: 5 paradas como mucho, la más nueva arriba','abrir-las-otras':'variante «Ver las otras {n}»: al abrir entra exactamente el resto','contraste-texto':'contraste del texto (4,5:1; 3:1 el grande), peor píxel, `contraste-rp.py`','contraste-graficos':'contraste de puntos, línea y tres puntos (3:1)'}
for k,v in M['cuenta'].items(): w(f"| {NOM.get(k,k)} (`{k}`) | {v['si']} de {v['total']} |")
w(f"| **Total** | **{M['total']['si']} de {M['total']['tot']}** |")
w('''
### Cada regla se vio fallar (`FALLA=<regla> ANCHO=440 ESTADOS=base,muchos node medir.js`; todas salieron con 1)
| Sabotaje | Qué rompe | Regla que falló | Qué imprimió (la primera falla) |
|---|---|---|---|''')
SAB=[('fuera','el dato de las filas del ahorro corrido 90 px a la derecha','fuera-cortado'),('encima','los stickers suben 28 px sobre «Tus logros»','espacio-8px'),('espacio','stickers a 2 px entre sí y el punto pegado al texto','espacio-8px'),('toque','las filas a 30 px de alto','toques-44'),('contraste','rótulos y fechas en #C9C3B8','contraste-texto'),('grafico','puntos, línea y tres puntos en #EFE6DC (de noche ese color sí se ve: por eso no fallan todos)','contraste-graficos'),('movimiento','una animación que no se apaga con «reducir movimiento»','reducir-movimiento'),('perdido','se esconde «Siguiente paso»','no-se-pierde'),('nuevo','una frase que no existe («Vas muy bien, seguí así»)','nada-nuevo'),('cifra','el monto de la primera parada cambia a ₡165,001','nada-nuevo'),('orden','las paradas al revés','orden-y-tope'),('error','un error en la consola','consola')]
for k,que,regla in SAB:
    try:
        d=J(f'medir-falla-{k}.json'); c=d['cuenta'].get(regla,{'si':'?','total':'?'}); pr=next((x for x in d['fallas'] if x.startswith(regla)),'(ninguna)')
        w(f"| `{k}` | {que} | `{regla}`: {c['si']} de {c['total']} | {pr[:230].replace('|','/')} |")
    except FileNotFoundError: w(f"| `{k}` | {que} | `{regla}` | NO SE CORRIÓ |")
w('''
La regla `abrir-las-otras` se vio fallar con los sabotajes `nuevo` y `cifra` (0 de 4 en los dos; imprimió «abierto, entra sin permiso: ["Vas muy bien, seguí así"]» y «abierto, entra sin permiso: ["₡165,001"] · falta: ["+₡60,000"]»).

**Un error mío al medir (07:54Z):** para parar una medición usé `pkill -f` con un patrón de Chromium y cerré de golpe dos navegadores de otras pruebas de esta máquina. Desde el aviso del coordinador cierro solo mis procesos, por su número. La regla que lo evita: nunca `pkill` ni `killall` por nombre en una máquina compartida.

### Lista de permitidos de «no se pierde nada» (exacta; `PERMITIDOS_SALEN` en `medir.js`)
La cuenta de cada cosa se lee por nodo en la v8 de hoy, en el mismo estado, y tiene que cuadrar exacto con lo que falta después.
| De qué nodo | Qué texto | Por qué sale | A dónde va |
|---|---|---|---|
| `#tuLista` | «Tu lista» · «Ya se fue 1 de N» / «Ya se fueron n de N» · el número de cada fila · «La próxima» · el nombre de cada deuda · «en 4 meses» (o «este mes») · «mar. 2027» · «Tachadas» · «✓ nombre» | el bloque sale: su orden es el camino de Deudas | Deudas (el orden). El mes de cada deuda no tiene destino hoy |
| `#fundBtns` | «Agregué» · «Usé» | salen del bloque del ahorro | «Anotar» («Agregué a mi ahorro», «Usé mi ahorro») |
| `#cahDoor` | «¿Querés ahorrar? Acá te ayudo» | solo en «Lo que llevás» y solo si hay «Siguiente paso» y «Entradas y salidas» | hoja «Siguiente paso», última fila |

Con la variante «Tu lista se queda», la primera fila no aplica (no sale nada de `#tuLista`).
Lo que entra: en «Lo que llevás», ningún texto. En «El camino recorrido», el texto de las filas de las dos hojas (5 paradas), el nombre de cada sticker que trajo una parada a la vista y, sin paradas, la frase `history_empty`.

### Cambios al medidor de contraste (`contraste-rp.py`, copia de `../reacomodo-tu-plata/contraste-tp.py`)
Tres casos en que el medidor daba un contraste falso, también en la v8 de hoy. No bajan el mínimo; cambian cómo se halla el fondo. El sabotaje de contraste sigue fallando con ellos (tabla de arriba).
- (a) texto muy angosto (el «1» de la ficha de «Tu lista»): se mira otra vez con 3 px más de cada lado.
- (b) texto sobre degradado (el bloque de vidrio bajo la franja): ningún color exacto llega al 3 % y el medidor tomaba la tinta como fondo (1,0:1). Los colores se agrupan de 16 en 16.
- (c) el borde suavizado del palo del «1» blanco sobre la ficha azul pasa del 3 % y el medidor lo tomaba como fondo: 2,17:1. El fondo de verdad es #5277C7 y da 4,35:1 (texto de 20 px en negrita: mínimo 3:1). Un color que es mezcla de la tinta con otro candidato más abundante no cuenta como fondo. Esto le pasa igual a `contraste8.py` con la v8 de hoy: conviene que el hilo de diseño lo sepa.

## 9 · Texto nuevo propuesto

Ninguna frase es nueva. Lo que hay que votar igual:
| Frase | Inglés | Dónde sale | Estado |
|---|---|---|---|
| «Tu primer pago anotado empieza el historial.» (`history_empty`) | «Your first saved payment starts the history.» (así está en el diccionario) | «El camino recorrido», cuando no hay ningún pago ni movimiento | **Ya está en el diccionario, en los dos idiomas, pero hoy no sale en ninguna pantalla.** Si Wil no la quiere, el bloque queda solo con «Tus logros» |
| «Ver las otras {n}» | «See the other {n}» | solo en la variante `data-reac-resto="otras"` | Aprobada para Deudas (PASE fila 31). Aquí «las otras» serían paradas (pagos y movimientos), no deudas: se lee menos claro. No la recomiendo |
| «Cuando metás o saqués plata del ahorro, anotalo aquí…» (`ct_prog_fd_b`, `ct_prog_fdn_b`) | — | recorrido de Progreso, paso del ahorro | **Hay que cambiarla si «Agregué» y «Usé» salen** (hoy diría algo falso). No propongo el texto: es de Wil |

## 10 · Decisiones de Wil (máximo 3) y lo que recomiendo

1. **¿Cuál propuesta?** Ahora recomiendo **«Todo un camino»** (sección 0). Es la única que cumple lo que Wil pidió: un bloque, una idea, menos largo que hoy, y lo ya hecho a la vista. Viene con sus reglas a voto: tope de 3 stickers por parada, el día como número bajo el rótulo del mes, y la frase `history_empty` para la persona nueva. Si alguna de esas reglas no pasa, la segunda opción es «El camino recorrido» con las dos puertas al pie (no «Ver las otras {n}»).
2. **¿Dónde vive «Tu lista»?** Recomiendo **dentro de la hoja «Cuánto del camino llevás»** (hecho en la tercera: 1 toque y no se pierde ningún mes). La otra salida, que el camino de Deudas lleve el mes de cada parada, depende de otra área; mientras no esté, en las dos primeras propuestas «Tu lista» se queda (`data-reac-lista="queda"`).
3. **«Agregué» y «Usé» salen del ahorro** (cambia la fila 25 del PASE). Recomiendo que salgan: con «Anotar» en la barra son un segundo camino a la misma hoja. Cuesta un toque más (1 → 2) y obliga a cambiar la frase del recorrido (`ct_prog_fd_b`), que es texto de Wil.

### Sobre «El camino recorrido» (mensaje de Wil de las 08:29Z: «simplificar, innovar, tomar riesgos y rediseñar todo»)
Quedó a medias: una idea clara, pero la pestaña sigue con 3 bloques y no es más corta que hoy. Lo que dije que haría más atrevido (una sola hoja, intereses y ahorro como paradas fijas, lo anotado por mes) es la tercera propuesta, ya hecha y medida (sección 0).

## 11 · Defectos que quedan y dudas

- **El mes de cada deuda se pierde** si «Tu lista» sale y Deudas no lo gana (decisión 2).
- **El recorrido de Progreso** queda con una frase falsa en el paso del ahorro y con el orden de hoy (sección 4). Arreglarlo es cambiar la app.
- **Los logros de los datos de ejemplo no tienen fecha**, así que en «base» ningún sticker va en una parada: lo que Wil va a ver primero es el camino sin stickers en las paradas. Para verlos: «ahorro-3m», «muchos» y «pagadas».
- **En «El camino recorrido», debajo de una parada con sticker la línea queda 12 px corta** (el margen de abajo de los stickers se sale de la parada). Lo vi al hacer la tercera, midiendo la captura `camino-recorrido-ahorro-3m-440-dia.png` (un hueco de 33 px donde tocan 20). No lo arreglé porque el encargo de la tercera pide no tocar las dos ya medidas; el arreglo es cambiar ese margen por relleno (en la tercera ya está así). Ninguna regla de `medir.js` mira que la línea sea continua.
- **«pagadas» es muy larga** en el camino (11 stickers de tres pagos del mismo día). No puse tope de stickers por parada: sería esconder logros sin regla aprobada.
- **Dos formatos de fecha** en el camino («15 de setiembre» y «24 de setiembre de 2026»): viene de las hojas.
- **Las 5 paradas se repiten** al abrir «Historial de pagos» o «Entradas y salidas» (las hojas no cambian). Es a propósito: ahí están los totales y «Deshacer».
- **Una parada del ahorro abre la hoja entera**, no un detalle (hoy sus filas no abren nada). Es una función nueva chica; si no se quiere, la parada queda sin flecha y sin toque.
- **«¿Querés ahorrar? Acá te ayudo» dentro de la hoja «Siguiente paso»** (solo «Lo que llevás»): una hoja que lleva a otra pantalla cerrándose primero, como «Anotar». La fila 19 del PASE pide que una hoja no abra otra: revisar si esto se acepta.
- **A 320 los stickers de la cabeza miden unos 50 px** de ancho (en «Lo que llevás», unos 65): se reconocen, no se leen.
- **En el bloque del ahorro, la última fila no lleva raya arriba** («¿Querés ahorrar?…» en el camino, «Entradas y salidas» no): ya viene así de la v8 de hoy; no lo toqué.
- La variante «Tu lista se queda» la pone al final de la hoja; no probé otro lugar.
- El orden entre un pago y un movimiento del ahorro del mismo día es una convención (no hay hora guardada).

## 12 · No comprobado en

- **iPhone** ni **Safari** (ninguna versión): todo se midió en Chromium sin cabeza. En particular `:has()` no se usa, pero sí `aspect-ratio`, `overflow-wrap:anywhere`, `content:"›"/""` y la animación de `::before`.
- **Lector de pantalla** (VoiceOver): los stickers van con `aria-hidden` y el botón de cada sticker lleva el `aria-label` del álbum; no lo oí.
- **Teclado y foco**: no medido.
- **En inglés**: la capa usa `t()`, pero no capturé ni medí en inglés.
- **Con el respaldo entre dos teléfonos** (lo que llega del otro teléfono mientras Progreso está abierta): no probado.
- **Junto con las otras capas de la tanda** (Deudas `data-reac="camino"`, Tu plata, Hoy): todas usan el atributo `data-reac`, así que hoy no pueden estar encendidas a la vez; al construir hay que darle un atributo a cada área. Solo probé la de Deudas, cambiando el atributo al entrar a esa pestaña.
- **Personas**: nadie la ha usado.
- **Con más de 26 pagos el mismo día, o cientos de pagos**: el estado más grande medido tiene 22.

## 13 · Archivos

`reac.css`, `reac.js` (la capa) · `h.js` (arnés: servidores 8161 y 8162, estados) · `armar.js` (capturas) · `medir.js` + `contraste-rp.py` (prueba; `datos/medir.json`, `datos/medir-falla-*.json`) · `toques.js` (`datos/toques-440.json`, `-320`, `-440-falla`) · `medidas.js` (`datos/medidas.json`) · `cuadros.js` (`cuadros/`, `datos/cuadros.json`; con `PROP=todo-un-camino`, `datos/cuadros-todo-un-camino.json`) · `tablas.py` (arma este archivo) · `ver.js` (una captura suelta).
''')
w(f"Capturas: {len(A)} en `capturas/` (más 2 de la hoja «Cuánto del camino llevás» con «Tu lista», que saca `toques.js`), {sum(1 for x in A if x['err'])} con errores de consola. Nombres: `antes-7114-base-…`, `v8-hoy-<estado>-…`, `lo-que-llevas-<estado>-…`, `camino-recorrido-<estado>-…`, `todo-un-camino-<estado>-…`, `todo-un-camino-hoja-cuanto-del-camino-<ancho>-dia.png` (la hoja con «Tu lista»), `camino-recorrido-otras-…` y `-otras-abierto-…` (base y muchos), `lo-que-llevas-lista-…` y `camino-recorrido-lista-…` (base y pagadas); cada una a 440, 390 y 320, de día y de noche.")
open(D+'MEDIDAS-reacomodo-progreso.md','w').write('\n'.join(o)+'\n'); print('escrito', len('\n'.join(o)))
