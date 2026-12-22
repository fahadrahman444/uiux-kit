# WCAG & ARIA

> **TL;DR -- WCAG (Web Content Accessibility Guidelines) defines *what* your content must do to
> be accessible -- organized around four principles: Perceivable, Operable, Understandable, and
> Robust (POUR). ARIA (Accessible Rich Internet Applications) gives you the *tools* to bridge the
> gap between custom UI components and assistive technologies when native HTML semantics are not
> enough. Together they form the technical backbone of web accessibility. Master WCAG to know the
> rules, master ARIA to implement them in complex interfaces, and master testing to verify that
> your work actually reaches users who depend on it.**

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [WCAG Overview](#wcag-overview)
  - [Versions](#wcag-versions)
  - [Conformance Levels](#conformance-levels)
  - [The POUR Principles](#the-pour-principles)
- [Perceivable](#perceivable)
  - [Text Alternatives](#text-alternatives)
  - [Time-Based Media](#time-based-media)
  - [Adaptable Content](#adaptable-content)
  - [Distinguishable](#distinguishable)
- [Operable](#operable)
  - [Keyboard Accessible](#keyboard-accessible)
  - [Focus Management](#focus-management)
  - [Enough Time](#enough-time)
  - [Seizures and Physical Reactions](#seizures-and-physical-reactions)
  - [Navigable](#navigable)
  - [Input Modalities](#input-modalities)
  - [Motion and Animation](#motion-and-animation)
- [Understandable](#understandable)
  - [Readable](#readable)
  - [Predictable](#predictable)
  - [Input Assistance](#input-assistance)
- [Robust](#robust)
  - [Compatible](#compatible)
  - [Status Messages](#status-messages)
- [WAI-ARIA Overview](#wai-aria-overview)
  - [The First Rule of ARIA](#the-first-rule-of-aria)
  - [ARIA Roles](#aria-roles)
  - [ARIA States and Properties](#aria-states-and-properties)
  - [Live Regions](#live-regions)
- [Common ARIA Patterns](#common-aria-patterns)
  - [Accessible Modal Dialog](#accessible-modal-dialog)
  - [Tab Interface](#tab-interface)
  - [Accordion](#accordion)
  - [Dropdown Menu](#dropdown-menu)
  - [Combobox / Autocomplete](#combobox--autocomplete)
  - [Toggle Button](#toggle-button)
- [ARIA Anti-Patterns](#aria-anti-patterns)
- [Accessibility Testing](#accessibility-testing)
  - [Automated Testing Tools](#automated-testing-tools)
  - [Manual Testing Checklist](#manual-testing-checklist)
  - [Screen Reader Testing](#screen-reader-testing)
  - [Browser DevTools Accessibility Features](#browser-devtools-accessibility-features)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Over one billion people worldwide live with some form of disability. In the United States alone,
one in four adults has a disability that affects major life activities. These are not edge cases
-- they are a significant portion of your user base. Beyond the ethical imperative, there are
practical reasons to care:

- **Legal compliance.** Lawsuits under the ADA, Section 508, and the European Accessibility Act
  are increasing year over year. In 2023, over 4,600 ADA-related web accessibility lawsuits were
  filed in the United States.
- **Market reach.** The global disability community controls over $13 trillion in annual
  disposable income. Inaccessible products lose customers.
- **SEO and performance.** Many accessibility practices -- semantic HTML, descriptive alt text,
  logical heading structure, fast load times -- directly improve search engine rankings and Core
  Web Vitals.
- **Better engineering.** Accessible code is well-structured code. Proper semantics, keyboard
  handling, and state management produce more maintainable, testable components.

```mermaid
flowchart TD
    A["Why Accessibility Matters"]
    style A fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    B["Ethical<br/>Imperative"]
    C["Legal<br/>Compliance"]
    D["Market<br/>Reach"]
    E["Better<br/>Engineering"]
    F["SEO &<br/>Performance"]

    style B fill:#7cc8d2,stroke:#333,color:#fff
    style C fill:#7cc8d2,stroke:#333,color:#fff
    style D fill:#7cc8d2,stroke:#333,color:#fff
    style E fill:#7cc8d2,stroke:#333,color:#fff
    style F fill:#7cc8d2,stroke:#333,color:#fff

    A --> B
    A --> C
    A --> D
    A --> E
    A --> F

    B -->|"1B+ people<br/>with disabilities"| G["Inclusive<br/>Products"]
    C -->|"ADA, Section 508,<br/>EAA"| G
    D -->|"$13T+ annual<br/>spending power"| G
    E -->|"Semantic HTML,<br/>better state mgmt"| G
    F -->|"Improved rankings,<br/>Core Web Vitals"| G

    style G fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold
```

---

## WCAG Overview

The **Web Content Accessibility Guidelines (WCAG)** are published by the W3C's Web Accessibility
Initiative (WAI). They are the internationally recognized standard for web accessibility and form
the basis of most accessibility legislation worldwide.

### WCAG Versions

| Version | Year | Key Additions |
|---------|------|---------------|
| **WCAG 2.0** | 2008 | Established the POUR framework. 12 guidelines, 61 success criteria. Became an ISO standard (ISO/IEC 40500:2012). |
| **WCAG 2.1** | 2018 | Added 17 new success criteria focused on mobile accessibility, low vision, and cognitive disabilities. Introduced criteria like Reflow (1.4.10), Text Spacing (1.4.12), and Target Size (2.5.5). |
| **WCAG 2.2** | 2023 | Added 9 new success criteria including Focus Not Obscured (2.4.11), Dragging Movements (2.5.7), Target Size Minimum (2.5.8), and Consistent Help (3.2.6). Removed 4.1.1 Parsing. |
| **WCAG 3.0** | Draft | Major restructuring using a new conformance model with "outcomes" instead of "success criteria." Introduces bronze/silver/gold scoring. Still in development. |

> **Note:** WCAG 2.1 is a superset of 2.0, and WCAG 2.2 is a superset of 2.1. Meeting 2.2
> automatically means you meet 2.1 and 2.0. Most current legislation references WCAG 2.1 Level
> AA as the minimum standard.

### Conformance Levels

WCAG defines three conformance levels, each building on the previous:

| Level | Meaning | Typical Requirement |
|-------|---------|---------------------|
| **A** | Minimum accessibility. Removes the most significant barriers. | Basic alt text, keyboard access, no keyboard traps, page titles. |
| **AA** | Addresses the most common barriers for the widest range of users. | Color contrast (4.5:1), resize text to 200%, consistent navigation, error suggestions. **This is the level most laws require.** |
| **AAA** | Highest level of accessibility. Not always achievable for all content. | Enhanced contrast (7:1), sign language for video, extended audio description, reading level. |

```mermaid
flowchart LR
    A["Level A<br/>Minimum"]
    B["Level AA<br/>Standard"]
    C["Level AAA<br/>Enhanced"]

    style A fill:#e06c75,stroke:#333,color:#fff,font-weight:bold
    style B fill:#e5c07b,stroke:#333,color:#333,font-weight:bold
    style C fill:#98c379,stroke:#333,color:#333,font-weight:bold

    A -->|"Builds on"| B
    B -->|"Builds on"| C

    A ---|"25 criteria<br/>(WCAG 2.2)"| A
    B ---|"33 criteria<br/>(WCAG 2.2)"| B
    C ---|"23 criteria<br/>(WCAG 2.2)"| C
```

### The POUR Principles

Every WCAG success criterion falls under one of four principles, collectively known as POUR:

```mermaid
flowchart TD
    POUR["POUR Principles"]
    style POUR fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    P["Perceivable<br/>Can users sense the content?"]
    O["Operable<br/>Can users interact with the UI?"]
    U["Understandable<br/>Can users comprehend the content?"]
    R["Robust<br/>Does it work across technologies?"]

    style P fill:#e06c75,stroke:#333,color:#fff,font-weight:bold
    style O fill:#e5c07b,stroke:#333,color:#333,font-weight:bold
    style U fill:#98c379,stroke:#333,color:#333,font-weight:bold
    style R fill:#61afef,stroke:#333,color:#fff,font-weight:bold

    POUR --> P
    POUR --> O
    POUR --> U
    POUR --> R

    P1["Text Alternatives"]
    P2["Time-Based Media"]
    P3["Adaptable"]
    P4["Distinguishable"]
    P --> P1
    P --> P2
    P --> P3
    P --> P4

    O1["Keyboard Accessible"]
    O2["Enough Time"]
    O3["Seizures"]
    O4["Navigable"]
    O5["Input Modalities"]
    O --> O1
    O --> O2
    O --> O3
    O --> O4
    O --> O5

    U1["Readable"]
    U2["Predictable"]
    U3["Input Assistance"]
    U --> U1
    U --> U2
    U --> U3

    R1["Compatible"]
    R --> R1
```

---

## Perceivable

> Information and user interface components must be presentable to users in ways they can
> perceive. If content cannot be perceived through at least one sense, it is invisible to
> that user.

### Text Alternatives

**Guideline 1.1 -- Provide text alternatives for any non-text content.**

Every image, icon, chart, video, audio clip, and CAPTCHA must have a text equivalent that serves
the same purpose:

```html
<!-- Informative image: describe what the image conveys -->
<img src="chart-q3-revenue.png"
     alt="Q3 revenue chart showing 23% growth from $4.2M to $5.2M" />

<!-- Decorative image: empty alt attribute (not missing, empty) -->
<img src="decorative-swirl.svg" alt="" />

<!-- Image used as a link: alt describes the destination/action -->
<a href="/dashboard">
  <img src="logo.svg" alt="Return to dashboard" />
</a>

<!-- Complex image (chart, infographic): provide detailed description -->
<figure>
  <img src="org-chart.png" alt="Organization chart" aria-describedby="org-desc" />
  <figcaption id="org-desc">
    The CEO reports to the board. Three VPs (Engineering, Product, Design)
    report to the CEO. Each VP manages 3-5 directors...
  </figcaption>
</figure>

<!-- Icon button: accessible name via aria-label -->
<button aria-label="Close dialog">
  <svg aria-hidden="true"><!-- X icon --></svg>
</button>
```

**Common mistakes:**
- Using `alt="image"` or `alt="photo"` -- these provide no useful information.
- Omitting the `alt` attribute entirely -- screen readers will read the filename instead.
- Writing alt text that begins with "Image of..." -- screen readers already announce it as an
  image.
- Using CSS background images for informative content with no text alternative.

### Time-Based Media

**Guideline 1.2 -- Provide alternatives for time-based media.**

| Media Type | Level A | Level AA | Level AAA |
|------------|---------|----------|-----------|
| Pre-recorded audio only | Transcript | -- | -- |
| Pre-recorded video only | Text or audio description | -- | -- |
| Pre-recorded audio+video | Captions | Audio description | Sign language, extended audio description |
| Live audio+video | Captions | -- | -- |

**Captions vs. subtitles:** Captions include all audio information (speech, sound effects,
music cues, speaker identification). Subtitles only translate dialogue. Accessibility requires
captions.

### Adaptable Content

**Guideline 1.3 -- Create content that can be presented in different ways without losing
information or structure.**

Key success criteria:

- **1.3.1 Info and Relationships (A):** Structure conveyed visually must also be conveyed
  programmatically. Use semantic HTML: `<h1>`-`<h6>` for headings, `<nav>` for navigation,
  `<table>` for data tables, `<fieldset>` and `<legend>` for form groups.
- **1.3.2 Meaningful Sequence (A):** The DOM order must match the visual reading order. CSS can
  reorder visually, but screen readers follow DOM order.
- **1.3.3 Sensory Characteristics (A):** Instructions must not rely solely on shape, color,
  size, visual location, or sound. "Click the round button" or "required fields are in red"
  fails this criterion.
- **1.3.4 Orientation (AA):** Content must not be restricted to a single display orientation
  (portrait or landscape) unless essential.
- **1.3.5 Identify Input Purpose (AA):** Input fields that collect user information must have
  programmatically determinable purposes via the `autocomplete` attribute.

```html
<!-- Good: autocomplete identifies input purpose -->
<label for="email">Email address</label>
<input type="email" id="email" name="email" autocomplete="email" />

<label for="fname">First name</label>
<input type="text" id="fname" name="fname" autocomplete="given-name" />

<label for="cc">Credit card number</label>
<input type="text" id="cc" name="cc" autocomplete="cc-number" />
```

### Distinguishable

**Guideline 1.4 -- Make it easier for users to see and hear content.**

This guideline contains some of the most frequently tested -- and frequently failed -- success
criteria in all of WCAG.

#### Color Contrast Ratios

Color contrast is measured as a ratio between the relative luminance of the foreground and
background colors. The higher the ratio, the more distinguishable the text.

| Criterion | Level | Normal Text (< 18pt / < 14pt bold) | Large Text (>= 18pt / >= 14pt bold) |
|-----------|-------|-------------------------------------|--------------------------------------|
| 1.4.3 Contrast (Minimum) | **AA** | **4.5 : 1** | **3 : 1** |
| 1.4.6 Contrast (Enhanced) | **AAA** | **7 : 1** | **4.5 : 1** |
| 1.4.11 Non-text Contrast | **AA** | -- | -- |

**Non-text contrast (1.4.11, AA):** UI components (buttons, form inputs, focus indicators) and
graphical objects (icons, chart segments) must have at least a **3:1** contrast ratio against
adjacent colors. This means a light gray button on a white background fails if the contrast
between the button border/fill and the background is less than 3:1.

```mermaid
flowchart TD
    A["Color Contrast Requirements"]
    style A fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    B["Text Contrast"]
    C["Non-Text Contrast"]
    style B fill:#7cc8d2,stroke:#333,color:#fff
    style C fill:#7cc8d2,stroke:#333,color:#fff

    A --> B
    A --> C

    B1["AA: 4.5:1<br/>(normal text)"]
    B2["AA: 3:1<br/>(large text)"]
    B3["AAA: 7:1<br/>(normal text)"]
    B4["AAA: 4.5:1<br/>(large text)"]

    B --> B1
    B --> B2
    B --> B3
    B --> B4

    C1["3:1 for UI<br/>components"]
    C2["3:1 for graphical<br/>objects"]

    C --> C1
    C --> C2
```

**Practical examples of passing and failing contrast:**

| Foreground | Background | Ratio | AA Normal | AA Large | AAA Normal |
|------------|------------|-------|-----------|----------|------------|
| `#000000` (black) | `#FFFFFF` (white) | 21:1 | Pass | Pass | Pass |
| `#333333` | `#FFFFFF` | 12.6:1 | Pass | Pass | Pass |
| `#767676` | `#FFFFFF` | 4.54:1 | Pass | Pass | Fail |
| `#949494` | `#FFFFFF` | 2.94:1 | Fail | Fail | Fail |
| `#FFFFFF` | `#0066CC` | 5.26:1 | Pass | Pass | Fail |
| `#FFFFFF` | `#3399FF` | 3.01:1 | Fail | Pass | Fail |

> **Tip:** Use tools like the [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/)
> or the [Colour Contrast Analyser](https://www.tpgi.com/color-contrast-checker/) to verify
> your color combinations before implementation.

#### Use of Color

**1.4.1 Use of Color (A):** Color must not be the only visual means of conveying information.
If a form field's error state is indicated only by turning red, users who cannot perceive red
will miss the error. Always combine color with text, icons, patterns, or other visual indicators.

```html
<!-- Bad: color is the only indicator -->
<input style="border-color: red" />

<!-- Good: color + icon + text -->
<div class="field-error">
  <input style="border-color: red" aria-describedby="email-error" aria-invalid="true" />
  <span id="email-error" class="error-message">
    <svg aria-hidden="true"><!-- warning icon --></svg>
    Please enter a valid email address
  </span>
</div>
```

#### Text Resizing and Reflow

- **1.4.4 Resize Text (AA):** Text must be resizable up to **200%** without assistive technology
  and without loss of content or functionality. Use relative units (`rem`, `em`, `%`) instead of
  `px` for font sizes.
- **1.4.10 Reflow (AA):** Content must reflow at **320 CSS pixels** width (equivalent to 1280px
  at 400% zoom) for vertical scrolling content, and at **256 CSS pixels** height for horizontal
  scrolling content, without requiring two-dimensional scrolling. This is effectively a
  responsive design requirement.
- **1.4.12 Text Spacing (AA):** Content must not lose functionality when users override text
  spacing: line height to 1.5x font size, paragraph spacing to 2x font size, letter spacing to
  0.12x font size, word spacing to 0.16x font size.

```css
/* Good: relative units and flexible layouts support reflow */
body {
  font-size: 100%; /* respects user's browser setting */
}

h1 {
  font-size: 2rem; /* scales with root font size */
}

.container {
  max-width: 80ch; /* readable line length, reflows naturally */
  margin: 0 auto;
  padding: 1rem;
}

/* Bad: fixed pixel sizes break at zoom */
.fixed-layout {
  font-size: 14px; /* does not scale */
  width: 960px; /* does not reflow */
  overflow: hidden; /* clips content at zoom */
}
```

---

## Operable

> User interface components and navigation must be operable. If users cannot interact with a
> component, it does not matter how well it is perceived or understood.

### Keyboard Accessible

**Guideline 2.1 -- Make all functionality available from a keyboard.**

This is one of the most critical guidelines in WCAG. Every interactive element -- every link,
button, form field, menu item, tab, slider, and custom widget -- must be fully operable using
only a keyboard. Many assistive technologies (screen readers, switch devices, voice control)
ultimately translate user actions into keyboard events.

**Key success criteria:**

- **2.1.1 Keyboard (A):** All functionality is operable through a keyboard interface.
- **2.1.2 No Keyboard Trap (A):** Focus can be moved away from any component using standard
  keystrokes. If non-standard keys are needed, the user must be informed.
- **2.1.4 Character Key Shortcuts (A, WCAG 2.1):** If single-character keyboard shortcuts exist,
  users must be able to remap or disable them.

**Standard keyboard interactions:**

| Key | Expected Behavior |
|-----|-------------------|
| `Tab` | Move focus to the next focusable element |
| `Shift + Tab` | Move focus to the previous focusable element |
| `Enter` | Activate the focused element (links, buttons) |
| `Space` | Activate buttons, toggle checkboxes |
| `Arrow keys` | Navigate within composite widgets (menus, tabs, radio groups, grids) |
| `Escape` | Close modals, menus, tooltips; cancel operations |
| `Home` / `End` | Move to first/last item in a list or menu |

```html
<!-- Skip link: allows keyboard users to bypass repeated navigation -->
<body>
  <a href="#main-content" class="skip-link">Skip to main content</a>
  <nav><!-- site navigation --></nav>
  <main id="main-content" tabindex="-1">
    <!-- page content -->
  </main>
</body>
```

```css
/* Skip link: visually hidden until focused */
.skip-link {
  position: absolute;
  top: -100%;
  left: 0;
  z-index: 1000;
  padding: 0.5rem 1rem;
  background: #000;
  color: #fff;
  text-decoration: none;
}

.skip-link:focus {
  top: 0;
}
```

#### Tab Order and Custom tabindex

The tab order should follow the logical reading order of the page, which should match the DOM
order:

```html
<!-- tabindex values and their meanings -->

<!-- tabindex="0": element is focusable in natural tab order -->
<div role="button" tabindex="0">Custom button</div>

<!-- tabindex="-1": programmatically focusable but not in tab order -->
<div id="modal" tabindex="-1"><!-- receives focus via JS, not Tab --></div>

<!-- tabindex="1+" : AVOID. Forces element to top of tab order.
     Creates confusing, unpredictable navigation. -->
<!-- <div tabindex="5">Don't do this</div> -->
```

> **Rule of thumb:** Never use `tabindex` values greater than `0`. They create a separate tab
> order that runs before the natural DOM order, leading to confusing navigation. If you need to
> change tab order, change the DOM order instead.

### Focus Management

Focus management is the practice of controlling which element has keyboard focus, ensuring that
focus is always visible and always in a logical location.

**Key success criteria:**

- **2.4.7 Focus Visible (AA):** The keyboard focus indicator must be visible. In WCAG 2.2, this
  was elevated from AA to apply more broadly.
- **2.4.11 Focus Not Obscured (Minimum) (AA, WCAG 2.2):** The focused element must not be
  entirely hidden by other content (sticky headers, cookie banners, floating toolbars).
- **2.4.12 Focus Not Obscured (Enhanced) (AAA, WCAG 2.2):** The focused element must not be
  even partially hidden.

```css
/* Custom focus styles: visible, high-contrast, respects user preferences */

/* Remove browser default only if replacing with custom style */
:focus {
  outline: none;
}

:focus-visible {
  outline: 3px solid #005fcc;
  outline-offset: 2px;
  border-radius: 2px;
}

/* :focus-visible applies only on keyboard focus, not click focus */
/* This prevents the outline from appearing on mouse clicks */
/* while keeping it for keyboard navigation */

/* focus-within for parent elements */
.form-group:focus-within {
  border-color: #005fcc;
  box-shadow: 0 0 0 3px rgba(0, 95, 204, 0.25);
}
```

**Focus restoration:** When a user closes a modal or completes a flow, focus should return to
the element that triggered it:

```javascript
// Focus restoration pattern
const openButton = document.getElementById('open-modal');
const modal = document.getElementById('modal');
const closeButton = modal.querySelector('.close-button');

openButton.addEventListener('click', () => {
  modal.classList.add('open');
  // Move focus into the modal
  modal.querySelector('[autofocus]')?.focus() || closeButton.focus();
});

closeButton.addEventListener('click', () => {
  modal.classList.remove('open');
  // Restore focus to the trigger element
  openButton.focus();
});
```

### Enough Time

**Guideline 2.2 -- Provide users enough time to read and use content.**

- **2.2.1 Timing Adjustable (A):** If content has a time limit, users must be able to turn off,
  adjust, or extend it (with at least 20 seconds warning and 10x extension).
- **2.2.2 Pause, Stop, Hide (A):** Moving, blinking, scrolling, or auto-updating content that
  starts automatically must be pausable, stoppable, or hideable.

### Seizures and Physical Reactions

**Guideline 2.3 -- Do not design content in a way that is known to cause seizures or physical
reactions.**

- **2.3.1 Three Flashes or Below Threshold (A):** Content must not flash more than three times
  per second, or the flash must be below general flash and red flash thresholds.
- Photosensitive epilepsy affects approximately 1 in 4,000 people. A single violation can cause
  a seizure.

### Navigable

**Guideline 2.4 -- Provide ways to help users navigate, find content, and determine where they
are.**

| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 2.4.1 Bypass Blocks | A | Skip navigation mechanism |
| 2.4.2 Page Titled | A | Descriptive page `<title>` |
| 2.4.3 Focus Order | A | Logical, meaningful focus sequence |
| 2.4.4 Link Purpose (In Context) | A | Link text describes its destination |
| 2.4.5 Multiple Ways | AA | More than one way to find a page (nav, search, sitemap) |
| 2.4.6 Headings and Labels | AA | Headings and labels describe topic or purpose |
| 2.4.7 Focus Visible | AA | Focus indicator is visible |
| 2.4.11 Focus Not Obscured | AA | Focused item not entirely hidden (WCAG 2.2) |

**Link text best practices:**

```html
<!-- Bad: meaningless link text -->
<a href="/report">Click here</a>
<a href="/report">Read more</a>
<a href="/report">Learn more</a>

<!-- Good: descriptive link text -->
<a href="/report">Read the Q3 revenue report</a>

<!-- Acceptable: context from surrounding content -->
<p>Our Q3 results exceeded expectations.
  <a href="/report">Read the full report</a>.
</p>
```

### Input Modalities

**Guideline 2.5 (WCAG 2.1) -- Make it easier for users to operate functionality through various
inputs beyond keyboard.**

- **2.5.1 Pointer Gestures (A):** Multipoint or path-based gestures (pinch, swipe) must have
  single-pointer alternatives.
- **2.5.2 Pointer Cancellation (A):** For single-pointer operations, at least one of the
  following is true: no down-event, can abort/undo, up-event reverses down-event.
- **2.5.4 Motion Actuation (A):** Functionality triggered by device motion (shake, tilt) must
  have UI alternatives and the ability to disable motion actuation.
- **2.5.5 Target Size (Enhanced, AAA):** Touch/click targets are at least **44x44 CSS pixels**.
- **2.5.8 Target Size (Minimum, AA, WCAG 2.2):** Touch/click targets are at least **24x24 CSS
  pixels** or have sufficient spacing.

```css
/* Minimum touch targets */
.button,
.link-action,
.form-control {
  min-height: 44px;
  min-width: 44px;
  /* Or at minimum, 24px with adequate spacing */
}

/* Ensure clickable area is large even if visual element is small */
.icon-button {
  position: relative;
  width: 24px;
  height: 24px;
}

.icon-button::before {
  content: '';
  position: absolute;
  top: -10px;
  left: -10px;
  right: -10px;
  bottom: -10px;
  /* Expands touch target to 44x44 without changing visual size */
}
```

### Motion and Animation

Motion preferences are a critical accessibility consideration. Some users experience motion
sickness, vertigo, or seizures from animated content.

```css
/* Respect user's motion preferences */
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

/* Better approach: opt-in to motion rather than opt-out */
.card {
  /* No animation by default */
  transition: none;
}

@media (prefers-reduced-motion: no-preference) {
  .card {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }

  .card:hover {
    transform: translateY(-4px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  }
}
```

> **Parallax scrolling** is a particular concern. For users with vestibular disorders, parallax
> effects can cause dizziness, nausea, and disorientation. Always gate parallax behind a
> `prefers-reduced-motion` check, or better yet, avoid it entirely.

---

## Understandable

> Information and the operation of the user interface must be understandable. Content should be
> readable and the interface should behave predictably.

### Readable

**Guideline 3.1 -- Make text content readable and understandable.**

- **3.1.1 Language of Page (A):** The default human language of the page must be programmatically
  determinable via the `lang` attribute.
- **3.1.2 Language of Parts (AA):** When content switches languages, the language change must be
  indicated.
- **3.1.5 Reading Level (AAA):** When text requires more than a lower secondary education
  reading level, a simplified alternative must be provided.

```html
<!-- Language of page -->
<html lang="en">

<!-- Language of parts -->
<p>The French phrase <span lang="fr">c'est la vie</span> means "that's life."</p>

<!-- Language affects screen reader pronunciation -->
<html lang="ja"><!-- Screen reader uses Japanese speech synthesis --></html>
```

### Predictable

**Guideline 3.2 -- Make web pages appear and operate in predictable ways.**

- **3.2.1 On Focus (A):** Receiving focus must not trigger a change of context (no automatic
  form submission, no page navigation on focus).
- **3.2.2 On Input (A):** Changing a form control must not automatically cause a change of
  context unless the user has been advised beforehand.
- **3.2.3 Consistent Navigation (AA):** Navigation mechanisms repeated across pages must occur
  in the same relative order.
- **3.2.4 Consistent Identification (AA):** Components with the same functionality must be
  identified consistently (same icon, same label) across pages.
- **3.2.6 Consistent Help (A, WCAG 2.2):** If help mechanisms (contact info, chat, FAQ) are
  provided on multiple pages, they must be in a consistent location.

### Input Assistance

**Guideline 3.3 -- Help users avoid and correct mistakes.**

This guideline is critical for forms, which are the primary interaction point for transactions:

| Criterion | Level | Requirement |
|-----------|-------|-------------|
| 3.3.1 Error Identification | A | Errors are identified and described in text |
| 3.3.2 Labels or Instructions | A | Labels or instructions are provided for user input |
| 3.3.3 Error Suggestion | AA | Suggested corrections are provided when errors are detected |
| 3.3.4 Error Prevention (Legal, Financial, Data) | AA | Submissions are reversible, checked, or confirmed |
| 3.3.7 Redundant Entry | A (WCAG 2.2) | Previously entered information is auto-populated or selectable |
| 3.3.8 Accessible Authentication | AA (WCAG 2.2) | Cognitive function tests (CAPTCHAs) have alternatives |

```html
<!-- Accessible form with error handling -->
<form novalidate>
  <div class="form-group">
    <label for="email">
      Email address <span aria-hidden="true">*</span>
      <span class="sr-only">(required)</span>
    </label>
    <input
      type="email"
      id="email"
      name="email"
      required
      autocomplete="email"
      aria-describedby="email-help email-error"
      aria-invalid="false"
    />
    <p id="email-help" class="help-text">We'll never share your email.</p>
    <p id="email-error" class="error-text" role="alert" hidden>
      Please enter a valid email address (e.g., name@example.com).
    </p>
  </div>

  <button type="submit">Create account</button>
</form>
```

```javascript
// Accessible form validation
const emailInput = document.getElementById('email');
const emailError = document.getElementById('email-error');

emailInput.addEventListener('blur', () => {
  const isValid = emailInput.validity.valid;

  emailInput.setAttribute('aria-invalid', String(!isValid));

  if (!isValid) {
    emailError.hidden = false;
    // role="alert" triggers screen reader announcement
  } else {
    emailError.hidden = true;
  }
});
```

---

## Robust

> Content must be robust enough that it can be reliably interpreted by a wide variety of user
> agents, including assistive technologies.

### Compatible

**Guideline 4.1 -- Maximize compatibility with current and future user agents, including
assistive technologies.**

- **4.1.2 Name, Role, Value (A):** For all user interface components, the name and role must be
  programmatically determinable. States, properties, and values that can be set by the user must
  be programmatically settable. Notification of changes must be available to user agents,
  including assistive technologies.

This is the criterion that makes custom components accessible. If you build a custom dropdown
using `<div>` elements, you must provide:
- A **name** (accessible label via `aria-label` or `aria-labelledby`)
- A **role** (what kind of widget it is, e.g., `role="listbox"`)
- A **value** (current state, e.g., `aria-expanded="true"`, `aria-selected="true"`)

> **Note:** WCAG 2.2 removed criterion 4.1.1 (Parsing) because modern browsers and assistive
> technologies are now robust enough to handle minor HTML parsing errors. Valid HTML is still
> best practice but no longer a WCAG requirement.

### Status Messages

- **4.1.3 Status Messages (AA, WCAG 2.1):** Status messages (success confirmations, error
  counts, progress updates) must be programmatically determinable through role or properties so
  they can be presented to the user by assistive technologies without receiving focus.

```html
<!-- Status messages using ARIA live regions -->
<div role="status" aria-live="polite">
  3 results found for "accessibility"
</div>

<div role="alert" aria-live="assertive">
  Your session will expire in 2 minutes.
</div>

<!-- Progress indicator -->
<div role="progressbar"
     aria-valuenow="75"
     aria-valuemin="0"
     aria-valuemax="100"
     aria-label="Upload progress">
  75% complete
</div>
```

---

## WAI-ARIA Overview

**WAI-ARIA (Web Accessibility Initiative -- Accessible Rich Internet Applications)** is a
specification that defines a set of attributes you can add to HTML elements to supplement
native semantics. It allows developers to communicate the **role**, **state**, and
**properties** of custom UI components to assistive technologies.

```mermaid
flowchart TD
    ARIA["WAI-ARIA"]
    style ARIA fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    R["Roles<br/>What is this element?"]
    S["States<br/>What is happening now?"]
    P["Properties<br/>What are its characteristics?"]

    style R fill:#e06c75,stroke:#333,color:#fff
    style S fill:#e5c07b,stroke:#333,color:#333
    style P fill:#98c379,stroke:#333,color:#333

    ARIA --> R
    ARIA --> S
    ARIA --> P

    R1["Landmark Roles<br/>(banner, main, nav)"]
    R2["Widget Roles<br/>(button, dialog, tab)"]
    R3["Document Structure<br/>(heading, list, img)"]

    R --> R1
    R --> R2
    R --> R3

    S1["aria-expanded"]
    S2["aria-selected"]
    S3["aria-checked"]
    S4["aria-disabled"]
    S5["aria-hidden"]

    S --> S1
    S --> S2
    S --> S3
    S --> S4
    S --> S5

    P1["aria-label"]
    P2["aria-labelledby"]
    P3["aria-describedby"]
    P4["aria-live"]
    P5["aria-current"]

    P --> P1
    P --> P2
    P --> P3
    P --> P4
    P --> P5
```

### The First Rule of ARIA

> **If you can use a native HTML element or attribute with the semantics and behavior you
> require already built in, instead of re-purposing an element and adding an ARIA role, state,
> or property to make it accessible, then do so.**
> -- W3C WAI-ARIA Authoring Practices

This is the most important rule in ARIA. Native HTML elements come with built-in keyboard
behavior, focus management, and screen reader semantics for free. ARIA only adds semantics --
it does not add behavior. If you use `role="button"` on a `<div>`, you still need to manually
add keyboard event handlers for `Enter` and `Space`, manage focus, and handle click events.

```html
<!-- Don't do this -->
<div role="button" tabindex="0" onclick="handleClick()"
     onkeydown="if(event.key==='Enter'||event.key===' ')handleClick()">
  Save
</div>

<!-- Do this instead -->
<button onclick="handleClick()">Save</button>
```

The native `<button>` gives you:
- Keyboard activation with `Enter` and `Space`
- Focus management
- `role="button"` semantics
- Form submission behavior
- Disabled state support
- All for free, with zero ARIA needed.

### ARIA Roles

ARIA roles define what an element *is*. They fall into several categories:

#### Landmark Roles

Landmark roles define the major regions of a page. Screen reader users can jump between
landmarks for efficient navigation.

| Role | HTML Equivalent | Purpose |
|------|-----------------|---------|
| `banner` | `<header>` (site-level) | Site header, logo, search |
| `navigation` | `<nav>` | Navigation links |
| `main` | `<main>` | Primary page content |
| `complementary` | `<aside>` | Supporting content |
| `contentinfo` | `<footer>` (site-level) | Footer, copyright, legal |
| `search` | `<search>` (HTML5.2) | Search functionality |
| `form` | `<form>` (with accessible name) | Form landmark |
| `region` | `<section>` (with accessible name) | Generic landmark |

> **Best practice:** Use native HTML elements (`<header>`, `<nav>`, `<main>`, `<aside>`,
> `<footer>`) rather than `<div role="banner">`. The semantic HTML provides the same landmark
> information with simpler, more maintainable code.

#### Widget Roles

Widget roles identify interactive components:

| Role | Description | Native Equivalent |
|------|-------------|-------------------|
| `button` | Clickable element that triggers an action | `<button>` |
| `link` | Navigation to another resource | `<a href>` |
| `checkbox` | Dual-state selection | `<input type="checkbox">` |
| `radio` | Single selection within a group | `<input type="radio">` |
| `textbox` | Text input field | `<input type="text">`, `<textarea>` |
| `combobox` | Combined input and popup list | -- |
| `listbox` | List of selectable options | `<select>` |
| `dialog` | Dialog or modal window | `<dialog>` |
| `alertdialog` | Dialog with urgent information | -- |
| `tab` | Tab in a tab list | -- |
| `tabpanel` | Content panel associated with a tab | -- |
| `tablist` | Container for tab elements | -- |
| `menu` | Menu of actions or functions | -- |
| `menuitem` | Item in a menu | -- |
| `slider` | Range input | `<input type="range">` |
| `progressbar` | Progress indicator | `<progress>` |
| `alert` | Urgent message | -- |
| `status` | Non-urgent status message | -- |
| `tooltip` | Popup with supplementary description | -- |
| `tree` | Hierarchical list | -- |
| `treeitem` | Item in a tree | -- |
| `grid` | Interactive data grid | -- |

#### Document Structure Roles

| Role | Purpose |
|------|---------|
| `presentation` / `none` | Removes element's semantics from accessibility tree |
| `heading` | Heading (use with `aria-level`) |
| `list` | List container |
| `listitem` | Item within a list |
| `img` | Image (use with `aria-label` for accessible name) |
| `math` | Mathematical expression |
| `note` | Supplementary content |
| `separator` | Visual divider (when not focusable) |

### ARIA States and Properties

States and properties provide dynamic information about elements. States change frequently
(e.g., expanded/collapsed); properties change less often (e.g., label).

| Attribute | Type | Purpose | Example |
|-----------|------|---------|---------|
| `aria-label` | Property | Provides an accessible name | `aria-label="Close dialog"` |
| `aria-labelledby` | Property | References element(s) that label this element | `aria-labelledby="section-title"` |
| `aria-describedby` | Property | References element(s) that describe this element | `aria-describedby="password-help"` |
| `aria-expanded` | State | Indicates if a collapsible section is open | `aria-expanded="false"` |
| `aria-hidden` | State | Hides element from accessibility tree | `aria-hidden="true"` |
| `aria-live` | Property | Defines a live region for dynamic updates | `aria-live="polite"` |
| `aria-selected` | State | Indicates selection state in tabs, listbox items | `aria-selected="true"` |
| `aria-checked` | State | Indicates checked state for checkboxes, switches | `aria-checked="mixed"` |
| `aria-disabled` | State | Indicates element is perceivable but not operable | `aria-disabled="true"` |
| `aria-current` | State | Indicates current item in a set | `aria-current="page"` |
| `aria-required` | Property | Indicates a required form field | `aria-required="true"` |
| `aria-invalid` | State | Indicates input validation state | `aria-invalid="true"` |
| `aria-controls` | Property | Identifies element(s) controlled by this element | `aria-controls="panel-1"` |
| `aria-owns` | Property | Identifies element(s) owned by this element (when DOM hierarchy differs from logical hierarchy) | `aria-owns="submenu-1"` |
| `aria-haspopup` | Property | Indicates a popup is available | `aria-haspopup="menu"` |
| `aria-busy` | State | Indicates a region is being updated | `aria-busy="true"` |

**`aria-hidden` vs `hidden` vs `.sr-only`:**

| Technique | Visual | Accessibility Tree | Use Case |
|-----------|--------|-------------------|----------|
| `hidden` attribute | Hidden | Removed | Content hidden from everyone |
| `display: none` | Hidden | Removed | Content hidden from everyone |
| `aria-hidden="true"` | **Visible** | Removed | Decorative icons, redundant text |
| `.sr-only` (visually hidden CSS) | Hidden | **Present** | Skip links, additional context for screen readers |

```css
/* Screen reader only: visually hidden but accessible */
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border-width: 0;
}
```

### Live Regions

Live regions allow screen readers to announce dynamic content changes without the user needing
to navigate to the changed content.

| Attribute | Values | Description |
|-----------|--------|-------------|
| `aria-live` | `off`, `polite`, `assertive` | Controls when the announcement happens |
| `aria-atomic` | `true`, `false` | Whether the entire region or just changed nodes are announced |
| `aria-relevant` | `additions`, `removals`, `text`, `all` | What types of changes are announced |

**`aria-live` values:**

- **`off`** (default): Changes are not announced.
- **`polite`**: Changes are announced when the user is idle. Use for non-urgent updates (search
  results count, saved confirmation, chat messages).
- **`assertive`**: Changes are announced immediately, interrupting current speech. Use sparingly
  -- only for time-sensitive alerts (session expiration, error messages).

```html
<!-- Search results count: polite because it is not urgent -->
<div aria-live="polite" aria-atomic="true">
  <span id="results-count">24 results found</span>
</div>

<!-- Error alert: assertive because user needs immediate notification -->
<div role="alert" aria-live="assertive">
  <!-- role="alert" implies aria-live="assertive" -->
  Payment failed. Please check your card details.
</div>

<!-- Chat messages: polite, only announce additions -->
<div aria-live="polite" aria-relevant="additions">
  <div class="message">Hello!</div>
  <!-- New messages added here will be announced -->
</div>
```

> **Important:** The live region element must exist in the DOM *before* the content changes.
> If you dynamically create a `<div aria-live="polite">` and immediately inject content, the
> screen reader may not detect the change. Add the live region container on page load, then
> update its content when needed.

---

## Common ARIA Patterns

The following patterns are based on the WAI-ARIA Authoring Practices Guide (APG). Each pattern
shows the required roles, states, properties, and keyboard interactions.

### Accessible Modal Dialog

```html
<!-- Trigger button -->
<button id="open-dialog" aria-haspopup="dialog">
  Edit Profile
</button>

<!-- Dialog -->
<div id="profile-dialog"
     role="dialog"
     aria-labelledby="dialog-title"
     aria-describedby="dialog-desc"
     aria-modal="true"
     tabindex="-1"
     hidden>

  <h2 id="dialog-title">Edit Profile</h2>
  <p id="dialog-desc">Update your display name and email address.</p>

  <form>
    <label for="display-name">Display name</label>
    <input type="text" id="display-name" autofocus />

    <label for="email">Email</label>
    <input type="email" id="email" />

    <div class="dialog-actions">
      <button type="button" id="cancel-dialog">Cancel</button>
      <button type="submit">Save changes</button>
    </div>
  </form>
</div>
```

**Keyboard requirements:**
- `Tab` / `Shift+Tab` -- cycle focus within the dialog (focus trap)
- `Escape` -- close the dialog and return focus to the trigger
- Focus moves to the first focusable element (or `autofocus` element) when dialog opens

```javascript
// Focus trap implementation
function trapFocus(dialogElement) {
  const focusableSelectors = [
    'a[href]', 'button:not([disabled])', 'input:not([disabled])',
    'select:not([disabled])', 'textarea:not([disabled])',
    '[tabindex]:not([tabindex="-1"])'
  ];

  const focusableElements = dialogElement.querySelectorAll(
    focusableSelectors.join(', ')
  );
  const firstFocusable = focusableElements[0];
  const lastFocusable = focusableElements[focusableElements.length - 1];

  dialogElement.addEventListener('keydown', (e) => {
    if (e.key === 'Tab') {
      if (e.shiftKey && document.activeElement === firstFocusable) {
        e.preventDefault();
        lastFocusable.focus();
      } else if (!e.shiftKey && document.activeElement === lastFocusable) {
        e.preventDefault();
        firstFocusable.focus();
      }
    }

    if (e.key === 'Escape') {
      closeDialog();
    }
  });
}
```

### Tab Interface

```html
<div class="tabs">
  <!-- Tab list -->
  <div role="tablist" aria-label="Project settings">
    <button role="tab"
            id="tab-general"
            aria-selected="true"
            aria-controls="panel-general"
            tabindex="0">
      General
    </button>
    <button role="tab"
            id="tab-members"
            aria-selected="false"
            aria-controls="panel-members"
            tabindex="-1">
      Members
    </button>
    <button role="tab"
            id="tab-billing"
            aria-selected="false"
            aria-controls="panel-billing"
            tabindex="-1">
      Billing
    </button>
  </div>

  <!-- Tab panels -->
  <div role="tabpanel"
       id="panel-general"
       aria-labelledby="tab-general"
       tabindex="0">
    <h3>General Settings</h3>
    <!-- Panel content -->
  </div>

  <div role="tabpanel"
       id="panel-members"
       aria-labelledby="tab-members"
       tabindex="0"
       hidden>
    <h3>Team Members</h3>
    <!-- Panel content -->
  </div>

  <div role="tabpanel"
       id="panel-billing"
       aria-labelledby="tab-billing"
       tabindex="0"
       hidden>
    <h3>Billing</h3>
    <!-- Panel content -->
  </div>
</div>
```

**Keyboard requirements:**
- `Left Arrow` / `Right Arrow` -- move between tabs (with `aria-selected` and `tabindex` updates)
- `Home` -- first tab
- `End` -- last tab
- `Tab` -- move from the active tab to the tab panel content

> **Key detail:** Only the active tab has `tabindex="0"`. Inactive tabs have `tabindex="-1"`.
> This means pressing `Tab` from the tab list moves focus to the panel, not the next tab. Arrow
> keys navigate between tabs. This is the "roving tabindex" pattern.

### Accordion

```html
<div class="accordion">
  <h3>
    <button aria-expanded="true" aria-controls="section1-content" id="section1-header">
      What is accessibility?
    </button>
  </h3>
  <div id="section1-content" role="region" aria-labelledby="section1-header">
    <p>Accessibility means designing products that people with disabilities can use...</p>
  </div>

  <h3>
    <button aria-expanded="false" aria-controls="section2-content" id="section2-header">
      Why does it matter?
    </button>
  </h3>
  <div id="section2-content" role="region" aria-labelledby="section2-header" hidden>
    <p>Over one billion people worldwide have some form of disability...</p>
  </div>

  <h3>
    <button aria-expanded="false" aria-controls="section3-content" id="section3-header">
      How do I get started?
    </button>
  </h3>
  <div id="section3-content" role="region" aria-labelledby="section3-header" hidden>
    <p>Start with semantic HTML and work your way up from there...</p>
  </div>
</div>
```

**Keyboard requirements:**
- `Enter` / `Space` -- toggle the accordion section
- `Arrow Down` / `Arrow Up` -- move focus between accordion headers (optional but recommended)
- `Home` -- first accordion header
- `End` -- last accordion header

### Dropdown Menu

```html
<div class="menu-container">
  <button id="menu-button"
          aria-haspopup="true"
          aria-expanded="false"
          aria-controls="action-menu">
    Actions
    <svg aria-hidden="true"><!-- chevron icon --></svg>
  </button>

  <ul id="action-menu"
      role="menu"
      aria-labelledby="menu-button"
      hidden>
    <li role="menuitem" tabindex="-1">Edit</li>
    <li role="menuitem" tabindex="-1">Duplicate</li>
    <li role="separator"></li>
    <li role="menuitem" tabindex="-1">Archive</li>
    <li role="menuitem" tabindex="-1">Delete</li>
  </ul>
</div>
```

**Keyboard requirements:**
- `Enter` / `Space` / `Down Arrow` -- open menu, focus first item
- `Up Arrow` -- open menu, focus last item
- `Arrow Down` / `Arrow Up` -- navigate between menu items
- `Enter` / `Space` -- activate focused menu item
- `Escape` -- close menu, return focus to trigger button
- `Home` -- first menu item
- `End` -- last menu item
- Type-ahead -- typing a character moves focus to the next item starting with that letter

### Combobox / Autocomplete

```html
<div class="combobox-container">
  <label for="city-input">City</label>
  <div class="combobox-wrapper">
    <input type="text"
           id="city-input"
           role="combobox"
           aria-expanded="false"
           aria-autocomplete="list"
           aria-controls="city-listbox"
           aria-activedescendant=""
           autocomplete="off" />

    <ul id="city-listbox"
        role="listbox"
        aria-label="Cities"
        hidden>
      <li id="city-1" role="option" aria-selected="false">Amsterdam</li>
      <li id="city-2" role="option" aria-selected="false">Berlin</li>
      <li id="city-3" role="option" aria-selected="false">Chicago</li>
      <li id="city-4" role="option" aria-selected="false">Dublin</li>
    </ul>
  </div>
</div>
```

**Keyboard requirements:**
- Typing filters the list and expands it (set `aria-expanded="true"`)
- `Down Arrow` -- open list if closed; move to next option if open
- `Up Arrow` -- move to previous option
- `Enter` -- select the focused option, close the list
- `Escape` -- close the list without selecting
- `aria-activedescendant` updates to the `id` of the visually focused option (this preserves
  text editing cursor position in the input)

```javascript
// aria-activedescendant pattern
const input = document.getElementById('city-input');
const listbox = document.getElementById('city-listbox');

input.addEventListener('keydown', (e) => {
  const options = listbox.querySelectorAll('[role="option"]');
  let currentIndex = [...options].findIndex(
    opt => opt.id === input.getAttribute('aria-activedescendant')
  );

  if (e.key === 'ArrowDown') {
    e.preventDefault();
    currentIndex = Math.min(currentIndex + 1, options.length - 1);
    const nextOption = options[currentIndex];
    input.setAttribute('aria-activedescendant', nextOption.id);
    nextOption.classList.add('focused');
  }

  if (e.key === 'ArrowUp') {
    e.preventDefault();
    currentIndex = Math.max(currentIndex - 1, 0);
    const prevOption = options[currentIndex];
    input.setAttribute('aria-activedescendant', prevOption.id);
    prevOption.classList.add('focused');
  }

  if (e.key === 'Enter' && currentIndex >= 0) {
    e.preventDefault();
    input.value = options[currentIndex].textContent;
    input.setAttribute('aria-expanded', 'false');
    listbox.hidden = true;
  }
});
```

### Toggle Button

```html
<!-- Simple toggle button -->
<button aria-pressed="false" id="dark-mode-toggle">
  <svg aria-hidden="true"><!-- moon icon --></svg>
  Dark mode
</button>

<!-- Switch (on/off) -->
<button role="switch" aria-checked="false" id="notifications-toggle">
  Notifications
</button>
```

```javascript
// Toggle button state management
const toggle = document.getElementById('dark-mode-toggle');

toggle.addEventListener('click', () => {
  const isPressed = toggle.getAttribute('aria-pressed') === 'true';
  toggle.setAttribute('aria-pressed', String(!isPressed));
  // Update visual state accordingly
  document.body.classList.toggle('dark-mode', !isPressed);
});

// Screen reader announces: "Dark mode, toggle button, not pressed"
// After click: "Dark mode, toggle button, pressed"
```

---

## ARIA Anti-Patterns

Understanding what *not* to do is as important as knowing the correct patterns.

### Common ARIA Mistakes

| Mistake | Why It Is Wrong | Correct Approach |
|---------|-----------------|------------------|
| Using `role="button"` on a `<div>` without keyboard handling | ARIA adds semantics, not behavior. The "button" will not respond to `Enter` or `Space`. | Use a native `<button>` element. |
| Adding `aria-label` to a non-interactive `<div>` | Most ARIA attributes only work on interactive elements or elements with landmark/widget roles. | Add a role or use a semantic element. |
| Using `aria-hidden="true"` on a focusable element | Creates a "ghost" element -- it receives focus but screen readers cannot see it. | Remove from tab order too (`tabindex="-1"`) or do not hide it. |
| Overriding native semantics: `<h2 role="button">` | The heading's semantic meaning is lost. Screen readers no longer treat it as a heading. | Nest a `<button>` inside the `<h2>`. |
| Using `role="presentation"` on a parent, expecting children to be hidden | `role="presentation"` only removes the element's own semantics, not its children's. `<table role="presentation">` removes table semantics but `<td>` children still exist. | Explicitly set children's roles if needed, or restructure HTML. |
| Duplicate ARIA: `<nav role="navigation">` | `<nav>` already has the `navigation` role. The redundancy is harmless but indicates a misunderstanding. | Use `<nav>` without `role`. |
| Using `aria-live` on too many elements | Causes a barrage of announcements that overwhelm screen reader users. | Use live regions sparingly, only for content that truly needs immediate announcement. |
| Using `aria-disabled="true"` without preventing interaction | Unlike the native `disabled` attribute, `aria-disabled` does not prevent clicks or form submission. | Add `aria-disabled="true"` *and* prevent the action via JavaScript, or use native `disabled`. |

### The "Div Soup" Problem

```html
<!-- Anti-pattern: everything is a div with ARIA bolted on -->
<div role="navigation" aria-label="Main">
  <div role="list">
    <div role="listitem">
      <div role="link" tabindex="0" onclick="navigate('/home')">Home</div>
    </div>
    <div role="listitem">
      <div role="link" tabindex="0" onclick="navigate('/about')">About</div>
    </div>
  </div>
</div>

<!-- Correct: semantic HTML, zero ARIA needed -->
<nav aria-label="Main">
  <ul>
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About</a></li>
  </ul>
</nav>
```

The semantic version is shorter, more maintainable, works without JavaScript, supports right-
click and middle-click, communicates link destination in the status bar, and is automatically
accessible without any ARIA attributes.

---

## Accessibility Testing

Automated tools catch approximately **30-40%** of accessibility issues. The remaining issues --
logical reading order, meaningful alt text, usable keyboard interactions, understandable error
messages -- require manual testing and human judgment.

```mermaid
flowchart TD
    A["Accessibility<br/>Testing Strategy"]
    style A fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    B["Automated<br/>Testing"]
    C["Manual<br/>Testing"]
    D["User<br/>Testing"]

    style B fill:#7cc8d2,stroke:#333,color:#fff
    style C fill:#7cc8d2,stroke:#333,color:#fff
    style D fill:#7cc8d2,stroke:#333,color:#fff

    A --> B
    A --> C
    A --> D

    B1["CI/CD Integration<br/>(axe, pa11y)"]
    B2["Linting<br/>(eslint-plugin-jsx-a11y)"]
    B3["Browser Extensions<br/>(WAVE, axe DevTools)"]
    B4["Lighthouse<br/>Audits"]

    B --> B1
    B --> B2
    B --> B3
    B --> B4

    C1["Keyboard<br/>Navigation"]
    C2["Screen Reader<br/>Testing"]
    C3["Zoom &<br/>Reflow"]
    C4["Color &<br/>Contrast"]

    C --> C1
    C --> C2
    C --> C3
    C --> C4

    D1["Users with<br/>Disabilities"]
    D2["Diverse Age<br/>Groups"]
    D3["Diverse<br/>Devices"]

    D --> D1
    D --> D2
    D --> D3

    B -.->|"Catches ~30-40%<br/>of issues"| E["Accessible<br/>Product"]
    C -.->|"Catches ~50-60%<br/>more issues"| E
    D -.->|"Validates<br/>real-world usability"| E

    style E fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold
```

### Automated Testing Tools

| Tool | Type | Best For |
|------|------|----------|
| **[axe-core](https://github.com/dequelabs/axe-core)** | JavaScript library | CI/CD integration, unit/integration tests. Open source, zero false positives policy. |
| **[axe DevTools](https://www.deque.com/axe/devtools/)** | Browser extension | Interactive debugging in Chrome/Firefox DevTools. |
| **[WAVE](https://wave.webaim.org/)** | Browser extension / web service | Visual overlay showing accessibility issues in context. |
| **[Lighthouse](https://developer.chrome.com/docs/lighthouse/)** | Built into Chrome DevTools | Quick audits combining performance, SEO, and accessibility. |
| **[eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y)** | ESLint plugin | Catch accessibility issues in JSX at development time. |
| **[pa11y](https://pa11y.org/)** | CLI / Node.js | Automated accessibility testing in CI pipelines. |
| **[jest-axe](https://github.com/nickcolley/jest-axe)** | Jest matcher | Accessibility assertions in component tests. |
| **[Storybook a11y addon](https://storybook.js.org/addons/@storybook/addon-a11y)** | Storybook plugin | Accessibility checks within component development environment. |

**Example: axe-core in a test suite**

```javascript
// Using jest-axe in a React testing environment
import { render } from '@testing-library/react';
import { axe, toHaveNoViolations } from 'jest-axe';

expect.extend(toHaveNoViolations);

describe('LoginForm', () => {
  it('should have no accessibility violations', async () => {
    const { container } = render(<LoginForm />);
    const results = await axe(container);
    expect(results).toHaveNoViolations();
  });
});
```

**Example: pa11y in CI/CD**

```bash
# Run pa11y against a URL
npx pa11y https://example.com --standard WCAG2AA --reporter cli

# Run pa11y against multiple URLs with a config file
npx pa11y-ci --config .pa11yci.json
```

```json
// .pa11yci.json
{
  "defaults": {
    "standard": "WCAG2AA",
    "timeout": 10000,
    "wait": 2000
  },
  "urls": [
    "http://localhost:3000/",
    "http://localhost:3000/login",
    "http://localhost:3000/dashboard",
    "http://localhost:3000/settings"
  ]
}
```

### Manual Testing Checklist

Use this checklist to supplement automated testing. These are things no tool can reliably catch.

#### Keyboard Testing

- [ ] Can you reach every interactive element using `Tab` alone?
- [ ] Is the focus order logical and matches the visual layout?
- [ ] Is the focus indicator clearly visible on every focused element?
- [ ] Can you activate all buttons and links with `Enter`?
- [ ] Can you toggle checkboxes and buttons with `Space`?
- [ ] Can you navigate within menus, tabs, and comboboxes with arrow keys?
- [ ] Can you close modals, menus, and tooltips with `Escape`?
- [ ] Are there any keyboard traps (focus gets stuck somewhere)?
- [ ] Does focus return to a logical element after closing dialogs?
- [ ] Is there a skip navigation link that works?

#### Screen Reader Testing

- [ ] Are all images announced with appropriate alt text?
- [ ] Are form fields associated with their labels?
- [ ] Are error messages announced when they appear?
- [ ] Do headings form a logical hierarchy (no skipped levels)?
- [ ] Are landmark regions present and correctly labeled?
- [ ] Do dynamic content updates (toasts, notifications) get announced?
- [ ] Are decorative elements hidden from screen readers?
- [ ] Do custom components announce their role, state, and value?

#### Zoom and Reflow

- [ ] Does the page remain usable at 200% browser zoom?
- [ ] Does content reflow to a single column at 320px width?
- [ ] Is there no horizontal scrolling at 400% zoom?
- [ ] Does text spacing remain acceptable when overridden?

#### Color and Contrast

- [ ] Do all text colors meet AA contrast ratios (4.5:1)?
- [ ] Do all UI components meet 3:1 non-text contrast?
- [ ] Is color never the sole means of conveying information?
- [ ] Is the interface usable in high-contrast mode?
- [ ] Is the interface understandable when viewed in grayscale?

### Screen Reader Testing

Screen readers are the most important assistive technology to test with. Each platform has its
dominant screen reader:

| Screen Reader | Platform | Browser Pairing | Market Share |
|---------------|----------|-----------------|--------------|
| **VoiceOver** | macOS / iOS | Safari | ~30% (desktop), ~70% (mobile) |
| **NVDA** | Windows | Chrome, Firefox | ~30% |
| **JAWS** | Windows | Chrome | ~30% |
| **TalkBack** | Android | Chrome | Majority on Android |
| **Narrator** | Windows | Edge | Growing |

**Essential VoiceOver commands (macOS):**

| Action | Shortcut |
|--------|----------|
| Turn on/off | `Cmd + F5` |
| Next element | `VO + Right Arrow` (VO = `Ctrl + Option`) |
| Previous element | `VO + Left Arrow` |
| Activate element | `VO + Space` |
| Read from cursor | `VO + A` |
| Open rotor | `VO + U` |
| Navigate by headings | `VO + Cmd + H` |

**Essential NVDA commands (Windows):**

| Action | Shortcut |
|--------|----------|
| Turn on/off | `Ctrl + Alt + N` |
| Next element | `Down Arrow` (browse mode) |
| Activate element | `Enter` |
| Toggle browse/focus mode | `NVDA + Space` |
| List headings | `NVDA + F7` |
| Navigate by heading level | `1` through `6` |
| Navigate by landmark | `D` |

**Testing workflow:**

1. Turn on the screen reader. Close your eyes or turn off the monitor.
2. Navigate to the page using only the keyboard.
3. Can you understand the page structure from headings alone?
4. Can you complete the primary task (fill out a form, make a purchase)?
5. Are dynamic changes (error messages, loading states, success confirmations) announced?
6. Turn the monitor back on. Does the visual focus indicator match the screen reader's position?

### Browser DevTools Accessibility Features

Modern browsers include built-in accessibility inspection tools:

**Chrome DevTools:**
- **Accessibility pane** (Elements panel): Shows the accessibility tree, computed accessible
  name, role, and ARIA attributes.
- **CSS Overview**: Highlights low-contrast text.
- **Lighthouse audit**: Built-in accessibility scoring.
- **Rendering tab**: Emulate vision deficiencies (protanopia, deuteranopia, tritanopia,
  achromatopsia, blurred vision).
- **`Ctrl+Shift+P` > "Show Accessibility Tree"**: Full page accessibility tree.

**Firefox DevTools:**
- **Accessibility Inspector**: Shows the full accessibility tree with role, name, value, and
  state for every element.
- **Check for issues**: Automated checks for contrast, keyboard, and text labels.
- **Tabbing order**: Visual overlay showing the tab order of the page.
- **Simulate color vision deficiencies**: Built-in color blindness simulation.

**Safari DevTools:**
- **Accessibility Inspector** (Elements tab): Shows accessibility tree node details.
- Integrates with VoiceOver for live testing.

---

## Key Takeaways

1. **WCAG is organized around POUR** -- Perceivable, Operable, Understandable, Robust. Level AA
   is the industry standard and legal baseline.

2. **Color contrast is the most commonly failed criterion.** Use 4.5:1 for normal text, 3:1 for
   large text (AA), and 3:1 for non-text UI components. Always verify with a contrast checker.

3. **Keyboard accessibility is non-negotiable.** Every interactive element must be reachable,
   operable, and escapable via keyboard. Test without a mouse.

4. **The first rule of ARIA is: do not use ARIA if native HTML will do the job.** Native
   elements provide keyboard behavior, focus management, and semantics for free.

5. **ARIA adds semantics, not behavior.** If you use `role="button"` on a `<div>`, you must
   also add keyboard event listeners, focus management, and click handling yourself.

6. **Live regions must exist in the DOM before content changes.** Use `aria-live="polite"` for
   non-urgent updates and `aria-live="assertive"` only for critical alerts.

7. **Automated tools catch only 30-40% of accessibility issues.** Supplement with manual
   keyboard testing, screen reader testing, and zoom/reflow verification.

8. **Focus management is critical for SPAs and dynamic content.** When content changes, manage
   focus explicitly -- restore it to triggers after dialogs close, move it to new content after
   navigation.

9. **Respect user preferences.** Honor `prefers-reduced-motion`, `prefers-color-scheme`,
   `prefers-contrast`, and browser font size settings.

10. **Test with real assistive technologies.** VoiceOver on Mac, NVDA on Windows, and TalkBack
    on Android are free. There is no substitute for hearing your interface read aloud.

---

## References

- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) -- W3C Recommendation, the current definitive standard.
- [WAI-ARIA 1.2 Specification](https://www.w3.org/TR/wai-aria-1.2/) -- The full ARIA specification.
- [WAI-ARIA Authoring Practices Guide (APG)](https://www.w3.org/WAI/ARIA/apg/) -- Patterns and examples for building accessible widgets.
- [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) -- Detailed explanations and examples for each success criterion.
- [WebAIM: Web Accessibility In Mind](https://webaim.org/) -- Practical resources, training, and the annual screen reader survey.
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) -- Tool for checking color contrast ratios.
- [WebAIM Million Report](https://webaim.org/projects/million/) -- Annual analysis of accessibility across the top 1 million home pages.
- [Deque University](https://dequeuniversity.com/) -- Comprehensive accessibility training and certification.
- [The A11Y Project](https://www.a11yproject.com/) -- Community-driven accessibility resources and checklist.
- [MDN: ARIA](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA) -- Mozilla Developer Network ARIA documentation.
- [Inclusive Components](https://inclusive-components.design/) by Heydon Pickering -- Accessible component patterns with detailed explanations.
- [axe-core GitHub Repository](https://github.com/dequelabs/axe-core) -- The accessibility testing engine used by axe DevTools, Lighthouse, and many other tools.
- [eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) -- Static AST checker for accessibility rules on JSX elements.
- [pa11y](https://pa11y.org/) -- Automated accessibility testing tool.
- [WCAG 2.2 What's New](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/) -- Summary of new success criteria in WCAG 2.2.
- [Using ARIA](https://www.w3.org/TR/using-aria/) -- W3C practical guide to using ARIA, including the five rules of ARIA.
- [Screen Reader User Survey by WebAIM](https://webaim.org/projects/screenreadersurvey10/) -- Data on screen reader usage patterns and preferences.
