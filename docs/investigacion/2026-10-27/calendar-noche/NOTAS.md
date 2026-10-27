# `calendar` de noche (hoja «Pagos de este mes»), 27 oct

Falla: de noche tenía contornos blancos, halos y el marco derecho de adentro relleno de crema; la misma falla que tenía la ventana grande de Hoy (punto 13, ver DECISIONES VENTANA-NOCHE-A).
Gasto: tarjeta «Aprobar» de Wil, 27 oct 20:31:02Z (6 créditos aprobados; se gastaron 5).

Pasos (el código no dibuja: solo enmascara, recolorea y escala):
1. Una edición en Weave del dibujo de noche viejo (`prompt.txt`, `runs.json`). La edición dejó tinta oscura y postigos azules, pero el marco crema siguió (17–19 px en 1200).
2. El marco crema se rellenó con el azul del marco (56,67,95), por relleno de región (umbral 60) y 2 px de borde claro.
3. Fondo de papel transparente con `../arte-chico/fondo_papel.py`.
4. Escalado y centrado a la misma caja de dibujo que el viejo (82,135)–(1161,706) en 1200 × 900.
5. Transparentes: el papel dentro del triángulo del cordel (2169 px) y la sombrita albaricoque del clavo; el borde claro del cordel pasa a tinta con su alfa.
Capturas: `cap.py` (440 × 956, DPR 3, oscuro, la hoja «Pagos de este mes»).
Archivos: /mnt/project-files/diseno/calendar-noche/ (`calendar-noche-nueva.png`, `antes-despues.jpg`, `dia-y-noche-hoy.jpg`).
6. Revisor (27 oct): halo gris de 1 px en el borde de afuera (867 de 4 079 px del borde) y 4 puntitos albaricoque junto al clavo. Arreglo: los píxeles a 2 px o menos de lo transparente que eran más claros que el dibujo de adentro toman el color del píxel de adentro más cercano (2 450 px); los puntitos quedan transparentes. Medida propia del halo: 659 → 3 px.
Nota honesta: las nubes cambiaron un poco con la edición (la de la derecha es más pareja). La luna y el círculo del calendario quedaron en el mismo lugar (±1 px).
