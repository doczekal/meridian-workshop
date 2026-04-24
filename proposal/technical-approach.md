# Technical Approach

**RFP #MC-2026-0417 — Inventory Dashboard Modernization**

---

Our approach to this engagement follows a simple sequence: understand before fixing, test before shipping, document as you go. We will not begin remediating the Reports module until we have completed an independent audit. We will not ship new features without automated coverage. And we will not treat architecture documentation as something produced at the end — it will be completed in Phase 1, before the bulk of the build, so Meridian IT has a clear picture of the system from the start.

---

## R1 — Reports Module Remediation

We will begin with a full discovery audit of the Reports module — not a targeted fix of the issues Meridian has already logged, but an independent sweep of the entire module. Meridian's existing issue list is a useful starting point, but our experience with incomplete vendor handoffs is that logged issues represent the visible surface. We will categorize defects by type: filter wiring and behavior, internationalization gaps, API call pattern inconsistencies, and console noise. Each defect will be documented before it is fixed.

Fixes will be delivered with test coverage in place. The goal is not just a module that works today, but one where regressions are caught automatically going forward.

**Assumption:** Meridian's partial issue list is a starting point, not the complete scope. Our fixed-fee price for R1 covers a full audit and remediation, not just the logged items.

---

## R2 — Restocking Recommendations

We will build a new Restocking view that surfaces purchase order recommendations based on three inputs: current stock levels per warehouse and SKU, demand forecast data, and an operator-supplied budget ceiling entered at query time.

The backend will compute recommendations and rank them by priority (lead time, stockout risk, demand trend). The frontend will present them in a filterable view — by warehouse and category — so operations staff can work through the list systematically. Before we write a line of code, we will validate the recommendation logic and priority ranking with R. Tanaka's team. The worst outcome for a feature like this is building the right interface around the wrong ranking model.

**Assumption:** Demand forecast data is already available in the existing data layer (per the vendor handoff). If additional data is required, we will flag this during the architecture review phase.

---

## R3 — Automated Browser Testing

Test coverage will be written using Playwright, which aligns with the existing project tooling. Coverage will be scoped to the flows Meridian IT identified as critical: inventory browsing and filter interactions, and the Restocking feature once it is built.

Critically, R3 is not a trailing phase. Browser tests for the Reports module will be written alongside R1 remediation — they are part of how we verify that fixes are correct and stay correct. Tests for R2 will be written as part of that feature's delivery. The result is a test suite that grows with the engagement rather than being assembled at the end.

The test suite will be structured so Meridian IT can run it in CI as a gate on future changes — which is, as we understand it, the primary reason IT requested R3.

---

## R4 — Architecture Documentation

The previous vendor's handoff notes are four pages of bullet points covering the tech stack and file map. That is useful as a starting point but is not architecture documentation. We will perform an independent review of the codebase — verifying what the handoff says, identifying what it omits, and tracing the actual data flows rather than the intended ones.

**How we will produce it.** We will walk the codebase systematically in four passes:

1. **Frontend component inventory.** Map every Vue view and component in `client/src/views/` and `client/src/components/`, identify which use Composition API vs. the older Options API (the migration was left incomplete), and document the props/emit contracts between them.

2. **API surface trace.** Walk every route in `server/main.py`, document the accepted query parameters and response shapes, and cross-reference against the actual calls in `client/src/api.js` — flagging any divergence between what the backend exposes and what the frontend actually uses.

3. **Data flow mapping.** Trace a request end-to-end: from a user filter interaction in Vue, through the reactive computed chain, to an API call, through FastAPI's in-memory filtering of the JSON data files in `server/data/`, back to the Pydantic response model, and into the frontend computed properties that render it. This path is where most of the Reports defects will live; documenting it precisely makes R1 remediation faster.

4. **Deployment topology.** Document how the two processes (Vite dev server on port 3000, FastAPI on port 8001) are run and connected, and what a production deployment of this stack would require — which the vendor handoff does not address at all.

We will deliver this as a self-contained HTML file with an interactive component diagram and a written narrative for each layer. The format is chosen so Meridian IT can open it in a browser without any tooling — no dependencies, no build step. This will be completed at the start of Phase 1, before remediation or feature work begins, so it serves as a shared reference for the entire engagement.

---

## D1 — UI Modernization

Meridian has no existing brand guidelines, so visual direction is at our discretion. Our proposed direction: tighten spacing, modernize typography, and improve contrast ratios — particularly for readability on warehouse floor stations where screens are often viewed at an angle or in variable lighting. This is a visual refresh, not a redesign. Navigation structure, layout, and information hierarchy stay as they are. The goal is a system that looks current and reads clearly, not one that requires retraining.

Delivered in Phase 2.

---

## D2 — Internationalization

The Tokyo warehouse team currently works in English-only views. We will audit the existing i18n implementation, identify all untranslated strings across remaining modules, and extend locale files with Japanese translations as the primary target. We will structure the work so additional languages can be added by Meridian's team without vendor involvement.

Delivered in Phase 2.

---

## D3 — Dark Mode

We will implement an operator-selectable theme toggle using CSS custom properties. Light and dark values are defined per design token; switching the theme is a single toggle with no page reload. For low-light station use cases, contrast ratios matter as much as aesthetics — our dark theme will meet WCAG AA contrast standards, not just look dark.

Delivered in Phase 2, scope-permitting.

---

## Assumptions

The following assumptions underlie this approach. We ask Meridian to confirm or correct these before contract execution:

1. The Reports module defect list Meridian holds is partial — our R1 scope covers full audit and remediation, not only logged items.
2. Demand forecast data for R2 is accessible in the existing data layer (no external data integration required).
3. Automated tests (R3) will be scoped to inventory/filter flows and the Restocking feature. Additional flow coverage can be added under a change order.
4. There is no existing Meridian brand guide — visual direction for D1 is at vendor's discretion.
5. Japanese is the primary language target for D2. Additional locales are out of scope unless added by change order.
6. Target delivery: Phase 1 (R1–R4) by end of Q3 2026; Phase 2 (D1–D3) by end of Q4 2026.
