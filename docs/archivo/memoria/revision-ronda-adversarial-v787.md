---
name: revision-ronda-adversarial-v787
description: Ronda adversarial de Revisión sobre la v7.87 publicada (2 nov 2026, beta-prueba 1d030a22): 1 real (respaldo que no cabe), dudosos para Wil, y cómo se armó
metadata:
  type: project
  modified: 2026-11-02T02:53:56.881Z
---

Pedido de Wil 2 nov 01:58:05Z («seguir testeando y revisones adversariales»), reparto de la directora. Informe: `/mnt/project-files/revision/ronda-adversarial-v787-2026-11-02.md`; guiones en `ronda-adversarial-v787-2026-11-02-pruebas/`.

- **R1 (conviene arreglar):** un respaldo con una clave desconocida enorme dice «Respaldo restaurado.», pero `save()` traga el error del tope de localStorage. Nada de la sesión se guarda y al recargar vuelve lo viejo. La prueba que falla hoy es `b/bk2.py`.
- **D1 (decide Wil, regla de cálculo):** `wi_no_plan` dice «no termina» de planes que crecen unos meses y después terminan (≥95 meses). El código sigue el spec C6 («si el total no baja en un mes completo después del segundo»). Recomendé cambiar solo el texto.
- **D3 (decide Wil):** restaurar un respaldo sin `pro` apaga el PRO de ahora; «Cargar un ejemplo» no lo apaga.
- Notas: deuda sin `apr` da NaN en `simulate` (`dueMin` usa `||0`); Armá tu plan borra lo escrito a medias al recargar; actualización lenta con red lenta (solo Chromium); el §5 invariante 3 no trae la excepción de 8e.8.
- `context.set_offline` de Playwright no corta los pedidos del service worker: para probar la caché sin red hay que apagar el servidor.

**Why:** son los pendientes que quedan de la v7.87 después de la ronda P059 de App.
**How to apply:** si App arregla R1, revisar con `bk2.py`. Si Wil decide D1, cambia el texto o la regla y `mathcheck.py` L72. `mathcheck.py` es un port del motor: para la matemática, usar invariantes o una cuenta aparte. Ver [[revision-v787-pro-gratis]].
