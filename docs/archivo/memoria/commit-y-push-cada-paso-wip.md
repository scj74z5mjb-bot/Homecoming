---
name: commit-y-push-cada-paso-wip
description: Todo paso de un agente constructor que deja archivos cambiados termina con commit y push (WIP si no está en verde); la rama proto se empuja desde el primer commit
metadata:
  type: feedback
  modified: 2026-10-20T09:04:59.704Z
---

Lo pidió la directora el 20 oct a las 09:04Z, después de la pausa de Wil (06:19Z a 09:01Z) y de un corte por límite a las ~07:37Z. Cada paso de un agente constructor que deja archivos cambiados termina con commit y push, aunque las pruebas no estén en verde. En ese caso, el mensaje empieza con «WIP:» y dice qué sigue rojo. La rama `proto/vXXX` se empuja desde el primer commit.

**Why:** `proto/v765` llevaba más de 20 commits y nunca se había empujado. El agente quedó cortado con 19 archivos sin commit en el disco del contenedor, y se perdían si el contenedor se reciclaba.

**How to apply:** escribirlo en el prompt de cada constructor. Si el agente sigue corriendo en el worktree, no hacer commits ahí. Para guardar lo que tenga sin tocar su índice: `S=$(git stash create "WIP …") && git push origin $S:refs/heads/proto/vXXX-wip`, y borrar esa rama cuando la versión cierre. Ver [[subagentes-y-linea-webp]].
