# Master Production-Grade UI/UX Blueprint
**Project:** Personal Portfolio
**Page:** Home / Landing Page (`home`)
**Style Archetype:** Editorial Minimalist
**Target Audience:** B2B Marketing and Sales Leaders
**Sections covered:** 15 sections
**Compliance:** WCAG 2.2 AA | Anti-Slop Gates Enabled

---
## 1. Global Design Token Foundation
- **Surface Background:** `#FAFAFA`
- **Card Surface / Raised:** `#FFFFFF`
- **Primary Action:** `#2563EB` (text `#FFFFFF`) — dual-ring focus
- **Text Primary:** `#09090B`
- **Text Secondary:** `#475569`
- **Border Subtle:** `#E4E4E7` (1px solid — borders/dividers only, never body/numeral text)
- **Heading Font:** `Bodoni Moda` — 600–700 weight max, tracking >= -0.015em (avoid 800/900 or 300 hairlines so hyphens, '+' signs, and serifs stay crisp; use body/mono `tabular-nums` for compact KPI numerals)
- **Body Font:** `Jost` — 400/500, leading-relaxed
- **Mono / Chips:** `JetBrains Mono` or `ui-monospace`
- **Motion:** 150–200ms `cubic-bezier(0.16,1,0.3,1)`, compositor-only (`transform`, `opacity`)
- **Anti-Slop:** Zero gradient blobs · Zero emoji icons · Zero rainbow borders

---
## 2. Section-by-Section Blueprint

### 01. Navbar / Header
**Pattern:** Drawer / Off-Canvas Editorial Overlay (`nav-05`)
**Rationale:** Awwwards-style creative studios, luxury brands, editorial agencies prioritizing visual canvas.
**Layout:** Top corner logo and top corner minimal menu trigger ('MENU' / 2-line icon); opens full-viewport modal overlay.
**Typography:** Overlay links: text-4xl sm:text-6xl font-normal (avoid font-light on high-contrast serifs) tracking-tight hover:italic transition-[color,transform].
**Components:** Minimal trigger, full-page overlay with social links and office locations in bottom grid.
**Responsive:** Unified interaction across desktop and mobile.
**A11y:** Focus trapped inside modal when open, body scroll locked, aria-modal='true'. On anchor link click, transfer focus to the destination section/heading after closing the dialog, and set scroll-margin-top on anchored sections for sticky headers.
**Anti-Slop:** Maintain quick dismiss button; never hide close button off-screen.

### 02. Hero Section
**Pattern:** Centered Minimalist Power-Typography (`hero-02`)
**Rationale:** Consultancies, design studios, strategic marketing firms with strong punchy messaging.
**Layout:** Centered single column max-w-4xl mx-auto py-24 sm:py-32 text-center flex flex-col items-center.
**Typography:** H1: clamp(2.5rem, 1.5rem + 3.6vw, 4.5rem) font-bold (600-700 for high-contrast Didone serifs like Bodoni Moda; avoid 800-900 weights and tighter than -0.015em tracking so hyphens/punctuation stay crisp) leading-[1.08]. Subhead: text-lg sm:text-xl max-w-2xl mt-6.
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
**Pattern:** Editorial Founder Story & Signature (`abt-01`)
**Rationale:** Boutique agencies, founder-led studios, high-trust consulting practices.
**Layout:** 2-column layout: Left column candid high-res founder portrait with location/bio pill; Right column personal manifesto letter with SVG signature.
**Typography:** Manifesto headline: text-3xl font-serif font-normal. Body: text-base leading-relaxed. Signature: SVG vector.
**Components:** Founder portrait, pull-quote block, handwritten SVG signature, credentials badges.
**Responsive:** Portrait stacks above letter on mobile with consistent 24px spacing.
**A11y:** Portrait has descriptive alt text; signature has aria-label='Founder signature'.
**Anti-Slop:** No fake AI-generated corporate headshots; real candid photo only.

### 05. Services Section
**Pattern:** Interactive Hover List with Floating Image Reveal (`srv-02`)
**Rationale:** Creative studios, Awwwards-style agencies offering 4 to 8 high-craft services.
**Layout:** Vertical list of services separated by 1px borders; hovering any item causes a smooth floating preview thumbnail to follow the cursor.
**Typography:** Service title: text-3xl sm:text-5xl font-normal sm:font-medium hover:translate-x-3 transition-[color,transform].
**Components:** Cursor-tracking floating image container (fixed pointer-events-none), service number index, category tag.
**Responsive:** Floating hover image disabled on touch screens; thumbnail appears statically beneath item title.
**A11y:** Full keyboard focus highlights row and displays thumbnail natively.
**Anti-Slop:** Ensure pointer-events-none on floating image so it never blocks click events.

### 06. Why Choose Us
**Pattern:** Big Statistic Anchors with Proof Copy (`wcu-03`)
**Rationale:** Agencies with compelling quantitative credibility: years in business, clients served, revenue generated.
**Layout:** Row of 3-4 oversized stat anchors with descriptor beneath, divider lines between, full-width centered container with cell padding constrained so 7-character values ($142.8M) never overflow.
**Typography:** Stat numeral: clamp(1.75rem, 1.2rem + 2vw, 3rem) font-bold tabular-nums tracking-tight text-[var(--color-primary)] (use Body/Mono sans for multi-char KPIs if pairing with a high-contrast Didone serif). Label: text-sm font-mono uppercase tracking-wider.
**Components:** Animated count-up on scroll-enter, verified data footnote, bottom differentiator sentence.
**Responsive:** 2x2 grid on mobile, horizontal row on desktop without cell-border overflow.
**A11y:** aria-label on each stat container reading the full statement.
**Anti-Slop:** All numbers must be specific and mathematically consistent across sample totals (no fabricated decimals like 96.2% of 47); mark placeholder benchmarks clearly if awaiting live telemetry.

### 07. How We Work / Our Process
**Pattern:** Big Number Typography (`hww-04`)
**Rationale:** Modern, premium agencies with short, confident copy and high visual impact.
**Layout:** 4-column grid dominated by giant oversized `01`, `02`, `03`, `04` numerals anchored above minimal titles.
**Typography:** Numeral: text-5xl sm:text-6xl font-bold text-[var(--text-muted)] opacity-45 group-hover:opacity-100 group-hover:text-[var(--color-primary)] transition-colors.
**Components:** Oversized typography numerals, micro-tag pill, bold title, concise summary.
**Responsive:** Numerals scale down gracefully using responsive font sizing.
**A11y:** Numerals marked aria-hidden='true' if redundant to semantic list index.
**Anti-Slop:** Keep numerals legible; never use 1px hairline border tokens (--border-subtle) as text color or unreadable decorative scripts.

### 08. Portfolio / Case Studies
**Pattern:** Minimalist Text List with Image Hover (`port-08`)
**Rationale:** Avant-garde design studios, editorial practices with prestigious client names.
**Layout:** Clean horizontal typography rows (Year, Client Name, Service, Award Badge); hovering row shows floating project thumbnail.
**Typography:** Client Name: text-2xl sm:text-4xl font-normal sm:font-medium hover:italic transition-colors.
**Components:** Floating pointer-following image preview, award badge (`Site of the Day`), arrow icon.
**Responsive:** Thumbnail renders inline beneath text on mobile viewports.
**A11y:** Standard HTML table or list markup with full keyboard accessibility.
**Anti-Slop:** Image hover must follow cursor smoothly without jitter.

### 09. Results / Achievements
**Pattern:** 4-Column Animated Counter Strip (`res-01`)
**Rationale:** Standard agencies wanting clean high-impact numerical proof: clients served, revenue generated, years active, success rate.
**Layout:** Full-width high-contrast surface band (visually distinct from Why Choose Us card grids) with 3-4 compact metric blocks separated by hairline vertical dividers.
**Typography:** Counter: clamp(1.75rem, 1.2rem + 2vw, 3rem) font-bold tabular-nums tracking-tight text-[var(--color-primary)]. Label: text-xs font-mono uppercase tracking-widest.
**Components:** Intersection Observer scroll-trigger, count-up animation via requestAnimationFrame, verified data footnote.
**Responsive:** 2x2 grid on mobile, horizontal row on desktop with consistent spacing and zero numeric overflow.
**A11y:** aria-label on each stat cell stating the full fact. Animation pauses if prefers-reduced-motion.
**Anti-Slop:** Every stat must be specific, defensible, and mathematically consistent; add month/year qualifier and avoid repeating identical Why Choose Us metrics.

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
**Pattern:** Founder-Focus Split with Supporting Grid (`team-02`)
**Rationale:** Boutique agencies where the 1-2 founders are the primary trust signal and supporting staff are secondary.
**Layout:** Top tier: 1 or 2 large founder cards (wider aspect ratio, expanded bio paragraph, awards listed). Bottom tier: compact grid of 4-6 supporting team member cards.
**Typography:** Founder name: text-2xl font-bold. Founder bio: text-base. Supporting name: text-base font-semibold.
**Components:** Large founder portrait (aspect-video or 3:4), credentials pill strip, expanded bio paragraph, compact team grid below.
**Responsive:** Founder cards stack above supporting team grid on mobile.
**A11y:** Clear H2 for Leadership section and H3 for Team subsection.
**Anti-Slop:** Founder bio must be specific with years experience, past companies, notable wins; no generic visionary leader copy.

### 13. FAQ Section
**Pattern:** Single-Column Centered Accordion (`faq-01`)
**Rationale:** Standard agencies with 5 to 8 common client questions.
**Layout:** Centered container (max-w-3xl mx-auto) with stacked accordion rows separated by subtle 1px borders.
**Typography:** Question trigger: text-base sm:text-lg font-semibold text-[var(--text-primary)]. Answer: text-sm sm:text-base leading-relaxed text-[var(--text-secondary)].
**Components:** Expanding container, plus/minus or rotating chevron icon, smooth height transition.
**Responsive:** Full width with 16px horizontal screen padding on mobile.
**A11y:** <button aria-expanded='false' aria-controls='faq-answer-1'>, keyboard Enter/Space toggles. Collapsed panels must set inert (or visibility: hidden) alongside aria-hidden='true' so closed descendants cannot receive focus.
**Anti-Slop:** No sudden jarring height jumps; use CSS grid 0fr -> 1fr transition.

### 14. Final CTA / Let's Talk
**Pattern:** Embedded Interactive Calendar Scheduler (`cta-02`)
**Rationale:** Agencies where booking a 30-minute discovery call is the sole metric of success.
**Layout:** Left column explains what happens on the call (Agenda, Who you will meet, Deliverables); Right column embeds an inline Cal.com / Calendly booking widget.
**Typography:** Agenda items: text-sm font-semibold. Call duration badge: text-xs font-mono.
**Components:** Agenda bullet list, host avatar & bio, responsive iframe/widget container with loading state.
**Responsive:** Stacks vertically on mobile with booking widget on bottom; embedded widget/iframe must auto-resize height on mobile (never lock to a rigid desktop pixel height that clips the submit button or forces nested scrollbars) and keep <select> labels concise so options never truncate.
**A11y:** Iframe has descriptive title='Book a discovery call on Cal.com'.
**Anti-Slop:** Do not embed broken widgets without a direct link fallback; never simulate fake 'Confirmation sent' emails or hardcoded .ics timestamps—either wire a real Cal.com/Calendly embed or API, or label local demo mode clearly and compute dynamic .ics dates/times.

### 15. Footer
**Pattern:** Editorial Giant Typography Footer (`ftr-02`)
**Rationale:** Awwwards-style creative design studios and luxury brands.
**Layout:** Top tier simple link row; Bottom tier dominated by a massive full-width agency name in 12vw typography stretching across the viewport.
**Typography:** Giant wordmark: text-[12vw] font-black uppercase tracking-tighter leading-none text-[var(--border-subtle)].
**Components:** Massive SVG or font wordmark, time zone clocks ('London 14:32 • New York 09:32'), minimal legal row.
**Responsive:** Viewport-width typography (`12vw`) scales smoothly without horizontal overflow.
**A11y:** Giant wordmark marked aria-hidden='true' if redundant to brand text. Every footer and social link must maintain >= 24x24px hit area (WCAG 2.5.8; >= 44px on touch) via padding/min-block-size—never let short links like 'X' shrink below 24px.
**Anti-Slop:** Ensure overflow-hidden on container to prevent horizontal scrollbar bugs.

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

---
## 4. Production Engineering & Audit Guardrails
1. **CSS Tokens & SVGs (`TOKEN-001`):** Define `:root` custom properties in `tokens.css` (or `:root` block only) and reference `var(--...)` / `currentColor` everywhere else—never hardcode raw hexes in hover rules, modal themes, or inline SVG `stroke`/`fill` attributes.
2. **Target Size & Sticky-Header Focus (`A11Y-001`, `2.4.11`):** Every interactive link/button (including footer, social, and inline links) MUST maintain `>= 24x24px` hit box (`>= 44x44px` on touch). Add `scroll-margin-top` to anchored sections and transfer focus to the destination section/heading after closing modal/drawer navigation.
3. **Accordion & Backdrop Discipline (`PERF-001`):** Collapsed `0fr` accordion panels must set `inert` or `visibility: hidden` alongside `aria-hidden='true'`. Never apply `backdrop-filter: blur(...)` to an animated `opacity` `<dialog>::backdrop`.
4. **Embedded Widgets & Real Data (`SLOP-003`):** Never freeze `<iframe>` scheduler heights on mobile (auto-resize height or render inline) and never simulate fake `'Confirmation sent'` emails or hardcoded `.ics` timestamps. Keep displayed numbers mathematically consistent, replace generic placeholder social URLs, and reserve `fetchpriority='high'` strictly for above-the-fold LCP media.
