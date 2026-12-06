# Technical UI/UX Review — SlopGuard (`uiux-kit` v1.7-dev / `v1.6.1` base)

> **Metadata:** Base Version `v1.6.1` + `v1.7` Mobile Foundation · Last Verified: `2026-12-07` · Scope: Mobile App Core (`SwiftUI`, `Jetpack Compose`, `React Native / Expo`, `Flutter`) · Reviewer: Antigravity Engineering Review  
> **Link Convention:** All file links below are relative to the repository root (`/home/fahad/Desktop/UI/uiux-kit`).

---

## Executive Verdict

**Suitable for** teams and AI coding agents seeking a **theory-first mobile UX rulebook, 4-platform stack datasets (`SwiftUI`, `Jetpack Compose`, `React Native`, `Flutter`), 8 native mobile screen templates, WCAG-verified palettes, a mobile `DESIGN.md` spec, and baseline static linting with explicit `verificationScope` reporting**.  
**Not yet suitable as** a turnkey native component library, cross-platform token compiler, or automated simulator/emulator QA gate—native component blueprints, AST parsers for Swift/Kotlin/Dart, and Maestro/XCTest/Compose runtime runners remain scheduled for `v1.8–v2.0` ([ROADMAP.md](ROADMAP.md)).  
**Recommended next investment (`v1.8`):** **P0 in parallel:** native AST auditing (Swift, Kotlin, Dart) and a multi-platform design token compiler (`tokens.json` → SwiftUI / Compose / Flutter / RN); **P1:** starter native component blueprints.

---

## Verification Scope Legend & Definitions

- **Verification Scopes (`verificationScope` in [audit_engine.py](../scripts/audit_engine.py)):**
  - `static-ast`: Parsed via TypeScript compiler AST ([ast_analyzer.mjs](../scripts/ast_analyzer.mjs)); immune to comments/non-JSX strings and supports cross-file wrapper tracking.
  - `static-regex`: Deterministic pattern match on source text; faster and multi-language (`.swift`, `.dart`, `.kt`, `.tsx`, `.css`), but lacks full semantic/type resolution.
  - `heuristic-regex`: Approximate structural/keyword heuristic (e.g., vanity metrics, 3-column grid checks); higher false-positive risk, intended for review prompts.
- **Section 2 Severity Definitions:**
  - **High:** Core capability gap that blocks native mobile adoption or risks false confidence in CI.
  - **Medium:** Transitional/ergonomic gap with workarounds available, but reduces developer velocity.
  - **Low:** Legacy cleanup item with minimal runtime or audit impact.
- **Silent No-Op by Design vs. Bug:** Web-DOM rules (`A11Y-005`, `A11Y-006`, `PERF-002`, `PERF-003`) intentionally skip `.swift`/`.dart`/`.kt` files (`silent no-op by design`) rather than emitting false positives; however, they do not yet cover native equivalents (`WebView`, `<Image>`/`AsyncImage`).

---

## 1. Covered Within Stated Scope

### UX Theory, Cognitive Laws & Platform Rules (`rules/`)
- **9 rule sets** covering visual identity, design philosophies, cognitive UX laws, enterprise design systems, WCAG accessibility, motion physics, **mobile ergonomics** ([rules/mobile-ergonomics.md](../rules/mobile-ergonomics.md)), **Apple iOS HIG** ([rules/ios-hig.md](../rules/ios-hig.md)), and **Android Material 3** ([rules/android-m3.md](../rules/android-m3.md)).
- Covers `44pt` (iOS) / `48dp` (Android) targets, safe-area insets, keyboard avoidance, gesture conflict avoidance, Dynamic Type / `fontScale` / `textScaler` scaling, VoiceOver/TalkBack labeling, just-in-time permission priming, loading/empty/error states, and haptics.
- *Boundary:* Documentation and agent guidance only; not all rules have automated static or runtime checks yet.

### Verified Color, Typography & Mobile Intelligence Datasets (`skills/ui-ux-pro-max/data/` & `databases/`)
- **4 of 4 target mobile stack datasets:** `swiftui.csv`, `jetpack-compose.csv` (20 Material 3 / Compose rules), `react-native.csv`, and `flutter.csv`, searchable via BM25 ([search.py](../skills/ui-ux-pro-max/scripts/search.py)).
- **8 native mobile screen templates** ([mobile-screen-templates.json](../skills/ui-ux-pro-max/data/mobile-screen-templates.json)): `onboarding`, `auth_biometric`, `home_feed`, `detail_sheet`, `search_filter`, `paywall_subscription`, `settings_account`, and `form_checkout` with per-platform implementation notes.
- **98 WCAG 2.2 AA/AAA palettes** (`588` hex tokens = `98 × 6`), **58 typography pairings**, **98 product profiles**, **102 reasoning rules**, and **106 UX guidelines**, verified via [system_audit.py](../skills/ui-ux-pro-max/scripts/system_audit.py) (`15/15`, `100.0/100` — *internal schema/contrast/consistency score, not an external production benchmark*).
  - *Calibration:* Compared to Apple HIG (~158 pages) or large pattern catalogs like Mobbin (thousands of flows), this dataset is a **curated, contrast-verified starter baseline**.
- **Standalone SQLite/SQL reference DB:** [databases/polygon-uiux-db](../databases/polygon-uiux-db/README.md) (`Dark Kinetic Emerald` tokens, button patterns, motion specs).
- *Boundary:* Palette/typography datasets are platform-agnostic, while `section-archetypes.*` and `page-templates.json` remain web/SaaS-centric.

### Audit Rule Documentation, Coverage Classification & Reporting
- **[AUDIT_RULES.md](AUDIT_RULES.md)** documents all **23 rules** (`A11Y-001..008`, `TOKEN-001..002`, `PERF-001..003`, `SLOP-001..006`, `MOB-001..004`), including severity, verification scope, supported platforms, known limitations, and remediations (also via `audit_engine.py --list-rules`).
- **[scripts/audit_engine.py](../scripts/audit_engine.py)** tags every finding with `verificationScope`, emits `detectedPlatforms` (`flutter`, `swiftui`, `jetpack-compose`, `react-native`) and `coverageSummary`, supports `.designrc.json` overrides and 90-day waivers, and prints actionable `Fix:` lines.
- **[design/templates/DESIGN_SYSTEM.md](../design/templates/DESIGN_SYSTEM.md)** provides a 9-section mobile `DESIGN.md` specification.
- *Boundary:* Documentation and reporting structure are complete for the 23 current rules; native language AST depth is partial (see §2).

---

## 2. Covered Partially

| Area | What Works | What Doesn't | Severity |
| :--- | :--- | :--- | :--- |
| **Static Code Auditing** ([audit_engine.py](../scripts/audit_engine.py)) | Scans `.tsx`, `.jsx`, `.ts`, `.js`, `.swift`, `.dart`, `.kt` (plus `.css`, `.scss`, `.html`, `.astro`, `.vue`, `.svelte`) across **23 rules** with `verificationScope` tagging and platform detection. | **AST parsing covers only JS/TS/JSX/TSX** ([ast_analyzer.mjs](../scripts/ast_analyzer.mjs)); `.ts`/`.js` are parsed for wrapper/token checks while UI-markup rules target `.tsx`/`.jsx`. `.swift`, `.dart`, and `.kt` rely solely on `static-regex`. **4 of 23 rules (~17%) remain web-DOM specific** (`A11Y-005`, `A11Y-006`, `PERF-002`, `PERF-003`). | **High** |
| **Templates & Archetypes** ([mobile-screen-templates.json](../skills/ui-ux-pro-max/data/mobile-screen-templates.json), [page-templates.json](../skills/ui-ux-pro-max/data/page-templates.json)) | **8 native mobile screen templates** are present and verified by `system_audit.py`. | Legacy `page-templates.json` (13 web/SaaS pages) and `section-archetypes.*` (188 web/SaaS section archetypes) still drive `generate_section_prompt.py` and `eval_golden_set.py`. | **Medium** |
| **Design Tokens** ([tokens.css](../design/tokens.css)) | Platform detection (`flutter`, `swiftui`, `jetpack-compose`, `react-native`) is supported in [audit_engine.py](../scripts/audit_engine.py). | Tokens are **CSS variables only**—no token compiler for SwiftUI, Compose, Flutter, or RN yet. | **Medium** |
| **Dataset Hygiene** ([skills/ui-ux-pro-max/data/](../skills/ui-ux-pro-max/data)) | All 4 mobile stacks (`swiftui`, `jetpack-compose`, `react-native`, `flutter`) are indexed and searchable. | `react-performance.csv` and `web-interface.csv` remain web-oriented. | **Low** |

### Web-DOM Rule Behavior on Native Files
- **`A11Y-005` (`scroll-mt-*`):** Silent no-op by design on `.swift`/`.dart`/`.kt` (AST-only).
- **`A11Y-006` (`outline-none`):** Silent no-op by design on native files (no false positives).
- **`PERF-002` (`<iframe>`) & `PERF-003` (`<img>`):** Silent no-ops by design on native files (do not yet check native `WebView` or `<Image>`/`AsyncImage`).

---

## 3. Not Covered — Priority Matrix

| Gap | Impact | Effort | Priority | Target Release |
| :--- | :--- | :--- | :--- | :--- |
| **Language-aware native AST auditing** (SwiftSyntax, Kotlin PSI, Dart Analyzer) | High | High | **P0** | `v1.8` |
| **Multi-platform token compiler** (`tokens.json` → SwiftUI, Compose, Flutter, RN) | High | Medium | **P0** | `v1.8` |
| **Native component blueprints & screen code templates** (Tab/Stack shells, BottomSheet, ActionButton, SwipeableRow, KeyboardAvoidingForm, PermissionPrimer, Paywall) | High | High | **P1** | `v1.8` |
| **Runtime mobile E2E & accessibility testing** (Maestro, Detox, XCTest UI, Compose UI Test, Flutter Integration/Golden) | High | High | **P2** | `v1.9` |
| **Visual regression, user text-scaling (100/150/200% across Dynamic Type, `fontScale`, `textScaler`), & device-size testing** | High | Medium | **P2** | `v1.9` |
| **App lifecycle, offline/sync, deep-link & Store compliance checks** (account deletion, Restore Purchases) | Medium | Medium | **P3** | `v2.0` |
| **Internationalization (RTL, string expansion) & Mobile Security UX** (biometrics, secure entry, cert pinning) | Medium | Medium | **P3** | `v2.0` |
| **Native motion & haptic code generators** (Reanimated, SwiftUI `.sensoryFeedback`, Compose `animate*AsState`) | Low–Med | Medium | **P3** | `v2.0` |

---

## 4. Release Acceptance Criteria (`v1.8` & `v1.9`)

- **`v1.8` Exit Criteria:**
  - **Token Compiler:** Parity snapshot tests pass across all 4 outputs (SwiftUI, Compose, Flutter, RN) from one `tokens.json` source with verified Light/Dark contrast.
  - **Native AST Auditing:** Swift, Kotlin, and Dart analyzers parse `>= 10` representative real-world/sample files per language with `< 5%` false-positive rate on `MOB-001..004`, and clear migration/deprecation plan for the 4 legacy web-DOM rules.
  - **Blueprints:** At least 6 core native primitives (`Button`, `TextField`, `BottomSheet`, `Dialog`, `Toast/Snackbar`, `Tab/Navigation` shell) compile/typecheck per target stack.
- **`v1.9` Exit Criteria:**
  - Maestro / platform test runner executes smoke + accessibility + `100%`/`200%` text-scaling checks in CI on at least 1 sample app per major target.

---

## 5. Key Risks & Mitigations

| Risk | Impact | Mitigation |
| :--- | :--- | :--- |
| **Regex brittleness on native code** | False positives/negatives on multi-line SwiftUI/Compose modifiers or aliased Dart widgets. | Upgrade `MOB-*` rules to language-native AST parsers in `v1.8`; keep `verificationScope` explicit in all reports. |
| **Native AST parser maintenance** | Toolchain drift across Swift, Kotlin, and Dart compiler versions. | Isolate each language adapter behind a narrow JSON stdin/stdout contract matching [ast_analyzer.mjs](../scripts/ast_analyzer.mjs). |
| **Token compiler drift** | Divergent spacing, elevation, or color semantics between iOS, Android, and RN. | Use a single canonical `tokens.json` schema with automated cross-platform parity tests in CI. |
| **Golden-set overfitting** | `100.00/100` on authored web briefs masks mobile prompt/audit blind spots. | Replace/augment `eval_golden_set.py` with held-out mobile app briefs and real open-source RN/SwiftUI/Flutter repos. |

---

## 6. Operational & Governance Gaps (Tracked)

| Item | Risk | Owner | Target / Release Gate |
| :--- | :--- | :--- | :--- |
| **Restore `LICENSE` & `NOTICE` at repo root** | [README.md](README.md) links to missing files; CC BY 4.0 attribution for adapted HIG text requires `NOTICE`. | Repo Maintainer | **Gate:** Block `v1.7` release tag until `LICENSE` (MIT) and `NOTICE` (CC BY 4.0) are added. |
| **HIG / Material 3 Refresh Cadence** | Annual Apple WWDC and Google I/O changes can make static rules stale. | Design Systems Owner | **Cadence:** Semi-annual review (post-WWDC & post-Google I/O) tracked in `CHANGELOG.md`. |
| **Production False-Positive Benchmarking** | Static rule precision on real-world native repos is currently unmeasured. | Audit Engine Maintainer | **Target:** `v1.8` pre-release benchmark against `>= 3` OSS mobile apps per stack. |

---

## 7. Methodology & Verification Footnotes

> **Note:** All numeric scores below are **internal regression and consistency scores**, not external validation. False-positive benchmarking on production SwiftUI/Compose/Flutter/RN repositories is pending.

- **WCAG Contrast (`audit_wcag_contrast()` in [system_audit.py](../skills/ui-ux-pro-max/scripts/system_audit.py)):** Validates `98` rows × `6` hex tokens (`588` total) in `colors.csv` via WCAG relative luminance `contrast_ratio()`. Thresholds: `>= 7.0:1` AAA / `>= 4.5:1` AA for Text/Bg (`98/98` AAA, `0` FAIL); `>= 3.0:1` vs Bg and `>= 4.5:1` vs `#FFFFFF` or `#020617` for CTA (`0` failures).
- **System Audit (`system_audit.py`):** Runs 11 audit functions producing 15 pass/fail checks (`100.0/100`, 0 warnings, 0 criticals — *internal consistency check*), including `4/4` mobile stack CSVs and `mobile-screen-templates.json`.
- **Golden-Set Evaluation ([eval_golden_set.py](../skills/ui-ux-pro-max/scripts/eval_golden_set.py)):** `100.00/100` *(internal regression score on 30 authored in-repo briefs across 9 legacy web page types — not mobile app generalization)*.
- **Static Unit Suite ([test_kit.py](tests/test_kit.py)):** `5/5` tests pass in `typescript-ast+multifile-css` mode, verifying all `23` rules in `RULES`, `jetpack-compose` search, `mobile-screen-templates.json`, `detect_project_platforms()`, and `verificationScope` tagging.
