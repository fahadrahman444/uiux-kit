# Psychology & Human Perception

> **"Design is not just what it looks like and feels like. Design is how it works."**
> -- Steve Jobs
>
> Every pixel on screen is processed by a human brain with millions of years of evolutionary
> wiring. Understanding how people perceive, think, and decide is not optional for designers
> and developers -- it is the foundation upon which every effective interface is built. This
> section explores the cognitive science behind great user experiences.

---

## What This Section Covers

Before we discuss color palettes, component libraries, or interaction patterns, we need to
understand the machine that consumes our interfaces: the human mind. This section dives into
the psychological principles that govern how people see, interpret, remember, and act on
information presented in digital interfaces. You will learn why certain layouts feel
"intuitive" while others feel "cluttered," why some forms convert at 80% while nearly
identical ones convert at 20%, and why the number of choices you present can make or break a
user's experience. These are not abstract academic concepts -- they are practical tools that
separate competent UI work from exceptional UI work.

---

## Concept Map

```mermaid
mindmap
  root((Psychology &<br/>Human Perception))
    Cognitive Principles
      Gestalt Principles
      Cognitive Load Theory
      Attention & Pre-attentive Processing
      Memory in Interface Design
      Mental Models
    Decision Making in Design
      Hick's Law
      Fitts's Law
      Paradox of Choice
      Cognitive Biases in UI
      Nudge Theory in UX
      Dual Process Theory
      Progressive Disclosure
```

---

## Topic Relationship Diagram

```mermaid
flowchart TD
    A["Psychology &<br/>Human Perception"]
    style A fill:#e06c75,stroke:#333,color:#fff,font-weight:bold

    B["Cognitive<br/>Principles"]
    C["Decision Making<br/>in Design"]
    style B fill:#e89a9f,stroke:#333,color:#fff
    style C fill:#e89a9f,stroke:#333,color:#fff

    A --> B
    A --> C

    B1["Gestalt Principles"]
    B2["Cognitive Load Theory"]
    B3["Attention &<br/>Pre-attentive Processing"]
    B4["Memory in<br/>Interface Design"]
    B5["Mental Models"]
    style B1 fill:#e89a9f,stroke:#333,color:#fff
    style B2 fill:#e89a9f,stroke:#333,color:#fff
    style B3 fill:#e89a9f,stroke:#333,color:#fff
    style B4 fill:#e89a9f,stroke:#333,color:#fff
    style B5 fill:#e89a9f,stroke:#333,color:#fff

    B --> B1
    B --> B2
    B --> B3
    B --> B4
    B --> B5

    C1["Hick's Law"]
    C2["Fitts's Law"]
    C3["Paradox of Choice"]
    C4["Cognitive Biases"]
    C5["Nudge Theory"]
    C6["Dual Process Theory"]
    C7["Progressive Disclosure"]
    style C1 fill:#e89a9f,stroke:#333,color:#fff
    style C2 fill:#e89a9f,stroke:#333,color:#fff
    style C3 fill:#e89a9f,stroke:#333,color:#fff
    style C4 fill:#e89a9f,stroke:#333,color:#fff
    style C5 fill:#e89a9f,stroke:#333,color:#fff
    style C6 fill:#e89a9f,stroke:#333,color:#fff
    style C7 fill:#e89a9f,stroke:#333,color:#fff

    C --> C1
    C --> C2
    C --> C3
    C --> C4
    C --> C5
    C --> C6
    C --> C7

    B1 -.->|"Informs layout<br/>decisions"| C2
    B2 -.->|"Motivates"| C7
    B4 -.->|"Constrains"| C3
    B5 -.->|"Shapes"| C4
    B3 -.->|"Drives"| C5
```

---

## Pages

| # | Page | Description |
|---|------|-------------|
| 1 | [Cognitive Principles](./cognitive-principles.md) | How the brain perceives, organizes, and remembers visual information. Covers Gestalt principles, cognitive load theory, attention and pre-attentive processing, memory constraints, and mental models. |
| 2 | [Decision Making in Design](./decision-making-in-design.md) | How users make choices and how interfaces can support (or hinder) those decisions. Covers Hick's Law, Fitts's Law, the Paradox of Choice, cognitive biases, nudge theory, dual-process thinking, and progressive disclosure. |

---

## Suggested Reading Order

```mermaid
flowchart LR
    A["1. Cognitive<br/>Principles"] --> B["2. Decision Making<br/>in Design"]
    style A fill:#e06c75,stroke:#333,color:#fff,font-weight:bold
    style B fill:#e89a9f,stroke:#333,color:#fff
```

**Start with Cognitive Principles.** It establishes the foundational vocabulary -- Gestalt
grouping, cognitive load, pre-attentive attributes, memory limits, and mental models -- that
the Decision Making page builds upon. For example, you need to understand cognitive load
before progressive disclosure makes full sense, and you need to understand memory limits
before the Paradox of Choice becomes concrete.

**Then move to Decision Making in Design.** It applies the cognitive foundations to the
specific challenge of helping users make decisions in interfaces. Hick's Law quantifies what
cognitive load theory describes qualitatively. Fitts's Law connects perceptual grouping to
motor action. Nudge theory operationalizes mental models into design strategies.

---

## Prerequisites

No prior design knowledge is required, but familiarity with basic web development concepts
(buttons, forms, navigation menus) will help you connect the principles to concrete
implementations. If you have ever wondered *why* a design decision felt right or wrong, this
section will give you the language and frameworks to articulate that intuition.

---

## How to Use This Section

- **If you are a developer:** Focus on the concrete UI examples and implementation
  implications. Each principle includes guidance on how it translates to code-level decisions
  (component structure, layout choices, state management for progressive disclosure).
- **If you are a designer:** Focus on the psychological foundations and the "why" behind
  each principle. Use the frameworks to justify design decisions to stakeholders.
- **If you are studying for interviews or certifications:** The Key Takeaways and TL;DR
  blocks at the start of each page provide quick-reference summaries.
