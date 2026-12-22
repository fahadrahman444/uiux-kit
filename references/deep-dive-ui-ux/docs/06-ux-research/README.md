# UX Research & Methods

> **"If we want users to like our software, we should design it to behave like a likeable person: respectful, generous, and helpful."**
> -- Alan Cooper, *About Face: The Essentials of Interaction Design*
>
> Research is not a phase you complete and move on from -- it is a continuous practice woven
> into every stage of design and development. Without research, you are guessing. You may
> guess well sometimes, but you are still guessing. UX research replaces assumptions with
> evidence, transforms opinions into insights, and grounds every design decision in the
> reality of human behavior. This section gives you the frameworks, methods, and practical
> skills to stop guessing and start knowing.

---

## What This Section Covers

This section equips you with the full toolkit of modern UX research -- from understanding
*which* method to use and *when*, to synthesizing raw data into actionable design artifacts.
You will learn qualitative methods that reveal the "why" behind user behavior (interviews,
usability tests, diary studies), quantitative methods that measure the "what" and "how much"
(surveys, A/B tests, analytics), and synthesis techniques that turn mountains of data into
clear direction (personas, journey maps, affinity diagrams). You will also learn how to
structure information so that users can find what they need -- the discipline of information
architecture. Whether you are a developer who wants to validate a feature idea, a designer
building a case for a redesign, or a product manager prioritizing a roadmap, this section
gives you the evidence-gathering skills to make confident decisions.

---

## Concept Map

```mermaid
graph TB
    UXR["UX Research<br/>& Methods"]
    style UXR fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    RM["Research Methods"]
    IA["Information<br/>Architecture"]
    style RM fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA fill:#f5a962,stroke:#d48b3a,color:#fff

    UXR --> RM
    UXR --> IA

    RM1["Qualitative Methods"]
    RM2["Quantitative Methods"]
    RM3["Synthesis & Artifacts"]
    RM4["UX Metrics"]
    RM5["Choosing the<br/>Right Method"]
    style RM1 fill:#f5a962,stroke:#d48b3a,color:#fff
    style RM2 fill:#f5a962,stroke:#d48b3a,color:#fff
    style RM3 fill:#f5a962,stroke:#d48b3a,color:#fff
    style RM4 fill:#f5a962,stroke:#d48b3a,color:#fff
    style RM5 fill:#f5a962,stroke:#d48b3a,color:#fff

    RM --> RM1
    RM --> RM2
    RM --> RM3
    RM --> RM4
    RM --> RM5

    RM1 --> Q1["User Interviews"]
    RM1 --> Q2["Usability Testing"]
    RM1 --> Q3["Diary Studies"]
    RM1 --> Q4["Contextual Inquiry"]
    RM1 --> Q5["Focus Groups"]
    style Q1 fill:#f5a962,stroke:#d48b3a,color:#fff
    style Q2 fill:#f5a962,stroke:#d48b3a,color:#fff
    style Q3 fill:#f5a962,stroke:#d48b3a,color:#fff
    style Q4 fill:#f5a962,stroke:#d48b3a,color:#fff
    style Q5 fill:#f5a962,stroke:#d48b3a,color:#fff

    RM2 --> N1["Surveys"]
    RM2 --> N2["A/B Testing"]
    RM2 --> N3["Analytics"]
    RM2 --> N4["Tree Testing"]
    RM2 --> N5["First-Click Testing"]
    style N1 fill:#f5a962,stroke:#d48b3a,color:#fff
    style N2 fill:#f5a962,stroke:#d48b3a,color:#fff
    style N3 fill:#f5a962,stroke:#d48b3a,color:#fff
    style N4 fill:#f5a962,stroke:#d48b3a,color:#fff
    style N5 fill:#f5a962,stroke:#d48b3a,color:#fff

    IA --> IA1["Organization Systems"]
    IA --> IA2["Labeling Systems"]
    IA --> IA3["Navigation Systems"]
    IA --> IA4["Search Systems"]
    IA --> IA5["Card Sorting &<br/>Tree Testing"]
    IA --> IA6["Content Strategy"]
    style IA1 fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA2 fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA3 fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA4 fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA5 fill:#f5a962,stroke:#d48b3a,color:#fff
    style IA6 fill:#f5a962,stroke:#d48b3a,color:#fff

    RM3 -.->|"Informs"| IA
    RM4 -.->|"Measures"| RM2
    Q2 -.->|"Validates"| IA3
```

---

## Pages

| # | Page | Description |
|---|------|-------------|
| 1 | [Research Methods](./research-methods.md) | The complete guide to UX research methods -- qualitative approaches (interviews, usability testing, diary studies, contextual inquiry, focus groups), quantitative approaches (surveys, A/B testing, analytics, tree testing, first-click testing), synthesis and artifacts (personas, journey maps, empathy maps, affinity diagrams, Jobs-to-be-Done), UX metrics (HEART framework, SUS, NPS, task success), and a decision matrix for choosing the right method at the right time. |
| 2 | [Information Architecture](./information-architecture.md) | The discipline of organizing, structuring, and labeling content so that users can find what they need. Covers organization systems, labeling systems, navigation patterns, search systems, card sorting, tree testing, sitemaps, content models, content strategy, and information architecture for complex applications. |

---

## Suggested Reading Order

```mermaid
flowchart LR
    A["1. Research<br/>Methods"] --> B["2. Information<br/>Architecture"]
    style A fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold
    style B fill:#f5a962,stroke:#d48b3a,color:#fff
```

**Start with Research Methods.** It provides the foundational toolkit for understanding
users -- how to listen to them, observe them, measure their behavior, and synthesize what
you learn into actionable artifacts. The methods and frameworks here (interviews, usability
testing, personas, journey maps) will be referenced throughout the Information Architecture
page, because good IA is always grounded in research.

**Then move to Information Architecture.** Once you understand how to research user needs
and mental models, Information Architecture teaches you how to translate that understanding
into the structural skeleton of your product -- how content is organized, labeled,
navigated, and searched. Card sorting and tree testing, covered in the IA page, are research
methods themselves, but they are best understood in the context of the IA problems they
solve.

---

## Prerequisites

This section benefits from prior reading of [Psychology & Human Perception](../01-psychology-and-perception/README.md), particularly the material on mental models and cognitive load theory. Understanding how users form expectations and how much information they can process at once directly informs research question design and information architecture decisions. However, each page in this section is self-contained enough to read independently.

---

## How to Use This Section

- **If you are a developer:** Focus on the quantitative methods (A/B testing, analytics, metrics) and information architecture patterns. These translate most directly to implementation decisions -- event tracking, feature flags, navigation component structure, and search indexing.
- **If you are a designer:** Focus on the qualitative methods and synthesis artifacts. Interviews, usability testing, personas, and journey maps are your primary tools for advocating design decisions with evidence.
- **If you are a product manager:** Focus on the "When to Use What" decision matrix and the UX metrics frameworks. These help you build a research practice into your team's workflow and define success criteria for product decisions.
- **If you are studying for interviews or certifications:** The TL;DR blocks, Key Takeaways, and tables in each page provide quick-reference summaries of core concepts.

---

**Next section:** [Accessibility](../07-accessibility/README.md) takes the user-centered mindset cultivated in this section and applies it to ensuring that interfaces work for everyone, including users with disabilities.
