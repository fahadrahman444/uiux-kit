# Master Production-Grade UI/UX Blueprint
**Project:** Apex Growth Agency
**Page:** Home / Landing Page (`home`)
**Style Archetype:** Industrial Minimalist
**Target Audience:** B2B Marketing and Sales Leaders
**Sections covered:** 15 sections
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

### 02. Hero Section
**Pattern:** Centered Minimalist Power-Typography (`hero-02`)
**Rationale:** Consultancies, design studios, strategic marketing firms with strong punchy messaging.
**Layout:** Centered single column max-w-4xl mx-auto py-24 sm:py-32 text-center flex flex-col items-center.
**Typography:** H1: text-5xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight leading-[1.08]. Subhead: text-lg sm:text-xl max-w-2xl mt-6.
**Components:** Category eyebrow tag, massive H1, centered dual CTA buttons, client logo strip below.
**Responsive:** Dynamic fluid typography using clamp() or responsive Tailwind steps (`text-4xl sm:text-6xl lg:text-7xl`).
**A11y:** High contrast ratio (min 7:1 for hero typography on dark or light background).
**Anti-Slop:** No rainbow gradient text fill; use solid white or high-contrast slate.

### 03. Trusted By / Social Proof Logos
**Pattern:** Infinite Greyscale Marquee (`tb-01`)
**Rationale:** Agencies with 8 to 20+ recognizable client logos.
**Layout:** Full-width overflow-hidden relative py-8 border-y border-[var(--border-subtle)]; CSS translateX animation running continuously.
**Typography:** Section title: text-xs font-mono uppercase tracking-widest text-center mb-6 text-[var(--text-muted)].
**Components:** CSS keyframe continuous marquee, left and right linear gradient fade masks (mask-image).
**Responsive:** Same layout on mobile; speed adjusted slightly for small viewport width.
**A11y:** Pause on hover and pause when prefers-reduced-motion is active.
**Anti-Slop:** All logos normalized to single monochrome color (slate-400/500) and equal visual height (24-32px).

### 04. About / Who We Are
**Pattern:** Philosophy Manifesto (Typography-First) (`abt-05`)
**Rationale:** Intellectual, high-craft design and development agencies with no photo assets.
**Layout:** Oversized paragraph text with highlighted keywords, structured into 3 core beliefs (01 / 02 / 03).
**Typography:** Belief statement: text-2xl sm:text-3xl font-medium leading-relaxed. Eyebrow: text-xs font-mono uppercase.
**Components:** Numbered anchors (`01`, `02`, `03`), subtle horizontal rules dividing beliefs.
**Responsive:** Fluid responsive font sizing preserving line-length between 45-75 characters.
**A11y:** Meets WCAG 2.2 AA text contrast (min 4.5:1, target 7:1).
**Anti-Slop:** No purple glowing text highlights; use high-contrast foreground color changes.

### 05. Services Section
**Pattern:** 3-Column Feature Cards (`srv-01`)
**Rationale:** Standard agencies offering 3, 6, or 9 structured services.
**Layout:** Standard 3-column grid (`grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 lg:gap-8`).
**Typography:** Service title: text-xl font-semibold. Body: text-sm leading-relaxed text-[var(--text-secondary)].
**Components:** SVG icon container (p-3 rounded-xl bg-primary/10), title, 3-bullet deliverables list, 'Learn more $\to$' link.
**Responsive:** 1 column mobile, 2 columns tablet, 3 columns desktop.
**A11y:** Cards use semantic <article>, links have descriptive aria-labels.
**Anti-Slop:** No cartoonish 3D emoji icons; use precision 1.5px stroke SVG icons.

### 06. Why Choose Us
**Pattern:** Big Statistic Anchors with Proof Copy (`wcu-03`)
**Rationale:** Agencies with compelling quantitative credibility: years in business, clients served, revenue generated.
**Layout:** Row of 3-4 oversized stat anchors (text-5xl font-black) with descriptor beneath, divider lines between, full-width centered container.
**Typography:** Stat numeral: text-5xl sm:text-6xl font-extrabold text-[var(--color-primary)]. Label: text-sm font-mono uppercase tracking-wider.
**Components:** Animated count-up on scroll-enter, verified data footnote, bottom differentiator sentence.
**Responsive:** 2x2 grid on mobile, horizontal row on desktop.
**A11y:** aria-label on each stat container reading the full statement.
**Anti-Slop:** All numbers must be specific and verifiable; no round unqualified numbers.

### 07. How We Work / Our Process
**Pattern:** Big Number Typography (`hww-04`)
**Rationale:** Modern, premium agencies with short, confident copy and high visual impact.
**Layout:** 4-column grid dominated by giant oversized `01`, `02`, `03`, `04` numerals anchored above minimal titles.
**Typography:** Numeral: text-6xl sm:text-7xl font-extrabold text-[var(--border-subtle)] hover:text-primary transition-colors.
**Components:** Oversized typography numerals, micro-tag pill, bold title, concise summary.
**Responsive:** Numerals scale down gracefully using responsive font sizing.
**A11y:** Numerals marked aria-hidden='true' if redundant to semantic list index.
**Anti-Slop:** Keep numerals legible; do not use unreadable decorative scripts.

### 08. Portfolio / Case Studies
**Pattern:** Masonry Visual Grid (`port-01`)
**Rationale:** Design agencies with stunning, varied visual assets across web, mobile, and branding.
**Layout:** 2 or 3-column masonry grid with staggered card heights and smooth hover zoom.
**Typography:** Project title: text-xl font-bold. Category tag: text-xs font-mono uppercase.
**Components:** Rounded image frame, category badge, subtle hover scale (`scale-[1.02]`), case study link.
**Responsive:** Collapses to single column on mobile.
**A11y:** Descriptive alt text for all portfolio imagery; keyboard focus ring on card.
**Anti-Slop:** No blurry thumbnail images; use crisp WebP assets.

### 09. Results / Achievements
**Pattern:** 4-Column Animated Counter Strip (`res-01`)
**Rationale:** Standard agencies wanting clean high-impact numerical proof: clients served, revenue generated, years active, success rate.
**Layout:** Full-width centered row of 3-4 stat blocks separated by subtle vertical dividers; each: giant counter numeral plus suffix plus descriptor label.
**Typography:** Counter: text-5xl sm:text-6xl font-extrabold text-[var(--color-primary)]. Label: text-sm font-mono uppercase tracking-widest.
**Components:** Intersection Observer scroll-trigger, count-up animation via requestAnimationFrame, verified data footnote.
**Responsive:** 2x2 grid on mobile, horizontal row on desktop with consistent spacing.
**A11y:** aria-label on each stat cell stating the full fact. Animation pauses if prefers-reduced-motion.
**Anti-Slop:** Every stat must be specific and defensible; no unqualified round numbers. Add month/year qualifier.

### 10. Testimonials / Client Reviews
**Pattern:** Masonry Wall of Love (`tst-01`)
**Rationale:** Agencies with 10+ glowing client reviews of varied lengths.
**Layout:** 3-column masonry card grid (`columns-1 md:columns-2 lg:columns-3 gap-6`).
**Typography:** Quote: text-sm leading-relaxed. Client Name: text-sm font-semibold. Title: text-xs text-[var(--text-muted)].
**Components:** Avatar image (40x40 rounded-full), 5-star SVG cluster, client role & company logo, verified review badge.
**Responsive:** Single column on mobile, 2 columns on tablet, 3 columns on desktop.
**A11y:** Each review wrapped in <blockquote> and <figure> with <figcaption>.
**Anti-Slop:** All reviewer photos must be real clients with verifiable LinkedIn/Twitter links.

### 11. Pricing / Packages
**Pattern:** 3-Tier Standard Cards (Starter / Growth / Scale) (`prc-01`)
**Rationale:** Agencies with standardized service tiers or retainer packages.
**Layout:** 3-column grid (`grid-cols-1 lg:grid-cols-3 gap-8`); center card elevated with primary border, 'Most Popular' chip, and prominent CTA.
**Typography:** Price: text-4xl sm:text-5xl font-extrabold. Tier name: text-lg font-bold. Period: text-sm text-[var(--text-muted)].
**Components:** Pill badge ('Most Popular'), price numeral, feature checkmark list, primary/secondary CTA button.
**Responsive:** Stacks into 3 cards on mobile with the highlighted tier shown first or labeled clearly.
**A11y:** Clear H3 per tier, feature lists use <ul> and accessible icons.
**Anti-Slop:** No hidden fee disclaimers in 8px unreadable micro-text.

### 12. Our Team
**Pattern:** Card Grid (Headshot + Bio + Role) (`team-01`)
**Rationale:** Agencies with 3-12 team members wanting a clean, professional team introduction.
**Layout:** Responsive card grid (grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-8). Each card: portrait photo (aspect-square rounded-2xl object-cover), name, role badge, 2-line bio, LinkedIn icon link.
**Typography:** Name: text-lg font-semibold. Role: text-xs font-mono uppercase tracking-wider. Bio: text-sm.
**Components:** Portrait photo (high-res, consistent aspect-square crop), role chip, 2-line bio, LinkedIn icon link.
**Responsive:** 1 column mobile, 2 columns tablet, 3-4 columns desktop.
**A11y:** Portrait alt text includes Name, Role and Agency name. LinkedIn link has aria-label.
**Anti-Slop:** No mismatched aspect ratios across team photos; enforce consistent cropping. No AI-generated headshots.

### 13. FAQ Section
**Pattern:** Single-Column Centered Accordion (`faq-01`)
**Rationale:** Standard agencies with 5 to 8 common client questions.
**Layout:** Centered container (max-w-3xl mx-auto) with stacked accordion rows separated by subtle 1px borders.
**Typography:** Question trigger: text-base sm:text-lg font-semibold text-[var(--text-primary)]. Answer: text-sm sm:text-base leading-relaxed text-[var(--text-secondary)].
**Components:** Expanding container, plus/minus or rotating chevron icon, smooth height transition.
**Responsive:** Full width with 16px horizontal screen padding on mobile.
**A11y:** <button aria-expanded='false' aria-controls='faq-answer-1'>, keyboard Enter/Space toggles.
**Anti-Slop:** No sudden jarring height jumps; use CSS grid 0fr -> 1fr transition.

### 14. Final CTA / Let's Talk
**Pattern:** Embedded Interactive Calendar Scheduler (`cta-02`)
**Rationale:** Agencies where booking a 30-minute discovery call is the sole metric of success.
**Layout:** Left column explains what happens on the call (Agenda, Who you will meet, Deliverables); Right column embeds an inline Cal.com / Calendly booking widget.
**Typography:** Agenda items: text-sm font-semibold. Call duration badge: text-xs font-mono.
**Components:** Agenda bullet list, host avatar & bio, responsive iframe/widget container with loading state.
**Responsive:** Stacks vertically on mobile with booking widget on bottom.
**A11y:** Iframe has descriptive title='Book a discovery call on Cal.com'.
**Anti-Slop:** Do not embed broken widgets without a direct link fallback.

### 15. Footer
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
