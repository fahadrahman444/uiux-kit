# Accessibility & Inclusive Design

> **"The power of the Web is in its universality. Access by everyone regardless of disability is
> an essential aspect."**
> -- Tim Berners-Lee, W3C Director and inventor of the World Wide Web
>
> Accessibility is not a feature you bolt on at the end of a project. It is a foundational design
> constraint that, when embraced early, produces better experiences for *everyone* -- not just
> users with disabilities. Curb cuts were designed for wheelchair users but they benefit parents
> with strollers, delivery workers with carts, and travelers with rolling luggage. Captions were
> created for deaf users but they help commuters watching video on mute, non-native speakers
> learning a language, and anyone in a noisy environment. This is the curb-cut effect: when you
> solve for the margins, the center benefits too. This section gives you the technical knowledge,
> design principles, and testing workflows to build interfaces that work for the widest possible
> range of human ability, context, and circumstance.

---

## What This Section Covers

Accessibility sits at the intersection of engineering, design, law, and ethics. This section
addresses all four dimensions. You will learn the **technical standards** -- WCAG conformance
levels, ARIA roles and properties, semantic HTML, keyboard interaction patterns -- that define
what "accessible" means in measurable terms. You will learn the **design philosophy** of
inclusive design: the disability spectrum, universal design principles, cultural considerations,
and the practice of solving for one to extend to many. You will learn **testing methodologies**
-- both automated tools and manual workflows -- so you can verify your work. And you will learn
the **legal landscape** -- ADA, Section 508, the European Accessibility Act -- so you understand
the regulatory context in which your products operate. Whether you are a developer writing
semantic markup, a designer choosing color palettes, a product manager defining requirements, or
a QA engineer building test plans, this section gives you the knowledge to make accessibility a
first-class concern in your work.

---

## Concept Map

```mermaid
mindmap
  root((Accessibility &<br/>Inclusive Design))
    WCAG & ARIA
      WCAG Principles
      Conformance Levels
      ARIA Roles
      ARIA States & Properties
      Live Regions
      Common Patterns
      Testing Tools
    Inclusive Design Principles
      Disability Spectrum
      Visual Considerations
      Motor Considerations
      Cognitive Considerations
      Auditory Considerations
      Cultural Considerations
      Universal Design
      Legal Landscape
```

---

## Topic Relationship Diagram

```mermaid
flowchart TD
    A["Accessibility &<br/>Inclusive Design"]
    style A fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold

    B["WCAG & ARIA"]
    C["Inclusive Design<br/>Principles"]
    style B fill:#7cc8d2,stroke:#333,color:#fff
    style C fill:#7cc8d2,stroke:#333,color:#fff

    A --> B
    A --> C

    B1["WCAG Principles<br/>(POUR)"]
    B2["Conformance Levels<br/>(A, AA, AAA)"]
    B3["ARIA Roles &<br/>Landmarks"]
    B4["ARIA States &<br/>Properties"]
    B5["Live Regions"]
    B6["Common ARIA<br/>Patterns"]
    B7["Testing Tools<br/>& Workflows"]
    style B1 fill:#7cc8d2,stroke:#333,color:#fff
    style B2 fill:#7cc8d2,stroke:#333,color:#fff
    style B3 fill:#7cc8d2,stroke:#333,color:#fff
    style B4 fill:#7cc8d2,stroke:#333,color:#fff
    style B5 fill:#7cc8d2,stroke:#333,color:#fff
    style B6 fill:#7cc8d2,stroke:#333,color:#fff
    style B7 fill:#7cc8d2,stroke:#333,color:#fff

    B --> B1
    B --> B2
    B --> B3
    B --> B4
    B --> B5
    B --> B6
    B --> B7

    C1["Disability<br/>Spectrum"]
    C2["Visual<br/>Considerations"]
    C3["Motor<br/>Considerations"]
    C4["Cognitive<br/>Considerations"]
    C5["Auditory<br/>Considerations"]
    C6["Cultural<br/>Considerations"]
    C7["Universal Design<br/>Principles"]
    C8["Legal<br/>Landscape"]
    style C1 fill:#7cc8d2,stroke:#333,color:#fff
    style C2 fill:#7cc8d2,stroke:#333,color:#fff
    style C3 fill:#7cc8d2,stroke:#333,color:#fff
    style C4 fill:#7cc8d2,stroke:#333,color:#fff
    style C5 fill:#7cc8d2,stroke:#333,color:#fff
    style C6 fill:#7cc8d2,stroke:#333,color:#fff
    style C7 fill:#7cc8d2,stroke:#333,color:#fff
    style C8 fill:#7cc8d2,stroke:#333,color:#fff

    C --> C1
    C --> C2
    C --> C3
    C --> C4
    C --> C5
    C --> C6
    C --> C7
    C --> C8

    B1 -.->|"Defines requirements<br/>for"| C2
    B1 -.->|"Defines requirements<br/>for"| C3
    B3 -.->|"Implements"| B6
    B4 -.->|"Used in"| B6
    B7 -.->|"Validates"| B1
    C1 -.->|"Informs"| C7
    C7 -.->|"Codified by"| B1
    C8 -.->|"References"| B2
```

---

## Pages

| # | Page | Description |
|---|------|-------------|
| 1 | [WCAG & ARIA](./wcag-and-aria.md) | A comprehensive technical guide to the Web Content Accessibility Guidelines (WCAG 2.0 through 2.2), including the POUR principles, conformance levels, color contrast ratios, keyboard interaction, and focus management. Covers WAI-ARIA in depth: roles, states, properties, live regions, and common implementation patterns (modals, tabs, accordions, comboboxes) with full code examples. Concludes with automated and manual testing tools and screen reader testing workflows. |
| 2 | [Inclusive Design Principles](./inclusive-design-principles.md) | A design-focused exploration of inclusive design methodology: the disability spectrum (permanent, temporary, situational), considerations for visual, motor, cognitive, auditory, cultural, and age-related diversity. Covers Microsoft's Inclusive Design Toolkit, the seven Universal Design Principles, practical design review checklists, the legal landscape (ADA, Section 508, European Accessibility Act), and strategies for building inclusive practices into your team's workflow. |

---

## Suggested Reading Order

```mermaid
flowchart LR
    A["1. WCAG & ARIA"] --> B["2. Inclusive Design<br/>Principles"]
    style A fill:#56b6c2,stroke:#333,color:#fff,font-weight:bold
    style B fill:#7cc8d2,stroke:#333,color:#fff
```

**Start with WCAG & ARIA.** This page establishes the technical foundation -- the standards,
specifications, and implementation patterns that define web accessibility. You will learn what
the rules are, why they exist, and how to implement them in code. WCAG gives you measurable
criteria (contrast ratios, keyboard operability, error handling) and ARIA gives you the tools to
make custom components accessible when native HTML is not sufficient. The testing section ensures
you can verify your work.

**Then move to Inclusive Design Principles.** Armed with the technical standards, this page
broadens your perspective from compliance to empathy. It shifts from "how do I make this
accessible?" to "how do I design for the widest range of human diversity from the start?" You
will learn to think about disability as a spectrum, understand the cultural and cognitive
dimensions of inclusion, and build inclusive practices into your team's design process. The legal
landscape section connects these principles to real-world regulatory requirements.

---

## Prerequisites

This section builds on concepts from [Visual Design Fundamentals](../02-visual-design-fundamentals/README.md),
particularly color theory (contrast, color blindness simulation), typography (readability, type
scales), and layout systems (responsive design, reflow). Familiarity with
[Psychology & Perception](../01-psychology-and-perception/README.md) is also valuable, since
cognitive load, attention, and mental models directly inform accessible design decisions. If you
have not read [Component Design](../03-component-design/README.md), you may want to review it
before diving into the ARIA patterns section, since those patterns build on an understanding of
interactive component anatomy.

---

## How to Use This Section

- **If you are a developer:** Focus on the ARIA patterns and code examples in the first page.
  Use the testing tools section to integrate accessibility checks into your development workflow
  and CI/CD pipeline.
- **If you are a designer:** Start with Inclusive Design Principles to build the right mindset,
  then use the WCAG section as a reference for specific requirements (contrast ratios, touch
  targets, motion preferences) during your design process.
- **If you are a product manager:** The legal landscape section and the WCAG conformance levels
  will help you define accessibility requirements for your product. The disability spectrum
  content will help you advocate for inclusive design in stakeholder conversations.
- **If you are a QA engineer:** The testing tools and manual testing checklist in the WCAG & ARIA
  page provide a comprehensive framework for accessibility testing.
- **If you are studying for interviews:** The Key Takeaways and summary tables in each page
  provide quick-reference material for common accessibility interview questions.
