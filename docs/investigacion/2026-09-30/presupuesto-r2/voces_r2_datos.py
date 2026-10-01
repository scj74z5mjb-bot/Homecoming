# Síntesis de lo que dijo cada persona simulada en la RONDA 2 (prototipo reparado, r2d). Sale de sus informes (informe-R2-*.md).
# Mismo esquema que voces_datos.py. Todas las personas hicieron las 8 tareas en A y en D, cada versión desde cero.
# tags: ahorro60 = contestó o casi contestó ₡60,000 como lo ahorrado; filasA = tocó la fila «Lo que te queda» de A, que no abre nada;
# minimos = no entiende «mínimos», «según el plan» o «+ más»; ingreso = «el 24», «al mes» o el salario no calzan con su ingreso;
# vence20 = «Vence el 20» con fecha 30 lo confunde; suma = tuvo que sumar a mano; dosnombres = ahorro con dos nombres («Apartá para imprevistos» / «Ahorro de emergencia»);
# ordenes = pide que la app le diga qué hacer; dostumes = dos pantallas «Tu mes» (tarjeta/pestaña y hoja); letra = letra gris chica junto a los números;
# desconfianza = aguinaldo prellenado o datos ajenos le quitan confianza; cuadre = un número que no le cuadra (2.1 meses, ₡4,000 por semana, horas);
# gastoreal = pide anotar lo gastado de verdad contra lo planeado. metaproto (error del prototipo de la ronda 1) ya no aparece.
P = []
def p(**k): P.append(k)

# ---------- Primera tanda ----------
p(id='P1', nombre='Marta', edad=42, perfil='Oficinista del sector público, Cartago. Cobra por quincena (15 y 30).', grupo='Primera tanda', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos (T8 a medias). A por poco: en D hay que adivinar que «imprevistos» abre el ahorro. El aguinaldo prellenado y «el 24» le quitan confianza.',
  citas=['«A mí me pagan el 15 y el 30, la mitad cada vez. ¿Por qué hasta el 24?»', '«¿Mínimos de qué? ¿Cuál es el plan? Yo no armé ninguno.»', '«¿Eso de ₡60,000 con el check es lo que tengo ahorrado? Ah no, más abajo dice ₡1,800,000.»', '«A, por poquito. En D tengo que adivinar que imprevistos me lleva al ahorro.»'],
  tags=['ahorro60', 'minimos', 'ingreso', 'dosnombres', 'vence20', 'ordenes', 'dostumes', 'desconfianza', 'cuadre'])
p(id='P2', nombre='Don Rodolfo', edad=53, perfil='Bodeguero, Alajuela. Solo préstamos, uno por planilla.', grupo='Primera tanda', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en las dos. A por poco: en D casi contesta ₡60,000 (4 toques). «Mínimo» no es de préstamo; «según el plan» sin plan; nadie le dice qué hacer con los 21 mil.',
  citas=['«¿Según cuál plan? Yo no armé ningún plan.»', '«Mínimo es de tarjeta. Esto es un préstamo, la cuota es la cuota.»', '«¿Sesenta mil? ¿Eso es lo que tengo ahorrado? No, eso es lo del mes… creo.»', '«Con los 21 mil que me quedan no me dice nada. ¿Los guardo? ¿Los gasto? Yo quisiera que me dijera.»'],
  tags=['ahorro60', 'filasA', 'minimos', 'ingreso', 'dosnombres', 'dostumes', 'vence20', 'ordenes', 'suma', 'desconfianza', 'gastoreal', 'letra'])
p(id='P3', nombre='Kevin', edad=29, perfil='Repartidor de plataforma, Heredia. Ingreso semanal que cambia.', grupo='Primera tanda', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en las dos. A por poco: el ahorro se ve en Tu plata; en D lo tapa la tarjeta del aguinaldo, que no aplica a un repartidor.',
  citas=['«Dice “hasta el 24”… a mí me pagan los viernes, no el 24.»', '«¿Cuál plan? Yo no armé nada. Y lo de mínimos me suena a la tarjeta, pero no sé si es eso.»', '«A mí no me cae aguinaldo. Eso me hace sentir que la app es para gente con planilla, no para mí.»', '«¿Y el ahorro dónde está? Tuve que tocar la fila de imprevistos para que saliera.»'],
  tags=['ingreso', 'minimos', 'vence20', 'desconfianza', 'dostumes', 'cuadre'])
p(id='P4', nombre='Daniela', edad=27, perfil='Dependienta, San José. Dos tarjetas.', grupo='Primera tanda', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos; T4 a medias en ambas (dijo ₡60,000 primero). A por poco: baja y ve todo sin abrir hojas. Pide gasto real.',
  citas=['«¿Ya se venció? ¿O es el 20 del otro mes? No dice.»', '«60 mil… ¿o eso es lo de este mes? Ah no, tengo 1,800,000.»', '«¿Cómo me va a repartir un aguinaldo que yo no le dije? Eso me da desconfianza.»', '«En la A bajo y veo todo sin andar tocando. En la D tuve que abrir una hoja para ver los 1,800,000.»'],
  tags=['ahorro60', 'filasA', 'ingreso', 'dosnombres', 'desconfianza', 'dostumes', 'vence20', 'suma', 'gastoreal', 'ordenes'])
p(id='P5', nombre='Doña Ligia', edad=61, perfil='Pensionada y costurera, Pérez Zeledón. Lee despacio, miedo de borrar.', grupo='Primera tanda', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en las dos. A por poco: en D el ahorro solo sale tocando «Apartá para imprevistos» (4 toques) y hay dos «Tu mes».',
  citas=['«Sesenta mil tengo apartados. …¡Ah no, es un millón ochocientos! ¿Y entonces los sesenta qué son?»', '«Dice “según el plan”. ¿Cuál plan? Yo no armé ningún plan.»', '«¿Son dos Tu mes? ¿Cuál es el bueno?»', '«Si no toco la flechita, yo me quedo creyendo que tengo sesenta mil.»'],
  tags=['ahorro60', 'dosnombres', 'dostumes', 'vence20', 'letra', 'desconfianza', 'ingreso', 'suma', 'minimos'])
# ---------- Jóvenes ----------
p(id='P6', nombre='Josué', edad=22, perfil='Call center bilingüe, Heredia. ₡550,000; ₡1,2 M en dos tarjetas. Lee poco.', grupo='Jóvenes', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='Logra lo mismo en las dos. D por poco: la pestaña se llama Tu mes y adentro está Tu mes; A es larga y tiene dos «Tu mes». Pide órdenes y quincena.',
  citas=['«41 mil. Ahí está grandote. ¿Hasta el 24? A mí me pagan quincenal.»', '«520. Sale de… “según el plan”. ¿Cuál plan? Ah, son las tres cuotas. Pero me sacó de la pantalla.»', '«60 mil… ah no, espere, es 1,800,000. Lo de 60 es lo del mes. ¿Imprevistos y emergencia es lo mismo?»', '«En A entro a Tu plata, arriba dice Tu mes, abajo hay un botón Ver tu mes que abre otro Tu mes igual. Mucha cosa.»'],
  tags=['ahorro60', 'dosnombres', 'ingreso', 'dostumes', 'ordenes', 'minimos', 'vence20', 'letra', 'desconfianza'])
p(id='P7', nombre='Valeria', edad=24, perfil='Cajera, San José. ₡450,000; tarjeta casi al tope con tasa cero.', grupo='Jóvenes', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='8 de 8 en las dos; en ambas dijo «60 mil» primero. D por poco: más corta y «Tu mes» le suena mejor, aunque le esconde el ahorro.',
  citas=['«Sesenta mil. …¡Ah no! Es un millón ocho. ¿Entonces los 60 mil qué son?»', '«¿Hoy no es 30? ¿Ya se me pasó el carro? Qué susto.»', '«¿Y el ahorro? ¿Se lo comieron? …Ah, estaba escondido.»', '«D, por poquito. Es más corta y «Tu mes» me dice mejor qué es.»'],
  tags=['ahorro60', 'ingreso', 'vence20', 'dosnombres', 'letra', 'desconfianza', 'dostumes'])
p(id='P8', nombre='Bryan', edad=20, perfil='Estudiante UTN y tienda de celulares, Alajuela. ₡380,000; ₡700,000 en tarjeta.', grupo='Jóvenes', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos. A por poco: en D tuvo que tocar para ver ₡1,800,000. Le molesta Tu plata / Tu mes / Tu mes. Pide una sola orden para hoy.',
  citas=["«₡60,000, dice 'Apartá para imprevistos' y tiene el ✓… ¡Uy, no! Es 1,800,000.»", '«Dice hasta el 24 y a mí me pagan el 30… y ₡1,450,000 no es mi salario ni de cerca.»', "«'Plan' ¿cuál plan? Yo no armé nada.»", "«Nada más me dice. Me gustaría que me diga 'hacé esto' clarito.»"],
  tags=['ahorro60', 'minimos', 'ingreso', 'dosnombres', 'vence20', 'ordenes', 'dostumes', 'desconfianza', 'gastoreal'])
p(id='P9', nombre='Sofía', edad=26, perfil='Asistente administrativa, Cartago. ₡700,000; ₡1,8 M en tres tarjetas, paga mínimos.', grupo='Jóvenes', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='Casi todo en las dos; ₡60,000 primero en ambas. D por poco: más corta y «Te llega al mes» arriba; pero quiere el ahorro visible como en A.',
  citas=['«60 mil, ahí dice apartado con chequecito.»', '«¿Cuál plan? Yo no armé nada.»', '«¿Aguinaldo? Eso no lo puse yo. ¿Y si me están inventando plata?»', '«Escondieron el ahorro, y lo del aguinaldo me dio desconfianza.»'],
  tags=['ahorro60', 'minimos', 'ingreso', 'dosnombres', 'vence20', 'dostumes', 'desconfianza', 'gastoreal'])
# ---------- Como Doña Ligia ----------
p(id='P10', nombre='Don Efraín', edad=67, perfil='Agricultor jubilado, San Carlos. Pensión y préstamo de cooperativa.', grupo='Como Doña Ligia', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en las dos. A por poco: ahorro y Marchamo bajando con el dedo. Una fila de A parece botón y no es; el aguinaldo de empresa privada no es de un jubilado.',
  citas=['«Vence el 20. Pero hoy es 30. ¿Entonces ya me pasé?»', '«Entonces lo que tengo apartado son 60 mil… no, eso es lo de cada mes. Déjeme tocar.»', '«¿Esta no se abre? Las otras tienen flechita y esta no. Pensé que estaba trabado.»', '«Me lo muestra, no me lo dice.»'],
  tags=['ahorro60', 'filasA', 'minimos', 'ingreso', 'vence20', 'suma', 'dosnombres', 'dostumes', 'letra', 'desconfianza', 'ordenes', 'cuadre', 'gastoreal'])
p(id='P11', nombre='Doña Marielos', edad=58, perfil='Limpia casas, Liberia. Quincena por SINPE; crédito de tienda y tarjeta.', grupo='Como Doña Ligia', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='Casi todo; T3 y T4 a medias en las dos. D por poco: «Te llega al mes» arriba le ordena la cabeza; si D le deja el ahorro a la vista, D claro.',
  citas=['«¿Cuál plan? Yo no hice ningún plan.»', '«Estaba escondido detrás de la fila. Si no la toco, me quedo con que son 60 mil.»', '«¿Y ese aguinaldo de dónde? A mí no me dan eso.»', '«Me gustaría que me dijera: esta quincena guardá tanto, así de claro.»'],
  tags=['ahorro60', 'minimos', 'ingreso', 'dosnombres', 'letra', 'desconfianza', 'dostumes', 'vence20', 'ordenes', 'suma', 'gastoreal'])
p(id='P12', nombre='Doña Carmen', edad=72, perfil='Viuda pensionada, Siquirres. Vista cansada, desconfía.', grupo='Como Doña Ligia', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='Todo en las dos, nada pasó de 4 toques. D por poco: en A tocó «Lo que te queda» y no hizo nada, y le dio miedo haber dañado algo.',
  citas=['«Sesenta mil tengo apartados. ¡Ah no! Es un millón ochocientos. Arriba dice imprevistos y aquí emergencia.»', '«¿Cuál plan? Yo no hice ningún plan. ¿Mínimos de qué?»', '«¿No hace nada? ¿O lo toqué mal?»', '«A mí no me llega un millón cuatrocientos. Me llega la pensión, y no el 24.»'],
  tags=['ahorro60', 'filasA', 'minimos', 'ingreso', 'dosnombres', 'letra', 'desconfianza', 'dostumes', 'vence20', 'suma', 'gastoreal'])
p(id='P13', nombre='Don Olman', edad=63, perfil='Chofer de bus, Puntarenas. Le pagan por semana.', grupo='Como Doña Ligia', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='Lo básico en las dos. A por poco: en D contestó ₡60,000 (T4 no) y el aguinaldo le quitó confianza. «El 24» y «al mes» no calzan con su semana.',
  citas=['«¿Hasta el 24? A mí me pagan los viernes. Ese 24 no es mío.»', '«Dice “según el plan”. ¿Cuál plan? Yo no armé nada.»', '«Tengo 60 mil apartados. (D)»', '«En la A vi mi ahorro sin andarlo buscando. En la D casi digo que tenía 60 mil.»'],
  tags=['ahorro60', 'minimos', 'ingreso', 'vence20', 'dosnombres', 'dostumes', 'letra', 'desconfianza', 'suma', 'ordenes'])
p(id='P14', nombre='Doña Rosa', edad=56, perfil='Pulpería, Turrialba. Sin salario; lleva cuaderno.', grupo='Como Doña Ligia', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='7 de 8 en las dos. A por poco: deslizando ve el ahorro sin tocar filas, que le da miedo. Pide anotar el gasto real como en su cuaderno.',
  citas=['«₡41,292. Pero a mí nadie me paga el 24. Yo vendo todos los días, lo que cae cae.»', '«¿Eso es lo que tengo? Sesenta mil… Ah no, es un millón ochocientos. Los sesenta son lo del mes.»', '«Yo no tengo aguinaldo. Esto es para gente con patrón.»', '«La A, por poquito. En la D tengo que tocar las filas y a mí me da cosa tocar, siento que voy a borrar algo.»'],
  tags=['ahorro60', 'filasA', 'minimos', 'ingreso', 'dosnombres', 'vence20', 'desconfianza', 'ordenes', 'gastoreal', 'letra'])
# ---------- Corporativos ----------
p(id='P15', nombre='Andrea', edad=34, perfil='Analista financiera en un banco, Escazú. ₡1,6 M; tarjetas y carro.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='Todo salvo T7 (solo lo planeado). A por poco: en D el ahorro quedó escondido. Notó «2.1 meses» (2.19) y «₡4,000» (4,913).',
  citas=['«520 según el plan. 140+165+215. Cuadra.»', '«1.8 entre 0.82 es 2.19. Redondeen bien.»', '«¿Progreso? No, son horas y logros. ¿«Apartá para imprevistos»? Ahí estaba.»', '«A, por poco: en A el ahorro está ahí; en D tuve que adivinar.»'],
  tags=['vence20', 'cuadre', 'desconfianza', 'gastoreal', 'dostumes'])
p(id='P17', nombre='Natalia', edad=29, perfil='Ingeniera de software, San José. ₡1,9 M; tarjeta y préstamo personal.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos; la matemática le cuadró a mano. A por poco: bajando una vez ve todo; en D el acumulado está detrás de «Apartá».',
  citas=['«¿Y por qué 520? Tuve que sumar 140 + 165 + 215.»', '«Dice 2.1 meses, pero 1,800,000 entre 820,000 da 2.19.»', '«En D el ahorro está detrás de una fila que dice «Apartá»; en A bajo y ya está.»', '«Sin lo que gasto de verdad, en dos semanas dejo de abrirla.»'],
  tags=['suma', 'dosnombres', 'dostumes', 'vence20', 'cuadre', 'gastoreal'])
p(id='P18', nombre='Carlos', edad=45, perfil='Contador de cooperativa, Cartago. ₡1,3 M; vivienda y tarjeta.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='Cuadró todo rápido en las dos. A por poco: ahorro, faltante y Marchamo a la vista. Le gusta más la lista de D porque empieza en «Te llega al mes».',
  citas=['«Cuadra: 1,450 menos 800, 520, 60 y 28,7 da 41,292.»', '«1,8 entre 820 me da 2,2, no 2,1. ¿Con qué lo dividen?»', '«¿Y el ahorro? ¿1,8 millones no merecen una tarjeta? Está escondido detrás de los 60 mil del mes.»', '«A, por poco. En A bajo y veo todo de un viaje. Si D me pusiera el ahorro abajo, me quedaría con D.»'],
  tags=['filasA', 'ingreso', 'vence20', 'dostumes', 'cuadre', 'desconfianza', 'gastoreal'])
p(id='P19', nombre='Mariana', edad=31, perfil='Abogada, San Pedro. ₡1,5 M; CONAPE y tarjetas.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 (T8 a medias). A por poco: todo en una bajada; en D cada cosa detrás de una fila. Pide gasto real y CONAPE como tipo de deuda.',
  citas=['«520 mil, “según el plan”. ¿Cuál plan? Toco y me saca de Tu mes y me manda a Hoy. Sumo: 140 + 165 + 215 = 520. ¿Eso son los mínimos o estoy pagando de más?»', '«“Apartá para imprevistos ₡60,000, Apartado ✓”. Eso es lo del mes, no lo que tengo. Toco. ₡1,800,000. Al fin.»', '«Yo quiero ver todo de una bajada. En A bajo una vez y tengo lo que me queda, el orden, el ahorro y el marchamo.»', '«La tarjeta de arriba también se llama “Tu mes”. ¿Son dos cosas o la misma?»'],
  tags=['suma', 'vence20', 'cuadre', 'dostumes', 'dosnombres', 'gastoreal', 'ordenes'])
p(id='P20', nombre='Diego', edad=27, perfil='Ventas B2B, Heredia. Base más comisiones (₡0,9–1,8 M); ₡2 M en tarjetas.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='clara',
  resumen='Casi todo en las dos. A clara: en D el ahorro no está en Tu mes ni en Progreso (4 toques). De D rescataría «Te llega al mes» arriba.',
  citas=['«Mínimos 435,500 más 84,500 que yo puse. Eso es lo que quería ver de una vez.»', '«¿Ahorrado… 60? No, qué va, eso es lo del mes.»', '«Lo escondieron. Y le llaman de dos formas.»', '«Mi aguinaldo no es eso, es el promedio con comisiones.»'],
  tags=['ahorro60', 'ingreso', 'dosnombres', 'vence20', 'dostumes', 'desconfianza', 'cuadre', 'gastoreal'])
p(id='P21', nombre='Paola', edad=36, perfil='RR. HH. en zona franca, Alajuela. Madre sola; carro y tarjeta.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en las dos. A por poco: el ahorro en la misma pantalla. En A, «Lo que te queda» no hace nada y hay tres nombres (Tu plata / Tu mes / Tu mes).',
  citas=['«Arriba se llama “imprevistos” y adentro “emergencia”. Es lo mismo, ¿verdad?»', '«¿Hasta el 24? A mí me pagan quincenal. Y hoy es 30; el 24 ya pasó.»', '«Dos “Tu mes” y una pestaña que se llama Tu plata. ¿Cuál es cuál?»', '«Esto es lo que planeé, no lo que gasté. Yo quiero ver si en comida me pasé de los 270.»'],
  tags=['filasA', 'ingreso', 'vence20', 'dosnombres', 'dostumes', 'cuadre', 'gastoreal', 'desconfianza'])
p(id='P22', nombre='Andrés', edad=41, perfil='Jefe de TI, San José. ₡2,5 M; hipoteca, préstamo y 3 tarjetas.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 casi sin toques perdidos. A por poco: el ahorro a la vista; en D lo halló por descarte. D tiene mejor nombre de pestaña.',
  citas=['«Dice “según el plan”. ¿Eso son los mínimos o incluye lo de más? No me lo aclara en ningún lado.»', '«El ahorro está escondido detrás de otro nombre: la fila dice ₡60,000 y adentro hay ₡1,800,000.»', '«Me pusieron el aguinaldo igual al salario. Es una adivinanza. Si adivinan eso, ¿qué más adivinan?»', '«1,800,000 ÷ 820,000 = 2.19. La app dice 2.1 meses.»'],
  tags=['suma', 'dosnombres', 'vence20', 'gastoreal', 'desconfianza', 'cuadre', 'ingreso', 'dostumes', 'minimos'])
p(id='P23', nombre='Karla', edad=33, perfil='Analista de datos, Heredia. ₡1,2 M; ₡1,8 M en tarjetas.', grupo='Corporativos', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='7 de 8 en las dos, 11 toques cada una. D por poco: la pestaña muestra lo que entra y así comprueba la resta. A gana en que el ahorro se ve al bajar.',
  citas=['«520. Sale de los tres pagos. Pero me sacó de la pestaña sin avisar; raro.»', '«Eso es lo del mes, no lo que tengo. ¿Dónde está el total?»', '«¿Por qué «Ver tu mes» si ya estoy en Tu mes?»', '«D, por poco. Me da la resta completa; en A tengo que confiar o abrir otra hoja.»'],
  tags=['dostumes', 'dosnombres', 'ingreso', 'vence20', 'cuadre', 'desconfianza', 'gastoreal'])
p(id='P25', nombre='Gabriela', edad=28, perfil='Consultora, Escazú. ₡1,7 M; ₡2,2 M en tarjetas de viajes. Revisa de noche.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='clara',
  resumen='Todo en A; en D no encontró el ahorro (T4 no, 7 toques perdidos). A clara. Pide gasto real.',
  citas=['«“Carro vence el 20”. Hoy es 30. ¿Ya se me pasó o es el 20 de octubre? No dice.»', '«¿Por qué estaba escondido detrás de una fila que dice “Apartá”? Yo pensé que era para anotar el apartado.»', '«Me puso el salario como aguinaldo. Yo no recibo aguinaldo. Si me lo cuenta en algún lado me está inflando la plata.»', '«Es un plan, no un control.»'],
  tags=['vence20', 'ahorro60', 'dostumes', 'desconfianza', 'cuadre', 'ingreso', 'gastoreal'])
p(id='P26', nombre='Roberto', edad=50, perfil='Gerente de sucursal bancaria, Liberia. ₡2,8 M; hipoteca, carro y tarjeta.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos. A por poco: con prisa, bajar una vez le gana a las hojas de D (13 toques contra 10), aunque A tiene ruido.',
  citas=['«60 mil es lo que aparto al mes, no lo que tengo. Toco… ₡1,800,000. Eso es lo ahorrado.»', '«Dice 2.1 meses. 1.8 entre 0.82 son 2.19: eso es 2.2, no 2.1. Redondeen bien.»', '«Hay un enlace “Ver tu mes” y lo toco: es la misma lista otra vez. ¿Para qué dos veces?»', '«A, por poco. Yo abro la app un minuto. En A bajo una vez y veo todo; en D son dos o tres toques por cada cosa.»'],
  tags=['ingreso', 'vence20', 'dostumes', 'cuadre', 'desconfianza', 'gastoreal'])
p(id='P27', nombre='Silvia', edad=44, perfil='Profesora universitaria, San José. Quincena; cooperativa y tarjeta.', grupo='Corporativos', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='Casi todo en las dos. D por poco: la ecuación completa con «Te llega al mes»; pero el ahorro escondido y el aguinaldo igual al salario.',
  citas=['«140 más 165 más 215… 520. Cuadra, pero yo lo sumé; la lista no dice el total.»', '«Hay un Tu aguinaldo ₡1,450,000 que yo no puse… ¿de dónde sacan que mi aguinaldo es igual al salario? Mal.»', '«Yo quiero ver lo que gasté de verdad contra esto. ¿Dónde anoto que en comida me fui a 300?»', '«A mí me pagan el 15 y el 30. Esto está pensado para mensual.»'],
  tags=['vence20', 'ingreso', 'suma', 'dosnombres', 'dostumes', 'desconfianza', 'cuadre', 'gastoreal'])
p(id='P28', nombre='Fabián', edad=32, perfil='Product manager, San José. ₡2 M; ₡3,5 M en tarjetas. Compara con YNAB.', grupo='Corporativos', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='T1–T6 iguales en las dos. D por poco: una pestaña con una lista; A tiene pestaña, tarjeta y hoja con nombres cruzados. Pide gasto real y quincena.',
  citas=['«OK, sale de los tres pagos. Pero yo quería ver el plan, no Hoy.»', '«Primero pensé que los 60 mil eran lo ahorrado. No: es lo del mes. Dos nombres para lo mismo.»', '«Es la misma pantalla dos veces: la tarjeta Tu mes y la hoja Tu mes. ¿Cuál es la buena?»', '«¿Qué hago con los 21 mil que me quedan? No me lo dice.»'],
  tags=['ingreso', 'dosnombres', 'dostumes', 'vence20', 'cuadre', 'gastoreal'])
p(id='P29', nombre='Laura', edad=37, perfil='Farmacéutica regente, Heredia. ₡1,8 M; vivienda y dos tarjetas.', grupo='Corporativos', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='T1–T7 en las dos. D por poco: «Tu mes» y «Te llega al mes» suenan a presupuesto; pero casi contesta ₡60,000 y el aguinaldo le quita confianza.',
  citas=['«₡520,000 según el plan. ¿Qué plan? Yo no armé nada.»', '«Si no leo bien, digo sesenta mil.»', '«Ese es el salario copiado, no mi aguinaldo. Eso me quita confianza.»', '«Me falta que me diga “te quedan 21 mil, no gastés más de 4 mil por semana” arriba, no al final de otra pestaña.»'],
  tags=['ahorro60', 'filasA', 'ingreso', 'dosnombres', 'desconfianza', 'dostumes', 'vence20', 'ordenes', 'suma', 'cuadre', 'gastoreal'])
p(id='P30', nombre='Jorge', edad=48, perfil='Auditor interno, sector público. Quincena; préstamos por planilla.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos. A por poco: el ahorro se ve sin tocar. «Vence el 20» un 30 es «una alerta roja sin bandera». Por planilla nunca «paga».',
  citas=['«Vence el 20» y hoy es 30. ¿Está vencido o no lo anoté? Eso es una alerta roja sin bandera.', '«21,292 al mes son casi 5,000 por semana, no 4,000. Redondea para abajo siempre.»', '«Toqué la fila «Tus deudas» esperando el plan y me botó a Hoy.»', '«Nadie me preguntó cuánto es mi aguinaldo; la app lo supuso igual al salario. ¿Por qué 553,000 a la tarjeta? Un auditor no acepta un número sin su origen.»'],
  tags=['ingreso', 'vence20', 'cuadre', 'dostumes', 'filasA', 'desconfianza', 'gastoreal'])
p(id='P31', nombre='Daniel', edad=26, perfil='Soporte bilingüe, Belén. ₡1,1 M; tarjeta y carro usado. Apps en inglés.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en A; en D casi contesta ₡60,000. A por poco; le gusta el nombre «Tu mes» de D.',
  citas=['«520 mil. Dice mínimos más 84,500. ¿Y los 84,500 de dónde? Supongo que los puse yo en algún plan.»', '«Bajé toda la pantalla y no está lo ahorrado. Progreso… tampoco. ¿La fila de 60 mil? Ah, aquí estaba: 1,8 millones. Si no toco esa fila, hubiera dicho 60.»', '«"Vence el 20" y hoy es 30… ¿se me pasó o es el 20 de octubre?»', '«A, por poco. El nombre Tu mes de D me gusta más, pero en D el ahorro quedó escondido.»'],
  tags=['ahorro60', 'ingreso', 'vence20', 'dosnombres', 'dostumes'])
p(id='P32', nombre='Verónica', edad=35, perfil='Gerente de mercadeo, San José. ₡2,4 M; ₡5 M en tarjetas.', grupo='Corporativos', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='T1–T7 en las dos. D por poco: lista limpia; en A el rollo largo con el aguinaldo repartido en setiembre le resta confianza.',
  citas=['«¿Se venció hace diez días o es el 20 de octubre? No me lo dice.»', '«Ah no, 60 es lo del mes. Lo guardado es 1,8 millones. Pero en una pantalla se llama “Apartá para imprevistos” y en la otra “Ahorro de emergencia”. ¿Es lo mismo?»', '«Está repartiendo un aguinaldo que todavía no existe, y es setiembre. Me pone nerviosa que decida tanto.»', '«D es más limpia. Tu mes es una lista y punto; en A todo está en un rollo largo con un dato del aguinaldo que no pedí.»'],
  tags=['vence20', 'dosnombres', 'desconfianza', 'cuadre', 'suma', 'gastoreal', 'dostumes', 'ingreso'])
p(id='P33', nombre='Alejandro', edad=42, perfil='Arquitecto independiente, Santa Ana. Ingreso variable; sin aguinaldo.', grupo='Corporativos', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='8 de 8 en las dos. D por poco: el ingreso arriba hace que la cuenta se lea de un tiro; pero la tarjeta del aguinaldo que él no tiene le quita confianza.',
  citas=['«₡520,000, «según el plan». ¿Cuál plan?»', '«Yo no tengo aguinaldo. Esto me da un número que no existe. Si la app asume eso, ¿qué más asume?»', '«Si no toco, me quedo creyendo que son ₡60,000.»', '«Esto es el presupuesto, no el gasto real. Yo quiero saber qué gasté de verdad.»'],
  tags=['ingreso', 'desconfianza', 'suma', 'vence20', 'dosnombres', 'dostumes', 'gastoreal'])
p(id='P34', nombre='Melissa', edad=30, perfil='Enfermera jefe, Alajuela. Turnos; préstamo y tarjeta.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 en las dos. A por poco: en D el total del ahorro escondido (fue a Progreso primero). Tres «Tu mes» y la pestaña se llama otra cosa.',
  citas=['‹Apartá para imprevistos ₡60,000› es lo del mes, no lo que tengo. La fila dice una cosa y la hoja otra.', '«Toco ‹Tus deudas› y me manda a Hoy sin avisar; 140 + 165 + 215 = 520, ok, pero tuve que ubicarme.»', '«Tres ‹Tu mes› y la pestaña se llama otra cosa.»', '«En A bajo con el dedo y veo plata, ahorro, Marchamo y lo que falta de un solo.»'],
  tags=['ingreso', 'vence20', 'dosnombres', 'dostumes', 'desconfianza', 'cuadre'])
p(id='P16', nombre='Luis', edad=38, perfil='Gerente de proyectos, zona franca Heredia. ₡2,2 M; hipoteca y dos tarjetas. Casado.', grupo='Corporativos', orden='A→D', proto='v3', pref='A', fuerza='por poco',
  resumen='8 de 8 (T8 a medias). A por poco: ahorro a la vista con su barra; en D hay que adivinar la fila y hay dos «Tu mes». Pide gasto real.',
  citas=['«Me dice: pagá el carro, ₡215,000. Nada más. Con lo que me queda no me dice nada.»', '«Por un segundo pensé ¿solo 60 mil?»', '«¿Por qué se llama una cosa afuera y otra adentro?»', '«Eso es lo planeado, no lo que gasté de verdad. Yo quiero ver real contra plan.»'],
  tags=['ingreso', 'vence20', 'suma', 'dosnombres', 'dostumes', 'desconfianza', 'cuadre', 'gastoreal', 'ordenes'])
p(id='P24', nombre='Esteban', edad=39, perfil='Ingeniero industrial, zona franca Cartago. ₡2 M; préstamo personal de ₡6 M.', grupo='Corporativos', orden='D→A', proto='v3', pref='A', fuerza='por poco',
  resumen='Casi todo en 1–2 toques. A por poco: una bajada y ve todo; pero el nombre «Tu mes» de D le dice más que «Tu plata».',
  citas=['«Eso es lo del mes, no lo ahorrado. ¿Y el total?»', '«Arriba dice "imprevistos", adentro dice "emergencia". Es lo mismo, pónganle un nombre.»', '«"Tu plata" suena a ahorros, no a gastos.»', '«En A bajo una vez y veo todo. Si a A le ponen el nombre de D, listo.»'],
  tags=['ingreso', 'vence20', 'dosnombres', 'dostumes', 'cuadre', 'desconfianza', 'ordenes', 'gastoreal'])
# ---------- Reales ----------
p(id='T1', nombre='Doña (la tester real)', edad=62, perfil='Mujer de más de 60, anteojos, vive de una renta (no tiene salario), un préstamo familiar pequeño e informal, sin acceso a crédito. iPhone 17 Pro Max. Lee despacio, palabra por palabra; no sabía que la pantalla seguía hacia abajo; «mínimos», «plan» y «qué monto poner» la confundieron; la letra pequeña le compite; Ajustes la abrumó. Cuando algo no entiende, no toca: pregunta o se detiene.', grupo='Reales', orden='A→D', proto='v3', pref='D', fuerza='por poco',
  resumen='T3, T4 y T8 a medias en las dos; contestó ₡60,000 en ambas. D por poco: «Tu mes» y «Lo que te queda» los entiende sin pensar; «Tu plata» no. En D el ahorro no está en ninguna pantalla.',
  citas=['«₡41,292. Dice hasta el 24. A mí nadie me paga el 24, la renta me cae cuando me cae.»', '«₡520,000. ¿Según cuál plan? Yo no hice ningún plan. ¿Qué son los mínimos?»', '«₡60,000. Ahí dice apartado, con chulito. … ¡Ah no, entonces es un millón ochocientos! ¿Y los 60,000 qué son?»', '«La D, por poquito. ‹Tu mes› y ‹Lo que te queda› los entiendo sin pensar. ‹Tu plata› suena a todo y a nada.»'],
  tags=['ahorro60', 'filasA', 'minimos', 'ingreso', 'vence20', 'suma', 'dosnombres', 'dostumes', 'letra', 'desconfianza', 'cuadre', 'ordenes'])
p(id='T2', nombre='La hija de la tester', edad=30, perfil='Mujer de 25 a 35, muy endeudada: muchas compras a minicuotas y tasa cero (Credix, tiendas) y una o dos tarjetas. Gastos emocionales. Hizo una bola de nieve por su cuenta y quiere quitarse todo de encima; se siente abrumada. Confía en el teléfono para que le diga qué hacer; prefiere una orden clara a una explicación. Poca paciencia: si hay mucho texto, lo pasa sin leer y toca lo primero que parece botón.', grupo='Reales', orden='D→A', proto='v3', pref='D', fuerza='por poco',
  resumen='Casi todo en las dos; ₡60,000 primero en ambas. D por poco: «Tu mes» dice qué hay; «Tu plata» no sabe si es ahorro o gasto. Le faltan sus 8 cuotitas y una orden para hoy.',
  citas=['«60 mil.» … «¡¿1.8 millones?! Ah no, lo de 60 es lo que aparto al mes.»', '«Que pague el carro, 215 mil. Pero no me dice qué hago con los 21 mil que me quedan. Yo quiero que me diga.»', '«Tu plata no sé si es ahorro o gasto. Tu mes sí me dice qué hay ahí.»', '«Mi vida son 8 cuotitas de Credix, Gollo, el Walmart… y aquí solo veo tres deudas grandes de otra persona.»'],
  tags=['ahorro60', 'minimos', 'dosnombres', 'vence20', 'ordenes', 'dostumes', 'desconfianza', 'letra', 'cuadre'])
