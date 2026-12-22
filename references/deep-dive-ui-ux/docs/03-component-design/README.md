# Component Design & Design Systems

> **"A design system is not a project. It is a product, serving products."**
> -- Nathan Curtis
>
> Great interfaces are not built from scratch every time. They are assembled from
> well-designed, reusable components governed by a coherent system. This section explores how
> to think about components at every level of granularity -- from a single button to a
> full-page template -- and how to organize them into design systems that scale across teams,
> products, and platforms. Whether you are building your first component library or evolving
> an enterprise design system, these concepts form the structural backbone of modern UI
> engineering.

---

## What This Section Covers

Component design sits at the intersection of visual design, engineering, and organizational
strategy. A well-designed component is more than a styled `<div>` -- it encodes design
decisions (spacing, color, typography), interaction behaviors (focus management, keyboard
navigation, animation), accessibility requirements (ARIA roles, screen reader
announcements), and API contracts (props, events, slots). When you assemble these components
into a design system, you create a shared language that eliminates ambiguity between
designers and developers, accelerates shipping velocity, and ensures consistency across
every surface your users touch. This section covers the foundational methodology (Atomic
Design), the mechanics of design tokens and component API design, the organizational
discipline of design systems, and the common UI patterns that recur across virtually every
application.

---

## Concept Map

```mermaid
mindmap
  root((Component Design &<br/>Design Systems))
    Atomic Design & Systems
      Atomic Design Methodology
      Design Tokens
      Design System Architecture
      Component API Design
    Common UI Patterns
      Form Patterns
      Navigation Patterns
      Data Display
      Modals & Overlays
      Search & Filtering
      Notifications & Loading
      Selection Controls
```

---

## Topic Relationship Diagram

```mermaid
flowchart TD
    A["Component Design &<br/>Design Systems"]
    style A fill:#61afef,stroke:#333,color:#fff,font-weight:bold

    B["Atomic Design<br/>& Systems"]
    C["Common UI<br/>Patterns"]
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#7cc4f5,stroke:#333,color:#fff

    A --> B
    A --> C

    B1["Atomic Design<br/>Methodology"]
    B2["Design Tokens"]
    B3["Design System<br/>Architecture"]
    B4["Component<br/>API Design"]
    style B1 fill:#7cc4f5,stroke:#333,color:#fff
    style B2 fill:#7cc4f5,stroke:#333,color:#fff
    style B3 fill:#7cc4f5,stroke:#333,color:#fff
    style B4 fill:#7cc4f5,stroke:#333,color:#fff

    B --> B1
    B --> B2
    B --> B3
    B --> B4

    C1["Form Patterns"]
    C2["Navigation Patterns"]
    C3["Data Display"]
    C4["Modals & Overlays"]
    C5["Search & Filtering"]
    C6["Notifications<br/>& Loading"]
    C7["Selection Controls"]
    style C1 fill:#7cc4f5,stroke:#333,color:#fff
    style C2 fill:#7cc4f5,stroke:#333,color:#fff
    style C3 fill:#7cc4f5,stroke:#333,color:#fff
    style C4 fill:#7cc4f5,stroke:#333,color:#fff
    style C5 fill:#7cc4f5,stroke:#333,color:#fff
    style C6 fill:#7cc4f5,stroke:#333,color:#fff
    style C7 fill:#7cc4f5,stroke:#333,color:#fff

    C --> C1
    C --> C2
    C --> C3
    C --> C4
    C --> C5
    C --> C6
    C --> C7

    B1 -.->|"Defines component<br/>granularity"| C1
    B2 -.->|"Provides visual<br/>consistency"| C3
    B3 -.->|"Governs pattern<br/>reuse"| C5
    B4 -.->|"Shapes component<br/>interfaces"| C7
    B1 -.->|"Structures<br/>composition"| C4
```

---

## Pages

| # | Page | Description |
|---|------|-------------|
| 1 | [Atomic Design & Systems](./atomic-design-and-systems.md) | The full lifecycle of component architecture: Brad Frost's Atomic Design methodology for structuring components from atoms to pages, design tokens for encoding platform-agnostic design decisions, building and governing design systems at scale, and principled component API design (props, composition, polymorphism, accessibility). |
| 2 | [Common UI Patterns](./common-ui-patterns.md) | A comprehensive catalog of recurring interface patterns: forms, navigation, data display, modals and overlays, search and filtering, notifications, content loading states, and selection controls. Includes guidance on when to use each pattern, accessibility considerations, and implementation trade-offs. |

---

## Suggested Reading Order

```mermaid
flowchart LR
    A["1. Atomic Design<br/>& Systems"] --> B["2. Common UI<br/>Patterns"]
    style A fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style B fill:#7cc4f5,stroke:#333,color:#fff
```

**Start with Atomic Design & Systems.** This page establishes the structural vocabulary you
need -- atoms, molecules, organisms, templates, pages -- along with the token and system
infrastructure that underpins every reusable component. You will learn *how* to think about
components before you learn *which* components to build.

**Then move to Common UI Patterns.** With the architectural foundation in place, this page
walks through the specific patterns you will encounter in virtually every application:
forms, navigation, tables, modals, search, notifications, and selection controls. Each
pattern discussion references the Atomic Design hierarchy and token system from the first
page, so the concepts build on each other.

---

## Prerequisites

Familiarity with at least one component-based UI framework (React, Vue, Angular, Svelte, or
similar) will help you connect the concepts to concrete code. You should also be comfortable
with basic HTML and CSS. If you have read Section 01 (Psychology & Human Perception) and
Section 02 (Visual Design Fundamentals), you will have additional context for *why* certain
component design decisions matter -- but those sections are not strictly required.

---

## How to Use This Section

- **If you are a developer:** Focus on the component API design principles, token
  implementation strategies, and the pattern-specific accessibility guidance. Each pattern
  includes notes on keyboard interaction, ARIA roles, and focus management.
- **If you are a designer:** Focus on the Atomic Design methodology, design token
  categories, and the design system governance models. These frameworks give you a shared
  language to communicate with engineering teams.
- **If you are a team lead or architect:** Focus on the design system maturity model,
  governance strategies, and adoption challenges. These sections address the organizational
  side of scaling a design system across multiple teams and products.
- **If you are studying for interviews:** The TL;DR blocks and Key Takeaways provide
  quick-reference summaries of each topic area.
