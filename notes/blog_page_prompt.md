# Master Production-Grade UI/UX Blueprint
**Project:** Apex Insights & Engineering
**Page:** Resources & Editorial Hub (`blog`)
**Style Archetype:** Industrial Minimalist
**Target Audience:** B2B Marketing and Sales Leaders
**Sections covered:** 6 sections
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

### 02. Lead Story & Editorial Spotlight
**Pattern:** Asymmetric 1+2 Editorial Trio (`bfeat-02`)
**Rationale:** Active publications and company blogs publishing 2-5 articles per week.
**Layout:** Asymmetric 12-column grid. Left (7 cols): Large hero card with full cover image, category badge, and bold title. Right (5 cols): 2 stacked secondary trending cards with smaller horizontal thumbnails, titles, and read times.
**Typography:** Hero title: text-2xl sm:text-3xl font-bold. Secondary title: text-lg font-semibold text-[var(--text-primary)]. Date: text-xs font-mono text-[var(--text-muted)].
**Components:** Primary lead card, 2 secondary stacked cards, 'Trending Stories' header, category tags.
**Responsive:** Stacks into 3 sequential cards on mobile viewports.
**A11y:** Articles wrapped in semantic <article> tags with independent headings.
**Anti-Slop:** Ensure thumbnail crops maintain consistent aspect ratios; no distorted imagery.

### 03. Faceted Topic Navigation & Article Feed
**Pattern:** 3-Column Responsive Article Card Grid (`bfeed-01`)
**Rationale:** Standard company blogs and knowledge bases with 15+ published articles across 4-6 topics.
**Layout:** Sticky topic filter pill bar (All, Engineering, Product, Culture, Case Studies). Below: 3-column card grid (grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 max-w-6xl mx-auto py-12). Each card: aspect-[16/10] cover, topic badge, publication date, H3 title, 2-line summary, and read-time pill.
**Typography:** Filter pill: text-xs font-semibold px-3 py-1.5. Card title: text-lg font-bold text-[var(--text-primary)]. Summary: text-sm text-[var(--text-secondary)].
**Components:** Topic filter pills with active state, article card with hover elevation, bookmark/save SVG button, pagination controls.
**Responsive:** Filter pills scroll horizontally with snap-x on mobile; grid collapses to single column.
**A11y:** role='tablist' on topic filters; each article card is an <article> with semantic H3.
**Anti-Slop:** Fast client-side filtering with zero layout jump; no infinite scroll without footer access.

### 04. In-Feed Newsletter & Knowledge Capture
**Pattern:** Split Curated Digest Box with RSS Fallback (`bnews-02`)
**Rationale:** Technical blogs catering to senior engineers and developers who value RSS and curated digests.
**Layout:** 2-column split card. Left: 'The Weekly Dispatch' + bullet list of 3 recent exclusive deep dives sent to subscribers. Right: Email subscription form + direct RSS feed link button.
**Typography:** Title: text-xl font-bold. Bullet items: text-xs font-medium text-[var(--text-secondary)]. RSS link: text-xs font-mono text-[var(--primary)].
**Components:** Curated issue preview list, email form, RSS XML feed icon link, frequency note ('Every Tuesday at 9am EST').
**Responsive:** Stacks vertically on mobile with preview list above form.
**A11y:** RSS link has aria-label='Subscribe via RSS XML feed (opens in reader)'.
**Anti-Slop:** Specify exact sending frequency and topic scope so users know what they are subscribing to.

### 05. Final CTA / Let's Talk
**Pattern:** High-Impact Contrast Card Band (`cta-01`)
**Rationale:** General agencies and SaaS landing pages with a clear primary conversion goal.
**Layout:** Centered rounded card (`rounded-3xl p-12 sm:p-16`) with high-contrast background (dark on light site, or primary gradient on dark site), bold H2, subtitle, and dual CTA buttons.
**Typography:** H2: text-3xl sm:text-4xl lg:text-5xl font-bold text-white tracking-tight. Subhead: text-lg text-slate-300.
**Components:** High-contrast container, primary action button, secondary ghost button, confidence guarantee tag ('No credit card required').
**Responsive:** Paddings reduce to p-8 on mobile; buttons stack full width.
**A11y:** Ensures min 7:1 contrast ratio between text and card background.
**Anti-Slop:** No purple radioactive gradient glows; use deep grounded slate or accessible navy.

### 06. Footer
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
