# Visual Design Fundamentals

> Visual design is where psychology meets craft. It is the discipline of arranging elements — type, color, space, and form — so that meaning is communicated before a single word is read. Great visual design does not decorate; it clarifies. It turns a wall of content into a scannable hierarchy, a palette of colors into an emotional signal, and a grid of pixels into a breathing, balanced composition. This section gives you the vocabulary, the principles, and the practical techniques to make every pixel intentional.

## What This Section Covers

This section breaks visual design into its two most foundational pillars: **Typography & Color** and **Layout & Spacing**. Together, these four disciplines account for the vast majority of what users perceive when they encounter an interface. Typography determines how readable and expressive your content is. Color establishes mood, hierarchy, and meaning. Layout provides structure, guiding the eye through a deliberate sequence. And spacing — often the most overlooked skill — is the connective tissue that turns a collection of elements into a coherent whole. Master these, and you have the tools to make any interface feel polished, professional, and purposeful.

## Concept Map

```mermaid
graph TB
    VDF[Visual Design Fundamentals]

    VDF --> TC[Typography & Color]
    VDF --> LS[Layout & Spacing]

    TC --> T1[Type Anatomy & Classification]
    TC --> T2[Font Pairing & Type Scale]
    TC --> T3[Readability & Responsive Type]
    TC --> T4[Web Font Performance]
    TC --> C1[Color Theory & Color Spaces]
    TC --> C2[Color Psychology & Palettes]
    TC --> C3[Color in UI & Dark Mode]
    TC --> C4[Color Accessibility]

    LS --> L1[Grid Systems]
    LS --> L2[The 8-Point Grid]
    LS --> L3[Visual Hierarchy]
    LS --> L4[Spacing Systems & Whitespace]
    LS --> L5[Alignment & Responsive Layout]
    LS --> L6[Composition Principles]

    style VDF fill:#4a90d9,stroke:#2c5f8a,color:#fff
    style TC fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style LS fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style T1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style T2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style T3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style T4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style C4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L1 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L2 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L3 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L4 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L5 fill:#6aacf0,stroke:#4a8ad0,color:#fff
    style L6 fill:#6aacf0,stroke:#4a8ad0,color:#fff
```

## Pages in This Section

| Page | Description |
|---|---|
| [Typography & Color](typography-and-color.md) | The anatomy of type, font classification and pairing, modular type scales, readability rules, web font loading, color theory and color spaces, psychology of color, building palettes, UI color patterns, dark mode design, and color accessibility. |
| [Layout & Spacing](layout-and-spacing.md) | Grid systems (column, modular, baseline), the 8-point grid, visual hierarchy techniques, consistent spacing scales, whitespace strategy, alignment (optical vs. mathematical), responsive layout patterns, and composition principles like the rule of thirds and visual weight. |

## Suggested Reading Order

1. **Start with [Typography & Color](typography-and-color.md).** Typography is the single most impactful design skill because nearly every interface is primarily text. Color builds on that foundation by adding meaning and emotion to the typographic hierarchy you have established.

2. **Then read [Layout & Spacing](layout-and-spacing.md).** Once you understand the elements (type and color), layout and spacing teach you how to *arrange* them. Grids, spacing systems, and composition principles give your designs structure and rhythm.

3. **Revisit both pages together** when you begin a real project. Typography, color, layout, and spacing are not independent decisions — they form an interconnected system. A type scale implies a spacing scale. A color palette implies a surface hierarchy. Reading both pages back-to-back will help you see those connections.

---

**Prerequisites:** This section builds on concepts from [Psychology & Perception](../01-psychology-and-perception/README.md), particularly Gestalt principles (proximity, similarity, figure-ground) and cognitive load theory. If you have not read that section yet, you will still follow along, but the *why* behind many decisions will click more deeply after you understand the perceptual foundations.

**Next section:** [Component Design & Design Systems](../03-component-design/README.md) takes the visual design vocabulary you learn here and applies it to reusable, systematic UI components.
