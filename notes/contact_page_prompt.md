# Master Production-Grade UI/UX Blueprint
**Project:** Apex Cloud Platform
**Page:** Contact & Sales Intake (`contact`)
**Style Archetype:** Industrial Minimalist
**Target Audience:** B2B Marketing and Sales Leaders
**Sections covered:** 7 sections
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

### 02. Lead Qualification & Intake Form
**Pattern:** Multi-Step Progressive Disclosure Wizard (`cform-02`)
**Rationale:** High-ticket services ($15k+) where qualified scoping is required before an executive consultation.
**Layout:** Centered max-w-2xl mx-auto py-16. Top progress bar (Step 1: Your Goals -> Step 2: Timeline & Budget -> Step 3: Contact Details). Each step reveals 3-4 interactive pill buttons rather than text inputs.
**Typography:** Step indicator: text-xs font-mono uppercase tracking-wider text-[var(--text-muted)]. Step question: text-2xl font-bold text-[var(--text-primary)]. Option pill: text-sm font-medium.
**Components:** Progress step bar, selectable option pills with check indicators, animated slide/fade step transition (opacity duration-150), Back and Next buttons.
**Responsive:** Full width pills on mobile with 48px tap targets.
**A11y:** role='form' with aria-live='polite' step announcements for screen readers; keyboard Arrow key navigation between options.
**Anti-Slop:** Never animate with jarring layout height jumps; step transitions use opacity only with fixed min-height container.

### 03. Guaranteed Response Time & Direct Channels
**Pattern:** Dual-Track Sales vs Support Routing Banner (`csla-02`)
**Rationale:** Preventing customer support tickets from cluttering the sales inquiry pipeline.
**Layout:** Split card container. Left half: 'Looking to hire us or buy? Stay on this page.' Right half: 'Already a customer? Visit our 24/7 Help Center or Submit a Ticket' with quick links.
**Typography:** Headline: text-base font-semibold. Link: text-sm font-medium text-[var(--primary)] underline.
**Components:** Split container, support portal button, status page indicator ('All Systems Operational').
**Responsive:** Stacks into 2 separate cards on mobile.
**A11y:** Both links have descriptive text avoiding generic 'Click here'.
**Anti-Slop:** Clean subtle borders; no screaming alert banners or bright yellow caution colors.

### 04. Global Office Hubs & Regional Routing
**Pattern:** Global Stylized Vector Map with Office Pins (`cmap-02`)
**Rationale:** Global enterprise platforms and multinational consultancies highlighting international coverage.
**Layout:** Full-width dark container featuring high-contrast monochrome SVG world map. Interactive glowing pins over active regions. Clicking a pin reveals office contact details.
**Typography:** Region title: text-sm font-bold. Pin popover text: text-xs font-mono.
**Components:** Monochrome SVG world map, pulse SVG pin markers, interactive popover cards, fallback accessible text list.
**Responsive:** Map scrolls horizontally on mobile or displays a stacked city directory list underneath.
**A11y:** Visual map paired with accessible HTML directory list for screen readers.
**Anti-Slop:** Crisp vector SVG map with zero blurry raster image backgrounds.

### 05. Trusted By / Social Proof Logos
**Pattern:** Infinite Greyscale Marquee (`tb-01`)
**Rationale:** Agencies with 8 to 20+ recognizable client logos.
**Layout:** Full-width overflow-hidden relative py-8 border-y border-[var(--border-subtle)]; CSS translateX animation running continuously.
**Typography:** Section title: text-xs font-mono uppercase tracking-widest text-center mb-6 text-[var(--text-muted)].
**Components:** CSS keyframe continuous marquee, left and right linear gradient fade masks (mask-image).
**Responsive:** Same layout on mobile; speed adjusted slightly for small viewport width.
**A11y:** Pause on hover and pause when prefers-reduced-motion is active.
**Anti-Slop:** All logos normalized to single monochrome color (slate-400/500) and equal visual height (24-32px).

### 06. FAQ Section
**Pattern:** Single-Column Centered Accordion (`faq-01`)
**Rationale:** Standard agencies with 5 to 8 common client questions.
**Layout:** Centered container (max-w-3xl mx-auto) with stacked accordion rows separated by subtle 1px borders.
**Typography:** Question trigger: text-base sm:text-lg font-semibold text-[var(--text-primary)]. Answer: text-sm sm:text-base leading-relaxed text-[var(--text-secondary)].
**Components:** Expanding container, plus/minus or rotating chevron icon, smooth height transition.
**Responsive:** Full width with 16px horizontal screen padding on mobile.
**A11y:** <button aria-expanded='false' aria-controls='faq-answer-1'>, keyboard Enter/Space toggles.
**Anti-Slop:** No sudden jarring height jumps; use CSS grid 0fr -> 1fr transition.

### 07. Footer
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
