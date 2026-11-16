# Independent review 2 · question page for v7.70.2 («Los números que no se movían: 4 preguntas») · 2026-10-28

Reviewed: `…/scratchpad/tanda7702/tanda-7702.html` (172 lines; `body.html` vs `body.antes.html` diffed, 9 hunks) with its 18 photos in `fotos/`. Checked against the build `…/scratchpad/w7702c` (branch `proto/v7702-codigo` @ 85f7f81, cache `homecoming-v7.70.2`; `app/index.html` last changed in 5a593c1 09:20), spec 6t (`docs/HOMECOMING-v7-SPEC.md:3473–3558`), `fotos7702.py` + `fotos7702/info.json`, `origin/beta-prueba`, and the author's `probar.py` (run by me: TODO PASA at 320/390/440, day and night). **Not checked on iPhone nor in the claude.ai artifact viewer.**

## Verdict: se puede entregar

The seven findings of the first review are applied and each fix is true against the source (table below). Everything new on the page is accurate. What remains is small wording (one attribution of Wilmer's words, one text that differs from the spec's wording, one label) and notes for the delivery message, not for the page.

## Findings 1–7 of the first review: all fixed, each checked at the source

| # | What was asked | What the page says now | Checked |
|---|---|---|---|
| 1 | Q4: say the other two debts already paid; option A not promising a row; «Pasa con el último pago» | «…Visa queda en ₡0, y las otras dos deudas ya pagaron lo suyo.»; A = «Cuenta como pagada: la app no te pide esos ₡33 y vuelven a «Lo que te queda». Cómo se ve en «Tu mes» lo revisa Revisión antes de construir.»; «Pasa con el último pago» | Matches `t65-p26.py` X29 (Tarjeta BAC and Préstamo paid their full parts, P = 99,967 < D = 100,000). A no longer names a row. |
| 2 | Don't imply Q1 is the only gate; update rc3/r05 | «espera tu respuesta a la 1 y la pasada completa de las pruebas. En beta-prueba está la v7.70.1.» | rc3 and r05 updated in their own commits (85f7f81, 3d46950, 10:41). I ran `SOLO=r05,rc3 python3 rtest.py` on the build: **r05 PASA, rc3 PASA**. The spec (6t.3 last line, «se dice cuáles») still does not name them; the commit messages do. See delivery note D1. |
| 3 | Photo 4 shows the Visa question over the Tarjeta BAC card | «Llegás desde «Ver los 3 pagos del mes» › Visa › «Ya pagué»; por eso atrás se ve la tarjeta de Hoy.» | True: `fotos7702.py:39–48` clicks `[data-action=month]` → `mp-pick c` → `pay c` → ₡20,000; `openSheet` (`index.html:2660`) replaces the one `#sheet`, so the Hoy tab shows behind; `info.json` `4_0_vuelve` = «Pagos de este mes». |
| 4 | Q3 title overclaims; add the «app asks» option; long date | Title «Que no lo marques pagado dos veces sin darte cuenta»; options A (line), B (nothing), C (the app asks, recommended); dates «el 28 de octubre de 2026»; «La fecha de abajo es un ejemplo.» | `date_long` ES = «{day} de {month} de {year}» (`fmtLong`, `index.html:2052`) → «28 de octubre de 2026» ✓. Neither «Ya anotaste» nor «¿Es otro pago?» exists in the build (grep) → «Ni A ni C están construidas» is true. |
| 5 | Say to tap photos; one column for pairs; explain 12,000 → 12,900 | «Tocá una foto para verla grande.»; `@media (max-width:500px){.fotos.par{grid-template-columns:minmax(0,1fr)}}`; «Por eso la cajita de arriba, lo que te toca por día, también sube: de ₡12,000 a ₡12,900.» | `probar.py` measures pair photos 236 px at 320, 306 at 390, 356 at 440 (one column; first review measured 114/174). Numbers: `dayAmount()` (`index.html:2118`) = floor(floor(freeCash ÷ paydays().days) ÷ 100) × 100; 362,500 ÷ 30 = 12,083 → 12,000; 387,500 ÷ 30 = 12,916 → 12,900; both photos show «₡12,000 / ₡12,900 · del mes, parejo» next to «2 días hasta el 30». |
| 6 | Say Q1 A is already built; what counts as the written yes | «Ya está construida así; si elegís B, se apaga con un cambio pequeño.»; «Con «1A» y «4A» en lo que pegás, me vale como tu sí.» | `const MARCA_MUEVE_PLAN=true` (`index.html:1843`), one switch (`:2870`). |
| 7 | `probar.py` could not fail; `rotas` showed `[None]` | `assert not malos, malos`; selects `.fotos img` only (`rotas: []`); checks `#ans` before/after clicks and that the dialog opens. | Ran it: 6 runs, all clean, «TODO PASA». The delivery sentence «no comprobado en el visor de claude.ai ni en iPhone» is for the message, which I cannot see (see «not checked»). |

Default answer string is «1A 2A 3C 4A» (`#ans`) and the script recomputes it from `.opt.rec` (`sel[n]=rec.dataset.l`), so the buttons and the string agree; `probar.py` asserts `a0 == '1A 2A 3C 4A'`.

## New findings, most severe first (all small)

### 1 · Q3 «Por qué C» presents Wilmer's words as a request about the double tap; he said them about the grace
- Page: «Vos pediste «que el app le pregunte».»
- Source: spec 6t.2 b, Wilmer 06:51:04Z: «Ok 2 meses pero quiero que a la gente le quede claro y el app le pregunte o haya un mecanismo de explicación, algo» — said when choosing the 2-month grace and how to explain it (he then chose A, the app asks, for that). The double tap after the grace is a border of the same feature (spec «Bordes que quedan»), so recommending C follows his preference, but the page should not read as if he asked for C.
- Fix (one sentence): «Para la gracia pediste «que el app le pregunte o haya un mecanismo de explicación»; C sigue esa misma idea.»
- Related, for the author not the page: C is not in the spec (6t.2 b only has the line, «texto nuevo»). If Wilmer picks C, spec first (rule 1), then the tests.

### 2 · Q3 option A quotes a text that is not the spec's text
- Page A: «Ya anotaste el de setiembre de 2026 el 28 de octubre de 2026.»
- Spec 6t.2 b: «Ya anotaste el de {mes corto} {año} el {fecha}.» with «set.» as the short month → «Ya anotaste el de set. 2026 el 28 de octubre de 2026.»
- Not wrong for a page that says «Los textos los ves antes», but if he answers 3A he may expect the long month and get «set.». Fix: write «set. 2026» (it is what the spec says) or add «(el mes puede ir corto: «set. 2026»)». Same for C, which reuses the sentence.

### 3 · «lo que te toca por día» names the box with words the app does not use
- The box is labelled «Por día · del mes, parejo» and its sheet says «Es un reparto parejo, no lo que…» (`day_sub`, `day_close`, `index.html:1030`). «Te toca» can read as an obligation. The description is honest (it is «Lo que te queda» ÷ the 30 days between paydays, rounded down to the hundred), so this is wording only.
- Fix: «Por eso la cajita «Por día» de arriba también sube: de ₡12,000 a ₡12,900.»

### 4 · «No, ya estaba» (Q3 C) is the least clear button on the page
- A 60-year-old reading «¿Es otro pago?» answers «sí» or «no»; «ya estaba» needs a second thought. Optional: «No, es el mismo». Since the texts are not built and «los ves antes», this can wait for his answer.

### 5 · The p390 PNGs are not the page as Wilmer opens it
- `probar.py` clicks 1B, 4B, 3A and the first photo before the full-page screenshot, so `p390-light.png` / `p390-dark.png` show the zoom dialog open over the top of the page and the buttons 1B/3A/4B pressed. Not a page defect; whoever looks at the PNGs should know. If the PNGs are meant as evidence, take them before the clicks.

## Delivery notes (for the message, not the page)
- **D1 · Suite.** The page's sentence («espera … la pasada completa de las pruebas») is honest, and it has to stay: `m7702/tourtest.log` (10:40) ends in `AssertionError` with three `chica` cases at 320×568 (`today3`, `debts0`, `debts1`); I did not check whether they also fail on v7.70.1. `v725test-b.log` (08:18) and `v751-v7507.log` (09:13) predate the last `index.html` commit (5a593c1, 09:20); `cazatest-b.log` (09:35) is current and green; `rtest` r05/rc3 pass now (my run); the rest of `rtest` was last run at 10:15, before the two fixes. Spec 6t.3 asks to name the old tests put up to date; the spec names none (the commits do).
- **D2 ·** Say «no comprobado en el visor de claude.ai ni en iPhone» in the message (first review, 7). The page itself says «no comprobado en iPhone» only, which is right for the photos.
- **D3 ·** The PRO page («ya lista») is still the author's claim; not reviewed here.

## Checked and found right
- **beta-prueba:** `git show origin/beta-prueba:app/sw.js` → `homecoming-v7.70.1` (83cab04 «beta-prueba: v7.70.1…»). The page's «En beta-prueba está la v7.70.1» and «Esta versión todavía no está en beta-prueba» are true; the build is only on `origin/proto/v7702-codigo`.
- **Q3 facts:** «la app deja de apartar 10 meses» = tap on 1 dic 2026 → k = 3 → counts for setiembre 2027 → resta 0 from dic to set (10 months), spec 6t.2 b; «hasta setiembre» = «hasta el próximo mes de cobro».
- **Q2:** sentence = `yv_paid_grace` via `yrGracePaid` (`index.html:3416`, `:1850`), matches photo 2c and `info.json` `2c_dia` word for word; «(es la tercera foto de arriba)» is right (2c is the third of the four).
- **Photos vs text:** 4n «Visa ₡25,000 · Faltan ₡25,000»; 4b «Visa ₡20,000 · pagado el 28 ✓»; 1 and 5 rows as `info.json` lists them (−20,000/−80,000 → −20,000/−55,000; ahorro −10,000/−10,000 both; 362,500 → 387,500); 3 «Apartá al mes ₡0 · Volvés a apartar desde enero».
- **Language:** no English words, no `MARCA`, `yrDone`, `all:1`, `monthParts`, `payCommit`, `fmtLong`, `mnDay`, `debtsDone`, `D'` on the page (grep); no «tú/usted» forms; voseo throughout («tocá», «pegás», «elegís», «decís»); sentences short. Names he already knows remain: «Chromium», «beta-prueba», «Revisión», «hilo de App», «PRO».
- **Layout:** `probar.py` 6/6 clean (no horizontal scroll, nothing outside the viewport, dialog opens, no console errors); 390 crops read well in day and night: one column for pairs, 2 × 2 for the four Riteve/Regalos photos (tiny, covered by «Tocá una foto para verla grande»), recommended option outlined in indigo, the fixed answer bar does not cover the last section, dark tokens under both `prefers-color-scheme` and `data-theme`, `body` background explicit.

## What I could not check
- iPhone / Safari and the claude.ai artifact viewer (fragment without doctype; fonts from Google; `navigator.clipboard` inside the iframe; the zoom dialog with a 918-px image in a short viewport).
- The delivery message itself (D2) and the PRO page (D3).
- Whether the three `tourtest` failures at 320×568 are new in v7.70.2 or already in v7.70.1; the full old suite on 85f7f81 (I ran only `rtest` r05 and rc3 and `probar.py`).
