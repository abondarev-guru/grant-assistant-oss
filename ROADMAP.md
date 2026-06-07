# Roadmap

This roadmap is **directional, not contractual**. Versions ship when they are useful, not on a fixed calendar.

## v0.1 — Foundations (current)

- [x] CLI skeleton (`draft`, `match`, `logframe`)
- [x] Donor adapter interface
- [x] Two reference donor adapters: House of Europe, generic EU project grant
- [x] LLM abstraction (OpenAI + Anthropic compatible)
- [ ] Smoke tests for each adapter
- [ ] Example briefs in `examples/`

## v0.2 — Languages & matching

- [ ] Ukrainian and Polish output (style packs + glossary)
- [ ] `match` command: rank donors against a project brief
- [ ] Logframe generator with measurable indicators
- [ ] CONTRIBUTING and code-of-conduct finalised

## v0.3 — Coverage & quality

- [ ] At least six donor adapters: HoE, EU Horizon Cluster 2, USAID DRG, Google.org Impact Challenges, EBRD Community Initiative, UN Women small grants
- [ ] `score` command: self-evaluate a draft against the donor's published rubric
- [ ] Russian output style pack
- [ ] First end-to-end pilot with a partner NGO documented as a case study

## v0.4 — Accessibility for non-developers

- [ ] Minimal web UI (single-page; runs locally with one command)
- [ ] Google Docs export
- [ ] Editable donor template library shipped as a separate `grant-assistant-templates` package

## v1.0 — Stability

- [ ] Stable Python API and CLI surface
- [ ] Multi-donor batch mode (one brief, parallel drafts for N donors)
- [ ] Audit-trail export (every section traceable to its source brief and LLM call)
- [ ] Plugin system for community-maintained adapters

---

## Out of scope (on purpose)

- Replacing grant writers. The tool exists to free up time for the parts that matter — relationships, evidence, narrative judgment.
- Closed-source donor data. Adapters are based **only on publicly available funder guidance**.
- Generic chat. There are excellent general-purpose assistants; this project is opinionated and structured by design.
