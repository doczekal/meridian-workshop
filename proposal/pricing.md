# Pricing

**RFP #MC-2026-0417 — Inventory Dashboard Modernization**

---

We are proposing a hybrid pricing structure: fixed-fee for all required items (R1–R4), and time-and-materials with a not-to-exceed ceiling for desired items (D1–D3). Fixed-fee pricing on the required scope gives Meridian cost certainty on the work that must happen. T&M with a ceiling on the desired scope reflects the reality that visual and localization work is harder to bound precisely — but the ceiling means there are no surprises.

---

## Phase 1 — Required Items (Fixed Fee)

| Item | Scope | Fee |
|------|-------|-----|
| R4 — Architecture documentation | Independent codebase audit; HTML diagram + written narrative | $8,000 |
| R1 — Reports remediation | Full defect audit, fixes, and Playwright test coverage for Reports flows | $22,000 |
| R2 — Restocking feature | Backend recommendation engine, frontend view, Playwright test coverage | $32,000 |
| Project management & delivery | Kickoff, weekly status, milestone reviews, final handoff package | $6,000 |
| **Phase 1 total** | | **$68,000** |

Fixed-fee terms: invoiced in three milestones — 30% at contract execution, 40% at R1/R4 delivery (end of week 6), 30% at Phase 1 close (end of week 8).

---

## Phase 2 — Desired Items (T&M, Not-to-Exceed)

| Item | Scope | NTE |
|------|-------|-----|
| D1 — UI modernization | Visual refresh: spacing, typography, contrast | $18,000 |
| D2 — Internationalization | i18n audit + Japanese locale extension across remaining modules | $14,000 |
| D3 — Dark mode | CSS custom property implementation, WCAG AA contrast validation | $10,000 |
| **Phase 2 NTE total** | | **$42,000** |

T&M rate: $175/hour. Invoiced monthly against actuals; no invoice will exceed the NTE ceiling for each item. Unused budget is not charged.

---

## Total Engagement

| | |
|-|-|
| Phase 1 (fixed) | $68,000 |
| Phase 2 (NTE) | $42,000 |
| **Total not-to-exceed** | **$110,000** |

---

## What is included

- All code, tests, and documentation delivered to Meridian under a work-for-hire arrangement — Meridian owns everything produced
- Architecture documentation (R4) and test suite (R3) structured for Meridian IT to maintain independently
- Two rounds of revision on D1 visual direction (additional rounds at T&M rate)

## What is not included

- Infrastructure, hosting, or deployment costs
- Additional language locales beyond Japanese (D2)
- Changes to underlying data sources or integrations with external systems
- Scope additions or change requests (handled via written change order at $175/hour)

---

## Pricing assumptions

- Engagement team: one senior engineer and one mid-level developer, with part-time project management
- Work performed remotely; no travel costs
- Meridian provides timely access to the codebase, staging environment (if applicable), and a designated point of contact for questions and reviews
- R1 fixed fee covers a full audit and remediation — not limited to Meridian's existing issue list
