# Layout & Spacing

> **TL;DR** — Layout is how you arrange elements on a page; spacing is the empty space between and around them. Together, they control visual hierarchy, readability, and the overall feeling of an interface. This page covers grid systems (column, modular, baseline), the 8-point grid, visual hierarchy techniques, consistent spacing scales, whitespace strategy, alignment (optical vs. mathematical), responsive layout patterns, and composition principles. The single most important takeaway: spacing is not the absence of design — it is the design.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [1. Grid Systems](#1-grid-systems)
  - [1.1 Column Grids](#11-column-grids)
  - [1.2 Modular Grids](#12-modular-grids)
  - [1.3 Baseline Grids](#13-baseline-grids)
  - [1.4 The 12-Column Grid](#14-the-12-column-grid)
  - [1.5 CSS Grid vs. Flexbox](#15-css-grid-vs-flexbox)
- [2. The 8-Point Grid](#2-the-8-point-grid)
  - [2.1 Why 8px](#21-why-8px)
  - [2.2 How to Apply It](#22-how-to-apply-it)
  - [2.3 Sub-Grids: 4px for Small Elements](#23-sub-grids-4px-for-small-elements)
  - [2.4 Material Design's 4dp Grid](#24-material-designs-4dp-grid)
- [3. Visual Hierarchy](#3-visual-hierarchy)
  - [3.1 The Tools of Hierarchy](#31-the-tools-of-hierarchy)
  - [3.2 Creating a Hierarchy Map](#32-creating-a-hierarchy-map)
- [4. Spacing Systems](#4-spacing-systems)
  - [4.1 Consistent Spacing Scales](#41-consistent-spacing-scales)
  - [4.2 Tailwind's Spacing Scale](#42-tailwinds-spacing-scale)
  - [4.3 Spacing Tokens in Practice](#43-spacing-tokens-in-practice)
- [5. Whitespace](#5-whitespace)
  - [5.1 Macro vs. Micro Whitespace](#51-macro-vs-micro-whitespace)
  - [5.2 Active vs. Passive Whitespace](#52-active-vs-passive-whitespace)
  - [5.3 How Whitespace Creates Grouping](#53-how-whitespace-creates-grouping)
- [6. Alignment](#6-alignment)
  - [6.1 Text Alignment](#61-text-alignment)
  - [6.2 Optical vs. Mathematical Alignment](#62-optical-vs-mathematical-alignment)
- [7. Responsive Layout](#7-responsive-layout)
  - [7.1 Breakpoints](#71-breakpoints)
  - [7.2 Fluid Grids](#72-fluid-grids)
  - [7.3 Container Queries](#73-container-queries)
  - [7.4 Responsive Patterns](#74-responsive-patterns)
- [8. Composition Principles](#8-composition-principles)
  - [8.1 Rule of Thirds](#81-rule-of-thirds)
  - [8.2 Golden Ratio in Layout](#82-golden-ratio-in-layout)
  - [8.3 Visual Weight](#83-visual-weight)
  - [8.4 Balance: Symmetrical vs. Asymmetrical](#84-balance-symmetrical-vs-asymmetrical)
  - [8.5 Focal Points](#85-focal-points)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Users never consciously notice layout and spacing — they notice when it is *wrong*. Inconsistent spacing makes an interface feel "off" without the user being able to articulate why. Poor hierarchy means users cannot find the important information. Missing grid structure makes elements feel scattered and untrustworthy. Layout and spacing are the invisible skeleton of every great interface.

Research from the Nielsen Norman Group consistently shows that users form first impressions of a website's credibility in about 50 milliseconds, and those impressions are dominated by visual design — not content. Layout and spacing are the largest contributors to that immediate perception of quality.

```mermaid
graph LR
    LS[Layout & Spacing]
    LS --> Structure["Structure — Where elements go"]
    LS --> Hierarchy["Hierarchy — What users see first"]
    LS --> Rhythm["Rhythm — Consistent patterns"]
    LS --> Breathing["Breathing Room — Space to think"]

    Structure --> Trust[User Trust & Credibility]
    Hierarchy --> Trust
    Rhythm --> Trust
    Breathing --> Trust

    style LS fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style Structure fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Hierarchy fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Rhythm fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Breathing fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Trust fill:#4a90d9,stroke:#2c5f8a,color:#fff
```

---

## 1. Grid Systems

Grids are invisible frameworks that organize content into consistent, predictable structures. They are the most fundamental layout tool.

### 1.1 Column Grids

A column grid divides the page into vertical columns with gutters (gaps) between them. Content spans one or more columns.

```mermaid
graph TB
    subgraph "12-Column Grid Anatomy"
        M1["Margin"] --- C1["Col 1"] --- G1["Gutter"] --- C2["Col 2"] --- G2["Gutter"] --- C3["Col 3"] --- G3["..."] --- C12["Col 12"] --- M2["Margin"]
    end

    style M1 fill:#f5f5f5,stroke:#ddd,color:#333
    style M2 fill:#f5f5f5,stroke:#ddd,color:#333
    style C1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C12 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style G1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style G2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style G3 fill:#a3cdf7,stroke:#7ab0e0,color:#333
```

**Key terms:**

| Term | Definition |
|---|---|
| **Column** | A vertical division of the layout. Content aligns to column edges. |
| **Gutter** | The space between columns. Typically 16px, 24px, or 32px. |
| **Margin** | The space between the grid and the edge of the viewport or container. |
| **Span** | The number of columns an element occupies. A "span 6" element takes half of a 12-column grid. |

### 1.2 Modular Grids

A modular grid adds horizontal divisions to the column grid, creating a matrix of rectangular modules. Each module is the same size.

| Grid Type | Divisions | Best For |
|---|---|---|
| **Column grid** | Vertical only | Most web layouts, text-heavy pages |
| **Modular grid** | Vertical + horizontal | Image galleries, dashboards, data-dense layouts, newspapers |
| **Manuscript grid** | Single column | Long-form articles, reading experiences |
| **Hierarchical grid** | No strict columns — organic zones | Creative layouts, portfolios, magazines |

### 1.3 Baseline Grids

A baseline grid aligns text across columns to the same horizontal lines, creating vertical rhythm. The baseline grid increment is typically equal to the body text's `line-height`.

**How it works:** If your body text is 16px with `line-height: 1.5`, the baseline increment is 24px. All elements — headings, images, cards — should have heights and margins that are multiples of 24px, so that text across adjacent columns lines up on the same baselines.

| Element | Example Height | Baseline Calculation |
|---|---|---|
| Body text line | 24px | 16px * 1.5 = 24px (1 baseline unit) |
| Heading (32px, line-height 1.25) | 40px | Round to 48px (2 baseline units) |
| Image | 240px | 10 baseline units |
| Card padding (top + bottom) | 48px | 2 baseline units |

> **In practice:** Strict baseline grids are hard to maintain in responsive web design. Most teams use a simplified version: consistent spacing values that are multiples of 4px or 8px, which approximates baseline rhythm without the rigidity.

### 1.4 The 12-Column Grid

The 12-column grid is the most widely used column system in web design because 12 divides evenly by 1, 2, 3, 4, 6, and 12 — giving maximum flexibility.

| Layout | Columns Used | Fraction |
|---|---|---|
| Full width | 12 of 12 | 100% |
| Two equal halves | 6 + 6 | 50% + 50% |
| Three equal thirds | 4 + 4 + 4 | 33.3% each |
| Four equal quarters | 3 + 3 + 3 + 3 | 25% each |
| Sidebar + content | 3 + 9 | 25% + 75% |
| Narrow sidebar + content | 2 + 10 | 16.7% + 83.3% |
| Content + sidebar + sidebar | 3 + 6 + 3 | 25% + 50% + 25% |
| Two-thirds + one-third | 8 + 4 | 66.7% + 33.3% |

```mermaid
graph TB
    subgraph "Common 12-Column Layouts"
        L1["Full Width: 12"]
        L2["Halves: 6 | 6"]
        L3["Thirds: 4 | 4 | 4"]
        L4["Sidebar: 3 | 9"]
        L5["Holy Grail: 3 | 6 | 3"]
    end

    style L1 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style L2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L5 fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

### 1.5 CSS Grid vs. Flexbox

CSS Grid and Flexbox are complementary layout tools, not competitors. They excel at different problems.

| Feature | CSS Grid | Flexbox |
|---|---|---|
| **Dimensionality** | Two-dimensional (rows AND columns) | One-dimensional (row OR column) |
| **Layout direction** | Defined by the grid template | Defined by flex-direction |
| **Item sizing** | Explicit — you define column/row sizes | Content-driven — items grow/shrink based on content |
| **Alignment** | Both axes simultaneously | One axis at a time (main + cross) |
| **Overlap** | Items can overlap via grid-area | Items cannot overlap |
| **Best for** | Page-level layout, card grids, dashboard panels, complex 2D arrangements | Navigation bars, button groups, centering, distributing items in a row |
| **Content vs. layout** | Layout-driven: you define the grid, content fills it | Content-driven: content defines the shape |

```mermaid
graph TB
    Decision["Which layout tool?"]
    Decision --> Q1{"Need 2D control?<br>Rows AND columns?"}
    Q1 -->|Yes| Grid["Use CSS Grid"]
    Q1 -->|No| Q2{"Items in a single line?<br>Row OR column?"}
    Q2 -->|Yes| Flex["Use Flexbox"]
    Q2 -->|No| Both["Use Grid for structure,<br>Flexbox for components within"]

    style Decision fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style Q1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Q2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Grid fill:#98c379,stroke:#6fa34e,color:#fff
    style Flex fill:#98c379,stroke:#6fa34e,color:#fff
    style Both fill:#f39c12,stroke:#c87f0a,color:#fff
```

**Common pattern:** Use CSS Grid for the overall page layout (sidebar + main + aside) and Flexbox for components within those regions (navigation items, button groups, card content).

```css
/* Grid for page layout */
.page {
  display: grid;
  grid-template-columns: 240px 1fr 300px;
  grid-template-rows: auto 1fr auto;
  gap: 24px;
  min-height: 100vh;
}

/* Flexbox for navigation items */
.nav {
  display: flex;
  align-items: center;
  gap: 16px;
}

/* Flexbox for card content */
.card {
  display: flex;
  flex-direction: column;
  gap: 12px;
}
```

---

## 2. The 8-Point Grid

The 8-point grid is a spacing system where all dimensions, padding, margins, and sizes are multiples of 8px. It is the most widely adopted spacing convention in modern UI design.

### 2.1 Why 8px

| Reason | Explanation |
|---|---|
| **Mathematical friendliness** | 8 divides cleanly by 2 and 4, giving you sub-values (4px, 2px) for fine adjustments without leaving the system. |
| **Screen density alignment** | Most screen resolutions are divisible by 8. An 8px grid renders crisply on 1x, 1.5x, 2x, and 3x displays without subpixel rendering. |
| **Industry standard** | Google Material Design, Apple Human Interface Guidelines, and most major design systems use 8px (or 4px) as their base unit. |
| **Reduces decision fatigue** | Instead of choosing from infinite spacing options, you choose from a small set of predetermined values. |
| **Visual consistency** | All spacing relationships are proportional, creating a harmonious rhythm across the entire interface. |

### 2.2 How to Apply It

Every spatial value in your design should be a multiple of 8:

| Property | 8px Grid Values |
|---|---|
| **Padding** | 8, 16, 24, 32, 40, 48, 56, 64 |
| **Margin** | 8, 16, 24, 32, 40, 48, 56, 64 |
| **Gap** | 8, 16, 24, 32 |
| **Component height** | 32 (small), 40 (medium), 48 (large), 56 (xl) |
| **Icon size** | 16, 24, 32, 48 |
| **Border radius** | 4, 8, 12, 16 (these can use 4px sub-grid) |
| **Section spacing** | 48, 64, 80, 96, 128 |

```mermaid
graph LR
    subgraph "8-Point Grid Scale"
        V1["8px"]
        V2["16px"]
        V3["24px"]
        V4["32px"]
        V5["40px"]
        V6["48px"]
        V7["56px"]
        V8["64px"]
    end

    V1 --> V2 --> V3 --> V4 --> V5 --> V6 --> V7 --> V8

    style V1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style V2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style V3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style V4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style V5 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style V6 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style V7 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style V8 fill:#4a90d9,stroke:#2c5f8a,color:#fff
```

### 2.3 Sub-Grids: 4px for Small Elements

Some elements are too small for 8px increments. For these, use a **4px sub-grid**:

| Use Case | Values | Why 4px |
|---|---|---|
| **Icon padding** | 4px, 8px | Icons need tighter spacing than text |
| **Border radius** | 2px, 4px, 6px, 8px | Small radii need fine control |
| **Badge/tag padding** | 4px horizontal, 2px vertical | Compact elements need sub-8 spacing |
| **Input internal spacing** | 4px, 8px, 12px | Text fields need precise padding |
| **Divider spacing** | 4px | Tight separation between list items |

> **Rule:** Use the 8px grid for all major spacing (margins, padding, gaps between sections). Drop to the 4px sub-grid only for internal component spacing where 8px is too coarse.

### 2.4 Material Design's 4dp Grid

Google's Material Design uses a 4dp (density-independent pixel) base grid with an 8dp layout grid:

| Grid | Increment | Usage |
|---|---|---|
| **4dp grid** | 4dp | Component internal dimensions — icon padding, typography, small spacing |
| **8dp grid** | 8dp | Layout dimensions — margins, padding between components, column widths |

Material Design uses `dp` (density-independent pixels) instead of `px` to account for varying screen densities. On the web, 1dp = 1px at standard density (1x), 2px at 2x (retina), and 3px at 3x (iPhone Pro Max).

The practical difference between Material's approach and a pure 8px grid is minimal. Material simply formalizes the 4px sub-grid that most teams naturally adopt.

---

## 3. Visual Hierarchy

Visual hierarchy is the arrangement of elements so that users naturally perceive them in the correct order of importance. It is how you answer the question: "What should the user see first, second, and third?"

### 3.1 The Tools of Hierarchy

You create hierarchy by manipulating contrast — making important elements stand out and less important elements recede.

| Tool | How It Creates Hierarchy | Example |
|---|---|---|
| **Size** | Larger elements attract attention first | H1 at 48px vs. body at 16px |
| **Color** | Saturated or high-contrast colors pop; muted colors recede | Blue CTA button on a gray page |
| **Contrast** | High contrast (dark on light, or reverse) draws the eye | Black headline on white vs. gray caption |
| **Position** | Top-left (in LTR languages) is read first. Above the fold is seen first. | Page title at the top, footer at the bottom |
| **Whitespace** | Isolation makes an element prominent. Crowding makes it feel secondary. | A hero section with generous padding |
| **Typography weight** | Bold text is read before regular weight text | Bold label vs. regular value in a form |
| **Depth** | Elevated elements (shadows, overlays) appear closer and more important | Modal dialog floating above the page |
| **Motion** | Animated elements draw attention (use sparingly) | Subtle pulse on a notification badge |

```mermaid
graph TB
    VH[Visual Hierarchy Tools]
    VH --> Size["Size — Larger = more important"]
    VH --> Color["Color — Saturated = attention"]
    VH --> Contrast["Contrast — Dark on light = prominence"]
    VH --> Position["Position — Top-left = first read"]
    VH --> Space["Whitespace — Isolation = importance"]
    VH --> Weight["Typography — Bold = emphasis"]
    VH --> Depth["Depth — Elevation = closeness"]
    VH --> Motion["Motion — Animation = attention (use sparingly)"]

    style VH fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style Size fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Color fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Contrast fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Position fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Space fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Weight fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Depth fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Motion fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

### 3.2 Creating a Hierarchy Map

Before designing a page, list every element and assign it a priority level:

| Priority | Elements | Treatment |
|---|---|---|
| **Level 1 — Primary** | Page title, primary CTA, hero image | Largest size, boldest weight, most contrast, most whitespace |
| **Level 2 — Secondary** | Section headings, key stats, navigation | Smaller than L1 but still prominent. Secondary color or weight. |
| **Level 3 — Tertiary** | Body text, descriptions, supporting content | Default size and weight. Neutral color. |
| **Level 4 — Quaternary** | Captions, metadata, timestamps, helper text | Smaller size, lighter color, less contrast |
| **Level 5 — Background** | Borders, dividers, background patterns | Subtle, low-contrast, should not attract attention |

> **The squint test:** Squint at your design until you can barely see the details. The elements that are still visible are your Level 1 and Level 2 items. If nothing stands out, your hierarchy is too flat. If everything stands out, everything is competing.

---

## 4. Spacing Systems

A spacing system is a predefined set of values used for all margins, paddings, and gaps throughout an application. It replaces arbitrary pixel values with a consistent vocabulary.

### 4.1 Consistent Spacing Scales

The most common approach is a geometric scale based on multiples of a base unit:

| Token | Value | Common Use Cases |
|---|---|---|
| `space-0` | 0px | No spacing (reset) |
| `space-0.5` | 2px | Hairline gaps, minor optical adjustments |
| `space-1` | 4px | Tight spacing — between icon and label, badge padding |
| `space-2` | 8px | Compact spacing — between list items, input padding |
| `space-3` | 12px | Default small gap — between related elements |
| `space-4` | 16px | Standard spacing — paragraph gaps, card padding |
| `space-5` | 20px | Slightly generous padding |
| `space-6` | 24px | Section padding, medium gaps |
| `space-8` | 32px | Large gaps between groups |
| `space-10` | 40px | Section margins |
| `space-12` | 48px | Major section spacing |
| `space-16` | 64px | Page-level section separation |
| `space-20` | 80px | Hero section padding |
| `space-24` | 96px | Large page sections |
| `space-32` | 128px | Maximum section spacing |

### 4.2 Tailwind's Spacing Scale

Tailwind CSS uses a spacing scale where each step is 4px (0.25rem). This is the most widely adopted spacing scale in modern web development:

| Tailwind Class | Value | Usage Example |
|---|---|---|
| `p-0` | 0px | Reset |
| `p-0.5` | 2px | Fine adjustment |
| `p-1` | 4px | Tight padding |
| `p-2` | 8px | Compact padding |
| `p-3` | 12px | Small padding |
| `p-4` | 16px | Default padding |
| `p-5` | 20px | Medium padding |
| `p-6` | 24px | Comfortable padding |
| `p-8` | 32px | Large padding |
| `p-10` | 40px | Generous padding |
| `p-12` | 48px | Section padding |
| `p-16` | 64px | Major section |
| `p-20` | 80px | Hero padding |
| `p-24` | 96px | Page section |

> **Note:** Tailwind's scale is based on 4px increments (the sub-grid), not 8px. Values like `p-3` (12px) fall outside a strict 8px grid but provide useful flexibility. This is a pragmatic compromise that works well in practice.

### 4.3 Spacing Tokens in Practice

Using design tokens for spacing ensures consistency across design tools and code:

```css
:root {
  --space-1:  4px;   /* 0.25rem */
  --space-2:  8px;   /* 0.5rem  */
  --space-3:  12px;  /* 0.75rem */
  --space-4:  16px;  /* 1rem    */
  --space-6:  24px;  /* 1.5rem  */
  --space-8:  32px;  /* 2rem    */
  --space-10: 40px;  /* 2.5rem  */
  --space-12: 48px;  /* 3rem    */
  --space-16: 64px;  /* 4rem    */
  --space-20: 80px;  /* 5rem    */
  --space-24: 96px;  /* 6rem    */
}

/* Usage */
.card {
  padding: var(--space-6);       /* 24px */
  gap: var(--space-4);           /* 16px */
  margin-bottom: var(--space-8); /* 32px */
}

.card-header {
  padding-bottom: var(--space-3); /* 12px */
  border-bottom: 1px solid var(--color-border);
}
```

### Spacing Relationships

The key insight about spacing is that **the amount of space between elements communicates their relationship**. This is Gestalt's law of proximity applied systematically:

| Relationship | Spacing | Example |
|---|---|---|
| **Tightly related** | 4--8px | Icon and its label, avatar and username |
| **Related within a group** | 8--16px | Form fields within a section, list items |
| **Group separation** | 24--32px | Between form sections, between card groups |
| **Section separation** | 48--64px | Between major page sections |
| **Page-level separation** | 80--128px | Between hero and content, between footer and body |

```mermaid
graph TB
    subgraph "Spacing Communicates Relationship"
        T["Tight: 4-8px — 'These belong together'"]
        R["Related: 8-16px — 'Same group'"]
        G["Group: 24-32px — 'Different groups'"]
        S["Section: 48-64px — 'Different topics'"]
        P["Page: 80-128px — 'Different zones'"]
    end

    T --> R --> G --> S --> P

    style T fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style R fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style G fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style P fill:#a3cdf7,stroke:#7ab0e0,color:#333
```

---

## 5. Whitespace

Whitespace (also called negative space) is the empty space in a design. It is not blank space waiting to be filled — it is a deliberate design element with specific functions.

### 5.1 Macro vs. Micro Whitespace

| Type | Scale | Examples | Purpose |
|---|---|---|---|
| **Macro whitespace** | Large areas between major elements | Margins around the page, padding within sections, space between content blocks | Creates breathing room, separates sections, establishes page structure |
| **Micro whitespace** | Small spaces within and between elements | Line height, letter spacing, padding inside buttons, space between icon and label | Ensures legibility, creates visual rhythm within components |

### 5.2 Active vs. Passive Whitespace

| Type | Definition | Example |
|---|---|---|
| **Active whitespace** | Intentionally added to improve structure, focus, or aesthetics | Extra padding around a hero CTA to draw attention. Wide margins on a reading page. |
| **Passive whitespace** | Naturally occurring space created by element arrangement | The space between lines of text (line-height). The gap between list items. |

Active whitespace is the hallmark of premium design. Budget sites and dashboards cram elements together; premium products use generous whitespace to create focus and elegance.

### 5.3 How Whitespace Creates Grouping

Whitespace is the primary mechanism for Gestalt's Law of Proximity: items that are close together are perceived as a group.

```mermaid
graph TB
    subgraph "Without Strategic Whitespace"
        A1["Name: John"]
        A2["Email: john@example.com"]
        A3["Billing Address"]
        A4["123 Main St"]
        A5["Payment Method"]
        A6["Visa ending 4242"]
    end

    subgraph "With Strategic Whitespace"
        B1["Name: John"]
        B2["Email: john@example.com"]
        B3[" "]
        B4["Billing Address"]
        B5["123 Main St"]
        B6[" "]
        B7["Payment Method"]
        B8["Visa ending 4242"]
    end

    style A1 fill:#e06c75,stroke:#a84e55,color:#fff
    style A2 fill:#e06c75,stroke:#a84e55,color:#fff
    style A3 fill:#e06c75,stroke:#a84e55,color:#fff
    style A4 fill:#e06c75,stroke:#a84e55,color:#fff
    style A5 fill:#e06c75,stroke:#a84e55,color:#fff
    style A6 fill:#e06c75,stroke:#a84e55,color:#fff
    style B1 fill:#98c379,stroke:#6fa34e,color:#fff
    style B2 fill:#98c379,stroke:#6fa34e,color:#fff
    style B3 fill:#ffffff,stroke:#ffffff,color:#fff
    style B4 fill:#98c379,stroke:#6fa34e,color:#fff
    style B5 fill:#98c379,stroke:#6fa34e,color:#fff
    style B6 fill:#ffffff,stroke:#ffffff,color:#fff
    style B7 fill:#98c379,stroke:#6fa34e,color:#fff
    style B8 fill:#98c379,stroke:#6fa34e,color:#fff
```

**The principle:** Space within a group should be significantly smaller than space between groups. A common ratio is 1:2 or 1:3 — if items within a group are 8px apart, groups should be 16--24px apart.

### Common Whitespace Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Equal spacing everywhere | Everything looks equally related — no grouping | Use tighter spacing within groups, looser spacing between groups |
| Filling every empty space | Interface feels cluttered and overwhelming | Resist the urge to fill. Whitespace is not waste. |
| Insufficient margins | Content feels pressed against edges, looks cheap | Use generous page margins (16--24px mobile, 48--80px desktop) |
| Ignoring vertical whitespace | Sections blend together without clear separation | Add 48--64px between major sections |
| Inconsistent padding | Cards, buttons, and containers with different padding look unfinished | Use spacing tokens consistently |

---

## 6. Alignment

Alignment is the placement of elements along a common edge or center line. It creates order, connection, and visual flow.

### 6.1 Text Alignment

| Alignment | When to Use | When to Avoid |
|---|---|---|
| **Left-aligned** | Body text, forms, lists, data — the default for LTR languages | Never avoid for body text in LTR languages |
| **Center-aligned** | Short headings, hero sections, cards with 1--3 lines, CTAs | Body paragraphs, forms, data tables, anything longer than 3 lines |
| **Right-aligned** | Numbers in tables (for decimal alignment), dates, prices | Body text, labels, headings (in LTR languages) |
| **Justified** | Print newspapers, formal documents (only with hyphenation enabled) | Web body text without `hyphens: auto` — creates ugly "rivers" of whitespace |

> **Strong recommendation:** Default to left-aligned text for everything except short headings and hero content. Left alignment creates a strong, consistent left edge that the eye can track easily when scanning.

### 6.2 Optical vs. Mathematical Alignment

Mathematical alignment places elements at exact pixel coordinates. Optical alignment adjusts positions so that elements *appear* aligned to the human eye.

| Situation | Mathematical Alignment | Optical Adjustment |
|---|---|---|
| **Play button in circle** | Centered mathematically | Shifted right ~2px (the triangle's visual center is right of its bounding box center) |
| **Text next to icon** | Vertically centered on identical midpoints | Text baseline shifted slightly down or icon shifted slightly up (depends on icon shape) |
| **Rounded shape next to square** | Same edge coordinate | Round shape extended ~1-2px beyond the edge (circles appear smaller than squares at the same size) |
| **Uppercase text vs. mixed case** | Same left edge | Uppercase shifted left slightly (the absence of descenders makes it appear to float higher) |
| **Drop cap** | Aligned to text baseline | Drop cap extended 1-2px left of the text column (the letter's visual weight needs to feel anchored) |
| **Triangle/arrow in a button** | Centered in bounding box | Shifted right 1-2px to account for the visual weight distribution of the triangle |

```mermaid
graph LR
    subgraph "Mathematical vs. Optical"
        M["Mathematical: Pixel-perfect coordinates"]
        O["Optical: Adjusted for human perception"]
    end

    M --> R1["Looks 'off' to the eye despite being exact"]
    O --> R2["Looks correct to the eye despite being imprecise"]

    style M fill:#e06c75,stroke:#a84e55,color:#fff
    style O fill:#98c379,stroke:#6fa34e,color:#fff
    style R1 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style R2 fill:#afd49a,stroke:#8fb47a,color:#333
```

> **The takeaway:** Trust your eyes over your pixel measurements. If something looks misaligned, it is misaligned — even if the coordinates say otherwise. Design tools often have optical alignment features (e.g., Figma's "Align to text baseline"), but sometimes you need to nudge manually by 1--2px.

---

## 7. Responsive Layout

Responsive layout ensures your design works across all screen sizes — from a 320px phone to a 3840px ultrawide monitor.

### 7.1 Breakpoints

Breakpoints are viewport widths where your layout changes. The standard approach uses mobile-first breakpoints (min-width queries):

| Breakpoint | Name | Target Devices | Typical Layout Change |
|---|---|---|---|
| **0px** | Default (mobile) | Small phones | Single column, stacked layout |
| **480px** | `xs` | Large phones | Minor adjustments, slightly wider cards |
| **640px** | `sm` | Small tablets, landscape phones | Two-column options begin |
| **768px** | `md` | Tablets, portrait iPads | Sidebar appears, multi-column grids |
| **1024px** | `lg` | Laptops, landscape tablets | Full desktop layout begins |
| **1280px** | `xl` | Desktops | Wider content area, more columns |
| **1536px** | `2xl` | Large desktops | Max content width, extra whitespace |

```css
/* Mobile-first: start with mobile styles, add complexity */
.grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

@media (min-width: 640px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
}

@media (min-width: 1024px) {
  .grid { grid-template-columns: repeat(3, 1fr); }
}

@media (min-width: 1280px) {
  .grid { grid-template-columns: repeat(4, 1fr); }
}
```

> **Mobile-first vs. desktop-first:** Always write mobile styles first (no media query) and add `min-width` queries for larger screens. This ensures mobile users download only the CSS they need, and it forces you to prioritize content for the smallest screens first.

### 7.2 Fluid Grids

Instead of fixed breakpoints with abrupt layout changes, fluid grids use percentage-based or fractional units that scale continuously:

```css
/* Fluid card grid — cards are at least 280px, fill available space */
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 24px;
}
```

This CSS produces:
- 1 column on phones (< 560px viewport)
- 2 columns on tablets (~600--900px)
- 3 columns on laptops (~900--1200px)
- 4+ columns on desktops (1200px+)

All without a single media query. The `auto-fill` keyword and `minmax()` function do the responsive work automatically.

### 7.3 Container Queries

Container queries let elements respond to *their container's size* rather than the viewport size. This is transformative for reusable components:

```css
/* Define a containment context */
.card-wrapper {
  container-type: inline-size;
  container-name: card;
}

/* Style based on container width, not viewport */
@container card (min-width: 400px) {
  .card {
    display: grid;
    grid-template-columns: 150px 1fr;
  }
}

@container card (min-width: 600px) {
  .card {
    grid-template-columns: 200px 1fr 100px;
  }
}
```

| Feature | Media Queries | Container Queries |
|---|---|---|
| **Responds to** | Viewport width | Container width |
| **Best for** | Page-level layout | Component-level layout |
| **Reusability** | Components must know their page context | Components are self-contained |
| **Browser support** | Universal | Modern browsers (baseline since 2023) |

### 7.4 Responsive Patterns

Common patterns for responsive layout:

```mermaid
graph TB
    RP[Responsive Patterns]
    RP --> Stack["Stack — columns collapse to single column"]
    RP --> Switch["Switch — layout switches at threshold"]
    RP --> Sidebar["Sidebar — sidebar collapses to top or bottom"]
    RP --> Reflow["Reflow — grid items wrap to next row"]
    RP --> Reveal["Reveal — hidden elements appear at larger sizes"]

    style RP fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style Stack fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Switch fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Sidebar fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Reflow fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Reveal fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

| Pattern | Description | Implementation |
|---|---|---|
| **Stack** | Multi-column layout collapses to a single column on mobile | `flex-direction: column` on mobile, `row` on desktop |
| **Switch** | Layout completely changes at a breakpoint (e.g., tabs to accordion) | Component swaps via media query or JavaScript |
| **Sidebar** | Sidebar stacks above or below content on mobile, beside it on desktop | `grid-template-columns: 1fr` on mobile, `240px 1fr` on desktop |
| **Reflow** | Grid items wrap to the next row as the viewport narrows | `grid-template-columns: repeat(auto-fill, minmax(280px, 1fr))` |
| **Reveal** | Additional content or navigation appears on larger screens | `display: none` on mobile, `display: block` on desktop (with accessible alternatives) |
| **Scale** | Elements scale proportionally with the viewport | Fluid typography with `clamp()`, percentage-based widths |

---

## 8. Composition Principles

Composition is the arrangement of visual elements to create a unified, effective design. These principles come from centuries of art and photography and apply directly to interface design.

### 8.1 Rule of Thirds

Divide the canvas into a 3x3 grid. Place key elements along the grid lines or at the four intersection points (called "power points").

```mermaid
graph TB
    subgraph "Rule of Thirds Grid"
        direction TB
        R1["Power Point"] --- M1["---"] --- R2["Power Point"]
        M2["|"] --- Center["Center"] --- M3["|"]
        R3["Power Point"] --- M4["---"] --- R4["Power Point"]
    end

    style R1 fill:#e06c75,stroke:#a84e55,color:#fff
    style R2 fill:#e06c75,stroke:#a84e55,color:#fff
    style R3 fill:#e06c75,stroke:#a84e55,color:#fff
    style R4 fill:#e06c75,stroke:#a84e55,color:#fff
    style Center fill:#f5f5f5,stroke:#ddd,color:#333
    style M1 fill:#f5f5f5,stroke:#ddd,color:#333
    style M2 fill:#f5f5f5,stroke:#ddd,color:#333
    style M3 fill:#f5f5f5,stroke:#ddd,color:#333
    style M4 fill:#f5f5f5,stroke:#ddd,color:#333
```

**In UI design:**
- Place the primary CTA at a power point (typically upper-right or lower-right third)
- Hero headlines often sit at the left-third vertical line
- Feature images aligned to the right two-thirds with text on the left third
- Navigation at the top third, content in the middle, footer in the bottom third

> **Why it works:** The rule of thirds creates dynamic, off-center compositions that feel more natural and engaging than perfectly centered layouts. The eye is drawn to the intersection points, making them ideal for primary actions or key messages.

### 8.2 Golden Ratio in Layout

The golden ratio (approximately 1:1.618) appears throughout nature and has been used in art and architecture for millennia. In layout, it provides a visually pleasing division of space.

| Application | Ratio | Example |
|---|---|---|
| **Content + Sidebar** | ~62% + ~38% | 960px total: 593px content + 367px sidebar |
| **Text area + Image** | ~62% + ~38% | Hero section with text on 3/5 and image on 2/5 |
| **Heading to body ratio** | 1:1.618 | If body is 16px, heading could be ~26px (16 * 1.618) |
| **Vertical sections** | ~62% + ~38% | Above the fold gets 62% of visual weight |

```css
/* Golden ratio sidebar layout */
.layout {
  display: grid;
  grid-template-columns: 1fr 0.618fr;
  gap: 32px;
}
```

> **Practical note:** The golden ratio is a helpful starting point, not a rigid requirement. A 60/40 or 65/35 split will look nearly identical to a true golden ratio split. The point is to avoid 50/50 splits for most content layouts, as they create static, indecisive compositions.

### 8.3 Visual Weight

Every element has visual weight — how much it attracts the eye relative to other elements. Visual weight is determined by multiple factors:

| Factor | Heavier | Lighter |
|---|---|---|
| **Size** | Large elements | Small elements |
| **Color** | Dark or saturated colors | Light or muted colors |
| **Contrast** | High contrast with surroundings | Low contrast with surroundings |
| **Density** | Dense, detailed elements (images, text blocks) | Simple, sparse elements (icons, whitespace) |
| **Shape** | Complex or irregular shapes | Simple geometric shapes |
| **Position** | Elements lower on the page feel heavier (gravity) | Elements higher feel lighter |
| **Isolation** | Isolated elements surrounded by whitespace | Elements in a crowd |
| **Texture** | Textured or patterned surfaces | Flat, uniform surfaces |

```mermaid
graph LR
    subgraph "Visual Weight Factors"
        Heavy["HEAVY: Large, dark, complex, isolated, textured"]
        Light["LIGHT: Small, pale, simple, crowded, flat"]
    end

    Heavy --> Balance["The goal: intentional balance"]
    Light --> Balance

    style Heavy fill:#1e1e1e,stroke:#444,color:#e0e0e0
    style Light fill:#f5f5f5,stroke:#ddd,color:#333
    style Balance fill:#4a90d9,stroke:#2c5f8a,color:#fff
```

### 8.4 Balance: Symmetrical vs. Asymmetrical

Balance means distributing visual weight so that no part of the design feels disproportionately heavy.

| Type | Description | Effect | Use Cases |
|---|---|---|---|
| **Symmetrical balance** | Elements are mirrored across a central axis | Formal, stable, orderly, static | Login pages, legal sites, government, institutional |
| **Asymmetrical balance** | Different elements of equal visual weight on each side | Dynamic, interesting, modern, energetic | Marketing sites, portfolios, SaaS landing pages |
| **Radial balance** | Elements radiate from a central point | Focus, importance, contained energy | Dashboard widgets, circular navigation, feature spotlights |

```mermaid
graph TB
    subgraph "Symmetrical"
        SL["Left Panel"] --- SC["Center"] --- SR["Right Panel"]
    end

    subgraph "Asymmetrical"
        AL["Large Image (heavy)"] --- AR["Small Text + CTA (light but balanced)"]
    end

    style SL fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style SC fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style SR fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style AL fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style AR fill:#a3cdf7,stroke:#7ab0e0,color:#333
```

> **For most modern web design, asymmetrical balance is preferred.** It feels more dynamic and allows you to create clear visual hierarchy (important elements get more visual weight on one side). Symmetrical balance is appropriate for formal or institutional contexts.

### 8.5 Focal Points

A focal point is the single element that the eye is drawn to first. Every page or section should have exactly one primary focal point.

**How to create a focal point:**

| Technique | Implementation |
|---|---|
| **Contrast** | Make the focal element a different color, size, or weight from its surroundings |
| **Isolation** | Surround it with whitespace so it stands alone |
| **Convergence** | Use lines, arrows, or the direction of images (e.g., a person looking toward the CTA) to point at the focal element |
| **Anomaly** | Make one element different from a pattern (e.g., one orange button among gray ones) |
| **Position** | Place it at a power point in the rule of thirds grid |

```mermaid
graph TB
    FP[Creating a Focal Point]
    FP --> Contrast["Contrast — Different from surroundings"]
    FP --> Isolation["Isolation — Surrounded by whitespace"]
    FP --> Convergence["Convergence — Lines/gaze pointing to it"]
    FP --> Anomaly["Anomaly — Breaking a pattern"]
    FP --> Position["Position — At a power point"]

    Contrast --> Goal["One clear primary action per page/section"]
    Isolation --> Goal
    Convergence --> Goal
    Anomaly --> Goal
    Position --> Goal

    style FP fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style Contrast fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Isolation fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Convergence fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Anomaly fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Position fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style Goal fill:#98c379,stroke:#6fa34e,color:#fff
```

### Multiple Focal Points

When a page has multiple sections, each section can have its own focal point, but the page as a whole should still have a single primary focal point. Create a hierarchy of focal points:

| Level | Example | Visual Treatment |
|---|---|---|
| **Primary focal point** | Hero CTA button | Largest, most contrast, most whitespace, primary color |
| **Secondary focal points** | Section headings, key feature cards | Prominent but clearly subordinate to primary |
| **Tertiary focal points** | Supporting CTAs, links, navigation items | Visible but not competing with primary or secondary |

> **The "one action per screen" principle:** On mobile especially, each screen or viewport-height section should direct the user toward one primary action. If a user has to choose between three equally prominent CTAs, they are likely to choose none (paradox of choice).

---

## Key Takeaways

1. **Use a grid system.** The 12-column grid is the standard for web layout. It provides structure and flexibility. Use CSS Grid for page-level layout and Flexbox for component-level arrangement.

2. **Adopt the 8-point grid for spacing.** All margins, padding, and component dimensions should be multiples of 8px. Use a 4px sub-grid for small, internal spacing.

3. **Visual hierarchy requires contrast.** Create hierarchy through size, color, weight, position, and whitespace. If everything is the same, nothing stands out.

4. **Use a spacing scale, not arbitrary values.** Define tokens (4, 8, 12, 16, 24, 32, 48, 64) and use only those values throughout your application. Consistency in spacing is the fastest way to make an interface feel polished.

5. **Spacing communicates relationships.** Tighter spacing = more related. Looser spacing = less related. This is Gestalt proximity in practice.

6. **Whitespace is a feature, not a bug.** It creates focus, grouping, and breathing room. Premium designs use more whitespace, not less.

7. **Default to left alignment for text.** Center alignment is only for short headings and hero sections. Right alignment is for numbers in tables.

8. **Trust optical alignment over mathematical alignment.** If it looks wrong, it is wrong — even if the coordinates are technically correct. Nudge by 1--2px when needed.

9. **Design mobile-first, then enhance.** Start with a single-column layout and add complexity at larger breakpoints using `min-width` media queries. Use fluid grids (`auto-fill` + `minmax()`) to reduce the number of breakpoints you need.

10. **Use container queries for reusable components.** Components that respond to their container width are more portable and predictable than those that respond to viewport width.

11. **Apply the rule of thirds for dynamic compositions.** Place key elements at intersection points. Avoid centering everything — off-center compositions feel more natural and direct attention more effectively.

12. **Every page needs one focal point.** Use contrast, isolation, and position to create a clear visual starting point. If everything competes for attention, nothing wins.

---

## References

### Grid Systems

- [A Complete Guide to CSS Grid (CSS-Tricks)](https://css-tricks.com/snippets/css/complete-guide-grid/) — The definitive CSS Grid reference
- [A Complete Guide to Flexbox (CSS-Tricks)](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) — The definitive Flexbox reference
- [Grid by Example (Rachel Andrew)](https://gridbyexample.com/) — Practical CSS Grid examples and patterns
- [Learn CSS Grid (Jen Simmons)](https://jensimmons.com/post/feb-27-2017/learn-css-grid) — Resources curated by a CSS Grid advocate

### Spacing and the 8-Point Grid

- [The 8-Point Grid (Spec.fm)](https://spec.fm/specifics/8-pt-grid) — The original 8-point grid article by Bryn Jackson
- [Space in Design Systems (Nathan Curtis)](https://medium.com/eightshapes-llc/space-in-design-systems-188bcbae0d62) — Comprehensive guide to spacing in design systems
- [Material Design Layout (Google)](https://m3.material.io/foundations/layout/understanding-layout/overview) — Google's approach to responsive layout and spacing
- [Tailwind CSS Spacing Scale](https://tailwindcss.com/docs/customizing-spacing) — Tailwind's spacing documentation

### Visual Hierarchy and Composition

- [Visual Hierarchy in UI Design (NNGroup)](https://www.nngroup.com/articles/visual-hierarchy-ux-definition/) — Nielsen Norman Group's research on visual hierarchy
- [The Principles of Design (Canva)](https://www.canva.com/designschool/courses/graphic-design-basics/) — Visual introduction to composition principles
- [Refactoring UI](https://www.refactoringui.com/) — Practical design tips for developers, with strong coverage of hierarchy and spacing
- [Every Layout (Heydon Pickering & Andy Bell)](https://every-layout.dev/) — CSS layout primitives that handle responsive design intrinsically

### Responsive Design

- [Responsive Web Design (Ethan Marcotte)](https://alistapart.com/article/responsive-web-design/) — The original article that coined the term
- [Container Queries (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries) — Mozilla's documentation on container queries
- [Utopia.fyi](https://utopia.fyi/) — Fluid responsive type and spacing calculator
- [The New Responsive (Una Kravets)](https://web.dev/articles/new-responsive) — Modern responsive design techniques including container queries

### Whitespace and Alignment

- [Whitespace in Web Design (Smashing Magazine)](https://www.smashingmagazine.com/2007/01/principles-of-effective-web-design/) — Guide to using whitespace effectively
- [Optical Alignment (Medium)](https://medium.muz.li/optical-effects-9fca82b4cd9a) — Comprehensive visual guide to optical alignment adjustments
- [Apple Human Interface Guidelines — Layout](https://developer.apple.com/design/human-interface-guidelines/layout) — Apple's approach to layout, spacing, and alignment

---

**Previous page:** [Typography & Color](typography-and-color.md)
**Next section:** [Component Design & Design Systems](../03-component-design/README.md)
