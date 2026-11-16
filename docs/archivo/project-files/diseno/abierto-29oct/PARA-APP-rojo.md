# Para App: rojo más claro en las palabras de noche (K007, Wil 29 oct 20:54:14Z, tarjeta «A · Rojo más claro en palabras»)

- De noche, todo texto rojo pasa a **#F47C7C**: `.warn` («Faltan…», «así la deuda crece»), `.door.danger`, `.onb-err`, `.wz-rm` y los dos «Quitar» con `style="color:var(--red)"` (deuda y gasto del año).
- **No cambian:** el botón rojo `.btn.danger` (fondo `--red` #E32C1E con letra blanca, ROJO-N del 20 oct), nada de día, los colores de los grupos.
- Sugerencia: un token nuevo de noche, por ejemplo `--red-text:#F47C7C` (de día `--red-text:var(--red)`), y que las palabras usen `--red-text`. Cambia un token de la interfaz: va al spec primero (regla 1).
- Medido (`k007_colores.py`): #F47C7C sobre la tarjeta de noche #272E3D 5,19:1 (antes 3,01); sobre el fondo #202532 5,85:1; contra el dorado de noche en deuteranopía ΔE 10,8 (antes 2,9).
- Prueba que debería fallar con la v7.80.1: de noche, el color computado de `.warn` es #F47C7C y su contraste contra su fondo es ≥ 4,5:1; el `.btn.danger` sigue con fondo #E32C1E.
- Foto: `rojo-claro-noche.jpg` (en esta carpeta y en /mnt/project-files/diseno/abierto-29oct/). No comprobado en el iPhone.
