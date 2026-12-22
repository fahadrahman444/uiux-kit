# Deep Dive into UI/UX Design

> A structured, tutorial-style knowledge base covering the psychology, principles, patterns, and practices of user interface and user experience design — from cognitive foundations to production-ready component systems.

## Learning Roadmap

```mermaid
graph LR
    A[Psychology & Perception] --> B[Visual Design Fundamentals]
    B --> C[Component Design & Systems]
    B --> D[Design Styles & Movements]
    C --> E[Interaction Design]
    A --> F[UX Research & Methods]
    E --> G[Accessibility & Inclusive Design]
    F --> G

    A --> A1[Cognitive Principles]
    A --> A2[Decision-Making in Design]

    B --> B1[Typography & Color]
    B --> B2[Layout & Spacing]

    C --> C1[Atomic Design & Systems]
    C --> C2[Common UI Patterns]

    D --> D1[Historical & Modern Styles]
    D --> D2[Choosing a Style]

    E --> E1[Micro-interactions & Feedback]
    E --> E2[Navigation & Responsive Design]

    F --> F1[Research Methods]
    F --> F2[Information Architecture]

    G --> G1[WCAG & ARIA]
    G --> G2[Inclusive Design Principles]

    style A fill:#e06c75,stroke:#a84e55,color:#fff
    style B fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style C fill:#61afef,stroke:#4a8ad0,color:#fff
    style D fill:#c678dd,stroke:#9a5cb5,color:#fff
    style E fill:#98c379,stroke:#6fa34e,color:#fff
    style F fill:#f39c12,stroke:#c87f0a,color:#fff
    style G fill:#56b6c2,stroke:#3d8f99,color:#fff

    style A1 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style A2 fill:#e89a9f,stroke:#c87a7f,color:#fff
    style B1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style B2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C1 fill:#7cc4f5,stroke:#5aa0d5,color:#fff
    style C2 fill:#7cc4f5,stroke:#5aa0d5,color:#fff
    style D1 fill:#d49ae5,stroke:#b07ac5,color:#fff
    style D2 fill:#d49ae5,stroke:#b07ac5,color:#fff
    style E1 fill:#afd49a,stroke:#8fb47a,color:#fff
    style E2 fill:#afd49a,stroke:#8fb47a,color:#fff
    style F1 fill:#f5a962,stroke:#d68e4a,color:#fff
    style F2 fill:#f5a962,stroke:#d68e4a,color:#fff
    style G1 fill:#7cc8d2,stroke:#5ca8b2,color:#fff
    style G2 fill:#7cc8d2,stroke:#5ca8b2,color:#fff
```

## Table of Contents

### 1. Psychology & Human Perception
- [Section Overview](docs/01-psychology-and-perception/README.md)
- [Cognitive Principles](docs/01-psychology-and-perception/cognitive-principles.md) — Gestalt laws, cognitive load theory, attention, memory, and the psychological foundations of interface design
- [Decision-Making in Design](docs/01-psychology-and-perception/decision-making-in-design.md) — Hick's Law, Fitts's Law, mental models, the paradox of choice, and how users actually make decisions

### 2. Visual Design Fundamentals
- [Section Overview](docs/02-visual-design-fundamentals/README.md)
- [Typography & Color](docs/02-visual-design-fundamentals/typography-and-color.md) — Type systems, font pairing, readability, color theory, color psychology, and building palettes
- [Layout & Spacing](docs/02-visual-design-fundamentals/layout-and-spacing.md) — Grid systems, visual hierarchy, whitespace, alignment, the 8-point grid, and responsive composition

### 3. Component Design & Design Systems
- [Section Overview](docs/03-component-design/README.md)
- [Atomic Design & Systems](docs/03-component-design/atomic-design-and-systems.md) — Atomic design methodology, design tokens, building component libraries, and maintaining design systems at scale
- [Common UI Patterns](docs/03-component-design/common-ui-patterns.md) — Forms, navigation, data display, modals, search, notifications, and established interaction patterns

### 4. Design Styles & Movements
- [Section Overview](docs/04-design-styles/README.md)
- [Historical & Modern Styles](docs/04-design-styles/historical-and-modern-styles.md) — Skeuomorphism, flat design, Material Design, neumorphism, glassmorphism, brutalism, and their design philosophies
- [Choosing a Style](docs/04-design-styles/choosing-a-style.md) — How to select a visual direction based on audience, brand, platform, and use case

### 5. Interaction Design
- [Section Overview](docs/05-interaction-design/README.md)
- [Micro-interactions & Feedback](docs/05-interaction-design/micro-interactions-and-feedback.md) — Animation principles, state transitions, loading patterns, haptic feedback, and delightful details
- [Navigation & Responsive Design](docs/05-interaction-design/navigation-and-responsive-design.md) — Navigation patterns, mobile-first design, breakpoints, adaptive layouts, and cross-platform considerations

### 6. UX Research & Methods
- [Section Overview](docs/06-ux-research/README.md)
- [Research Methods](docs/06-ux-research/research-methods.md) — User interviews, usability testing, surveys, A/B testing, personas, journey mapping, and when to use each method
- [Information Architecture](docs/06-ux-research/information-architecture.md) — Card sorting, tree testing, sitemaps, content strategy, and organizing information for findability

### 7. Accessibility & Inclusive Design
- [Section Overview](docs/07-accessibility/README.md)
- [WCAG & ARIA](docs/07-accessibility/wcag-and-aria.md) — Web Content Accessibility Guidelines, ARIA roles and attributes, color contrast, keyboard navigation, and screen reader compatibility
- [Inclusive Design Principles](docs/07-accessibility/inclusive-design-principles.md) — Designing for diverse abilities, cultural considerations, universal design, and building products that work for everyone

### Resources
- [Books & Papers](resources/books-and-papers.md) — Curated reading list with annotations
- [Tools & Frameworks](resources/tools-and-frameworks.md) — Reference guide to the design and development tool ecosystem
- [Design Systems Reference](resources/design-systems-reference.md) — Notable open-source design systems and what you can learn from each

## Who Is This For?

- **Frontend Developers** who want to build interfaces informed by design principles rather than guesswork
- **UI/UX Designers** looking for a structured, principle-first reference from psychology to implementation
- **Product Managers** who need to evaluate design decisions and communicate effectively with design teams
- **Full-Stack Engineers** building products end-to-end who want their UIs to feel professional
- **Students & Career-Switchers** entering UI/UX who want a comprehensive, opinionated guide

## Quick-Start Reading Guide

| Your Goal | Start Here |
|---|---|
| Understand why users behave the way they do | [Cognitive Principles](docs/01-psychology-and-perception/cognitive-principles.md) |
| Learn core visual design skills | [Typography & Color](docs/02-visual-design-fundamentals/typography-and-color.md) |
| Build a design system or component library | [Atomic Design & Systems](docs/03-component-design/atomic-design-and-systems.md) |
| Choose a visual style for your product | [Choosing a Style](docs/04-design-styles/choosing-a-style.md) |
| Make interactions feel polished | [Micro-interactions & Feedback](docs/05-interaction-design/micro-interactions-and-feedback.md) |
| Run user research effectively | [Research Methods](docs/06-ux-research/research-methods.md) |
| Make your product accessible | [WCAG & ARIA](docs/07-accessibility/wcag-and-aria.md) |
| Find the best books and papers | [Books & Papers](resources/books-and-papers.md) |
| Pick design tools for your workflow | [Tools & Frameworks](resources/tools-and-frameworks.md) |
| Study real design systems | [Design Systems Reference](resources/design-systems-reference.md) |

## Design Principles This Guide Follows

This deep dive is opinionated. Here are the principles that guide the recommendations throughout:

1. **Users don't read, they scan.** Every design decision should account for how humans actually process visual information.
2. **Psychology before pixels.** Understanding *why* something works matters more than memorizing *what* to do.
3. **Consistency reduces cognitive load.** Systems and patterns beat one-off decisions.
4. **Accessibility is not optional.** If your design doesn't work for everyone, it doesn't work.
5. **Simplicity is the ultimate sophistication.** The best interfaces are the ones users don't notice.
