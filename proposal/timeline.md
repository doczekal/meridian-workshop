# Timeline

**RFP #MC-2026-0417 — Inventory Dashboard Modernization**

---

We propose a two-phase engagement with Phase 1 completing all required items (R1–R4) by end of Q3 2026 and Phase 2 completing desired items (D1–D3) by end of Q4 2026. The phasing is deliberate: Phase 1 establishes a stable, tested, documented foundation; Phase 2 builds on it without risk to the core system.

Assumed contract start: **June 2, 2026** (allowing ~3 weeks post-submission for evaluation and award).

---

## Phase 1 — Foundation (Weeks 1–8, June 2 – July 24)

| Week | Deliverable | Notes |
|------|-------------|-------|
| 1–2 | Architecture review (R4) | Independent codebase audit; HTML diagram + narrative delivered by end of week 2. Serves as shared reference for all subsequent work. |
| 2–3 | Reports defect audit (R1) | Full discovery sweep alongside architecture review; defect list documented and shared with Meridian before fixes begin. |
| 3–6 | Reports remediation + tests (R1, R3) | Fixes delivered with Playwright test coverage in place. IT-runnable test suite for inventory/filter flows delivered by end of week 6. |
| 6–8 | Restocking feature + tests (R2, R3) | Backend recommendation logic validated with operations team in week 6 before frontend build begins. Playwright tests for Restocking flows delivered alongside the feature. |

**Phase 1 milestone:** By July 24, all four required items are complete. IT has a green-light test suite. The Reports module is clean. The Restocking view is live. Architecture documentation is in Meridian IT's hands.

---

## Phase 2 — Enhancement (Weeks 9–20, July 27 – October 16)

| Week | Deliverable | Notes |
|------|-------------|-------|
| 9–12 | UI modernization (D1) | Visual refresh scoped to spacing, typography, and contrast. Direction proposed and approved by Meridian in week 9 before implementation begins. |
| 13–16 | Internationalization (D2) | i18n audit weeks 13–14; Japanese locale extension weeks 15–16. |
| 17–20 | Dark mode (D3) | CSS custom property implementation; WCAG AA contrast validation before delivery. |

**Phase 2 milestone:** By October 16, all desired items delivered — 10+ weeks ahead of the year-end soft target, leaving buffer for any scope additions or change orders.

---

## Key sequencing decisions

**Architecture review first.** R4 is positioned at the start of Phase 1, not the end. Completing it first means every subsequent decision — which Reports defects to fix, how to structure the Restocking API, where to add test coverage — is made with a clear map of the system.

**Tests alongside fixes, not after.** R3 is not a trailing phase. Playwright tests for the Reports module are written as part of R1 remediation. Tests for Restocking are written as part of R2 delivery. This means IT's test suite is complete when Phase 1 closes, not pending a separate testing sprint.

**Logic validation before Restocking build.** We will not begin frontend development on R2 until the recommendation logic has been reviewed with R. Tanaka's operations team. One week of alignment in week 6 prevents a rebuild later.

---

## Assumptions

- Contract executed and access granted by June 2, 2026.
- Meridian operations team (R. Tanaka or delegate) available for a 1-hour logic review in week 6 for R2.
- UI direction review (D1) requires Meridian sign-off in week 9; delays shift the Phase 2 schedule proportionally.
- Timeline is based on a dedicated engagement team; resource contention or scope additions would be handled via change order.
