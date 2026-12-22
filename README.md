# SlopGuard (Gemini UI/UX Kit — Web & App Edition)

[![CI](https://github.com/fahadrahman444/uiux-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/fahadrahman444/uiux-kit/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-v1.6.1-blue.svg)](VERSION)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A unified UI/UX engineering kit with **separated Web and Mobile App surfaces**, design-intelligence databases, UX theory & ergonomics rulebook, and static AST auditor.

The kit enforces **WCAG 2.2 AA accessibility**, **mobile ergonomics (`>= 44px`/`48dp` touch targets & safe-area discipline)**, **compositor-safe motion**, **semantic design tokens**, and **anti-slop quality gates**.

---

## Core Playbooks & Documentation

* **[WORKFLOW.md](docs/WORKFLOW.md):** Hardened operational UI/UX engineering workflow (`v1.6.1`), 3-tier token architecture, single-source-of-truth rules, and waiver governance.
* **[AUDIT_RULES.md](docs/AUDIT_RULES.md):** Complete catalog of all 23 static/heuristic rules with verification scope, limitations, and remediations.
* **[TECHNICAL_REVIEW.md](docs/TECHNICAL_REVIEW.md):** Decision-grade technical UI/UX review and gap priority matrix.
* **[ROADMAP.md](docs/ROADMAP.md):** Release roadmap (`v1.7 → v2.0`) for native mobile auditing, templates, token compilation, and QA.
* **[AUDIT_REPORT.md](docs/AUDIT_REPORT.md):** Historical audit baseline.
* **[TEST_CASES.md](docs/TEST_CASES.md):** Functional and accessibility test matrix.
* **[databases/README.md](databases/README.md):** Standalone reusable reference design databases including [polygon-uiux-db](databases/polygon-uiux-db/README.md) (`Dark Kinetic Emerald` SQLite DB, ANSI SQL, design tokens, CSS primitives, button catalog, motion choreography, and templates with zero company data).
* **[repo.md](docs/repo.md):** Curated mobile app HIG, Material Design 3, and automated mobile audit references.
* **[CHANGELOG.md](CHANGELOG.md):** Release and development history.

---

## Key Capabilities

### 1. Separated Web & App Surfaces (`skills/ui-ux-pro-max/`, `components/`, `apps/demo/`, `docs/`)
* **Web Surface (`--target web`):**
  * **8 Web Stack Guides:** `html-tailwind`, `react`, `nextjs`, `vue`, `nuxtjs`, `nuxt-ui`, `svelte`, `shadcn`.
  * **Accessible React Component Library (`components/`):** `feedback/`, `navigation/`, `overlays/`, `patterns/`.
  * **Demo App & GitHub Pages Studio:** Vite + React demo (`apps/demo/`) and interactive static studio (`docs/index.html`, `scripts/build_studio_bundle.py`).
* **App Surface (`--target app`):**
  * **4 Mobile App Stack Guides:** `react-native`, `flutter`, `swiftui`, `jetpack-compose`.
  * **Mobile Screen Templates & Rules:** `mobile-screen-templates.json`, `rules/ios-hig.md`, `rules/android-m3.md`, `rules/mobile-ergonomics.md`, and `MOB-001..004` static checks.
* **Shared Design Intelligence & Databases (`databases/`):**
  * **98 WCAG AA/AAA Palettes (588 Hex Tokens)** with zero deprecated `Neumorphism` recommendations (`98` normalized products, `102` reasoning rules, `106` UX guidelines).
  * **58 Typography Pairings**, **43 Sections & 188 Reachable Archetypes**, and **13 Page/Screen Templates**.
  * **Standalone Kinetic Emerald Database (`databases/polygon-uiux-db/`):** Relational SQLite (`polygon_uiux.db`), SQL dump, tokens, button patterns, motion specs, and remediation rules.

### 2. Theory, Rules & Autonomous Skills (`rules/` & `skills/`)
* **9 Core Rule Sets:** Visual identity, design philosophies, cognitive UX laws, enterprise design systems, WCAG accessibility, mobile ergonomics, motion physics, iOS HIG, and Android Material 3.
* **14 Autonomous Skills:** `a11y-auditing`, `anti-slop-design`, `anti-ui-slop`, `design-tokens`, `micro-interactions`, `responsive-layouts`, `text-density-reduction`, `timeless-patterns`, `ui-ux-pro-max`, `unslop`, `unslop-commit`, `unslop-engine`, `unslop-review`, and `ux-patterns-guide`.

### 3. Static AST Auditor (`scripts/`)
* **23-Rule Static & Heuristic Auditor:** [scripts/audit_engine.py](scripts/audit_engine.py) and [scripts/ast_analyzer.mjs](scripts/ast_analyzer.mjs).
* **Direct Execution:** `python3 scripts/audit_engine.py [path]` (`--list-rules`, `--ci`, `--strict`, `--out <file>`).

---

## Architecture

```text
uiux-kit/
├── .github/workflows/             # CI verification & GitHub Pages Studio deployment
├── apps/demo/                     # Web demo host app (Vite + React + Tailwind)
├── bin/                           # CLI entrypoints (gemini-uiux, slopguard)
├── components/                    # Web React component library (feedback, navigation, overlays, patterns)
├── databases/polygon-uiux-db/     # Shared reference SQLite DB, SQL dump, tokens & motion specs
├── design/                        # Tier 2 semantic tokens (tokens.css) & starter templates
├── docs/                          # Playbooks, audit catalog, roadmap & GitHub Pages Studio
├── notes/                         # Working notes, prompt drafts & contrast/concept references
├── references/                    # External UI/UX & skill reference repos (incl. agentic-awesome-skills submodule)
├── rules/                         # Shared + Web + App UX theory & engineering rule sets
├── scripts/                       # Static audit engine, AST analyzer & studio bundler
├── skills/                        # 14 design/engineering skills & UI/UX Pro Max datasets
└── tests/                         # Python unit/adversarial tests + Playwright web/studio E2E specs
```

---

## Local Verification & Development

```bash
# Install dependencies
npm install

# Run Web-only checks
npm run test:web

# Run App / Core checks
npm run test:app

# Run combined CI verification (Typecheck, System Audit, Static Audit, Golden Eval, Unit Tests)
npm test
```

---

## License

Distributed under the MIT License ([LICENSE](LICENSE)). Text methodologies carry attribution to original authors under CC BY 4.0 (see [NOTICE](NOTICE)).
