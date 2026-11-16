# cazatest 5026 (para el revisor, ronda 7 §4)

- `caza5000-despues.json` es el CAZA_OUT y `caza5000-despues.out` la salida. Los dos son de la tanda desde 5000, N=50, corrida el 16 oct a las 22:06Z.
- Dónde corrió: `proto/v761`, con la app en `b1df720`, después del arreglo de `fechaquieta_ref` (`d9b7c63`).
- ~~**Ojo, mi lectura, no comprobada:** el `cazamodelo.py` de `proto/v761` no tiene 8e.9.~~ [Corrección, 17 oct 02:34Z: el revisor encontró que la diferencia viene de que ese modelo no tenía **8e.5**, no 8e.9. Ejemplo: Tarjeta 2 (0 %) con pago de ₡1,000 y ₡200 de interés anotado da ₡1,000 en la app y ₡800 en el modelo viejo. La app está bien. El Traceback es el `assert` de la prueba, no un fallo. Cierre en el §4 de `/mnt/project-files/revision/v762-revision-ronda7-2026-10-17.md`.]
- El `.out` termina con un Traceback de `asyncio.run`. La primera línea dice 1 escenario con diferencias (5026), con `paso5_filas` y `paso5_este_mes`.
