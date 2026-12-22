# Atomic Design & Design Systems

> **TL;DR**
>
> Atomic Design decomposes interfaces into five hierarchical levels -- atoms, molecules,
> organisms, templates, and pages -- giving teams a shared vocabulary for component
> granularity. Design tokens encode visual decisions (colors, spacing, typography) in
> platform-agnostic formats so a single source of truth can drive CSS, iOS, Android, and
> more. A design system combines a design language, component library, and pattern library
> under a governance model that treats the system as an internal product. Finally, good
> component API design favors composition over configuration, builds accessibility in from
> the start, and keeps the public surface area minimal.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Atomic Design Methodology](#atomic-design-methodology)
  - [The Five Levels](#the-five-levels)
  - [Concrete Examples at Every Level](#concrete-examples-at-every-level)
  - [Mapping Atomic Design to Frameworks](#mapping-atomic-design-to-frameworks)
  - [Benefits of Atomic Design](#benefits-of-atomic-design)
  - [Criticisms and Limitations](#criticisms-and-limitations)
- [Design Tokens](#design-tokens)
  - [What Are Design Tokens?](#what-are-design-tokens)
  - [Token Categories](#token-categories)
  - [Token Naming Conventions](#token-naming-conventions)
  - [Token Formats and Tooling](#token-formats-and-tooling)
  - [Multi-Platform Token Delivery](#multi-platform-token-delivery)
- [Design Systems](#design-systems)
  - [What Makes a Design System](#what-makes-a-design-system)
  - [The Three Pillars](#the-three-pillars)
  - [Design System Maturity Model](#design-system-maturity-model)
  - [Governance](#governance)
  - [Documentation](#documentation)
  - [Adoption Challenges](#adoption-challenges)
- [Component API Design](#component-api-design)
  - [API Design Principles](#api-design-principles)
  - [Controlled vs Uncontrolled Components](#controlled-vs-uncontrolled-components)
  - [Compound Components Pattern](#compound-components-pattern)
  - [Polymorphic Components](#polymorphic-components)
  - [Accessibility: Built-In vs Bolt-On](#accessibility-built-in-vs-bolt-on)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Every product team eventually hits the same wall: designers create beautiful mockups, but
the implemented UI drifts from the spec. Different developers build subtly different buttons.
A "quick redesign" turns into a month-long project because the same color value is
hardcoded in 347 places. Spacing is inconsistent. The mobile app looks nothing like the web
app.

These are not individual failures -- they are systemic problems that arise when teams lack a
shared component architecture and a governing design system. Atomic Design provides the
mental model for structuring components. Design tokens provide the mechanism for encoding
design decisions. Design systems provide the organizational discipline for maintaining
consistency at scale. And thoughtful component API design ensures that the components
themselves are a joy to use for both developers and end users.

Understanding these concepts is essential whether you are a solo developer building a side
project or a design engineer at a company with dozens of product teams. The principles scale
in both directions.

---

## Atomic Design Methodology

Brad Frost introduced Atomic Design in 2013, drawing an analogy from chemistry: just as all
matter is composed of atoms that combine into molecules and larger structures, all
interfaces are composed of small, reusable pieces that combine into progressively more
complex assemblies.

### The Five Levels

```mermaid
flowchart LR
    A["Atoms"] --> B["Molecules"]
    B --> C["Organisms"]
    C --> D["Templates"]
    D --> E["Pages"]

    style A fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#98d8c8,stroke:#333,color:#333
    style D fill:#f7dc6f,stroke:#333,color:#333
    style E fill:#e06c75,stroke:#333,color:#fff
```

#### Level 1: Atoms

Atoms are the smallest, indivisible UI elements. They cannot be broken down further without
ceasing to be functional. Atoms include:

- HTML elements: `<button>`, `<input>`, `<label>`, `<img>`
- Design tokens applied visually: a color swatch, a font size, a spacing unit
- Icons, avatars, badges, dividers

Atoms are not useful on their own in most cases -- a label without an input, or a button
with no context -- but they are the fundamental building blocks.

```
// Atom: Button
<Button variant="primary" size="md">
  Submit
</Button>

// Atom: Text Input
<TextInput placeholder="Enter your email" />

// Atom: Icon
<Icon name="search" size={16} />
```

#### Level 2: Molecules

Molecules are small groups of atoms that function together as a unit. The key distinction
is that a molecule does something that its individual atoms cannot do alone.

- A **search field** = text input (atom) + button (atom) + icon (atom)
- A **form field** = label (atom) + input (atom) + helper text (atom) + error message (atom)
- A **media object** = image (atom) + heading (atom) + paragraph (atom)

```
// Molecule: Search Field
<SearchField>
  <Icon name="search" />
  <TextInput placeholder="Search..." />
  <Button variant="ghost">Go</Button>
</SearchField>
```

#### Level 3: Organisms

Organisms are relatively complex UI sections composed of molecules and/or atoms. They form
distinct sections of an interface.

- A **site header** = logo (atom) + navigation (molecule) + search field (molecule) + user
  menu (molecule)
- A **product card grid** = multiple product cards (molecules) arranged in a layout
- A **comment section** = comment form (molecule) + comment list (multiple comment
  molecules)

```
// Organism: Site Header
<Header>
  <Logo />
  <Navigation items={navItems} />
  <SearchField />
  <UserMenu user={currentUser} />
</Header>
```

#### Level 4: Templates

Templates are page-level layouts that define the content structure without using real data.
They establish the skeleton -- where organisms sit in relation to each other, how the grid
is structured, and what the information hierarchy looks like.

- A **blog post template** = header (organism) + sidebar (organism) + article area
  (placeholder) + footer (organism)
- A **dashboard template** = top bar (organism) + side navigation (organism) + main content
  grid (layout) + widget slots (placeholders)

Templates are the first level where you see the overall design of a page, but they use
placeholder content (lorem ipsum, gray boxes) rather than real data.

#### Level 5: Pages

Pages are specific instances of templates filled with real, representative content. This is
where you validate that the design actually works with real data: long product names, missing
images, edge-case quantities, localized text that is three times longer in German.

- A **blog post page** = blog post template filled with an actual article, real author
  photo, actual comments
- A **search results page** = search template showing results for "running shoes" with
  real product data

Pages are not a separate component in code -- they are the rendered output of templates with
real data injected.

### Concrete Examples at Every Level

```mermaid
flowchart TD
    subgraph Pages
        P1["Homepage with<br/>real content"]
        P2["Product page for<br/>'Nike Air Max 90'"]
    end

    subgraph Templates
        T1["Homepage<br/>Template"]
        T2["Product Detail<br/>Template"]
    end

    subgraph Organisms
        O1["Site Header"]
        O2["Product Card Grid"]
        O3["Footer"]
        O4["Product Detail<br/>Section"]
    end

    subgraph Molecules
        M1["Search Field"]
        M2["Product Card"]
        M3["Navigation Menu"]
        M4["Price Display"]
        M5["Rating Stars"]
    end

    subgraph Atoms
        A1["Button"]
        A2["Text Input"]
        A3["Icon"]
        A4["Image"]
        A5["Label"]
        A6["Badge"]
    end

    P1 --> T1
    P2 --> T2
    T1 --> O1
    T1 --> O2
    T1 --> O3
    T2 --> O1
    T2 --> O4
    T2 --> O3
    O1 --> M1
    O1 --> M3
    O2 --> M2
    O4 --> M4
    O4 --> M5
    M1 --> A2
    M1 --> A1
    M1 --> A3
    M2 --> A4
    M2 --> A5
    M2 --> A6
    M4 --> A5
    M5 --> A3

    style P1 fill:#e06c75,stroke:#333,color:#fff
    style P2 fill:#e06c75,stroke:#333,color:#fff
    style T1 fill:#f7dc6f,stroke:#333,color:#333
    style T2 fill:#f7dc6f,stroke:#333,color:#333
    style O1 fill:#98d8c8,stroke:#333,color:#333
    style O2 fill:#98d8c8,stroke:#333,color:#333
    style O3 fill:#98d8c8,stroke:#333,color:#333
    style O4 fill:#98d8c8,stroke:#333,color:#333
    style M1 fill:#7cc4f5,stroke:#333,color:#fff
    style M2 fill:#7cc4f5,stroke:#333,color:#fff
    style M3 fill:#7cc4f5,stroke:#333,color:#fff
    style M4 fill:#7cc4f5,stroke:#333,color:#fff
    style M5 fill:#7cc4f5,stroke:#333,color:#fff
    style A1 fill:#61afef,stroke:#333,color:#fff
    style A2 fill:#61afef,stroke:#333,color:#fff
    style A3 fill:#61afef,stroke:#333,color:#fff
    style A4 fill:#61afef,stroke:#333,color:#fff
    style A5 fill:#61afef,stroke:#333,color:#fff
    style A6 fill:#61afef,stroke:#333,color:#fff
```

| Level | Example | Composed Of |
|-------|---------|-------------|
| Atom | `<Button>` | Self-contained HTML element with styles |
| Atom | `<TextInput>` | Self-contained input with label hook |
| Molecule | `<SearchField>` | TextInput + Button + Icon |
| Molecule | `<ProductCard>` | Image + Label + Badge + Button |
| Organism | `<SiteHeader>` | Logo + Navigation + SearchField + UserMenu |
| Organism | `<ProductGrid>` | Multiple ProductCards in a layout grid |
| Template | `<HomepageTemplate>` | SiteHeader + HeroBanner + ProductGrid + Footer |
| Page | Homepage | HomepageTemplate with real content from CMS |

### Mapping Atomic Design to Frameworks

The Atomic Design hierarchy maps naturally to component-based frameworks, although the
exact directory structure varies by team preference.

| Atomic Level | React | Vue | Angular |
|-------------|-------|-----|---------|
| Atoms | `src/components/atoms/Button.tsx` | `src/components/atoms/BaseButton.vue` | `src/app/atoms/button/button.component.ts` |
| Molecules | `src/components/molecules/SearchField.tsx` | `src/components/molecules/SearchField.vue` | `src/app/molecules/search-field/` |
| Organisms | `src/components/organisms/Header.tsx` | `src/components/organisms/AppHeader.vue` | `src/app/organisms/header/` |
| Templates | `src/templates/BlogTemplate.tsx` | `src/layouts/BlogLayout.vue` | `src/app/templates/blog/` |
| Pages | `src/pages/BlogPost.tsx` | `src/pages/BlogPost.vue` | `src/app/pages/blog-post/` |

A common alternative is to skip the atomic naming and use a simpler `primitives/` vs
`composites/` or `base/` vs `features/` split. The exact naming matters less than having a
consistent, agreed-upon taxonomy.

```mermaid
flowchart TD
    subgraph "React Project Structure"
        direction TB
        SRC["src/"]
        COMP["components/"]
        ATOMS["atoms/"]
        MOL["molecules/"]
        ORG["organisms/"]
        TMPL["templates/"]
        PAGES["pages/"]

        SRC --> COMP
        COMP --> ATOMS
        COMP --> MOL
        COMP --> ORG
        SRC --> TMPL
        SRC --> PAGES

        A1F["Button.tsx"]
        A2F["Input.tsx"]
        A3F["Icon.tsx"]
        M1F["SearchField.tsx"]
        M2F["FormField.tsx"]
        O1F["Header.tsx"]
        O2F["Footer.tsx"]
        T1F["DashboardLayout.tsx"]
        P1F["Dashboard.tsx"]

        ATOMS --> A1F
        ATOMS --> A2F
        ATOMS --> A3F
        MOL --> M1F
        MOL --> M2F
        ORG --> O1F
        ORG --> O2F
        TMPL --> T1F
        PAGES --> P1F
    end

    style SRC fill:#61afef,stroke:#333,color:#fff
    style COMP fill:#7cc4f5,stroke:#333,color:#fff
    style ATOMS fill:#98d8c8,stroke:#333,color:#333
    style MOL fill:#98d8c8,stroke:#333,color:#333
    style ORG fill:#98d8c8,stroke:#333,color:#333
    style TMPL fill:#f7dc6f,stroke:#333,color:#333
    style PAGES fill:#e06c75,stroke:#333,color:#fff
```

### Benefits of Atomic Design

1. **Shared vocabulary.** Designers and developers can discuss components at the same level
   of abstraction. "That molecule needs a new atom" is more precise than "that thing needs a
   new thingy."

2. **Reusability by design.** When you build atoms first, you naturally create reusable
   pieces. The same `<Button>` atom appears in dozens of molecules and organisms.

3. **Consistency.** All search fields across the product use the same `<SearchField>`
   molecule, which means the same spacing, the same icon, the same interaction behavior.

4. **Parallel development.** Different developers can work on different levels of the
   hierarchy simultaneously without stepping on each other.

5. **Testing efficiency.** Atoms can be unit tested in isolation. Molecules need only
   integration tests for how atoms work together. This reduces the combinatorial explosion
   of test cases.

### Criticisms and Limitations

| Criticism | Detail | Mitigation |
|-----------|--------|------------|
| **Rigid categorization** | Not every component fits neatly into one level. Is a dropdown an atom or a molecule? | Treat the levels as guidelines, not laws. Discuss edge cases as a team and document decisions. |
| **Over-engineering** | Small projects do not need five levels of hierarchy. A todo app does not need "organisms." | Scale the methodology to fit the project. Use two or three levels for small projects. |
| **Chemistry metaphor confusion** | The atomic metaphor can confuse non-technical stakeholders. "Molecule" means nothing to a product manager. | Use simpler labels in stakeholder communication: "small components," "sections," "layouts." |
| **Template vs Page distinction** | The difference between templates and pages is not always clear in code, especially with server-rendered frameworks. | In practice, templates are layout components and pages are route-level data fetching. The distinction is conceptual, not always structural. |
| **Dependency direction** | Strictly forbidding upward dependencies (an atom cannot depend on a molecule) can be impractical. | Allow pragmatic exceptions with clear documentation of why the dependency exists. |

---

## Design Tokens

### What Are Design Tokens?

Design tokens are the **platform-agnostic representation of design decisions**. They are the
single source of truth for the visual attributes of a design system -- colors, spacing,
typography, shadows, motion, and more -- stored in a format that can be transformed into any
platform's native format.

The concept was pioneered by Salesforce's design system team (Lightning Design System) and
has since been adopted across the industry. The W3C Design Tokens Community Group is working
on a standardized specification (the Design Tokens Format Module).

```mermaid
flowchart LR
    A["Design Decisions<br/>(Figma, Sketch)"] --> B["Token Definition<br/>(JSON/YAML)"]
    B --> C["Build Tool<br/>(Style Dictionary)"]
    C --> D["CSS Custom<br/>Properties"]
    C --> E["Tailwind<br/>Config"]
    C --> F["iOS Swift<br/>Constants"]
    C --> G["Android XML<br/>Resources"]
    C --> H["React Native<br/>Styles"]

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#98d8c8,stroke:#333,color:#333
    style D fill:#f7dc6f,stroke:#333,color:#333
    style E fill:#f7dc6f,stroke:#333,color:#333
    style F fill:#f7dc6f,stroke:#333,color:#333
    style G fill:#f7dc6f,stroke:#333,color:#333
    style H fill:#f7dc6f,stroke:#333,color:#333
```

Think of tokens as **named design decisions** rather than raw values. Instead of
`#1a73e8`, you have `color-primary-500`. Instead of `16px`, you have `spacing-md`. Instead
of `0 2px 4px rgba(0,0,0,0.1)`, you have `shadow-sm`.

### Token Categories

| Category | Examples | Purpose |
|----------|----------|---------|
| **Color** | `color-primary-500`, `color-neutral-100`, `color-error-600` | Brand colors, semantic colors, neutral palette |
| **Spacing** | `spacing-xs` (4px), `spacing-sm` (8px), `spacing-md` (16px) | Consistent rhythm and whitespace |
| **Typography** | `font-family-sans`, `font-size-lg`, `font-weight-bold`, `line-height-tight` | Font stacks, sizes, weights, line heights |
| **Shadows** | `shadow-sm`, `shadow-md`, `shadow-lg` | Elevation and depth |
| **Borders** | `border-radius-sm`, `border-width-thin`, `border-color-default` | Border styling |
| **Motion** | `duration-fast` (150ms), `duration-normal` (300ms), `easing-ease-out` | Animation timing and curves |
| **Breakpoints** | `breakpoint-sm` (640px), `breakpoint-md` (768px), `breakpoint-lg` (1024px) | Responsive layout thresholds |
| **Z-index** | `z-index-dropdown` (1000), `z-index-modal` (1400), `z-index-toast` (1700) | Stacking order management |
| **Opacity** | `opacity-disabled` (0.5), `opacity-overlay` (0.7) | Transparency levels |
| **Size** | `size-icon-sm` (16px), `size-icon-md` (24px), `size-avatar-lg` (48px) | Component-specific sizing |

### Token Naming Conventions

Token naming is one of the most debated aspects of design systems. There are two primary
approaches, and most mature systems use both in a tiered structure.

#### Primitive (Global) Tokens

Primitive tokens define raw values with no semantic meaning. They are the palette.

```json
{
  "color": {
    "blue": {
      "100": { "value": "#dbeafe" },
      "200": { "value": "#bfdbfe" },
      "300": { "value": "#93c5fd" },
      "400": { "value": "#60a5fa" },
      "500": { "value": "#3b82f6" },
      "600": { "value": "#2563eb" },
      "700": { "value": "#1d4ed8" },
      "800": { "value": "#1e40af" },
      "900": { "value": "#1e3a8a" }
    },
    "red": {
      "500": { "value": "#ef4444" },
      "600": { "value": "#dc2626" }
    }
  },
  "spacing": {
    "0": { "value": "0px" },
    "1": { "value": "4px" },
    "2": { "value": "8px" },
    "3": { "value": "12px" },
    "4": { "value": "16px" },
    "6": { "value": "24px" },
    "8": { "value": "32px" }
  }
}
```

#### Semantic (Alias) Tokens

Semantic tokens reference primitive tokens and assign meaning. They describe *purpose*,
not *appearance*.

```json
{
  "color": {
    "primary": { "value": "{color.blue.600}" },
    "primary-hover": { "value": "{color.blue.700}" },
    "error": { "value": "{color.red.600}" },
    "error-bg": { "value": "{color.red.100}" },
    "text-primary": { "value": "{color.neutral.900}" },
    "text-secondary": { "value": "{color.neutral.600}" },
    "bg-surface": { "value": "{color.white}" },
    "bg-muted": { "value": "{color.neutral.100}" }
  },
  "spacing": {
    "component-padding": { "value": "{spacing.4}" },
    "section-gap": { "value": "{spacing.8}" },
    "inline-gap": { "value": "{spacing.2}" }
  }
}
```

#### Component-Specific Tokens (Optional Third Tier)

Some systems add a third tier that scopes tokens to specific components:

```json
{
  "button": {
    "padding-x": { "value": "{spacing.component-padding}" },
    "padding-y": { "value": "{spacing.2}" },
    "border-radius": { "value": "{border-radius.md}" },
    "primary-bg": { "value": "{color.primary}" },
    "primary-bg-hover": { "value": "{color.primary-hover}" },
    "primary-text": { "value": "{color.white}" }
  }
}
```

```mermaid
flowchart TD
    subgraph "Tier 1: Primitive"
        P1["color.blue.600<br/>#2563eb"]
        P2["color.blue.700<br/>#1d4ed8"]
        P3["spacing.4<br/>16px"]
        P4["border-radius.md<br/>6px"]
    end

    subgraph "Tier 2: Semantic"
        S1["color.primary<br/>→ color.blue.600"]
        S2["color.primary-hover<br/>→ color.blue.700"]
        S3["spacing.component-padding<br/>→ spacing.4"]
    end

    subgraph "Tier 3: Component"
        C1["button.primary-bg<br/>→ color.primary"]
        C2["button.primary-bg-hover<br/>→ color.primary-hover"]
        C3["button.padding-x<br/>→ spacing.component-padding"]
        C4["button.border-radius<br/>→ border-radius.md"]
    end

    P1 --> S1
    P2 --> S2
    P3 --> S3
    S1 --> C1
    S2 --> C2
    S3 --> C3
    P4 --> C4

    style P1 fill:#61afef,stroke:#333,color:#fff
    style P2 fill:#61afef,stroke:#333,color:#fff
    style P3 fill:#61afef,stroke:#333,color:#fff
    style P4 fill:#61afef,stroke:#333,color:#fff
    style S1 fill:#7cc4f5,stroke:#333,color:#fff
    style S2 fill:#7cc4f5,stroke:#333,color:#fff
    style S3 fill:#7cc4f5,stroke:#333,color:#fff
    style C1 fill:#98d8c8,stroke:#333,color:#333
    style C2 fill:#98d8c8,stroke:#333,color:#333
    style C3 fill:#98d8c8,stroke:#333,color:#333
    style C4 fill:#98d8c8,stroke:#333,color:#333
```

#### Why the Tier Structure Matters

- **Theming.** To create a dark theme, you only swap the semantic tier. `color.primary`
  points to `color.blue.300` instead of `color.blue.600`. No component code changes.
- **Rebranding.** To change the brand color, you update primitive tokens. Every semantic
  and component token that references them updates automatically.
- **Platform adaptation.** Semantic tokens can resolve to different primitive values on
  iOS vs Android to respect platform conventions.

### Token Formats and Tooling

| Tool | Format | Strengths |
|------|--------|-----------|
| **Style Dictionary** (Amazon) | JSON/JSONC | Industry standard build tool; highly extensible transform pipeline; multi-platform output |
| **Tokens Studio** (Figma plugin) | JSON (W3C draft) | Direct Figma integration; syncs tokens between design and code via Git |
| **Theo** (Salesforce) | JSON/YAML | Predecessor to Style Dictionary; simpler API; good for Salesforce ecosystem |
| **W3C Design Tokens Format** | JSON | Emerging standard; vendor-neutral; supported by Tokens Studio, Style Dictionary v4 |
| **Tailwind CSS Config** | JavaScript | Not a token format per se, but serves as a token source for Tailwind projects |

A typical Style Dictionary token file:

```json
{
  "$type": "color",
  "primary": {
    "$value": "#2563eb",
    "$description": "Primary brand color used for CTAs and key interactive elements"
  },
  "primary-hover": {
    "$value": "#1d4ed8",
    "$description": "Hover state for primary color"
  }
}
```

### Multi-Platform Token Delivery

The power of design tokens is that a single source definition generates platform-native
outputs.

**CSS Custom Properties:**

```css
:root {
  --color-primary: #2563eb;
  --color-primary-hover: #1d4ed8;
  --spacing-md: 16px;
  --font-size-base: 1rem;
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
}
```

**Tailwind CSS Config:**

```js
module.exports = {
  theme: {
    colors: {
      primary: {
        DEFAULT: '#2563eb',
        hover: '#1d4ed8',
      },
    },
    spacing: {
      md: '16px',
    },
  },
};
```

**iOS Swift:**

```swift
public enum ColorTokens {
    public static let primary = UIColor(hex: "#2563eb")
    public static let primaryHover = UIColor(hex: "#1d4ed8")
}

public enum SpacingTokens {
    public static let md: CGFloat = 16
}
```

**Android XML:**

```xml
<resources>
    <color name="color_primary">#2563eb</color>
    <color name="color_primary_hover">#1d4ed8</color>
    <dimen name="spacing_md">16dp</dimen>
</resources>
```

```mermaid
flowchart TD
    SOURCE["tokens.json<br/>(Single Source of Truth)"]

    SD["Style Dictionary<br/>Build Pipeline"]
    SOURCE --> SD

    CSS["CSS Variables<br/>:root { --color-primary: ... }"]
    SCSS["SCSS Variables<br/>$color-primary: ..."]
    TW["Tailwind Config<br/>theme.colors.primary"]
    IOS["iOS Swift Constants<br/>ColorTokens.primary"]
    AND["Android Resources<br/>@color/color_primary"]
    RN["React Native<br/>StyleSheet"]

    SD --> CSS
    SD --> SCSS
    SD --> TW
    SD --> IOS
    SD --> AND
    SD --> RN

    style SOURCE fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style SD fill:#98d8c8,stroke:#333,color:#333
    style CSS fill:#f7dc6f,stroke:#333,color:#333
    style SCSS fill:#f7dc6f,stroke:#333,color:#333
    style TW fill:#f7dc6f,stroke:#333,color:#333
    style IOS fill:#f7dc6f,stroke:#333,color:#333
    style AND fill:#f7dc6f,stroke:#333,color:#333
    style RN fill:#f7dc6f,stroke:#333,color:#333
```

---

## Design Systems

### What Makes a Design System

A design system is **not just a component library**. A component library is a collection of
reusable UI components. A design system is a complete ecosystem that includes the
components, the design language that governs them, the documentation that teaches them, and
the governance process that maintains them.

| Artifact | Component Library | Design System |
|----------|------------------|---------------|
| Reusable components | Yes | Yes |
| Design tokens | Sometimes | Yes |
| Usage guidelines | Rarely | Yes |
| Interaction patterns | No | Yes |
| Content guidelines | No | Often |
| Accessibility standards | Ad hoc | Systematic |
| Governance process | No | Yes |
| Versioning strategy | npm version | Coordinated release process |
| Figma/design tool parity | Rare | Expected |
| Contribution model | Informal | Formalized |

### The Three Pillars

```mermaid
flowchart TD
    DS["Design System"]

    DL["Design Language"]
    CL["Component Library"]
    PL["Pattern Library"]

    DS --> DL
    DS --> CL
    DS --> PL

    DL1["Brand guidelines"]
    DL2["Design principles"]
    DL3["Design tokens"]
    DL4["Tone and voice"]
    DL5["Iconography standards"]

    CL1["UI components"]
    CL2["Component variants"]
    CL3["Component API docs"]
    CL4["Storybook stories"]
    CL5["Unit/integration tests"]

    PL1["Page layouts"]
    PL2["Form patterns"]
    PL3["Navigation patterns"]
    PL4["Error handling patterns"]
    PL5["Loading state patterns"]

    DL --> DL1
    DL --> DL2
    DL --> DL3
    DL --> DL4
    DL --> DL5

    CL --> CL1
    CL --> CL2
    CL --> CL3
    CL --> CL4
    CL --> CL5

    PL --> PL1
    PL --> PL2
    PL --> PL3
    PL --> PL4
    PL --> PL5

    style DS fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style DL fill:#7cc4f5,stroke:#333,color:#fff
    style CL fill:#98d8c8,stroke:#333,color:#333
    style PL fill:#f7dc6f,stroke:#333,color:#333
    style DL1 fill:#7cc4f5,stroke:#333,color:#fff
    style DL2 fill:#7cc4f5,stroke:#333,color:#fff
    style DL3 fill:#7cc4f5,stroke:#333,color:#fff
    style DL4 fill:#7cc4f5,stroke:#333,color:#fff
    style DL5 fill:#7cc4f5,stroke:#333,color:#fff
    style CL1 fill:#98d8c8,stroke:#333,color:#333
    style CL2 fill:#98d8c8,stroke:#333,color:#333
    style CL3 fill:#98d8c8,stroke:#333,color:#333
    style CL4 fill:#98d8c8,stroke:#333,color:#333
    style CL5 fill:#98d8c8,stroke:#333,color:#333
    style PL1 fill:#f7dc6f,stroke:#333,color:#333
    style PL2 fill:#f7dc6f,stroke:#333,color:#333
    style PL3 fill:#f7dc6f,stroke:#333,color:#333
    style PL4 fill:#f7dc6f,stroke:#333,color:#333
    style PL5 fill:#f7dc6f,stroke:#333,color:#333
```

**Pillar 1: Design Language** defines the visual and verbal identity. It answers "what does
our brand look, feel, and sound like?" This includes design principles (e.g., "clarity over
cleverness"), color palettes, typography scales, spacing systems, iconography guidelines,
illustration styles, motion principles, and content/voice guidelines.

**Pillar 2: Component Library** is the coded implementation of the design language. Each
component encodes design tokens, interaction behaviors, accessibility requirements, and a
public API. Components are versioned, tested, and documented.

**Pillar 3: Pattern Library** provides guidance on how to combine components to solve common
UX problems. While a component library tells you *what* a date picker looks like and how it
works, a pattern library tells you *when* to use a date picker vs a text input with date
validation, how to lay out a multi-step form, and what error handling strategy to use for
inline editing.

### Design System Maturity Model

```mermaid
flowchart LR
    L1["Level 1<br/>Style Guide"]
    L2["Level 2<br/>Component<br/>Library"]
    L3["Level 3<br/>Design System"]
    L4["Level 4<br/>Design System<br/>Ecosystem"]

    L1 --> L2
    L2 --> L3
    L3 --> L4

    style L1 fill:#e06c75,stroke:#333,color:#fff
    style L2 fill:#f7dc6f,stroke:#333,color:#333
    style L3 fill:#98d8c8,stroke:#333,color:#333
    style L4 fill:#61afef,stroke:#333,color:#fff
```

| Level | Name | Characteristics |
|-------|------|----------------|
| 1 | **Style Guide** | Static document (PDF or wiki) with color values, font names, spacing guidelines. No code. Quickly becomes outdated. |
| 2 | **Component Library** | Coded, reusable components published as an npm package. Basic documentation. One-way flow from library to consumers. |
| 3 | **Design System** | Component library + design tokens + pattern library + usage guidelines + contribution process. Figma and code stay in sync. |
| 4 | **Design System Ecosystem** | Fully integrated with CI/CD. Visual regression testing. Automated token syncing between Figma and code. Plugins and extensions. Community of contributors across multiple teams. Metrics dashboards tracking adoption. |

Most organizations are at Level 1 or 2. Reaching Level 3 requires dedicated staffing.
Level 4 is the domain of large organizations like Google (Material Design), Microsoft
(Fluent), Adobe (Spectrum), Atlassian, and Shopify (Polaris).

### Governance

Design system governance answers three critical questions: **Who owns it? How do people
contribute? How is it versioned?**

#### Ownership Models

```mermaid
flowchart TD
    subgraph "Centralized"
        CT["Dedicated DS Team"]
        CT --> P1["Product Team A"]
        CT --> P2["Product Team B"]
        CT --> P3["Product Team C"]
    end

    subgraph "Federated"
        FT["DS Core Team"]
        FC1["Contributor<br/>Team A"]
        FC2["Contributor<br/>Team B"]
        FC3["Contributor<br/>Team C"]
        FT <--> FC1
        FT <--> FC2
        FT <--> FC3
    end

    subgraph "Decentralized"
        DT1["Team A<br/>owns Button"]
        DT2["Team B<br/>owns Modal"]
        DT3["Team C<br/>owns Table"]
        DT1 <--> DT2
        DT2 <--> DT3
        DT1 <--> DT3
    end

    style CT fill:#61afef,stroke:#333,color:#fff
    style FT fill:#98d8c8,stroke:#333,color:#333
    style DT1 fill:#f7dc6f,stroke:#333,color:#333
    style DT2 fill:#f7dc6f,stroke:#333,color:#333
    style DT3 fill:#f7dc6f,stroke:#333,color:#333
```

| Model | Pros | Cons |
|-------|------|------|
| **Centralized** | Consistent quality; clear ownership; dedicated resources | Bottleneck for new components; may not understand product-specific needs |
| **Federated** | Scales across teams; shared ownership; diverse perspectives | Requires strong coordination; inconsistent quality without review gates |
| **Decentralized** | Fast iteration; teams own what they know best | Fragmentation; inconsistency; duplication; hard to maintain coherence |

The **federated model** (sometimes called "inner source") is the most common approach for
mid-to-large organizations. A small core team maintains the infrastructure, review process,
and overall direction, while product teams contribute components based on their domain
expertise.

#### Contribution Process

A healthy contribution model typically follows this workflow:

```mermaid
flowchart TD
    A["1. Proposal<br/>RFC or GitHub Issue"] --> B["2. Design Review<br/>Design team approval"]
    B --> C["3. Implementation<br/>Code + tests + docs"]
    C --> D["4. Code Review<br/>DS team review"]
    D --> E["5. Visual Review<br/>Storybook + Chromatic"]
    E --> F["6. Release<br/>Versioned npm publish"]
    F --> G["7. Announcement<br/>Changelog + migration guide"]

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#7cc4f5,stroke:#333,color:#fff
    style D fill:#98d8c8,stroke:#333,color:#333
    style E fill:#98d8c8,stroke:#333,color:#333
    style F fill:#f7dc6f,stroke:#333,color:#333
    style G fill:#f7dc6f,stroke:#333,color:#333
```

#### Versioning Strategy

Design systems should follow **semantic versioning** (semver):

- **Patch** (1.0.x): Bug fixes, token value adjustments that do not change visual output
- **Minor** (1.x.0): New components, new component variants, new tokens
- **Major** (x.0.0): Breaking API changes, removed components, token renames

Some systems use **calendar versioning** (calver) instead -- e.g., Material Design 3
(2021), Carbon v11 (2022). This works well when the system evolves in coordinated releases
rather than continuous delivery.

### Documentation

Documentation is the primary interface between a design system team and its consumers.
Without excellent documentation, even a well-built system will fail to gain adoption.

| Tool | Purpose | Strengths |
|------|---------|-----------|
| **Storybook** | Interactive component playground | Industry standard; framework-agnostic; rich addon ecosystem; supports visual testing |
| **Docusaurus** | Documentation website | MDX support; versioning; search; great for writing prose alongside code |
| **Zeroheight** | Design system documentation | Connects to Figma; aimed at designers; visual-first |
| **Supernova** | Design system management | Token management; documentation; Figma integration; enterprise features |
| **Chromatic** | Visual regression testing | Built by Storybook team; catches unintended visual changes; review workflows |

A good design system documentation site includes:

1. **Getting started guide** -- installation, setup, theming
2. **Component catalog** -- every component with live examples, API reference, usage
   guidelines, do/don't examples, and accessibility notes
3. **Design token reference** -- browsable token values with visual previews
4. **Pattern guides** -- how to combine components for common use cases
5. **Migration guides** -- step-by-step instructions for upgrading between major versions
6. **Changelog** -- what changed in each release and why

### Adoption Challenges

Building a design system is the easy part. Getting people to use it is the hard part.

#### Challenge 1: Organizational Buy-In

Design systems require sustained investment. The ROI is real but delayed -- you spend months
building infrastructure before product teams see velocity improvements. Strategies for
gaining buy-in:

- **Quantify the cost of inconsistency.** Audit how many different button styles exist
  across your products. Count the hours spent rebuilding the same components.
- **Start small and show wins.** Build the five most-used components first. Migrate one
  product. Measure the time saved.
- **Get executive sponsorship.** A VP-level champion who can protect the team's funding
  when quarterly pressure hits.

#### Challenge 2: Migration

Adopting a design system in an existing codebase is a gradual process, not a rewrite.

```mermaid
flowchart LR
    A["Phase 1<br/>Tokens only"] --> B["Phase 2<br/>Leaf components<br/>(atoms)"]
    B --> C["Phase 3<br/>Composite<br/>components"]
    C --> D["Phase 4<br/>Full adoption<br/>+ deprecation"]

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#98d8c8,stroke:#333,color:#333
    style D fill:#f7dc6f,stroke:#333,color:#333
```

- **Phase 1:** Replace hardcoded color/spacing values with design tokens (CSS custom
  properties). This is low risk and immediately improves consistency.
- **Phase 2:** Replace leaf components (buttons, inputs, icons) with design system
  components. These have the smallest blast radius.
- **Phase 3:** Replace composite components (forms, cards, modals) as features are updated.
  Do not rewrite pages just to adopt the system.
- **Phase 4:** Deprecate and remove old components. Add linting rules to prevent importing
  deprecated components.

#### Challenge 3: The "Not Invented Here" Problem

Developers often resist using components they did not build. Counter this with:

- **Inner source model:** Product team developers contribute to the design system. They
  have ownership and investment in the code.
- **Customization hooks:** Provide theming, slots, and render props so teams can adapt
  components without forking.
- **Escape hatches:** Allow teams to build product-specific components that use design
  system tokens and primitives without requiring every component to come from the system.

#### Challenge 4: Keeping Design and Code in Sync

The most common failure mode is Figma components drifting from coded components.

- **Tokens Studio** (Figma plugin) syncs design tokens between Figma and a Git repository.
- **Chromatic** captures screenshots of Storybook stories and detects visual regressions.
- **Regular syncs** between design and engineering -- weekly reviews of new components and
  changes.

---

## Component API Design

The public API of a component -- its props, events, slots, and composition patterns --
determines how pleasant it is to use and how well it ages. A badly designed API creates
confusion, bugs, and resistance to adoption.

### API Design Principles

#### 1. Minimal Surface Area

Every prop you add is a maintenance commitment. Before adding a prop, ask: "Can this be
achieved through composition instead?"

```
// BAD: Kitchen-sink API
<Card
  title="Product Name"
  subtitle="Category"
  image="/photo.jpg"
  imageAlt="Product photo"
  badge="Sale"
  badgeColor="red"
  footer={<Price value={29.99} />}
  onClick={handleClick}
  variant="horizontal"
  shadow="md"
/>

// GOOD: Composable API
<Card variant="horizontal" shadow="md" onClick={handleClick}>
  <Card.Image src="/photo.jpg" alt="Product photo" />
  <Card.Badge color="red">Sale</Card.Badge>
  <Card.Body>
    <Card.Title>Product Name</Card.Title>
    <Card.Subtitle>Category</Card.Subtitle>
  </Card.Body>
  <Card.Footer>
    <Price value={29.99} />
  </Card.Footer>
</Card>
```

#### 2. Composition Over Configuration

Prefer components that compose together over components with many configuration props.
This follows the Unix philosophy: small tools that do one thing well, combined together.

| Approach | Example | When to Use |
|----------|---------|-------------|
| **Configuration** | `<Input leftIcon="search" rightIcon="clear" error="Required" helper="Enter email">` | Simple components with predictable layouts |
| **Composition** | `<InputGroup><InputLeftElement><SearchIcon /></InputLeftElement><Input /><InputRightElement><ClearButton /></InputRightElement></InputGroup>` | Complex components where consumers need layout control |

#### 3. Sensible Defaults

Components should work well out of the box. The zero-config usage should cover the most
common case.

```
// This should just work with sensible defaults:
<Button>Submit</Button>

// Variants are opt-in:
<Button variant="secondary" size="sm">Cancel</Button>
```

#### 4. Predictable Prop Names

Follow platform conventions and be consistent across your library:

| Pattern | Convention | Examples |
|---------|-----------|----------|
| Boolean props | Adjective or `is`-prefixed | `disabled`, `loading`, `isOpen` |
| Event handlers | `on`-prefixed | `onClick`, `onChange`, `onClose` |
| Variants | `variant` prop with union type | `variant="primary" \| "secondary" \| "ghost"` |
| Sizes | `size` prop with t-shirt sizes | `size="xs" \| "sm" \| "md" \| "lg" \| "xl"` |
| Render customization | `render`-prefixed or slots | `renderIcon`, `renderEmpty` |

### Controlled vs Uncontrolled Components

This is one of the most important API design decisions for interactive components.

```mermaid
flowchart TD
    subgraph "Controlled"
        CC["Parent owns state"]
        CC --> CV["value prop"]
        CC --> CO["onChange callback"]
        CC --> CR["Parent re-renders<br/>with new value"]
    end

    subgraph "Uncontrolled"
        UC["Component owns state"]
        UC --> UD["defaultValue prop"]
        UC --> UE["Internal state<br/>management"]
        UC --> UF["Ref for imperative<br/>access"]
    end

    style CC fill:#61afef,stroke:#333,color:#fff
    style UC fill:#98d8c8,stroke:#333,color:#333
```

| Aspect | Controlled | Uncontrolled |
|--------|-----------|-------------|
| **State location** | Parent component | Internal to component |
| **Props** | `value` + `onChange` | `defaultValue` |
| **Use case** | Form validation, dependent fields, undo/redo | Simple forms, prototyping |
| **Complexity** | More boilerplate | Less boilerplate |
| **Testability** | Easy to test state logic | Need refs or DOM queries |
| **Example** | `<Input value={name} onChange={setName} />` | `<Input defaultValue="John" ref={inputRef} />` |

The best component libraries support both modes. React's native `<input>` element does this:
pass `value` for controlled mode, `defaultValue` for uncontrolled mode.

```
// Controlled
function ControlledInput() {
  const [value, setValue] = useState('');
  return <Input value={value} onChange={(e) => setValue(e.target.value)} />;
}

// Uncontrolled
function UncontrolledInput() {
  const ref = useRef(null);
  return <Input defaultValue="initial" ref={ref} />;
}
```

### Compound Components Pattern

Compound components are a group of components that work together to form a cohesive unit,
sharing implicit state. They model a parent-child relationship where the parent manages
state and children render specific parts.

```
// Compound component usage
<Tabs defaultValue="tab1">
  <Tabs.List>
    <Tabs.Tab value="tab1">Account</Tabs.Tab>
    <Tabs.Tab value="tab2">Security</Tabs.Tab>
    <Tabs.Tab value="tab3">Notifications</Tabs.Tab>
  </Tabs.List>
  <Tabs.Panel value="tab1">Account settings...</Tabs.Panel>
  <Tabs.Panel value="tab2">Security settings...</Tabs.Panel>
  <Tabs.Panel value="tab3">Notification preferences...</Tabs.Panel>
</Tabs>
```

How it works under the hood:

```mermaid
flowchart TD
    TABS["Tabs (Parent)<br/>- Manages active tab state<br/>- Provides context"]
    LIST["Tabs.List<br/>- Renders tab buttons<br/>- Handles keyboard nav"]
    TAB["Tabs.Tab<br/>- Reads active state from context<br/>- Calls setActive on click"]
    PANEL["Tabs.Panel<br/>- Reads active state from context<br/>- Renders if active"]

    TABS --> LIST
    TABS --> PANEL
    LIST --> TAB

    TABS -.->|"React Context<br/>{ activeTab, setActiveTab }"| TAB
    TABS -.->|"React Context<br/>{ activeTab }"| PANEL

    style TABS fill:#61afef,stroke:#333,color:#fff
    style LIST fill:#7cc4f5,stroke:#333,color:#fff
    style TAB fill:#98d8c8,stroke:#333,color:#333
    style PANEL fill:#98d8c8,stroke:#333,color:#333
```

Benefits of compound components:

- **Flexible rendering.** Consumers control the DOM structure and can insert custom elements
  between compound children.
- **Implicit state sharing.** No prop drilling. The parent provides context, and children
  consume it.
- **Readable API.** `<Tabs.Tab>` is more intuitive than `<Tab tabsId="tabs1">`.
- **Type safety.** TypeScript can enforce that `Tabs.Tab` only appears inside `Tabs`.

Libraries that use this pattern extensively: Radix UI, Headless UI, Reach UI, Adobe React
Aria.

### Polymorphic Components

Polymorphic components can render as different HTML elements or other components using an
`as` (or `asChild`) prop. This is critical for building components that are semantically
correct in different contexts.

```
// Render as different HTML elements
<Button as="a" href="/about">About Us</Button>    // renders <a>
<Button as="button" type="submit">Submit</Button>  // renders <button>
<Button as="div" role="button">Click</Button>      // renders <div>

// Render as another component (e.g., React Router Link)
<Button as={Link} to="/dashboard">Go to Dashboard</Button>
```

Why this matters:

- A "button" that navigates should be an `<a>` tag for accessibility and SEO.
- A component that displays text might need to be an `<h2>` in one context and a `<span>`
  in another.
- A card component might be a `<div>` normally but an `<article>` inside a blog feed.

The `asChild` pattern (popularized by Radix UI) takes this further by merging props onto the
child element rather than accepting a string or component:

```
// asChild pattern
<Button asChild>
  <a href="/about">About Us</a>
</Button>
// Renders: <a href="/about" class="button-styles">About Us</a>
```

### Accessibility: Built-In vs Bolt-On

There are two approaches to accessibility in component libraries, and only one of them
works reliably.

```mermaid
flowchart TD
    subgraph "Built-In (Correct)"
        BI["Component includes<br/>ARIA roles, keyboard<br/>handling, focus management<br/>by default"]
        BI --> BIR["Consumers get<br/>accessibility for free"]
    end

    subgraph "Bolt-On (Fragile)"
        BO["Component is<br/>visual only"]
        BO --> BOD["Developer must<br/>add aria-* props"]
        BO --> BOK["Developer must<br/>add keyboard handlers"]
        BO --> BOF["Developer must<br/>manage focus"]
        BOD --> BOX["Often forgotten<br/>or done incorrectly"]
        BOK --> BOX
        BOF --> BOX
    end

    style BI fill:#98d8c8,stroke:#333,color:#333
    style BIR fill:#98d8c8,stroke:#333,color:#333
    style BO fill:#e06c75,stroke:#333,color:#fff
    style BOD fill:#e06c75,stroke:#333,color:#fff
    style BOK fill:#e06c75,stroke:#333,color:#fff
    style BOF fill:#e06c75,stroke:#333,color:#fff
    style BOX fill:#e06c75,stroke:#333,color:#fff
```

**Built-in accessibility** means the component handles ARIA roles, keyboard interactions,
and focus management internally, without requiring the consumer to do anything special.

A well-built `<Dialog>` component should:

- Set `role="dialog"` and `aria-modal="true"` automatically
- Trap focus inside the dialog when open
- Return focus to the trigger element when closed
- Close on Escape key press
- Manage `aria-labelledby` by connecting to the dialog title
- Prevent scrolling of the background content

The consumer should only need to write:

```
<Dialog open={isOpen} onClose={handleClose}>
  <Dialog.Title>Confirm Deletion</Dialog.Title>
  <Dialog.Description>
    Are you sure you want to delete this item?
  </Dialog.Description>
  <Dialog.Actions>
    <Button onClick={handleClose}>Cancel</Button>
    <Button variant="danger" onClick={handleDelete}>Delete</Button>
  </Dialog.Actions>
</Dialog>
```

If the consumer has to manually add `role="dialog"`, implement focus trapping, and handle
Escape key -- that is bolt-on accessibility, and it will inevitably be done inconsistently
or forgotten entirely.

**Headless UI libraries** like Radix UI, React Aria (Adobe), and Headless UI
(Tailwind Labs) provide the behavior and accessibility layer without styling, allowing teams
to apply their own design tokens and visual styles while inheriting correct accessibility
behavior.

| Library | Approach | Styling | Accessibility |
|---------|----------|---------|---------------|
| **Radix UI** | Headless + optional styles | Bring your own CSS | Built-in (WAI-ARIA compliant) |
| **React Aria** (Adobe) | Hooks-based headless | Bring your own CSS | Built-in (extensive) |
| **Headless UI** (Tailwind) | Headless | Tailwind classes | Built-in |
| **MUI** (Material UI) | Styled | Material Design (customizable) | Built-in |
| **Chakra UI** | Styled | Style props system | Built-in |
| **shadcn/ui** | Copy-paste + Radix | Tailwind classes | Built-in (via Radix) |
| **Ant Design** | Styled | Ant Design system | Partial |

---

## Key Takeaways

1. **Atomic Design is a mental model, not a rigid taxonomy.** Use the five levels (atoms,
   molecules, organisms, templates, pages) as a shared vocabulary for discussing component
   granularity, but do not over-engineer the categorization.

2. **Design tokens are the connective tissue of a design system.** They ensure a single
   source of truth for visual decisions and enable theming, rebranding, and multi-platform
   delivery without code changes.

3. **Use a tiered token structure.** Primitive tokens define raw values, semantic tokens
   assign meaning, and component tokens scope decisions to specific components. Theming
   happens by swapping semantic references.

4. **A design system is a product, not a project.** It requires dedicated ownership,
   governance, versioning, documentation, and organizational buy-in. Budget for it
   accordingly.

5. **Favor composition over configuration.** Components with composable APIs (compound
   components, slots, children) are more flexible and maintainable than components with
   dozens of configuration props.

6. **Build accessibility in, not on.** Components should handle ARIA roles, keyboard
   navigation, and focus management internally. Consumers should get accessibility for
   free.

7. **Support both controlled and uncontrolled modes.** This gives consumers the right level
   of control for their use case without forcing unnecessary boilerplate.

8. **Adopt incrementally.** Migrate to a design system in phases -- tokens first, then leaf
   components, then composites. Do not attempt a big-bang rewrite.

9. **Keep design and code in sync.** Use tooling like Tokens Studio and Chromatic to
   automate synchronization between Figma and code. Schedule regular sync meetings.

10. **Document everything.** The best component in the world is useless if no one knows it
    exists or how to use it. Storybook stories, usage guidelines, do/don't examples, and
    migration guides are not optional.

---

## References

- [Atomic Design by Brad Frost](https://atomicdesign.bradfrost.com/) -- The original book
  and methodology, available free online.
- [Design Tokens W3C Community Group](https://www.w3.org/community/design-tokens/) --
  The emerging standard for design token format and interoperability.
- [Style Dictionary (Amazon)](https://amzn.github.io/style-dictionary/) -- The industry-
  standard build tool for transforming design tokens into platform-native formats.
- [Tokens Studio for Figma](https://tokens.studio/) -- Figma plugin for managing and
  syncing design tokens between design tools and code.
- [Storybook](https://storybook.js.org/) -- The most widely used tool for building,
  documenting, and testing UI components in isolation.
- [Chromatic](https://www.chromatic.com/) -- Visual regression testing and review tool,
  built by the Storybook team.
- [Radix UI](https://www.radix-ui.com/) -- Headless, accessible component primitives for
  building design systems.
- [React Aria (Adobe)](https://react-spectrum.adobe.com/react-aria/) -- A library of
  hooks for building accessible UI components.
- [Headless UI (Tailwind Labs)](https://headlessui.com/) -- Unstyled, accessible components
  for Tailwind CSS projects.
- [Material Design](https://m3.material.io/) -- Google's design system and component
  guidelines.
- [Fluent UI (Microsoft)](https://fluent2.microsoft.design/) -- Microsoft's cross-platform
  design system.
- [Polaris (Shopify)](https://polaris.shopify.com/) -- Shopify's design system, known for
  excellent documentation and governance.
- [Carbon Design System (IBM)](https://carbondesignsystem.com/) -- IBM's open-source design
  system with comprehensive accessibility support.
- [Lightning Design System (Salesforce)](https://www.lightningdesignsystem.com/) -- Where
  design tokens were pioneered.
- [Nathan Curtis - Design System Articles](https://medium.com/@nathanacurtis) -- Extensive
  writing on design system strategy, governance, and team structures.
- [Design Systems by Alla Kholmatova (Smashing Magazine)](https://www.smashingmagazine.com/design-systems-book/) --
  A practical guide to creating design systems.
- [shadcn/ui](https://ui.shadcn.com/) -- A collection of reusable components built with
  Radix UI and Tailwind CSS, using a copy-paste model rather than npm dependency.
- [Docusaurus (Meta)](https://docusaurus.io/) -- Documentation site generator often used
  for design system docs.
- [Component-Driven Development](https://www.componentdriven.org/) -- Community resources
  for building UIs component-first.
