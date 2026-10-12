---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to `docs/handoff/AAAA-MM-DD-tema.md` in this repo (not the OS temp directory: the cloud container is ephemeral and everything important must live in git). Commit it and push only to the working branch, never `main`.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Homecoming adaptations (not in Matt Pocock's original)

**Read `docs/ARRANQUE-CHAT-NUEVO.md`, step 2b, first: it defines the required sections, including the mandatory audit of Wilmer's decisions against `docs/DECISIONES.md`, and where old handoffs go. This skill alone does not do the audit.**

- Write the handoff in Spanish (Costa Rica, voseo), short sentences.
- Point to `docs/ESTADO.md` and `docs/DECISIONES.md` instead of copying them; list only what is new since they were last updated, and update them if they are stale.
- Quote Wilmer's decisions with his own words and the date.
- No model names or identifiers in the file (repo rule). Never include the `const WEBP=` line, any `.xlsx` data, or secrets.
- Add a "suggested skills" section that names the Homecoming agents too (`revisor-entrega`, `revisor-iphone`).
