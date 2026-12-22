# Typography & Color

> **TL;DR** — Typography and color are the two most powerful tools in visual design. Typography controls readability, hierarchy, and personality; color controls mood, meaning, and focus. This page covers type anatomy, classification, font pairing, modular scales, readability rules, responsive type, and web font performance. On the color side, it covers the color wheel, color spaces, psychology, palette construction, UI color patterns, dark mode, and accessibility. Master these two disciplines and your interfaces will communicate clearly before a user reads a single word.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Part 1: Typography](#part-1-typography)
  - [1.1 Anatomy of Type](#11-anatomy-of-type)
  - [1.2 Type Classification](#12-type-classification)
  - [1.3 Font Pairing Strategies](#13-font-pairing-strategies)
  - [1.4 Type Scale and Modular Scales](#14-type-scale-and-modular-scales)
  - [1.5 Readability and Legibility](#15-readability-and-legibility)
  - [1.6 Responsive Typography](#16-responsive-typography)
  - [1.7 Web Font Loading Strategies](#17-web-font-loading-strategies)
- [Part 2: Color](#part-2-color)
  - [2.1 Color Theory Fundamentals](#21-color-theory-fundamentals)
  - [2.2 Color Spaces](#22-color-spaces)
  - [2.3 Color Psychology](#23-color-psychology)
  - [2.4 Building a Color Palette](#24-building-a-color-palette)
  - [2.5 Color in UI](#25-color-in-ui)
  - [2.6 Dark Mode Design](#26-dark-mode-design)
  - [2.7 Color Accessibility](#27-color-accessibility)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Interfaces are overwhelmingly made of text and color. Studies consistently show that users spend the majority of their time on a page reading (or scanning) text, and that color is the first visual property the brain registers — before shape, before size, before motion. If your typography is poor, users cannot read your content. If your color is arbitrary, users cannot interpret your interface. Together, these two disciplines form the bedrock of visual communication. Every design system, every component library, and every production UI depends on getting typography and color right.

```mermaid
graph LR
    A[Visual Design] --> B[Typography]
    A --> C[Color]

    B --> B1[Readability]
    B --> B2[Hierarchy]
    B --> B3[Personality]

    C --> C1[Mood & Emotion]
    C --> C2[Meaning & Status]
    C --> C3[Focus & Attention]

    B1 --> D[Effective Interface]
    B2 --> D
    B3 --> D
    C1 --> D
    C2 --> D
    C3 --> D

    style A fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style B fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style D fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style B1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style B2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style B3 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style C1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style C2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style C3 fill:#a3cdf7,stroke:#7ab0e0,color:#333
```

---

# Part 1: Typography

## 1.1 Anatomy of Type

Before you can make informed typographic decisions, you need to understand the physical structure of letterforms. Every typeface is constructed from a shared set of anatomical components, and these components directly influence how a font feels to read.

### The Anatomy Diagram

```mermaid
graph TB
    subgraph "Vertical Metrics"
        AH["Ascender Line — top of b, d, h, k, l"]
        CH["Cap Height — top of flat capitals like H, E"]
        XH["x-Height — top of lowercase x, a, e, o"]
        BL["Baseline — where letters sit"]
        DL["Descender Line — bottom of g, p, q, y"]
    end

    AH --> CH --> XH --> BL --> DL

    style AH fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style CH fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style XH fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style BL fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style DL fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

### Key Anatomy Terms

| Term | Definition | Why It Matters |
|---|---|---|
| **Baseline** | The invisible line where letters sit. Descenders hang below it. | Alignment reference for all text. Baseline grids use this for vertical rhythm. |
| **x-Height** | The height of lowercase letters like `x`, `a`, `e`, `o` (no ascenders or descenders). | The single biggest factor in perceived font size. A font with a large x-height looks bigger at the same point size. |
| **Ascender** | The portion of lowercase letters (`b`, `d`, `h`, `k`, `l`) that rises above the x-height. | Tall ascenders give a font an elegant, airy feel. Short ascenders make text compact. |
| **Descender** | The portion of lowercase letters (`g`, `p`, `q`, `y`) that drops below the baseline. | Descenders need line-height clearance. Short descenders allow tighter line spacing. |
| **Cap Height** | The height of flat-topped uppercase letters like `H`, `E`, `I`. | Usually slightly shorter than the ascender line. Important for aligning type with icons or other elements. |
| **Tracking** | The uniform adjustment of spacing across an entire word or block of text. Also called *letter-spacing* in CSS. | Loose tracking improves readability of uppercase text. Tight tracking creates density for headings. |
| **Leading** | The vertical space between lines of text, measured from baseline to baseline. Mapped to `line-height` in CSS. | Too tight and lines collide. Too loose and text feels disconnected. Optimal range: 1.4--1.6 for body text. |
| **Kerning** | The adjustment of spacing between *specific pairs* of letters (e.g., `AV`, `To`, `Wa`). | Built into professional fonts as kern tables. CSS: `font-kerning: normal`. Poor kerning makes text look amateurish. |

### x-Height Comparison

Fonts with identical point sizes can appear very different because of x-height:

| Font | x-Height Ratio | Visual Effect |
|---|---|---|
| Garamond | ~0.38 | Appears small, elegant, classical |
| Georgia | ~0.48 | Appears moderate, sturdy, readable on screen |
| Verdana | ~0.55 | Appears large, open, highly legible at small sizes |
| Futura | ~0.47 | Appears geometric, modern, balanced |

> **Rule of thumb:** When comparing fonts for body text, always compare them at the same x-height, not the same point size. A 14px Verdana reads like a 16px Garamond.

---

## 1.2 Type Classification

Typefaces are grouped into broad classifications based on their structural characteristics. Understanding these categories helps you select the right tool for the job.

```mermaid
graph TB
    TF[Typeface Classifications]

    TF --> S[Serif]
    TF --> SS[Sans-Serif]
    TF --> M[Monospace]
    TF --> D[Display]
    TF --> H[Handwriting / Script]

    S --> S1[Old Style: Garamond, Caslon]
    S --> S2[Transitional: Times, Baskerville]
    S --> S3[Modern: Didot, Bodoni]
    S --> S4[Slab: Rockwell, Courier]

    SS --> SS1[Grotesque: Akzidenz, Franklin Gothic]
    SS --> SS2[Neo-Grotesque: Helvetica, Arial]
    SS --> SS3[Geometric: Futura, Avenir]
    SS --> SS4[Humanist: Gill Sans, Open Sans]

    style TF fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style S fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style SS fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style M fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style D fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style H fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style S2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style S3 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style S4 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style SS1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style SS2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style SS3 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style SS4 fill:#a3cdf7,stroke:#7ab0e0,color:#333
```

### Classification Comparison

| Classification | Characteristics | Personality | Common Use Cases | Examples |
|---|---|---|---|---|
| **Serif** | Small strokes (serifs) at the ends of letterforms. Varying stroke width. | Traditional, authoritative, literary, trustworthy | Long-form reading, editorial, law, finance, academia | Georgia, Times New Roman, Merriweather, Lora |
| **Sans-Serif** | No serifs. Cleaner, more uniform stroke width. | Modern, clean, neutral, approachable | UI text, headlines, tech products, SaaS, mobile | Inter, Roboto, Helvetica, Open Sans, SF Pro |
| **Monospace** | Every character occupies the same horizontal width. | Technical, precise, mechanical | Code editors, terminals, data tables, technical docs | JetBrains Mono, Fira Code, Source Code Pro, IBM Plex Mono |
| **Display** | Designed for large sizes. High personality, low readability at small sizes. | Bold, expressive, attention-grabbing | Headlines, posters, logos, hero sections | Playfair Display, Abril Fatface, Lobster |
| **Handwriting / Script** | Mimics handwritten or calligraphic letterforms. | Personal, warm, elegant, or casual | Invitations, branding, accents, pull quotes | Dancing Script, Pacifico, Great Vibes |

> **For UI work:** The vast majority of your typography will use sans-serif for body and UI text, possibly serif for editorial or long-form content, and monospace for code. Display and handwriting fonts should be used sparingly and only for headlines or decorative accents.

---

## 1.3 Font Pairing Strategies

Pairing fonts is one of the most subjective areas of typography, but there are reliable principles that produce harmonious combinations.

### The Core Principle: Contrast, Not Conflict

Good font pairings create **contrast** (they look different enough to be intentional) without creating **conflict** (they do not fight each other for attention). Two fonts that are too similar look like a mistake. Two fonts with opposing personalities create visual tension.

```mermaid
graph LR
    subgraph "Bad Pairing"
        B1["Helvetica + Arial"]
        B2["Too similar — looks like an error"]
    end

    subgraph "Good Pairing"
        G1["Playfair Display + Source Sans Pro"]
        G2["High contrast — serif headline + sans body"]
    end

    subgraph "Bad Pairing "
        B3["Lobster + Pacifico"]
        B4["Two display fonts — visual conflict"]
    end

    style B1 fill:#e06c75,stroke:#a84e55,color:#fff
    style B2 fill:#e06c75,stroke:#a84e55,color:#fff
    style G1 fill:#98c379,stroke:#6fa34e,color:#fff
    style G2 fill:#98c379,stroke:#6fa34e,color:#fff
    style B3 fill:#e06c75,stroke:#a84e55,color:#fff
    style B4 fill:#e06c75,stroke:#a84e55,color:#fff
```

### Pairing Strategies

| Strategy | How It Works | Example |
|---|---|---|
| **Serif + Sans-Serif** | The classic approach. Use one for headings and the other for body. The structural contrast is inherently harmonious. | Playfair Display (headings) + Source Sans Pro (body) |
| **Superfamily** | Use fonts designed together that include both serif and sans variants. Guaranteed harmony. | IBM Plex Serif + IBM Plex Sans |
| **Same Designer** | Fonts by the same type designer often share underlying proportions and philosophy. | Proxima Nova + Museo (both by Mark Simonson) |
| **Weight Contrast** | Use the same font family but create contrast through weight differences (e.g., Bold headings, Regular body). | Inter Bold (headings) + Inter Regular (body) |
| **Contrasting x-Height** | Pair a font with a large x-height (geometric) with one that has a small x-height (humanist). | Futura (headings) + Garamond (body) |

### Classic Pairings That Work

| Heading Font | Body Font | Personality |
|---|---|---|
| Playfair Display | Source Sans Pro | Editorial, elegant |
| Montserrat | Merriweather | Modern headings, readable body |
| Raleway | Lora | Clean geometric + warm serif |
| Oswald | Open Sans | Bold condensed + neutral body |
| Roboto Slab | Roboto | Material Design superfamily |
| IBM Plex Serif | IBM Plex Sans | Corporate, systematic |
| DM Serif Display | DM Sans | Cohesive, contemporary |
| Lora | Source Sans Pro | Literary, approachable |

### Rules of Thumb

1. **Limit yourself to 2 fonts** (3 at absolute maximum). Each additional font adds visual complexity.
2. **Assign clear roles.** One font for headings, one for body. Never use two fonts interchangeably.
3. **Match x-heights** when pairing fonts for adjacent text (like a heading and subheading) so they feel proportional.
4. **Test at real sizes.** A pairing that looks great in a Figma specimen sheet might fail at 14px body text on mobile.
5. **When in doubt, use one font family** with multiple weights. A well-designed family like Inter or Roboto can handle headings, body, captions, and UI labels all on its own.

---

## 1.4 Type Scale and Modular Scales

A **type scale** is a set of predetermined font sizes that create visual hierarchy. Rather than choosing sizes arbitrarily, a modular scale uses a mathematical ratio to generate a harmonious progression of sizes.

### How Modular Scales Work

You start with a **base size** (typically 16px, the browser default) and multiply by a **ratio** to generate each step up. You divide by the same ratio for each step down.

```
... 10px  12px  16px  20px  25px  32px  40px  50px ...
         \   |   /
     ratio = 1.25 (Major Third)
```

### Common Ratios

| Ratio | Name | Scale (from 16px base) | Character |
|---|---|---|---|
| **1.067** | Minor Second | 16, 17, 18, 19, 21 | Very subtle. Tight hierarchy. |
| **1.125** | Major Second | 16, 18, 20, 23, 26 | Gentle. Good for dense UI. |
| **1.200** | Minor Third | 16, 19, 23, 28, 33 | Balanced. Popular for web apps. |
| **1.250** | Major Third | 16, 20, 25, 31, 39 | Clear hierarchy. Versatile default. |
| **1.333** | Perfect Fourth | 16, 21, 28, 38, 50 | Strong contrast. Good for editorial. |
| **1.414** | Augmented Fourth | 16, 23, 32, 45, 64 | Dramatic. Bold hierarchy. |
| **1.500** | Perfect Fifth | 16, 24, 36, 54, 81 | Very dramatic. Expressive layouts. |
| **1.618** | Golden Ratio | 16, 26, 42, 67, 109 | Grand. Best for large displays only. |

### Practical Type Scale (Major Third, 1.250)

| Token | Size | Use Case |
|---|---|---|
| `text-xs` | 10px (0.625rem) | Fine print, legal text (use sparingly) |
| `text-sm` | 13px (0.8125rem) | Captions, helper text, metadata |
| `text-base` | 16px (1rem) | Body text, paragraphs, default |
| `text-lg` | 20px (1.25rem) | Lead paragraphs, emphasized text |
| `text-xl` | 25px (1.5625rem) | H4, subheadings |
| `text-2xl` | 31px (1.9375rem) | H3, section headings |
| `text-3xl` | 39px (2.4375rem) | H2, page titles |
| `text-4xl` | 49px (3.0625rem) | H1, hero headings |
| `text-5xl` | 61px (3.8125rem) | Display headings |

```mermaid
graph LR
    subgraph "Major Third Scale (1.250)"
        S1["10px — xs"]
        S2["13px — sm"]
        S3["16px — base"]
        S4["20px — lg"]
        S5["25px — xl"]
        S6["31px — 2xl"]
        S7["39px — 3xl"]
        S8["49px — 4xl"]
    end

    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8

    style S3 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style S1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style S2 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style S4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S5 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S6 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S7 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style S8 fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

### Choosing a Ratio

- **Dense UI** (dashboards, admin panels, data-heavy apps): Use a tighter ratio like **1.125** or **1.200**. You need many size steps with subtle differentiation.
- **Content sites** (blogs, documentation, marketing): Use **1.250** or **1.333**. Clear hierarchy between headings and body.
- **Expressive layouts** (portfolios, landing pages, editorial): Use **1.414** or higher. Large headings, dramatic contrast.
- **Mobile-first**: Consider a tighter ratio for small screens and a wider ratio for large screens. The scale can adapt to viewport.

> **Tool:** [Type Scale](https://type-scale.com/) lets you preview modular scales interactively with your chosen font.

---

## 1.5 Readability and Legibility

**Legibility** is whether individual characters can be distinguished from each other (a property of the typeface). **Readability** is whether blocks of text are comfortable to read (a property of how the type is set).

### The Three Pillars of Readable Body Text

| Factor | Optimal Range | Why |
|---|---|---|
| **Line length** (measure) | **45--75 characters** per line. Ideal: ~66 characters. | Too short: the eye has to jump to a new line constantly, breaking reading rhythm. Too long: the eye struggles to track back to the start of the next line. |
| **Line height** (leading) | **1.4--1.6** relative to font size. 1.5 is a safe default. | Too tight: ascenders and descenders collide between lines, creating visual noise. Too loose: lines feel disconnected, and the eye cannot track from one to the next. |
| **Font size** | **16px minimum** for body text on screens. 14px minimum for secondary text. | Smaller than 16px forces users to lean in or zoom. Mobile users on varying screen qualities need at least 16px. |

### Readability Checklist

```mermaid
graph TB
    R[Readable Text]
    R --> LL["Line length: 45-75 chars"]
    R --> LH["Line height: 1.4-1.6"]
    R --> FS["Font size: >= 16px body"]
    R --> CO["Contrast: >= 4.5:1"]
    R --> AL["Alignment: left-aligned for LTR"]
    R --> SP["Paragraph spacing: 1em+"]
    R --> FC["Font choice: large x-height, open counters"]

    style R fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style LL fill:#98c379,stroke:#6fa34e,color:#fff
    style LH fill:#98c379,stroke:#6fa34e,color:#fff
    style FS fill:#98c379,stroke:#6fa34e,color:#fff
    style CO fill:#98c379,stroke:#6fa34e,color:#fff
    style AL fill:#98c379,stroke:#6fa34e,color:#fff
    style SP fill:#98c379,stroke:#6fa34e,color:#fff
    style FC fill:#98c379,stroke:#6fa34e,color:#fff
```

### Line Length in CSS

Controlling line length is straightforward:

```css
.prose {
  max-width: 65ch; /* ch unit = width of the "0" character */
}
```

The `ch` unit is ideal because it adapts to font size. `65ch` will produce approximately 65 characters per line regardless of the font size, making it robust across responsive breakpoints.

### Common Readability Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Full-width text on large screens | Lines of 120+ characters are exhausting to read | Set `max-width: 65ch` on text containers |
| Line height of 1.0 or 1.2 | Lines feel cramped, especially with long paragraphs | Use `line-height: 1.5` for body text |
| Light gray text on white | Insufficient contrast, especially for older users or bright environments | Ensure body text is at least `#333` on white (contrast ratio >= 7:1 preferred) |
| Centered body text | Ragged left edge makes it hard to find the next line start | Left-align all body text. Center alignment is for short headings only. |
| All caps body text | Removes ascender/descender variation, making words harder to recognize | Reserve ALL CAPS for short labels, buttons, or section overlines |
| Justified text without hyphenation | Creates "rivers" of whitespace running through paragraphs | Use `text-align: left` or enable `hyphens: auto` with justified text |

---

## 1.6 Responsive Typography

Text must adapt to screen size. What reads well on a 27-inch monitor is far too large for a phone, and what is comfortable on a phone is cramped on a desktop.

### Approaches to Responsive Type

| Approach | Technique | Pros | Cons |
|---|---|---|---|
| **Breakpoint-based** | Media queries changing font-size at specific widths | Simple, predictable, explicit control | Jumps between sizes; many breakpoints to manage |
| **Viewport units** | `font-size: 4vw` | Scales fluidly with viewport | Unreadable at extremes (too small on mobile, too large on desktop) |
| **Fluid type with clamp()** | `font-size: clamp(1rem, 2.5vw, 2rem)` | Smooth scaling between min and max. Best of both worlds. | Slightly harder to reason about |
| **Container queries** | `font-size: 3cqw` | Responds to container width, not viewport | Limited browser support for font sizing |

### The clamp() Approach (Recommended)

`clamp()` takes three values: a minimum, a preferred (fluid) value, and a maximum:

```css
h1 {
  /* Minimum 2rem, scales with viewport, maximum 4rem */
  font-size: clamp(2rem, 5vw + 1rem, 4rem);
}

p {
  /* Minimum 1rem (16px), fluid, maximum 1.25rem (20px) */
  font-size: clamp(1rem, 1vw + 0.75rem, 1.25rem);
}
```

### Fluid Type Scale Example

| Element | Mobile (375px) | Tablet (768px) | Desktop (1440px) | CSS |
|---|---|---|---|---|
| Body | 16px | 17px | 18px | `clamp(1rem, 0.5vw + 0.875rem, 1.125rem)` |
| H4 | 18px | 21px | 24px | `clamp(1.125rem, 1vw + 0.875rem, 1.5rem)` |
| H3 | 22px | 27px | 32px | `clamp(1.375rem, 1.5vw + 0.875rem, 2rem)` |
| H2 | 28px | 36px | 44px | `clamp(1.75rem, 2.5vw + 0.875rem, 2.75rem)` |
| H1 | 36px | 52px | 72px | `clamp(2.25rem, 5vw + 0.875rem, 4.5rem)` |

> **Tool:** [Utopia.fyi](https://utopia.fyi/type/calculator/) generates fluid type scales with clamp() values. You input your min/max viewport widths and min/max font sizes, and it produces the CSS.

---

## 1.7 Web Font Loading Strategies

Custom fonts improve brand expression but introduce performance costs. Understanding font loading behavior is essential for production interfaces.

### The Loading Problem

When a browser encounters a custom font in CSS, it must download the font file before rendering text. During this download, one of two things happens:

```mermaid
graph TB
    FL[Font Loading]
    FL --> FOIT["FOIT — Flash of Invisible Text"]
    FL --> FOUT["FOUT — Flash of Unstyled Text"]

    FOIT --> FD1["Text is invisible until font loads"]
    FOIT --> FP1["User sees blank space — bad for LCP"]

    FOUT --> FD2["System font shown, then swapped"]
    FOUT --> FP2["Text reflows when font arrives — layout shift"]

    style FL fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style FOIT fill:#e06c75,stroke:#a84e55,color:#fff
    style FOUT fill:#f39c12,stroke:#c87f0a,color:#fff
    style FD1 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style FP1 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style FD2 fill:#f5c96b,stroke:#d6a94b,color:#333
    style FP2 fill:#f5c96b,stroke:#d6a94b,color:#333
```

### The `font-display` Property

CSS gives you control over this behavior:

| Value | Behavior | Best For |
|---|---|---|
| `font-display: auto` | Browser default (usually FOIT for up to 3 seconds) | Avoid using this |
| `font-display: block` | FOIT for up to 3 seconds, then fallback | Icon fonts where invisible text is acceptable |
| `font-display: swap` | FOUT — immediately show fallback, swap when ready | Body text — content is always visible |
| `font-display: fallback` | Brief FOIT (100ms), then fallback. Only swap if font loads quickly. | Balanced approach for non-critical fonts |
| `font-display: optional` | Brief FOIT (100ms), then fallback. Font may never be used even if it loads. | Best for performance. Browser decides if the swap is worth it. |

### Performance Best Practices

| Practice | Implementation | Impact |
|---|---|---|
| **Preload critical fonts** | `<link rel="preload" href="font.woff2" as="font" crossorigin>` | Font download starts earlier, reducing FOIT/FOUT duration |
| **Use WOFF2 format** | Modern, compressed format. ~30% smaller than WOFF. | Faster download, less bandwidth |
| **Subset fonts** | Remove unused glyphs (e.g., Cyrillic if only using Latin) | Can reduce file size by 50-80% |
| **Limit font weights** | Load only the weights you actually use (e.g., 400, 600, 700) | Each weight is a separate file download |
| **Use `font-display: swap`** | Ensures text is always visible | Eliminates FOIT, improves LCP |
| **Self-host fonts** | Host fonts on your own CDN instead of Google Fonts | Eliminates third-party DNS lookup and connection |
| **Use system font stack as fallback** | `font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif` | Fallback font is visually close, reducing layout shift |

### System Font Stacks

For maximum performance, consider using system fonts entirely:

```css
body {
  font-family:
    -apple-system,        /* macOS / iOS Safari */
    BlinkMacSystemFont,   /* macOS Chrome */
    'Segoe UI',           /* Windows */
    Roboto,               /* Android */
    'Helvetica Neue',     /* older macOS */
    Arial,                /* universal fallback */
    sans-serif;           /* generic fallback */
}

code {
  font-family:
    'SF Mono',            /* macOS */
    'Cascadia Code',      /* Windows Terminal */
    'JetBrains Mono',     /* JetBrains IDEs */
    'Fira Code',          /* popular choice */
    Consolas,             /* Windows */
    'Liberation Mono',    /* Linux */
    monospace;            /* generic fallback */
}
```

> **Tradeoff:** System fonts are instant (zero loading time) but sacrifice brand consistency across platforms. Custom fonts provide consistency but add loading cost. For most applications, a single custom font family with `font-display: swap` is the right balance.

---

# Part 2: Color

## 2.1 Color Theory Fundamentals

Color theory is the framework for understanding how colors relate to each other and how those relationships can be used to create visual harmony or intentional tension.

### The Color Wheel

The color wheel organizes colors by their relationship to primary colors. In the traditional (RYB) model used in art and design:

```mermaid
graph TB
    subgraph "Color Relationships"
        P[Primary Colors]
        S[Secondary Colors]
        T[Tertiary Colors]

        P --> P1[Red]
        P --> P2[Yellow]
        P --> P3[Blue]

        S --> S1["Orange (Red + Yellow)"]
        S --> S2["Green (Yellow + Blue)"]
        S --> S3["Violet (Blue + Red)"]

        T --> T1[Red-Orange]
        T --> T2[Yellow-Orange]
        T --> T3[Yellow-Green]
        T --> T4[Blue-Green]
        T --> T5[Blue-Violet]
        T --> T6[Red-Violet]
    end

    style P fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style S fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style T fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style P1 fill:#e06c75,stroke:#a84e55,color:#fff
    style P2 fill:#f5c96b,stroke:#d6a94b,color:#333
    style P3 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style S1 fill:#f39c12,stroke:#c87f0a,color:#fff
    style S2 fill:#98c379,stroke:#6fa34e,color:#fff
    style S3 fill:#c678dd,stroke:#9a5cb5,color:#fff
    style T1 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style T2 fill:#f5c96b,stroke:#d6a94b,color:#333
    style T3 fill:#afd49a,stroke:#8fb47a,color:#333
    style T4 fill:#56b6c2,stroke:#3d8f99,color:#fff
    style T5 fill:#a3a0d5,stroke:#8380b5,color:#fff
    style T6 fill:#d49ae5,stroke:#b07ac5,color:#fff
```

### Color Harmonies

Color harmonies are systematic combinations derived from positions on the color wheel:

| Harmony | Description | Effect | Best For |
|---|---|---|---|
| **Complementary** | Two colors directly opposite each other (e.g., blue + orange) | High contrast, vibrant, energetic | Call-to-action buttons, accent colors, sports brands |
| **Analogous** | Three colors adjacent on the wheel (e.g., blue, blue-green, green) | Harmonious, calm, low contrast | Nature themes, gradients, serene interfaces |
| **Triadic** | Three colors equally spaced, 120 degrees apart (e.g., red, yellow, blue) | Balanced, colorful, playful | Children's products, creative apps, vibrant brands |
| **Split-Complementary** | A base color + the two colors adjacent to its complement | High contrast but less tension than complementary | More nuanced designs where complementary feels too aggressive |
| **Tetradic (Double Complementary)** | Two pairs of complementary colors | Rich, complex, many options | Complex dashboards, data visualization (with care) |
| **Monochromatic** | One hue with variations in saturation and lightness | Unified, sophisticated, elegant | Minimalist design, single-brand pages, dark mode |

```mermaid
graph LR
    subgraph "Complementary"
        C1["Blue"] --- C2["Orange"]
    end

    subgraph "Analogous"
        A1["Blue"] --- A2["Blue-Green"] --- A3["Green"]
    end

    subgraph "Triadic"
        T1["Red"] --- T2["Yellow"] --- T3["Blue"]
    end

    subgraph "Split-Complementary"
        SC1["Blue"] --- SC2["Red-Orange"]
        SC1 --- SC3["Yellow-Orange"]
    end

    style C1 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style C2 fill:#f39c12,stroke:#c87f0a,color:#fff
    style A1 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style A2 fill:#56b6c2,stroke:#3d8f99,color:#fff
    style A3 fill:#98c379,stroke:#6fa34e,color:#fff
    style T1 fill:#e06c75,stroke:#a84e55,color:#fff
    style T2 fill:#f5c96b,stroke:#d6a94b,color:#333
    style T3 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style SC1 fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style SC2 fill:#e06c75,stroke:#a84e55,color:#fff
    style SC3 fill:#f39c12,stroke:#c87f0a,color:#fff
```

---

## 2.2 Color Spaces

A color space is a mathematical model for representing colors. Different color spaces are better suited for different tasks.

| Color Space | Format | Strengths | Weaknesses | When to Use |
|---|---|---|---|---|
| **RGB** | `rgb(66, 133, 244)` | Direct mapping to screens (red, green, blue channels) | Unintuitive for humans — hard to predict what "more green" looks like | Low-level color manipulation, canvas/WebGL |
| **Hex** | `#4285F4` | Compact notation, ubiquitous in web | Same as RGB — just a different notation | CSS shorthand, design tokens, brand guidelines |
| **HSL** | `hsl(217, 89%, 61%)` | Intuitive: Hue (color), Saturation (vividness), Lightness (brightness) | Perceptually non-uniform — HSL "50% lightness" is not equally bright for all hues | General CSS work, creating tint/shade variations |
| **HSB/HSV** | `hsb(217, 73%, 96%)` | Used in design tools (Figma, Sketch). Brightness is more intuitive than Lightness. | Not available in CSS natively | Design tools, color pickers |
| **LAB** | `lab(54% 6 -52)` | Perceptually uniform — equal numeric changes produce equal visual changes | Larger gamut can produce colors outside sRGB | Color science, perceptually uniform gradients |
| **OKLCH** | `oklch(62% 0.19 255)` | Perceptually uniform like LAB but uses intuitive Lightness/Chroma/Hue. Modern CSS. | Newer, less tooling support | Modern CSS, creating perceptually uniform palettes, dark mode color adjustments |

### Why OKLCH Is the Future

OKLCH (Lightness, Chroma, Hue) solves the fundamental problem with HSL: perceptual non-uniformity. In HSL, `hsl(60, 100%, 50%)` (yellow) and `hsl(240, 100%, 50%)` (blue) have the same "lightness" value (50%) but look vastly different in brightness to the human eye. Yellow appears much brighter.

OKLCH fixes this. Equal lightness values in OKLCH appear equally bright regardless of hue, making it ideal for:

- **Generating accessible color palettes** where each shade has predictable contrast
- **Dark mode conversions** where you can adjust lightness without shifting hue
- **Systematic palette generation** where each step feels visually even

```css
/* OKLCH in CSS */
:root {
  --primary-50:  oklch(97% 0.02 250);
  --primary-100: oklch(93% 0.04 250);
  --primary-200: oklch(85% 0.08 250);
  --primary-300: oklch(75% 0.13 250);
  --primary-400: oklch(65% 0.17 250);
  --primary-500: oklch(55% 0.19 250);  /* base */
  --primary-600: oklch(47% 0.17 250);
  --primary-700: oklch(39% 0.14 250);
  --primary-800: oklch(31% 0.10 250);
  --primary-900: oklch(23% 0.07 250);
}
```

---

## 2.3 Color Psychology

Colors carry emotional and cultural associations. While these are not universal rules, they are strong tendencies in Western digital design that influence user perception.

| Color | Emotional Associations | Common UI Usage | Cultural Notes |
|---|---|---|---|
| **Red** | Urgency, danger, passion, energy, excitement | Error states, destructive actions, sale badges, notifications | In China, red symbolizes luck and prosperity. In Western finance, red means loss. |
| **Orange** | Warmth, enthusiasm, creativity, friendliness | CTAs, warnings, social/creative products | Less aggressive than red. Amazon, Etsy, and SoundCloud use orange for warmth. |
| **Yellow** | Optimism, attention, caution, warmth | Warnings, highlights, accent color | Can be hard to read on white. Cultural association with cowardice in some contexts. |
| **Green** | Growth, nature, success, safety, health | Success states, positive actions ("confirm", "go"), health/finance apps | In Islam, green is sacred. In Western finance, green means gain. |
| **Blue** | Trust, stability, calm, professionalism | Primary brand color for tech/finance/healthcare, links, info states | The world's most popular "favorite color." Facebook, LinkedIn, Twitter all use blue. |
| **Purple** | Luxury, creativity, wisdom, mystery | Premium tiers, creative tools, brand differentiation | Historically associated with royalty (purple dye was expensive). |
| **Pink** | Playfulness, romance, compassion, youth | Consumer products, lifestyle brands, accents | Increasingly used in tech (Dribbble, Lyft) to stand out from blue-dominated competitors. |
| **Black** | Sophistication, power, elegance, authority | Luxury brands, dark mode surfaces, high-contrast text | Universal elegance. Apple, Chanel, Nike use black prominently. |
| **White** | Cleanliness, simplicity, space, clarity | Backgrounds, cards, whitespace | In some East Asian cultures, white is associated with mourning. |
| **Gray** | Neutrality, balance, professionalism | Disabled states, borders, secondary text, backgrounds | The workhorse of UI. Most of your interface will be gray. |

> **Important:** Color psychology is descriptive, not prescriptive. These associations come from cultural context, not inherent meaning. Always validate color choices with your specific audience through user testing.

---

## 2.4 Building a Color Palette

A production color palette is not a random collection of pretty colors. It is a systematic toolkit designed to handle every situation your UI will encounter.

### The 60-30-10 Rule

A classic interior design principle that translates perfectly to UI:

| Proportion | Role | Example |
|---|---|---|
| **60%** | Dominant color — backgrounds, large surfaces | White, light gray, or dark surface in dark mode |
| **30%** | Secondary color — cards, sections, supporting surfaces | Slightly different neutral, or tinted background |
| **10%** | Accent color — CTAs, links, active states, focus indicators | Brand primary color |

```mermaid
graph LR
    subgraph "60-30-10 in Practice"
        D["60% — Background surfaces"]
        S["30% — Cards, sections, navigation"]
        A["10% — Buttons, links, focus rings"]
    end

    style D fill:#f5f5f5,stroke:#ddd,color:#333
    style S fill:#e0e0e0,stroke:#bbb,color:#333
    style A fill:#4a90d9,stroke:#2c5f8a,color:#fff
```

### Anatomy of a Complete Palette

| Category | Purpose | Typical Contents |
|---|---|---|
| **Primary** | Brand identity, main interactive color | 10-shade scale from 50 (lightest) to 900 (darkest) |
| **Secondary** | Supporting brand color, secondary actions | 10-shade scale |
| **Neutral** | Text, backgrounds, borders, dividers | 10-shade gray scale (the most used colors in your palette) |
| **Success** | Positive feedback, confirmations, completed states | Green scale (typically 3-5 shades) |
| **Warning** | Caution, non-critical alerts, pending states | Yellow/amber scale (3-5 shades) |
| **Error/Danger** | Errors, destructive actions, critical alerts | Red scale (3-5 shades) |
| **Info** | Informational messages, tips, neutral alerts | Blue scale (3-5 shades, can overlap with primary) |

### Building a 10-Shade Scale

For each color, generate a scale from very light (tint) to very dark (shade):

| Shade | Lightness (OKLCH) | Use Case |
|---|---|---|
| **50** | ~97% | Subtle backgrounds (selected row, hover state background) |
| **100** | ~93% | Light backgrounds (badges, tags, alert backgrounds) |
| **200** | ~85% | Borders on colored backgrounds |
| **300** | ~75% | Disabled text on light backgrounds |
| **400** | ~65% | Secondary icons, placeholder text |
| **500** | ~55% | **Base color** — the "brand" shade |
| **600** | ~47% | Hover states for interactive elements using the 500 |
| **700** | ~39% | Active/pressed states |
| **800** | ~31% | Text on light backgrounds |
| **900** | ~23% | Headings, high-contrast text |

> **Tool:** [Tailwind CSS Color Generator](https://uicolors.app/create) generates full 10-shade palettes from a single base color, producing values that work well as design tokens.

---

## 2.5 Color in UI

Color in user interfaces serves functional purposes beyond aesthetics. It communicates hierarchy, state, and meaning.

### Surface Hierarchy

Surfaces (backgrounds) use subtle color differences to create depth and grouping:

```mermaid
graph TB
    subgraph "Surface Hierarchy (Light Mode)"
        BG["Background — #FFFFFF (white)"]
        S1["Surface 1 — #F8F9FA (cards, panels)"]
        S2["Surface 2 — #F1F3F5 (nested cards, sections)"]
        S3["Surface 3 — #E9ECEF (input fields, wells)"]
    end

    BG --> S1 --> S2 --> S3

    style BG fill:#ffffff,stroke:#ddd,color:#333
    style S1 fill:#f8f9fa,stroke:#ddd,color:#333
    style S2 fill:#f1f3f5,stroke:#ddd,color:#333
    style S3 fill:#e9ecef,stroke:#ddd,color:#333
```

### Interactive State Colors

Every interactive element needs multiple color states:

| State | Description | Color Treatment |
|---|---|---|
| **Default** | Normal resting state | Base color (e.g., primary-500) |
| **Hover** | Mouse cursor is over the element | Slightly darker (primary-600) or subtle background tint |
| **Focus** | Element has keyboard focus | Visible focus ring (2px solid, offset, high-contrast color) |
| **Active / Pressed** | Currently being clicked or tapped | Darker still (primary-700) |
| **Disabled** | Not interactive | Reduced opacity (0.4-0.5) or gray replacement |
| **Loading** | Action in progress | Reduced opacity + spinner or skeleton |
| **Selected** | Currently chosen in a group | Tinted background (primary-50) + primary border or indicator |

### Status Colors

Status colors provide semantic meaning. They must work independently of color (for accessibility) but strongly reinforce the message:

| Status | Color | Hex Example | Usage |
|---|---|---|---|
| **Success** | Green | `#16A34A` | Confirmation messages, completed steps, positive metrics |
| **Warning** | Amber/Yellow | `#D97706` | Caution alerts, approaching limits, review needed |
| **Error** | Red | `#DC2626` | Validation errors, failed operations, destructive confirmations |
| **Info** | Blue | `#2563EB` | Informational banners, tips, neutral notifications |

> **Critical rule:** Never use color alone to communicate meaning. Always pair color with an icon, text label, or pattern. Approximately 8% of men and 0.5% of women have some form of color vision deficiency.

---

## 2.6 Dark Mode Design

Dark mode is not simply inverting your colors. It requires a distinct design approach to maintain readability, hierarchy, and aesthetics.

### Core Principles

```mermaid
graph TB
    DM[Dark Mode Design]
    DM --> P1["Invert surfaces, not colors"]
    DM --> P2["Reduce saturation"]
    DM --> P3["Use elevation through tints, not shadows"]
    DM --> P4["Adjust contrast — avoid pure white on pure black"]
    DM --> P5["Test all status colors for readability"]

    style DM fill:#1e1e1e,stroke:#444,color:#e0e0e0
    style P1 fill:#2d2d2d,stroke:#555,color:#e0e0e0
    style P2 fill:#2d2d2d,stroke:#555,color:#e0e0e0
    style P3 fill:#2d2d2d,stroke:#555,color:#e0e0e0
    style P4 fill:#2d2d2d,stroke:#555,color:#e0e0e0
    style P5 fill:#2d2d2d,stroke:#555,color:#e0e0e0
```

### Surface Hierarchy in Dark Mode

In light mode, higher surfaces are lighter. In dark mode, **higher surfaces are also lighter** (not darker). Elevation is communicated by adding white tint, following Material Design's approach:

| Surface Level | Light Mode | Dark Mode | Dark Mode Technique |
|---|---|---|---|
| Background | `#FFFFFF` | `#121212` | Base dark surface |
| Elevation 1 (cards) | `#F8F9FA` | `#1E1E1E` | 5% white overlay on base |
| Elevation 2 (raised cards) | `#F1F3F5` | `#232323` | 7% white overlay |
| Elevation 3 (dialogs) | `#E9ECEF` | `#282828` | 8% white overlay |
| Elevation 4 (menus) | `#DEE2E6` | `#2D2D2D` | 9% white overlay |

### Dark Mode Color Adjustments

| Element | Light Mode | Dark Mode Adjustment |
|---|---|---|
| **Body text** | `#1A1A1A` (near-black) | `#E0E0E0` (not pure white — reduces eye strain) |
| **Secondary text** | `#6B7280` | `#9CA3AF` (lighter gray — needs more contrast against dark BG) |
| **Primary color** | `hsl(217, 89%, 51%)` | `hsl(217, 80%, 62%)` — desaturated and lightened |
| **Success green** | `hsl(142, 71%, 45%)` | `hsl(142, 60%, 55%)` — lighter, less saturated |
| **Error red** | `hsl(0, 72%, 51%)` | `hsl(0, 65%, 60%)` — softer against dark |
| **Borders** | `#E5E7EB` | `#374151` — lighter than surface but still subtle |
| **Shadows** | `rgba(0,0,0,0.1)` | Shadows are invisible on dark surfaces — use border or tint instead |

### Common Dark Mode Mistakes

| Mistake | Why It Is Wrong | Fix |
|---|---|---|
| Pure black background (`#000000`) | Creates too much contrast with text. Causes "halation" where bright text bleeds on OLED. | Use `#121212` or `#1A1A1A` as your darkest surface. |
| Pure white text (`#FFFFFF`) | Excessive contrast causes eye strain, especially in low-light environments. | Use `#E0E0E0` or `#EBEBEB` for body text. |
| Using light-mode colors unchanged | Saturated colors that work on white backgrounds become garish on dark surfaces. | Desaturate by 10-20% and increase lightness by 10-15%. |
| Losing surface hierarchy | Making all dark surfaces the same shade. | Maintain at least 3 distinct surface levels with progressively lighter tints. |
| Relying on shadows for elevation | Shadows are nearly invisible against dark backgrounds. | Use subtle lighter borders or tinted surfaces to show elevation. |

---

## 2.7 Color Accessibility

Color accessibility is not optional. It is a legal requirement in many jurisdictions and a fundamental aspect of inclusive design.

### WCAG Contrast Requirements

The Web Content Accessibility Guidelines (WCAG) specify minimum contrast ratios between text and its background:

| Level | Normal Text (< 18px or < 14px bold) | Large Text (>= 18px or >= 14px bold) | Non-Text (UI components, icons) |
|---|---|---|---|
| **AA** (minimum) | **4.5:1** | **3:1** | **3:1** |
| **AAA** (enhanced) | **7:1** | **4.5:1** | Not defined |

```mermaid
graph TB
    CA[Color Accessibility]
    CA --> AA["WCAG AA — 4.5:1 for normal text"]
    CA --> AAA["WCAG AAA — 7:1 for normal text"]
    CA --> NC["Non-text UI — 3:1 minimum"]
    CA --> CB["Color blindness — never use color alone"]

    AA --> AA1["The minimum standard for all products"]
    AAA --> AAA1["Required for body text in some jurisdictions"]
    NC --> NC1["Buttons, inputs, icons, focus indicators"]
    CB --> CB1["Always pair color with icon, text, or pattern"]

    style CA fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style AA fill:#98c379,stroke:#6fa34e,color:#fff
    style AAA fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style NC fill:#f39c12,stroke:#c87f0a,color:#fff
    style CB fill:#c678dd,stroke:#9a5cb5,color:#fff
    style AA1 fill:#afd49a,stroke:#8fb47a,color:#333
    style AAA1 fill:#a3cdf7,stroke:#7ab0e0,color:#333
    style NC1 fill:#f5c96b,stroke:#d6a94b,color:#333
    style CB1 fill:#d49ae5,stroke:#b07ac5,color:#fff
```

### Contrast Examples

| Foreground | Background | Ratio | WCAG AA | WCAG AAA |
|---|---|---|---|---|
| `#000000` (black) | `#FFFFFF` (white) | 21:1 | Pass | Pass |
| `#333333` | `#FFFFFF` | 12.6:1 | Pass | Pass |
| `#6B7280` | `#FFFFFF` | 4.6:1 | Pass (normal text) | Fail |
| `#9CA3AF` | `#FFFFFF` | 2.9:1 | Fail | Fail |
| `#FFFFFF` | `#2563EB` (blue) | 4.6:1 | Pass (normal text) | Fail |
| `#FFFFFF` | `#16A34A` (green) | 3.1:1 | Fail (normal text), Pass (large text) | Fail |

> **That green example is critical.** Many "success green" colors fail WCAG AA for normal text on white. Always verify your status colors.

### Types of Color Vision Deficiency

| Type | Prevalence | Affected Colors | Design Implication |
|---|---|---|---|
| **Deuteranopia** (red-green) | ~6% of males | Red and green appear similar | Never use red vs. green as the only differentiator (e.g., for pass/fail) |
| **Protanopia** (red-green) | ~2% of males | Red appears darker, shifts toward green | Red warning indicators may be less visible |
| **Tritanopia** (blue-yellow) | ~0.01% | Blue and yellow appear similar | Rare, but affects blue/yellow color coding |
| **Achromatopsia** (total) | ~0.003% | No color perception, only luminance | Ensure all meaning is conveyed through luminance contrast and non-color cues |

### Accessible Color Strategies

1. **Always pair color with another cue.** Use icons (checkmark for success, X for error), text labels, and patterns/textures.
2. **Test with a color blindness simulator.** Chrome DevTools has one built in (Rendering panel > Emulate vision deficiencies).
3. **Use sufficient luminance contrast.** Even for users without CVD, low-contrast text is hard to read in bright sunlight, on cheap monitors, or as users age.
4. **Do not put red text on green backgrounds** (or vice versa). This is the single most common CVD-hostile pattern.
5. **Check every color combination.** Use tools like [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) or the Figma plugin "Stark."
6. **Design for grayscale first.** If your design still communicates hierarchy and meaning in grayscale, it will work for everyone.

### Tools for Checking Color Accessibility

| Tool | Type | What It Does |
|---|---|---|
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Web tool | Input foreground/background colors, get contrast ratio and WCAG pass/fail |
| [Stark](https://www.getstark.co/) | Figma/Sketch plugin | Contrast checking, color blindness simulation, accessibility audit |
| Chrome DevTools | Browser tool | Inspect element contrast ratios, simulate vision deficiencies |
| [Polypane](https://polypane.app/) | Browser | Side-by-side color blindness simulation of your live site |
| [Who Can Use](https://www.whocanuse.com/) | Web tool | Shows how a color combination appears for different vision types and contexts |
| [Color Oracle](https://colororacle.org/) | Desktop app | System-wide color blindness simulation for any application |

---

## Key Takeaways

1. **Typography is the most impactful visual design skill for UI.** Interfaces are mostly text. Getting type right — scale, measure, leading, font choice — makes everything else easier.

2. **x-Height matters more than point size.** When evaluating body text fonts, compare their x-heights. A font with a large x-height reads larger and more legible at the same nominal size.

3. **Limit yourself to 2 fonts and assign clear roles.** One for headings, one for body. Use weight and size for variation within each family rather than adding more fonts.

4. **Use a modular type scale.** Pick a mathematical ratio (1.250 for most projects) and generate your size steps from it. This creates automatic visual harmony.

5. **The 45--75 character line length rule is non-negotiable.** Set `max-width: 65ch` on your text containers. This single CSS rule dramatically improves readability.

6. **Use `clamp()` for responsive typography.** It provides smooth scaling between minimum and maximum sizes without breakpoint jumps.

7. **Optimize web font loading.** Use `font-display: swap`, preload critical fonts, use WOFF2, subset unused glyphs, and self-host when possible.

8. **Learn OKLCH.** It is the perceptually uniform color space that makes palette generation, dark mode, and accessibility much more predictable than HSL.

9. **Follow the 60-30-10 rule.** 60% neutral backgrounds, 30% supporting surfaces, 10% accent/brand color. This prevents color overload.

10. **Dark mode is not an inversion.** Invert surfaces, reduce saturation, use tinted overlays for elevation, and avoid pure black/pure white.

11. **Never use color alone for meaning.** Always pair color with icons, text labels, or patterns. Approximately 8% of men have some form of color vision deficiency.

12. **Check every text color combination for WCAG AA (4.5:1).** There are no exceptions. Use automated tools to verify.

---

## References

### Typography

- [Butterick's Practical Typography](https://practicaltypography.com/) — The best free online resource for typography fundamentals, by Matthew Butterick
- [Google Fonts](https://fonts.google.com/) — Free, open-source font library with excellent knowledge section
- [Type Scale Calculator](https://type-scale.com/) — Interactive modular scale preview tool
- [Utopia.fyi](https://utopia.fyi/type/calculator/) — Fluid responsive type scale generator using clamp()
- [The Elements of Typographic Style Applied to the Web](http://webtypography.net/) — Robert Bringhurst's classic principles adapted for web
- [Font loading best practices (web.dev)](https://web.dev/articles/font-best-practices) — Google's comprehensive guide to web font performance
- [Variable Fonts Guide (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_fonts/Variable_fonts_guide) — Mozilla's documentation on variable fonts

### Color

- [Color theory for designers (Smashing Magazine)](https://www.smashingmagazine.com/2010/01/color-theory-for-designers-part-1-the-meaning-of-color/) — A foundational series on color theory in design
- [OKLCH Color Picker](https://oklch.com/) — Interactive OKLCH color space explorer and picker
- [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) — The standard tool for checking WCAG contrast ratios
- [Material Design Color System](https://m3.material.io/styles/color/overview) — Google's systematic approach to color in UI
- [Who Can Use](https://www.whocanuse.com/) — Color combination accessibility checker showing impact on different vision types
- [Tailwind CSS Color Palette Generator](https://uicolors.app/create) — Generate 10-shade scales from a single color
- [A Perceptual Color Space for Image Processing (Oklab)](https://bottosson.github.io/posts/oklab/) — Bjorn Ottosson's original post introducing the Oklab/OKLCH color space
- [WCAG 2.2 Understanding Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) — The W3C's official guidance on contrast requirements

---

**Previous page:** [Section Overview](README.md)
**Next page:** [Layout & Spacing](layout-and-spacing.md)
