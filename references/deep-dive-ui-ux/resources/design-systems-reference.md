# Design Systems Reference

> A design system is more than a component library — it is a shared language of principles, patterns, tokens, and tools that enables teams to build consistent, accessible, and scalable products. Studying how leading organizations build their design systems is one of the fastest ways to level up your own practice.

---

## Table of Contents

- [What You Can Learn from Studying Design Systems](#what-you-can-learn-from-studying-design-systems)
- [Notable Design Systems](#notable-design-systems)
  - [Material Design (Google)](#material-design-google)
  - [Human Interface Guidelines (Apple)](#human-interface-guidelines-apple)
  - [Fluent Design System (Microsoft)](#fluent-design-system-microsoft)
  - [Carbon Design System (IBM)](#carbon-design-system-ibm)
  - [Lightning Design System (Salesforce)](#lightning-design-system-salesforce)
  - [Polaris (Shopify)](#polaris-shopify)
  - [Atlassian Design System](#atlassian-design-system)
  - [Primer (GitHub)](#primer-github)
  - [Spectrum (Adobe)](#spectrum-adobe)
  - [Orbit (Kiwi.com)](#orbit-kiwicom)
  - [Paste (Twilio)](#paste-twilio)
  - [Base Web (Uber)](#base-web-uber)
  - [Evergreen (Segment)](#evergreen-segment)
  - [Garden (Zendesk)](#garden-zendesk)
  - [GOV.UK Design System](#govuk-design-system)
  - [US Web Design System (USWDS)](#us-web-design-system-uswds)
- [Comparison Table](#comparison-table)
- [What to Study in a Design System](#what-to-study-in-a-design-system)
  - [Component API Patterns](#component-api-patterns)
  - [Token Architecture](#token-architecture)
  - [Accessibility Approach](#accessibility-approach)
  - [Documentation Quality](#documentation-quality)
  - [Contribution Model](#contribution-model)
- [How to Use This Reference](#how-to-use-this-reference)

---

## What You Can Learn from Studying Design Systems

Before diving into individual systems, it is worth understanding why studying existing design systems is valuable:

1. **Component API Design** — How do the best teams structure their component props, variants, and composition patterns? Studying APIs like Radix, React Aria, and the components in Primer or Polaris reveals hard-won decisions about flexibility vs. simplicity.

2. **Token Architecture** — How do organizations structure their design tokens? What is the relationship between global tokens, alias tokens, and component-specific tokens? Carbon and Spectrum have particularly sophisticated approaches.

3. **Accessibility Patterns** — How do enterprise-scale systems handle keyboard navigation, focus management, screen reader announcements, and ARIA patterns? GOV.UK and USWDS are gold standards for accessible-by-default design.

4. **Documentation as Product** — The documentation site itself is a design artifact. How do the best systems teach their users? Polaris and Carbon set the standard for developer-friendly documentation.

5. **Governance & Contribution** — How do design systems accept contributions, manage breaking changes, and evolve over time? Open-source systems like Primer and Carbon provide transparent examples.

6. **Cross-Platform Consistency** — How do systems maintain coherent experiences across web, iOS, Android, and other platforms? Material Design and Human Interface Guidelines provide the most comprehensive cross-platform frameworks.

---

## Notable Design Systems

### Material Design (Google)

| Attribute | Detail |
|-----------|--------|
| **URL** | [m3.material.io](https://m3.material.io/) |
| **Organization** | Google |
| **Current Version** | Material 3 (Material You) |
| **Framework Support** | Android (Jetpack Compose), Flutter, Web (MWC) |
| **Open Source** | Yes |

**What Makes It Notable:**

Material Design is the most widely adopted design system in the world, serving as the default visual language for Android and a major influence on web design. Material 3 (Material You) introduced dynamic color — a system that generates an entire color scheme from a single seed color, including light/dark modes and accessibility-compliant contrast ratios.

**Key Features:**
- Dynamic color theming with algorithmic palette generation
- Motion system with emphasis on shared element transitions
- Comprehensive component library spanning dozens of patterns
- Detailed specifications for elevation, shape, and typography
- Cross-platform implementation guides for Android, Flutter, and Web
- Extensive design guidelines for adaptive layouts across form factors

**What You Can Learn:**
- How to build a color system that scales from a single brand color
- How to document motion and animation principles systematically
- How to support both opinionated (themed) and customizable use cases
- How cross-platform consistency works when web, mobile, and desktop must coexist

---

### Human Interface Guidelines (Apple)

| Attribute | Detail |
|-----------|--------|
| **URL** | [developer.apple.com/design](https://developer.apple.com/design/human-interface-guidelines/) |
| **Organization** | Apple |
| **Current Version** | Continuously updated |
| **Framework Support** | iOS (UIKit, SwiftUI), macOS, watchOS, tvOS, visionOS |
| **Open Source** | No (guidelines are public, implementation is platform SDK) |

**What Makes It Notable:**

Apple's HIG is not a component library you install — it is a comprehensive philosophy of design that shapes the world's most valuable platform ecosystem. The guidelines cover not just visual components but interaction paradigms, spatial design (visionOS), and platform-specific behaviors that no other design system attempts.

**Key Features:**
- Platform-specific guidance for iOS, macOS, watchOS, tvOS, and visionOS
- Detailed guidance on spatial design and immersive experiences
- SF Symbols — a library of 5,000+ symbols designed to integrate with San Francisco type
- Emphasis on direct manipulation, gesture-based interaction, and haptic feedback
- Human-centered design principles woven throughout every guideline
- Accessibility built into the platform with VoiceOver, Dynamic Type, and Reduce Motion

**What You Can Learn:**
- How to write design guidelines that emphasize principles over prescriptions
- How platform conventions shape user expectations (and why violating them has a cost)
- How to design for multiple input modalities (touch, mouse, keyboard, voice, gaze)
- The value of integrated accessibility — making it a platform feature, not an afterthought

---

### Fluent Design System (Microsoft)

| Attribute | Detail |
|-----------|--------|
| **URL** | [fluent2.microsoft.design](https://fluent2.microsoft.design/) |
| **Organization** | Microsoft |
| **Current Version** | Fluent 2 |
| **Framework Support** | React (Fluent UI React v9), Web Components, Windows (WinUI 3) |
| **Open Source** | Yes |

**What Makes It Notable:**

Fluent 2 represents Microsoft's unification of design language across an extraordinarily diverse product portfolio — from Windows and Office to Teams, Azure, and Xbox. The system must work for consumer products, enterprise applications, and developer tools simultaneously, which makes its approach to theming and density particularly instructive.

**Key Features:**
- Density modes (compact, normal, spacious) for different contexts
- Themeable design tokens that adapt across Microsoft's product portfolio
- Strong focus on productivity-oriented patterns (data tables, command bars, ribbons)
- Web Components implementation alongside React for framework flexibility
- Comprehensive icon system (Fluent Icons) with 4,000+ icons
- Accessibility baked into every component with ARIA patterns and high-contrast mode

**What You Can Learn:**
- How to design for multiple density levels within the same system
- How to unify design language across radically different products
- How to support both consumer and enterprise use cases in one system
- The importance of high-contrast mode and Windows-specific accessibility

---

### Carbon Design System (IBM)

| Attribute | Detail |
|-----------|--------|
| **URL** | [carbondesignsystem.com](https://carbondesignsystem.com/) |
| **Organization** | IBM |
| **Current Version** | Carbon v11 |
| **Framework Support** | React, Angular, Vue, Svelte, Web Components |
| **Open Source** | Yes |

**What Makes It Notable:**

Carbon is one of the most technically sophisticated design systems available. Its token architecture is exemplary — a layered system of global tokens, contextual tokens, and component tokens that enables theming at every level. Carbon also stands out for its multi-framework support, offering native implementations in React, Angular, Vue, Svelte, and Web Components.

**Key Features:**
- Layered token architecture (global, contextual, component)
- Multi-framework support with dedicated implementations per framework
- Data visualization guidelines and a dedicated charting library (Carbon Charts)
- Comprehensive grid system with responsive breakpoints and micro-layouts
- Detailed contribution guidelines for the open-source community
- Carbon for IBM Products — extended patterns for IBM's enterprise product suite
- AI-specific design patterns (Carbon for AI) for AI-powered interfaces

**What You Can Learn:**
- How to architect a multi-tier token system that scales
- How to maintain design consistency across multiple framework implementations
- How to document data visualization patterns as part of a design system
- How to manage an open-source design system with a corporate contribution model

---

### Lightning Design System (Salesforce)

| Attribute | Detail |
|-----------|--------|
| **URL** | [lightningdesignsystem.com](https://www.lightningdesignsystem.com/) |
| **Organization** | Salesforce |
| **Current Version** | SLDS (continuously updated) |
| **Framework Support** | Lightning Web Components, React (unofficial) |
| **Open Source** | Yes |

**What Makes It Notable:**

SLDS is designed for one of the most complex use cases in software: enterprise CRM interfaces with dense data tables, complex forms, and deeply nested navigation. Its approach to handling high-density information displays while maintaining usability is a masterclass in enterprise UI design.

**Key Features:**
- Blueprint-based documentation with HTML/CSS code examples
- Comprehensive patterns for data-heavy interfaces (reports, dashboards, record pages)
- Design tokens with Theo (Salesforce's open-source token transformation tool)
- Detailed accessibility guidelines with ARIA patterns for complex widgets
- Mobile-specific patterns for the Salesforce mobile experience
- Extensive iconography system (Salesforce Lightning Icons)

**What You Can Learn:**
- How to design for information-dense enterprise interfaces
- How to structure data tables, forms, and record layouts for complex workflows
- How token-first architecture enables platform-wide theming
- How to document component blueprints that are framework-agnostic

---

### Polaris (Shopify)

| Attribute | Detail |
|-----------|--------|
| **URL** | [polaris.shopify.com](https://polaris.shopify.com/) |
| **Organization** | Shopify |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Polaris is widely regarded as having the best design system documentation in the industry. Every component page includes usage guidelines, best practices, content guidelines, and accessibility annotations. The system also includes dedicated content design guidelines — rare in design systems — that cover voice, tone, grammar, and naming conventions.

**Key Features:**
- Exceptional documentation quality with usage guidelines per component
- Content design guidelines covering voice, tone, and UX writing
- Design token system with a visual token picker
- Pattern library for common merchant-facing workflows
- Comprehensive accessibility guidelines with testing checklists
- Icons library designed specifically for commerce contexts
- Component-level "do/don't" examples with visual comparisons

**What You Can Learn:**
- How to write world-class design system documentation
- How to integrate content design guidelines into a component library
- How to structure component pages with usage, best practices, and accessibility
- The value of showing "do/don't" examples alongside every guideline

---

### Atlassian Design System

| Attribute | Detail |
|-----------|--------|
| **URL** | [atlassian.design](https://atlassian.design/) |
| **Organization** | Atlassian |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes (partially) |

**What Makes It Notable:**

Atlassian's design system powers a diverse suite of productivity tools (Jira, Confluence, Trello, Bitbucket). Its strength lies in its comprehensive treatment of foundations — color, typography, spacing, elevation, and motion are all deeply documented with clear rationale for every decision. The system also provides brand-specific guidance alongside component patterns.

**Key Features:**
- Detailed foundations documentation (color, spacing, typography, elevation)
- Brand guidelines integrated alongside component documentation
- Pragmatic design principles ("champion the everyday," "be bold, not busy")
- Token-based theming with light and dark mode support
- Comprehensive iconography system
- Content guidelines with real examples from Atlassian products
- Inclusive design principles woven throughout

**What You Can Learn:**
- How to document design foundations with depth and rationale
- How to integrate brand identity into a technical design system
- How to write design principles that are specific enough to be actionable
- How to evolve a design system across a portfolio of distinct but related products

---

### Primer (GitHub)

| Attribute | Detail |
|-----------|--------|
| **URL** | [primer.style](https://primer.style/) |
| **Organization** | GitHub |
| **Current Version** | Continuously updated |
| **Framework Support** | React, Rails (ViewComponents), Figma |
| **Open Source** | Yes |

**What Makes It Notable:**

Primer is built by developers, for developers. Its React component library (Primer React) is exceptionally well-engineered with TypeScript-first APIs, compound component patterns, and first-class accessibility. The system is also notable for supporting both React and Rails (via ViewComponents), reflecting GitHub's hybrid tech stack.

**Key Features:**
- TypeScript-first React components with compound component patterns
- Rails ViewComponent implementations alongside React
- Comprehensive Figma component library that mirrors code 1:1
- Design tokens using a three-tier system (base, functional, component)
- Strong focus on developer experience with clear prop documentation
- Accessibility-first component design with keyboard navigation and ARIA
- Open development process with public RFCs and contribution guidelines

**What You Can Learn:**
- How to design component APIs that feel natural to developers
- How to maintain parity between design files and code components
- How to support multiple rendering frameworks (React + server-side)
- How to run an open-source design system with transparent governance

---

### Spectrum (Adobe)

| Attribute | Detail |
|-----------|--------|
| **URL** | [spectrum.adobe.com](https://spectrum.adobe.com/) |
| **Organization** | Adobe |
| **Current Version** | Spectrum 2 |
| **Framework Support** | React (React Spectrum), Web Components (Spectrum Web Components) |
| **Open Source** | Yes |

**What Makes It Notable:**

Spectrum is the design system behind Adobe's creative tools — Photoshop, Illustrator, Lightroom, and more. Its React implementation (React Spectrum) is built on React Aria, which provides a world-class accessibility layer. The separation between behavior (React Aria), state (React Stately), and styling (Spectrum theme) is an architectural pattern worth studying deeply.

**Key Features:**
- Layered architecture: React Aria (behavior) + React Stately (state) + Spectrum (theme)
- Built-in internationalization with RTL support and localized strings
- Spectrum Design Tokens with sophisticated theming capabilities
- Express theme for Adobe's consumer-facing products
- Comprehensive color system with automatic accessible contrast
- Detailed interaction patterns for desktop-class applications
- Web Components implementation for framework-agnostic usage

**What You Can Learn:**
- How to separate behavior, state, and styling into composable layers
- How to build internationalization into a design system from the ground up
- How to design for professional-grade desktop applications (not just websites)
- How React Aria provides an accessibility foundation other systems can build on

---

### Orbit (Kiwi.com)

| Attribute | Detail |
|-----------|--------|
| **URL** | [orbit.kiwi](https://orbit.kiwi/) |
| **Organization** | Kiwi.com |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Orbit is a travel industry design system that demonstrates how a domain-specific design system adds value. It includes patterns tailored to booking flows, pricing displays, itineraries, and other travel-specific interactions. Its documentation is clear, practical, and focused on the specific needs of travel product teams.

**Key Features:**
- Domain-specific patterns for travel (booking flows, itineraries, pricing)
- Clear, developer-friendly component documentation
- Design tokens with a focus on spacing and responsive design
- Illustration library with a consistent visual style
- Accessibility guidelines integrated into component documentation
- Figma library that mirrors the React implementation

**What You Can Learn:**
- How to build a domain-specific design system (vs. a generic one)
- How industry-specific patterns (booking, pricing) add design system value
- How a mid-size company can build and maintain a public design system
- The value of including illustrations as part of a design system

---

### Paste (Twilio)

| Attribute | Detail |
|-----------|--------|
| **URL** | [paste.twilio.design](https://paste.twilio.design/) |
| **Organization** | Twilio |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Paste is remarkable for its depth of design token documentation and its principled approach to composition. Every design decision is traced back to a token, and the token documentation explains not just what each token is but why it exists and when to use it. The system also provides extensive pattern documentation for complex interactions.

**Key Features:**
- Deep design token documentation with usage rationale
- Composition-first component architecture (primitives you compose)
- Comprehensive UX patterns with detailed implementation guides
- Strong accessibility foundation with WAI-ARIA compliance
- Theme-able architecture for Twilio's multi-product portfolio
- Detailed contribution guidelines and decision records
- Content design guidelines and voice/tone documentation

**What You Can Learn:**
- How to document design tokens with depth and rationale
- How composition patterns enable flexibility without sacrificing consistency
- How to write comprehensive UX pattern documentation
- How to build a theme-able system that serves multiple products

---

### Base Web (Uber)

| Attribute | Detail |
|-----------|--------|
| **URL** | [baseweb.design](https://baseweb.design/) |
| **Organization** | Uber |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Base Web's standout feature is its override system — every component exposes every sub-element for styling and behavior customization through a structured overrides API. This approach solves the common design system problem of components that are almost-but-not-quite right by making deep customization a first-class feature.

**Key Features:**
- Overrides API for deep component customization at every level
- Styletron-based styling (atomic CSS-in-JS) for optimal CSS performance
- Comprehensive component set optimized for data-intensive applications
- Accessibility-first component implementation
- Built-in theming with light and dark modes
- TypeScript support with well-typed component APIs
- Interactive documentation with live code editing

**What You Can Learn:**
- How to design an overrides API that enables deep customization
- How atomic CSS-in-JS (Styletron) optimizes CSS delivery at scale
- How to balance component opinion with customization flexibility
- How Uber's design requirements (maps, pricing, rider/driver flows) shape component design

---

### Evergreen (Segment)

| Attribute | Detail |
|-----------|--------|
| **URL** | [evergreen.segment.com](https://evergreen.segment.com/) |
| **Organization** | Segment (Twilio) |
| **Current Version** | v7 |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Evergreen is designed for building ambitious enterprise web applications. It is intentionally "not a CSS framework" — every component is a React component with real behavior, state management, and accessibility built in. Its pragmatic approach to component design reflects the needs of data-intensive B2B SaaS products.

**Key Features:**
- React-only component library (no CSS framework dependency)
- Designed for enterprise web application UIs
- Built-in theming with customizable design tokens
- Pragmatic component set focused on common enterprise patterns
- Table and data display components optimized for large datasets
- Clean, minimal default styling that is easy to customize

**What You Can Learn:**
- How to build a component library without a CSS framework dependency
- How to design for enterprise B2B SaaS applications specifically
- How to keep a design system focused and pragmatic rather than exhaustive
- How acquisition (Segment by Twilio) affects design system strategy

---

### Garden (Zendesk)

| Attribute | Detail |
|-----------|--------|
| **URL** | [garden.zendesk.com](https://garden.zendesk.com/) |
| **Organization** | Zendesk |
| **Current Version** | Continuously updated |
| **Framework Support** | React |
| **Open Source** | Yes |

**What Makes It Notable:**

Garden takes a "ground up" approach, providing low-level CSS components alongside React components. Its theming system is built on a curated set of design tokens that map to CSS custom properties, making it one of the most CSS-standards-aligned design systems available. The documentation is clear and developer-focused.

**Key Features:**
- CSS components alongside React components
- Design tokens mapped to CSS custom properties
- Comprehensive theming with palette generation
- Modular package structure (each component is a separate npm package)
- Strong accessibility with keyboard navigation patterns
- Clear, developer-focused documentation

**What You Can Learn:**
- How to align a design system with CSS standards (custom properties)
- How modular packaging (per-component npm packages) affects adoption
- How to provide both CSS-only and React component implementations
- The trade-offs of granular packaging vs. monolithic libraries

---

### GOV.UK Design System

| Attribute | Detail |
|-----------|--------|
| **URL** | [design-system.service.gov.uk](https://design-system.service.gov.uk/) |
| **Organization** | UK Government Digital Service (GDS) |
| **Current Version** | Continuously updated |
| **Framework Support** | Nunjucks, plain HTML/CSS |
| **Open Source** | Yes |

**What Makes It Notable:**

GOV.UK is the gold standard for accessible, inclusive, content-first design. Every component and pattern has been rigorously tested with real users, including users with disabilities, users with low digital literacy, and users under stress. The system prioritizes clarity over aesthetics and function over form — a philosophy that produces remarkably effective interfaces.

**Key Features:**
- Uncompromising accessibility (WCAG 2.2 AA as a minimum)
- Evidence-based design decisions documented with research findings
- Content design patterns with plain English guidelines
- Tested with real users across a wide spectrum of abilities and contexts
- Progressive enhancement as a core principle
- Comprehensive contribution model with community involvement
- Patterns for complex government services (applying for things, paying, checking eligibility)

**What You Can Learn:**
- How to design for accessibility as a non-negotiable requirement
- How to document the research evidence behind every design decision
- How content design principles integrate into a component system
- How progressive enhancement ensures universal access regardless of browser capability

---

### US Web Design System (USWDS)

| Attribute | Detail |
|-----------|--------|
| **URL** | [designsystem.digital.gov](https://designsystem.digital.gov/) |
| **Organization** | US Digital Service / 18F / GSA |
| **Current Version** | USWDS 3 |
| **Framework Support** | HTML/CSS/JS, React (community), Web Components (community) |
| **Open Source** | Yes |

**What Makes It Notable:**

USWDS serves the United States federal government, providing a unified design language for hundreds of government websites. Its approach to accessibility is among the most rigorous in any design system — mandated by Section 508 compliance. USWDS 3 introduced a utility-first CSS approach and a sophisticated design token system with contextual theming.

**Key Features:**
- Section 508 compliance (equivalent to WCAG 2.0 AA) as a baseline
- Utility-first CSS classes alongside component styles
- Comprehensive design token system with project-level theming
- Page templates for common government service patterns
- Detailed accessibility testing procedures and checklists
- Extensive documentation covering both design and implementation
- Community-contributed framework implementations (React, Angular, etc.)

**What You Can Learn:**
- How to design for government-scale compliance requirements
- How a utility-first approach can coexist with component-based architecture
- How to structure design tokens for project-level customization
- How to serve hundreds of diverse teams with a single design system

---

## Comparison Table

| System | Org | Framework Support | Tokens | Figma Kit | Notable Feature |
|--------|-----|-------------------|--------|-----------|-----------------|
| [Material Design](https://m3.material.io/) | Google | Android, Flutter, Web | Yes | Yes | Dynamic color theming from a seed color |
| [Human Interface Guidelines](https://developer.apple.com/design/) | Apple | iOS, macOS, watchOS, visionOS | Platform SDK | Yes (UI kits) | Spatial design for visionOS |
| [Fluent 2](https://fluent2.microsoft.design/) | Microsoft | React, Web Components, WinUI | Yes | Yes | Density modes for different contexts |
| [Carbon](https://carbondesignsystem.com/) | IBM | React, Angular, Vue, Svelte, WC | Yes (layered) | Yes | Multi-framework + layered token architecture |
| [Lightning](https://www.lightningdesignsystem.com/) | Salesforce | Lightning Web Components | Yes (Theo) | Yes | Enterprise data-density patterns |
| [Polaris](https://polaris.shopify.com/) | Shopify | React | Yes | Yes | Best-in-class documentation and content guidelines |
| [Atlassian](https://atlassian.design/) | Atlassian | React | Yes | Yes | Integrated brand + component guidelines |
| [Primer](https://primer.style/) | GitHub | React, Rails | Yes (3-tier) | Yes | Developer-first API design + multi-framework |
| [Spectrum](https://spectrum.adobe.com/) | Adobe | React, Web Components | Yes | Yes | React Aria accessibility layer |
| [Orbit](https://orbit.kiwi/) | Kiwi.com | React | Yes | Yes | Travel domain-specific patterns |
| [Paste](https://paste.twilio.design/) | Twilio | React | Yes (deep docs) | Yes | Token rationale documentation |
| [Base Web](https://baseweb.design/) | Uber | React | Yes | Yes | Overrides API for deep customization |
| [Evergreen](https://evergreen.segment.com/) | Segment | React | Yes | No | Pragmatic enterprise B2B focus |
| [Garden](https://garden.zendesk.com/) | Zendesk | React + CSS | Yes (CSS vars) | Yes | CSS custom properties alignment |
| [GOV.UK](https://design-system.service.gov.uk/) | UK Gov | Nunjucks, HTML/CSS | No (CSS vars) | Community | Evidence-based, accessibility gold standard |
| [USWDS](https://designsystem.digital.gov/) | US Gov | HTML/CSS/JS | Yes | Community | Section 508 compliance + utility CSS |

---

## What to Study in a Design System

When you explore a new design system, do not just browse the component gallery. Go deeper by examining these five dimensions:

### Component API Patterns

The component API is where design decisions meet developer experience. Study how systems handle these challenges:

**Questions to ask:**
- How are variants expressed? (Enumerated props like `variant="primary"` vs. boolean props like `isPrimary`)
- How do components compose? (Compound components, slots, render props, or children)
- How is styling customized? (Tokens, className, style props, overrides, or CSS variables)
- How are defaults chosen? (What happens when you render the component with zero props?)
- How are types defined? (TypeScript interfaces, PropTypes, or documentation-only)

**Systems to study for API patterns:**
- **Primer React** — Clean TypeScript-first APIs with compound components
- **Base Web** — The overrides pattern for deep customization
- **React Aria** — Hooks-based API that separates behavior from rendering
- **Radix UI** — Compound components with explicit composition

**Example: Button API Comparison**

```
// Primer — explicit variant prop
<Button variant="primary" size="medium">Save</Button>

// Base Web — overrides for deep customization
<Button overrides={{ BaseButton: { style: { backgroundColor: 'blue' } } }}>Save</Button>

// React Aria — hook-based, you provide the element
const { buttonProps } = useButton(props, ref);
<button {...buttonProps} ref={ref}>Save</button>

// Radix — unstyled primitive, you add styling
<Button asChild><a href="/save">Save</a></Button>
```

---

### Token Architecture

Design tokens are the atomic values (colors, spacing, typography, elevation) that encode design decisions. How tokens are structured determines how flexible and maintainable the system is.

**Questions to ask:**
- How many tiers exist? (Global, alias/semantic, component-specific)
- How are tokens named? (By purpose like `color-text-primary` or by value like `blue-500`)
- How do tokens handle theming? (CSS custom properties, runtime JS, build-time transforms)
- What format are tokens stored in? (JSON, YAML, Figma Variables, DTCG format)
- How are tokens transformed for different platforms? (Style Dictionary, Theo, custom scripts)

**Systems to study for token architecture:**
- **Carbon** — Three-tier token system (global, contextual, component)
- **Paste** — Deep token documentation with usage rationale
- **Primer** — Functional token layer for semantic meaning
- **Material Design** — Dynamic color tokens generated algorithmically

**Example: Token Tiers**

```
/* Tier 1: Global (raw values) */
--color-blue-500: #2563eb;
--spacing-4: 16px;

/* Tier 2: Alias/Semantic (purpose-driven) */
--color-action-primary: var(--color-blue-500);
--spacing-component-padding: var(--spacing-4);

/* Tier 3: Component-specific */
--button-background-color: var(--color-action-primary);
--button-padding: var(--spacing-component-padding);
```

---

### Accessibility Approach

How a design system handles accessibility reveals its true quality. Surface-level accessibility (adding ARIA labels) is different from deep accessibility (keyboard navigation, focus management, screen reader announcements, reduced motion support).

**Questions to ask:**
- Is accessibility documented per-component or in a separate section?
- Are keyboard interactions specified for every interactive component?
- How is focus management handled for complex patterns (modals, dropdowns, roving tabindex)?
- Are components tested with real screen readers (VoiceOver, NVDA, JAWS)?
- How does the system handle reduced motion preferences?
- Is color contrast guaranteed at the token level or checked per-component?

**Systems to study for accessibility:**
- **GOV.UK** — Accessibility as a non-negotiable requirement with evidence-based decisions
- **React Aria / Spectrum** — The most comprehensive programmatic accessibility layer
- **USWDS** — Government-mandated Section 508 compliance
- **Radix UI** — Accessible primitives with all ARIA patterns implemented

---

### Documentation Quality

Documentation is the user interface of a design system. Bad documentation undermines even the best components.

**Questions to ask:**
- Is every component accompanied by usage guidelines (not just an API reference)?
- Are there "do/don't" visual examples?
- Is the documentation written for designers, developers, or both?
- Can you search the documentation effectively?
- Are examples interactive (live code playgrounds)?
- Is the documentation versioned alongside the code?
- Are there content/copy guidelines alongside component guidelines?

**Systems to study for documentation:**
- **Polaris** — The gold standard; every component has usage, best practices, accessibility, and content guidelines
- **Carbon** — Comprehensive and well-organized across multiple frameworks
- **GOV.UK** — Research evidence cited alongside every design decision
- **Primer** — Developer-focused with clear prop tables and live examples

---

### Contribution Model

A design system is a living product. How it accepts contributions, handles requests, and evolves determines its long-term health.

**Questions to ask:**
- Is the contribution process documented?
- Are there public RFCs or proposals for new components?
- How are breaking changes communicated?
- Is there a public roadmap?
- How is the design system team structured (centralized, federated, or hybrid)?
- How do design and engineering contributions differ in process?

**Systems to study for contribution models:**
- **Primer** — Public RFCs and open development process
- **Carbon** — Open-source with documented contribution guidelines
- **GOV.UK** — Community-driven with a formal proposal and review process
- **USWDS** — Government open-source with community implementations

---

## How to Use This Reference

### For building a new design system:

1. Study **Polaris** for documentation structure and content guidelines
2. Study **Carbon** or **Primer** for token architecture
3. Study **React Aria** or **Radix** for accessible component foundations
4. Study **GOV.UK** for accessibility-first design thinking
5. Study **Base Web** for customization API patterns

### For evaluating an existing design system:

Use the five dimensions above (API, Tokens, Accessibility, Documentation, Contribution) as an evaluation rubric. Score each dimension and identify the gaps that matter most for your team.

### For choosing a design system to adopt:

| Your Context | Consider |
|--------------|----------|
| React web app, want full control | Radix UI or React Aria (headless) + custom theme |
| React web app, want speed | shadcn/ui (built on Radix) or Chakra UI |
| Material Design alignment | MUI (Material UI) |
| Enterprise / data-heavy app | Carbon, Ant Design, or Lightning |
| Government / public sector | GOV.UK (UK) or USWDS (US) |
| Multi-framework team | Carbon (React, Angular, Vue, Svelte, WC) |
| Android / mobile | Material Design |
| Apple platforms | Human Interface Guidelines |

### For learning:

Pick one design system and study it deeply — read its documentation like a textbook, examine its source code, and try building something with it. You will learn more from deeply understanding one system than from skimming ten.

> **Note:** Design systems are living products. URLs, version numbers, and feature sets change. The descriptions in this document reflect the state of these systems as of early 2025. Visit each system's website for the most current information.
