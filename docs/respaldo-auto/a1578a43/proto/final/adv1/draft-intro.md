# Adversario de la unión v7.51 + prototipo · ronda 1

- Rama revisada: `proto/union`, HEAD `3ddf8d4` (worktree `/home/user/Homecoming/.claude/worktrees/union`, `git status` limpio). No toqué el worktree: todo corrió sobre copias con `git archive` en `scratchpad/proto/final/adv1/` (`head/` = 3ddf8d4, `v751/` = bbc864a, `proto/` = 2d409ae). Sin commits, sin push.
- Padres de la unión: `2d409ae` (prototipo, cierre) y `ae87402`/`bbc864a` (v7.51). Base común `7e2ce8c` (su `index.html` es idéntico al de v7.50, `9666926`).
- La línea `const WEBP=` nunca se imprimió: comparé copias con esa línea cambiada por un marcador (`adv1/nw/*.html`).
