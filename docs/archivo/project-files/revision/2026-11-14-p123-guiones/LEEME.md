# Guiones del juicio de P1, P2, P3, D0 y PM (14 nov 2026)

Van con `revision/2026-11-14-rev761-p123-juicio.md`. Son copias de lo que usaron los jueces y los que intentaron refutarlos. Solo leen y comparan. No cambian el repo. Las copias de la app (de 5 a 16 MB cada una) no vienen: se arman como se dice abajo.

## Para correrlos

- Entorno:
  - `CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome`;
  - sin `N` ni `TOPE`.
- Casi todos piden `APP=<ruta a index.html>`.
- `RONDA5=<carpeta pruebas/rev761/ronda5 del árbol>` lo pide `P3/sonda_arriba.py` para importar el modelo.
- Corré cada uno desde su carpeta. En los `.out` copiados, las rutas del revisor dicen `<revisor>`.

## P1/

- **`m6bh3v_spec.py`:** m6bh3v con «queda en cero» escrito desde el spec («la fila cubre lo que debe»). Lo escribió la refutación y no tiene otra revisión.
- **`barrido_medias.py`** (importa `modelos.py`): el barrido con pagos a medias con céntimos que mostró W3.
- **`casos.py`:** los estados T, V, V2, V3, N, S y W.

## P2/

- **`parchar.py`:** arma las copias de la app v1 a v4 desde `APP`. Las variantes se explican en el informe.
- **`sonda_p2.py` y `estados.py`:** el caso «visible», contra esas copias.
- **`tabla.py`:** cuenta las incoherencias, pero solo con la medida angosta. La amplia (13, 16, 18 y 20) cuenta también «Tu plan no nombra a nadie y la deuda del mes sí»; está en el informe, sin guion.
- **`modelo_p2.py`:** el modelo con P2.

## P3/

- **`sonda_p3.py`:** casos A y B, la dirección hacia abajo. Da 7 fallas con la app de 09759673 y 0 con `bud1` redondeado.
- **`sonda_arriba.py`:** la otra dirección, con `k140.json`. Sale con 1 si falla. Da 2 fallas con 09759673 y 0 con `bud1` redondeado.
- **La copia con el arreglo:** la app con `if(!(g>0))return budget;` cambiado por `if(!(g>0))return Math.round(budget);` (una sola vez en el archivo).
- **`q3_caso225.py`:** el caso A por la interfaz.
- **`h.py`:** lo que usa `sonda_arriba.py`.

## D0/

- **`sonda_q40.py`:** el caso 40 de la semilla 2.
- **`listar_afectados.py`.**
- **`r5fix/`:** borrador de las pruebas de la ronda 5 con `cero_6y2` (6y.2) después de `generar`. Lo escribió el juez y no es para unir sin revisión.

## PM/

- **`fix2_m6bh3.diff` y `fix2_m6bh3v.diff`:** el Faltan de 6bh.3 con el `fin ? 0` de 6t.7 punto 6, sobre el modelo de rev761 y sobre el de App. Necesitan una revisión aparte antes de usarlos.
- **`c/`:** la carpeta de trabajo de la refutación. Tiene los modelos `viejo/` (m6bh3), `viejo_v/` (m6bh3v), `fix/` (el primer arreglo, con el error), `fix2/` y `fix2_m6bh3/` (los corregidos), y además:
  - `casos*.py`: los estados;
  - `sonda_pm.py`: los 6 casos, en la app y en `sinc.html`;
  - `ui_v3.py`: el caso anotado con la hoja real (₡12,000.80, se anota 12000.50 con interés 0);
  - `cmp_fix2.py`: compara fix2 con la app. Lee los `.out` de la carpeta de arriba.
  - `barrido_pm.py`: el barrido.
- **`c/sinc.diff`:** el cambio de una línea que convierte la app (la de e35e4479 o la de 09759673; comprobado con las dos) en `sinc.html` (la regla vieja de Faltan). Para armarla: `patch -o sinc.html index.html < sinc.diff`.
- **`*.out`:** las salidas de las corridas de la refutación.
- **Ojo con la prueba nueva de pagos a medias:**
  - La tiene que escribir alguien que no haya hecho el arreglo. `c/sonda_pm.py` sirve para empezar.
  - Con una sola deuda con saldo, Tu plan no dice «Lo de más va a» y la sonda lo marca como falla.
