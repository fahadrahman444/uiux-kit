# Master Production-Grade UI/UX Blueprint
**Project:** Apex Cloud Platform
**Page:** Dedicated Pricing & Plans (`pricing`)
**Style Archetype:** Industrial Minimalist
**Target Audience:** B2B Marketing and Sales Leaders
**Sections covered:** 10 sections
**Compliance:** WCAG 2.2 AA | Anti-Slop Gates Enabled

---
## 1. Global Design Token Foundation
- **Surface Background:** `#F8FAFC`
- **Card Surface / Raised:** `#FFFFFF`
- **Primary Action:** `#0369A1` (text `#FFFFFF`) — dual-ring focus
- **Text Primary:** `#020617`
- **Text Secondary:** `#475569`
- **Border Subtle:** `#E2E8F0` (1px solid)
- **Heading Font:** `Bodoni Moda` — Bold, tracking-tight
- **Body Font:** `Jost` — 400/500, leading-relaxed
- **Mono / Chips:** `JetBrains Mono` or `ui-monospace`
- **Motion:** 150–200ms `cubic-bezier(0.16,1,0.3,1)`, compositor-only (`transform`, `opacity`)
- **Anti-Slop:** Zero gradient blobs · Zero emoji icons · Zero rainbow borders

---
## 2. Section-by-Section Blueprint

### 01. Navbar / Header
**Pattern:** Minimal Floating Pill (`nav-01`)
**Rationale:** Modern SaaS, design studios, portfolios, sites with < 5 navigation links.
**Layout:** Fixed/sticky floating container centered horizontally with max-w-4xl, rounded-full, px-6 py-2.5, backdrop-blur-md.
**Typography:** Links: text-sm font-medium tracking-normal. Brand: text-sm font-semibold or monospaced icon.
**Components:** Logo, 3-5 links, compact pill primary CTA button.
**Responsive:** Collapses to pill with logo + compact hamburger trigger; drawer expands downwards as floating card.
**A11y:** role='navigation', aria-label='Primary Navigation', 2px focus ring with 2px offset.
**Anti-Slop:** No screaming gradient borders, no 50px excessive blurs that lag scroll performance.

### 02. Pricing Hero & Frequency Switch
**Pattern:** Centered Toggle Hero with Trial Chip (`phero-01`)
**Rationale:** SaaS products offering self-serve monthly and annual plans with a discount incentive.
**Layout:** Centered max-w-4xl mx-auto py-20 text-center flex flex-col items-center. Category eyebrow chip, punchy H1, subtitle, followed by an accessible segmented control pill toggle (Monthly / Annual [Save 20%]).
**Typography:** H1: text-5xl sm:text-6xl font-extrabold tracking-tight. Pill text: text-sm font-semibold. Discount badge: text-xs font-mono font-bold text-emerald-600 bg-emerald-500/10 px-2 py-0.5 rounded-full.
**Components:** Category chip, massive H1, subhead, segmented pill button toggle with active sliding indicator, 14-day trial badge.
**Responsive:** Stays centered; pill toggle remains full-width or auto-centered with 44px min tap target.
**A11y:** Segmented switch uses role='radiogroup' or aria-pressed='true' on the selected billing interval.
**Anti-Slop:** No shouting fake urgency timers ('Offer ends in 3 mins!'); keep discount pill tasteful and quiet.

### 03. Pricing / Packages
**Pattern:** 3-Tier Standard Cards (Starter / Growth / Scale) (`prc-01`)
**Rationale:** Agencies with standardized service tiers or retainer packages.
**Layout:** 3-column grid (`grid-cols-1 lg:grid-cols-3 gap-8`); center card elevated with primary border, 'Most Popular' chip, and prominent CTA.
**Typography:** Price: text-4xl sm:text-5xl font-extrabold. Tier name: text-lg font-bold. Period: text-sm text-[var(--text-muted)].
**Components:** Pill badge ('Most Popular'), price numeral, feature checkmark list, primary/secondary CTA button.
**Responsive:** Stacks into 3 cards on mobile with the highlighted tier shown first or labeled clearly.
**A11y:** Clear H3 per tier, feature lists use <ul> and accessible icons.
**Anti-Slop:** No hidden fee disclaimers in 8px unreadable micro-text.

### 04. Granular Feature Comparison Matrix
**Pattern:** Sticky Header Grouped Category Matrix (`pmat-01`)
**Rationale:** Products with 20+ features categorized across Core, Security, Integrations, and Support tiers.
**Layout:** Full-width table with sticky top row containing plan names and mini-CTAs on window scroll. Rows grouped by category headers (collapsible). Cells display checkmarks, dashes, or specific numeric limits.
**Typography:** Category headers: text-xs font-mono uppercase tracking-wider text-[var(--text-muted)]. Feature names: text-sm font-medium text-[var(--text-primary)]. Tier headers: text-base font-bold.
**Components:** Sticky thead, info tooltip triggers on technical terms, category accordion headers, SVG check / minus icons, plan CTA buttons.
**Responsive:** Horizontal swipe container on mobile with sticky first column (feature name) and scroll indicators.
**A11y:** th scope='col' on plan names, th scope='row' on feature names, tooltips accessible via keyboard focus and Esc to close.
**Anti-Slop:** Do not use low-contrast grey checks against light backgrounds; use high-contrast primary or emerald checkmarks.

### 05. Modular Add-ons & Expansion
**Pattern:** 2-Column Selectable Add-on Card Grid (`padd-01`)
**Rationale:** Products with specialized upgrades (Dedicated IP, Custom Onboarding, SOC2 Report, Extra Storage).
**Layout:** 2-column grid (grid-cols-1 md:grid-cols-2 gap-6 max-w-5xl mx-auto py-12). Each card features checkbox/switch, addon title, description, and '+ $X/mo' badge.
**Typography:** Addon title: text-base font-semibold. Price tag: text-sm font-mono font-bold text-[var(--primary)]. Description: text-xs text-[var(--text-secondary)].
**Components:** Custom accessible checkbox, price badge, title, 2-line explanation, optional tooltip.
**Responsive:** Single column stack on mobile with full-width tap target cards.
**A11y:** role='checkbox' with aria-checked, keyboard Space to toggle, card click delegates to input.
**Anti-Slop:** No pre-checking optional add-ons as sneaky dark patterns; all add-ons default to unchecked.

### 06. Enterprise SLA & Procurement Hub
**Pattern:** Full-Width High-Trust Procurement Card (`psla-01`)
**Rationale:** Enterprise procurement teams requiring SOC2, HIPAA, custom MSAs, 99.99% uptime, and vendor diligence.
**Layout:** Full-width elevated card (max-w-6xl mx-auto py-12 px-8 sm:px-12 rounded-3xl bg-[var(--surface-raised)] border border-[var(--border-subtle)]). Left 2/3: Enterprise capability matrix (SAML SSO, SCIM, Dedicated CSM, Custom Legal MSA). Right 1/3: 'Contact Enterprise Sales' primary action card with guaranteed response time.
**Typography:** Eyebrow: text-xs font-mono uppercase tracking-widest text-[var(--primary)]. Title: text-2xl sm:text-3xl font-bold. Checklist: text-sm font-medium.
**Components:** Security certification badges (SOC2, HIPAA, ISO27001, GDPR), 4-item compliance checklist, 'Talk to Enterprise Sales' CTA button, response time guarantee chip ('< 2 hr response').
**Responsive:** Stacks into single column on mobile with CTA pinned below the checklist.
**A11y:** Semantic list <ul> with SVG checkmarks having aria-hidden='true', CTA button has descriptive focus ring.
**Anti-Slop:** No generic 'Enterprise-grade' marketing buzzwords without citing actual verified protocols (e.g. specify SAML 2.0 / Okta / Azure AD).

### 07. Trust, Security & Risk Reversal Banner
**Pattern:** 3-Badge Security & Money-Back Strip (`pbar-01`)
**Rationale:** Overcoming final purchase anxiety before checkout across both consumer and B2B SaaS.
**Layout:** Full-width subtle container py-8 border-y border-[var(--border-subtle)] bg-[var(--surface-subtle)]. 3-column layout (grid-cols-1 md:grid-cols-3 gap-6 text-center).
**Typography:** Badge title: text-sm font-bold text-[var(--text-primary)]. Sub-text: text-xs text-[var(--text-secondary)].
**Components:** Shield SVG icon (30-day money-back guarantee), Lock SVG icon (256-bit SSL encrypted checkout), Refresh SVG icon (Cancel or downgrade anytime with 1 click).
**Responsive:** Stacks into 3 centered items on mobile with 16px vertical gap.
**A11y:** Semantic section with aria-label='Security and Guarantee Commitments'.
**Anti-Slop:** No fake green padlock clipart or unverified security badges; clean monochromatic outline SVG icons only.

### 08. FAQ Section
**Pattern:** Single-Column Centered Accordion (`faq-01`)
**Rationale:** Standard agencies with 5 to 8 common client questions.
**Layout:** Centered container (max-w-3xl mx-auto) with stacked accordion rows separated by subtle 1px borders.
**Typography:** Question trigger: text-base sm:text-lg font-semibold text-[var(--text-primary)]. Answer: text-sm sm:text-base leading-relaxed text-[var(--text-secondary)].
**Components:** Expanding container, plus/minus or rotating chevron icon, smooth height transition.
**Responsive:** Full width with 16px horizontal screen padding on mobile.
**A11y:** <button aria-expanded='false' aria-controls='faq-answer-1'>, keyboard Enter/Space toggles.
**Anti-Slop:** No sudden jarring height jumps; use CSS grid 0fr -> 1fr transition.

### 09. Final CTA / Let's Talk
**Pattern:** High-Impact Contrast Card Band (`cta-01`)
**Rationale:** General agencies and SaaS landing pages with a clear primary conversion goal.
**Layout:** Centered rounded card (`rounded-3xl p-12 sm:p-16`) with high-contrast background (dark on light site, or primary gradient on dark site), bold H2, subtitle, and dual CTA buttons.
**Typography:** H2: text-3xl sm:text-4xl lg:text-5xl font-bold text-white tracking-tight. Subhead: text-lg text-slate-300.
**Components:** High-contrast container, primary action button, secondary ghost button, confidence guarantee tag ('No credit card required').
**Responsive:** Paddings reduce to p-8 on mobile; buttons stack full width.
**A11y:** Ensures min 7:1 contrast ratio between text and card background.
**Anti-Slop:** No purple radioactive gradient glows; use deep grounded slate or accessible navy.

### 10. Footer
**Pattern:** Multi-Column Sitemap Hub (Standard Corporate) (`ftr-01`)
**Rationale:** Standard agencies with rich sitemaps, services, resources, and legal pages.
**Layout:** 4 or 5-column grid: Column 1 brand logo & mission summary; Columns 2-4 category link columns; Column 5 newsletter / social links.
**Typography:** Column headers: text-xs font-mono uppercase tracking-wider text-[var(--text-muted)]. Links: text-sm text-[var(--text-secondary)] hover:text-white.
**Components:** Brand logo, social icon strip (SVG), category columns, bottom copyright and legal bar (Privacy, Terms, Cookies).
**Responsive:** Collapses to 2-column on tablet, single accordion or stacked list on mobile.
**A11y:** role='contentinfo', link lists wrapped in <ul>, valid focus states.
**Anti-Slop:** No broken placeholder links; all links must resolve.

---
## 3. Universal Interactive State Matrix
All buttons, inputs, cards, accordions MUST implement:
1. `default` — Resting semantic token colors
2. `hover` — Subtle transform/brightness shift (duration-150)
3. `focus-visible` — `outline-2 outline-offset-2 outline-blue-600 forced-colors:outline-[Highlight]`
4. `active` — Tactical downscale `scale-[0.98]`
5. `disabled` — `aria-disabled='true' opacity-50 cursor-not-allowed`
6. `loading` — Animated SVG spinner + `aria-busy='true'` + label preserved
7. `error` — `aria-invalid='true'` + `aria-describedby` pointing to inline error
