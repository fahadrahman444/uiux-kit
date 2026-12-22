# Interaction Design

> **"Interaction design is the creation of a dialogue between a person and a product, system,
> or service. This dialogue is both physical and emotional in nature and is manifested in the
> interplay between form, function, and technology as experienced over time."**
> -- John Kolko, *Thoughts on Interaction Design*
>
> Static screens are blueprints. Interaction design is the architecture that makes them
> habitable. It governs how interfaces respond to taps, clicks, gestures, and keystrokes --
> how they animate between states, how they communicate progress and errors, and how they
> guide users through complex spatial models across devices and screen sizes. This section
> moves beyond what interfaces look like to explore how they *behave*.

---

## What This Section Covers

Interaction design is the bridge between visual design and engineering. Where visual design
defines the appearance of a button, interaction design defines what happens when that button
is pressed, hovered, focused, or disabled -- and how the interface transitions between those
states in a way that feels responsive, natural, and informative. This section covers two
broad territories: **Micro-Interactions & Feedback**, which zooms into the moment-to-moment
behavior of individual components (animations, loading states, haptic responses, optimistic
UI), and **Navigation & Responsive Design**, which zooms out to the structural level -- how
users move through an application and how that application adapts to every device, viewport,
and input method. Together, these topics ensure that your interfaces are not just visually
polished but dynamically alive.

---

## Concept Map

```mermaid
mindmap
  root((Interaction<br/>Design))
    Micro-Interactions & Feedback
      Dan Saffer's Framework
      Animation Principles
      Easing & Duration
      Loading States
      Optimistic UI
      State Transitions
      Haptic & Audio Feedback
    Navigation & Responsive Design
      Navigation Models
      Top & Side Navigation
      Mobile Navigation
      Search as Navigation
      Responsive Patterns
      Container Queries
      Responsive Media
      Touch vs Pointer
```

---

## Topic Relationship Diagram

```mermaid
flowchart TD
    A["Interaction<br/>Design"]
    style A fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    B["Micro-Interactions<br/>& Feedback"]
    C["Navigation &<br/>Responsive Design"]
    style B fill:#afd49a,stroke:#333,color:#333
    style C fill:#afd49a,stroke:#333,color:#333

    A --> B
    A --> C

    B1["Dan Saffer's<br/>Framework"]
    B2["Animation<br/>Principles"]
    B3["Easing &<br/>Duration"]
    B4["Loading &<br/>Feedback States"]
    B5["Optimistic UI"]
    B6["State<br/>Transitions"]
    B7["Haptic & Audio<br/>Feedback"]
    style B1 fill:#afd49a,stroke:#333,color:#333
    style B2 fill:#afd49a,stroke:#333,color:#333
    style B3 fill:#afd49a,stroke:#333,color:#333
    style B4 fill:#afd49a,stroke:#333,color:#333
    style B5 fill:#afd49a,stroke:#333,color:#333
    style B6 fill:#afd49a,stroke:#333,color:#333
    style B7 fill:#afd49a,stroke:#333,color:#333

    B --> B1
    B --> B2
    B --> B3
    B --> B4
    B --> B5
    B --> B6
    B --> B7

    C1["Navigation<br/>Models"]
    C2["Top & Side<br/>Navigation"]
    C3["Mobile<br/>Navigation"]
    C4["Search as<br/>Navigation"]
    C5["Responsive<br/>Patterns"]
    C6["Container<br/>Queries"]
    C7["Responsive<br/>Media & Type"]
    C8["Touch vs<br/>Pointer"]
    style C1 fill:#afd49a,stroke:#333,color:#333
    style C2 fill:#afd49a,stroke:#333,color:#333
    style C3 fill:#afd49a,stroke:#333,color:#333
    style C4 fill:#afd49a,stroke:#333,color:#333
    style C5 fill:#afd49a,stroke:#333,color:#333
    style C6 fill:#afd49a,stroke:#333,color:#333
    style C7 fill:#afd49a,stroke:#333,color:#333
    style C8 fill:#afd49a,stroke:#333,color:#333

    C --> C1
    C --> C2
    C --> C3
    C --> C4
    C --> C5
    C --> C6
    C --> C7
    C --> C8

    B1 -.->|"Defines interaction<br/>structure"| B2
    B2 -.->|"Requires timing<br/>knowledge"| B3
    B4 -.->|"Enables"| B5
    B6 -.->|"Connects to<br/>spatial model"| C1
    C1 -.->|"Determines<br/>structure"| C2
    C5 -.->|"Enhanced by"| C6
    C3 -.->|"Requires"| C8
```

---

## Pages

| # | Page | Description |
|---|------|-------------|
| 1 | [Micro-Interactions & Feedback](./micro-interactions-and-feedback.md) | The moment-to-moment behavior of interfaces: Dan Saffer's micro-interaction framework (trigger, rules, feedback, loops & modes), Disney's 12 animation principles applied to UI, CSS/JS easing functions and duration guidelines, the FLIP technique, reduced motion accessibility, visual and haptic feedback patterns, loading states (skeleton screens, spinners, progress bars), optimistic UI strategies, state machines for component states, and performance-conscious page transitions. |
| 2 | [Navigation & Responsive Design](./navigation-and-responsive-design.md) | The structural behavior of interfaces across devices: navigation models (hierarchical, flat, hub-and-spoke, matrix), top/side/bottom navigation patterns, breadcrumbs, search-driven navigation and command palettes, pagination vs infinite scroll, deep linking and URL design, mobile-first responsive strategy, breakpoint philosophy, responsive layout patterns, container queries, responsive images and typography, touch target sizing, and multi-device progressive enhancement. |

---

## Suggested Reading Order

```mermaid
flowchart LR
    A["1. Micro-Interactions<br/>& Feedback"] --> B["2. Navigation &<br/>Responsive Design"]
    style A fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style B fill:#afd49a,stroke:#333,color:#333
```

**Start with Micro-Interactions & Feedback.** This page works at the component level --
individual animations, state changes, feedback loops -- and establishes the vocabulary of
*how interfaces move and respond*. You need to understand easing functions, duration
guidelines, and state transitions before you can apply them to the larger-scale patterns
covered in the next page. Concepts like the FLIP technique and optimistic UI are
self-contained enough to study independently, but they build a mental model of "time in
interfaces" that makes navigation transitions and responsive adaptations more intuitive.

**Then move to Navigation & Responsive Design.** This page zooms out to the structural
level: how users move through an entire application and how that application adapts across
viewports and input methods. It references micro-interaction concepts constantly -- page
transitions use the easing and duration principles from page one, mobile navigation requires
the touch target sizing discussed in feedback patterns, and responsive adaptations are
themselves state transitions at the layout level. Reading the pages in order ensures these
connections land naturally.

---

## Prerequisites

Familiarity with HTML, CSS, and at least one component framework (React, Vue, Angular,
Svelte) is recommended. You should understand basic CSS animations and transitions
(`transition`, `@keyframes`, `transform`, `opacity`). Knowledge of Section 01 (Psychology &
Human Perception) -- particularly cognitive load and pre-attentive processing -- will deepen
your understanding of *why* certain animation durations and feedback patterns work. Section
02 (Visual Design Fundamentals) provides the spacing and typography foundations that
responsive design adapts across viewports.

---

## How to Use This Section

- **If you are a developer:** Focus on the implementation sections -- CSS easing functions,
  the FLIP technique, `will-change` performance, container queries, `srcset`/`sizes`, and
  `prefers-reduced-motion`. Each concept includes code-level guidance you can apply
  immediately.
- **If you are a designer:** Focus on the frameworks and principles -- Saffer's
  micro-interaction model, Disney's 12 principles applied to UI, navigation model selection,
  and responsive pattern categories. These give you a structured vocabulary to specify
  interaction behavior in design handoffs.
- **If you are a team lead or architect:** Focus on the structural decisions -- navigation
  model selection, mobile-first vs desktop-first strategy, and the shift from viewport-based
  to container-based responsive design. These decisions shape application architecture.
- **If you are studying for interviews:** The TL;DR blocks and Key Takeaways at the start
  and end of each page provide quick-reference summaries of all major concepts.
