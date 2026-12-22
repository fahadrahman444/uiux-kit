# Cognitive Principles for Interface Design

> **TL;DR**
>
> Human perception is not a passive camera -- it actively organizes, filters, and
> reconstructs visual information using deeply ingrained rules. The Gestalt principles
> explain how we group elements into meaningful wholes. Cognitive load theory tells us
> why interfaces feel "simple" or "overwhelming." Pre-attentive processing determines
> what users see *before they even try to look*. Memory constraints (7 plus or minus 2,
> serial position effects) dictate how much information we can juggle at once. And mental
> models -- the internal simulations users carry in their heads -- determine whether an
> interface feels "intuitive" or "broken." Master these principles and you will understand
> *why* design best practices work, not just *that* they work.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Gestalt Principles of Perception](#gestalt-principles-of-perception)
  - [Proximity](#1-proximity)
  - [Similarity](#2-similarity)
  - [Continuity](#3-continuity)
  - [Closure](#4-closure)
  - [Figure-Ground](#5-figure-ground)
  - [Common Fate](#6-common-fate)
  - [Common Region](#7-common-region)
  - [Gestalt Principles Summary](#gestalt-principles-summary)
- [Cognitive Load Theory](#cognitive-load-theory)
  - [The Three Types of Cognitive Load](#the-three-types-of-cognitive-load)
  - [Minimizing Cognitive Load in Interfaces](#minimizing-cognitive-load-in-interfaces)
- [Attention and Pre-attentive Processing](#attention-and-pre-attentive-processing)
  - [Pre-attentive Visual Attributes](#pre-attentive-visual-attributes)
  - [Visual Pop-Out](#visual-pop-out)
  - [Selective Attention](#selective-attention)
  - [Change Blindness](#change-blindness)
  - [Banner Blindness](#banner-blindness)
- [Memory in Interface Design](#memory-in-interface-design)
  - [Miller's 7 Plus or Minus 2](#millers-7-plus-or-minus-2)
  - [Chunking](#chunking)
  - [Recognition vs Recall](#recognition-vs-recall)
  - [The Serial Position Effect](#the-serial-position-effect)
- [Mental Models](#mental-models)
  - [What Mental Models Are](#what-mental-models-are)
  - [How Mental Models Form](#how-mental-models-form)
  - [Aligning Interfaces with Mental Models](#aligning-interfaces-with-mental-models)
  - [When Interfaces Violate Mental Models](#when-interfaces-violate-mental-models)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Every interface is, at its core, a conversation between a system and a human brain. The
system communicates through pixels, colors, shapes, motion, and text. The brain interprets
those signals through perceptual and cognitive processes that evolved long before screens
existed. When an interface aligns with how the brain naturally works, users describe it as
"intuitive," "clean," or "easy." When it fights against those processes, users say it is
"confusing," "cluttered," or "frustrating" -- even if they cannot articulate exactly why.

Understanding cognitive principles gives you predictive power. Instead of relying on A/B
tests to discover that a particular layout works better (a reactive approach), you can
*predict* which layout will work better before writing a single line of code (a proactive
approach). This saves time, reduces iteration cycles, and produces higher-quality first
drafts.

```mermaid
flowchart TD
    A["User Sees Interface"] --> B{"Brain Applies<br/>Perceptual Rules"}
    B -->|"Gestalt grouping<br/>Pre-attentive scan"| C["Perceives Structure"]
    C --> D{"Cognitive<br/>Processing"}
    D -->|"Low cognitive load"| E["Understands Quickly"]
    D -->|"High cognitive load"| F["Feels Confused"]
    E --> G{"Matches<br/>Mental Model?"}
    G -->|"Yes"| H["Feels Intuitive"]
    G -->|"No"| I["Feels Broken"]
    F --> J["Abandons Task"]

    style A fill:#e06c75,stroke:#333,color:#fff
    style H fill:#61afef,stroke:#333,color:#fff
    style J fill:#e06c75,stroke:#333,color:#fff
```

---

## Gestalt Principles of Perception

The Gestalt principles were developed by German psychologists Max Wertheimer, Kurt Koffka,
and Wolfgang Kohler in the early 20th century. The word "Gestalt" roughly translates to
"unified whole" or "form." The central insight is that **the brain perceives organized
patterns and wholes rather than individual components.** We do not see a collection of
lines, dots, and shapes -- we see a button, a navigation bar, a form.

These principles are not guidelines you choose to follow; they are descriptions of how
human visual perception *actually works*. Your users' brains will apply these rules whether
you design for them or not. The question is whether you harness them intentionally.

```mermaid
flowchart TD
    G["Gestalt Principles"]
    style G fill:#e06c75,stroke:#333,color:#fff,font-weight:bold

    P["Proximity"]
    S["Similarity"]
    CO["Continuity"]
    CL["Closure"]
    FG["Figure-Ground"]
    CF["Common Fate"]
    CR["Common Region"]

    style P fill:#e89a9f,stroke:#333,color:#fff
    style S fill:#e89a9f,stroke:#333,color:#fff
    style CO fill:#e89a9f,stroke:#333,color:#fff
    style CL fill:#e89a9f,stroke:#333,color:#fff
    style FG fill:#e89a9f,stroke:#333,color:#fff
    style CF fill:#e89a9f,stroke:#333,color:#fff
    style CR fill:#e89a9f,stroke:#333,color:#fff

    G --> P
    G --> S
    G --> CO
    G --> CL
    G --> FG
    G --> CF
    G --> CR
```

### 1. Proximity

**Principle:** Elements that are close together are perceived as belonging to the same group.

This is arguably the most powerful and commonly used Gestalt principle in interface design.
Spatial closeness creates implicit relationships -- no borders, lines, or labels needed.

**Visual description:** Imagine twelve dots arranged in a grid. If you space them evenly,
you see a single block of twelve dots. Now increase the horizontal spacing between columns
3 and 4 -- suddenly you see two groups of six dots. Nothing changed about the dots
themselves; only the space between them changed.

**UI Examples:**

| Application | How Proximity Works |
|-------------|-------------------|
| **Form design** | Related fields (First Name / Last Name) are placed close together, with more space before the next group (Address fields). Users intuitively understand which fields belong together without needing section headers. |
| **Navigation menus** | Items within a category are tightly spaced; gaps between categories signal different sections. |
| **Card layouts** | The title, image, description, and action buttons within a card are tightly grouped. The gap *between* cards signals they are separate entities. |
| **Toolbars** | Related tools (Bold, Italic, Underline) are grouped with small gaps; larger gaps separate formatting tools from alignment tools. |

**Implementation Tip:** In CSS, the difference between `margin-bottom: 8px` (within-group
spacing) and `margin-bottom: 24px` (between-group spacing) is the difference between a form
that feels organized and one that feels like a random list of fields. Establish a spacing
scale (e.g., 4px, 8px, 16px, 24px, 32px, 48px) and use smaller values within groups and
larger values between groups.

---

### 2. Similarity

**Principle:** Elements that share visual characteristics (color, shape, size, orientation,
texture) are perceived as belonging to the same group.

Similarity works alongside proximity but operates through a different channel. While
proximity uses space, similarity uses visual attributes to signal relationships.

**Visual description:** Imagine a grid of circles, all the same size and color. Now change
every other row to squares. You immediately perceive horizontal rows, not a unified grid.
Change the coloring instead -- alternate rows between blue and red circles -- and you again
see rows, even though the shapes are identical.

**UI Examples:**

| Attribute | UI Application |
|-----------|---------------|
| **Color** | All primary action buttons are blue; all destructive actions are red. Users learn to associate color with function. |
| **Shape** | Circular avatars vs. rectangular content cards -- the shape alone tells you which elements are "people" and which are "things." |
| **Size** | Section headers are 24px; body text is 16px. The size difference creates a visual hierarchy that users parse instantly. |
| **Typography** | Links styled in a consistent color and underline treatment are immediately recognizable as interactive, distinct from static text. |
| **Iconography** | A consistent icon style (outlined, filled, or duotone) across a toolbar signals that all icons belong to the same functional set. |

**Warning:** When similarity is violated inconsistently, users get confused. If most
primary buttons are blue but one important primary button is green, users may hesitate --
is the green button something different? More important? Less trustworthy?

---

### 3. Continuity

**Principle:** The eye follows the smoothest path. Elements arranged along a line or curve
are perceived as related and as continuing beyond their visible endpoints.

**Visual description:** Two curved lines crossing each other are perceived as two continuous
lines rather than four line segments meeting at a point. The brain "wants" to see smooth
continuation, not abrupt changes.

**UI Examples:**

| Application | How Continuity Works |
|-------------|---------------------|
| **Progress indicators** | A horizontal progress bar with colored segments leverages continuity -- the eye follows the bar left to right, understanding the sequence. |
| **Horizontal scrolling** | Content that bleeds off the right edge of the viewport (showing a partial card) signals to the user that more content continues in that direction. |
| **Breadcrumbs** | `Home > Products > Electronics > Headphones` -- the arrow separators create a visual line that the eye follows, establishing a hierarchical path. |
| **Timelines** | A vertical line connecting events leverages continuity to show temporal sequence. |
| **Carousels** | Partially visible items at the edges signal continuity -- there is more to see. |

**Implementation Tip:** When designing horizontal scroll areas, always show a sliver of the
next item. If all items fit perfectly within the viewport, users may not realize the area is
scrollable. The partial item leverages continuity to signal "this continues."

---

### 4. Closure

**Principle:** The brain fills in missing information to perceive a complete shape, even when
parts are missing.

This is one of the most elegant Gestalt principles. The brain is so good at pattern
completion that it can recognize objects from minimal visual cues.

**Visual description:** Three Pac-Man shapes arranged with their "mouths" facing inward
create the perception of a white triangle in the center -- a triangle that does not actually
exist in the image. The brain closes the gaps and constructs the missing shape.

**UI Examples:**

| Application | How Closure Works |
|-------------|-------------------|
| **Logos** | The IBM logo uses horizontal stripes with gaps, but you perceive solid letters. The WWF panda logo has no complete outline, but the brain fills in the missing lines. |
| **Icons** | Many icons use incomplete shapes that the brain completes. A magnifying glass icon does not need every pixel of its circle to be recognizable. |
| **Loading indicators** | A circular progress indicator with a gap still reads as a circle, and the gap itself communicates "incomplete." |
| **Cropped images** | A profile photo cropped in a circle still reads as a full face, even though the edges are cut off. |
| **Card truncation** | Text truncated with an ellipsis (`...`) signals that the full content exists -- the brain "closes" the sentence. |

**Design Implication:** Closure means you can simplify. You do not need to draw every line
or spell out every detail. Strategic incompleteness can make designs feel lighter and more
elegant while still communicating effectively.

---

### 5. Figure-Ground

**Principle:** The brain automatically separates visual input into a foreground figure and a
background. The figure is the element of focus; the ground is the undifferentiated
background.

**Visual description:** The classic Rubin's vase illusion shows either two faces in profile
(figure) against a white background (ground), or a white vase (figure) against a dark
background (ground). The brain cannot see both simultaneously -- it must choose which is
figure and which is ground.

**UI Examples:**

| Application | How Figure-Ground Works |
|-------------|------------------------|
| **Modal dialogs** | A dialog box (figure) appears over a dimmed page (ground). The dimming explicitly pushes the page content into the background and pulls the dialog into the foreground. |
| **Dropdown menus** | An open dropdown (figure) overlays the page content (ground), often with a subtle shadow to reinforce the depth separation. |
| **Toast notifications** | A notification slides in as a distinct figure against the page ground. Its shadow and elevated position reinforce the separation. |
| **Card design** | Cards with box-shadows appear to float above the page surface, establishing a clear figure-ground relationship. |
| **Text on images** | A dark overlay on a hero image creates a stable ground so that white text (figure) remains legible. |

**Ambiguity is the Enemy:** When figure-ground relationships are ambiguous, users become
disoriented. If a modal dialog does not dim the background, users may not realize they are
in a modal context. If a dropdown lacks a shadow, it may blend into the page content beneath
it. Always make the figure-ground relationship unambiguous.

```mermaid
flowchart LR
    subgraph "Clear Figure-Ground"
        A["Modal Dialog<br/>(bright, sharp, shadowed)"]
        B["Page Content<br/>(dimmed, blurred)"]
    end

    subgraph "Ambiguous Figure-Ground"
        C["Modal Dialog<br/>(no shadow, no dimming)"]
        D["Page Content<br/>(same brightness)"]
    end

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#5c6370,stroke:#333,color:#ccc
    style C fill:#abb2bf,stroke:#333,color:#333
    style D fill:#abb2bf,stroke:#333,color:#333
```

---

### 6. Common Fate

**Principle:** Elements that move in the same direction at the same speed are perceived as
a group.

This is the kinetic sibling of proximity and similarity. While those principles use spatial
and visual attributes to create groups, common fate uses motion.

**Visual description:** Imagine a field of randomly positioned dots, all stationary. You see
no grouping. Now imagine that half the dots begin moving to the right while the other half
remain still. Instantly, you perceive two groups: "the moving dots" and "the still dots."

**UI Examples:**

| Application | How Common Fate Works |
|-------------|----------------------|
| **Parallax scrolling** | Elements that scroll at the same speed are perceived as being on the same layer. Elements at different speeds feel like they are at different depths. |
| **Drag-and-drop** | When you select multiple files and drag them, they all move together, reinforcing that they are a group. |
| **Animated transitions** | When a sidebar slides in, all of its child elements move together, reinforcing that they are a single unit. |
| **Loading skeletons** | Skeleton screens where the shimmer animation moves across multiple placeholder blocks simultaneously make them feel like parts of the same loading process. |
| **Hover effects** | When hovering over a card causes both the card and its shadow to transform, the coordinated change reinforces that they are one element. |

---

### 7. Common Region

**Principle:** Elements enclosed within the same boundary are perceived as a group.

Common region is the explicit version of proximity. While proximity implies grouping through
space, common region enforces grouping through visible boundaries.

**Visual description:** Draw a rectangle around five of twelve randomly placed dots. Those
five dots are immediately perceived as a group, regardless of their spacing relative to the
other dots.

**UI Examples:**

| Application | How Common Region Works |
|-------------|------------------------|
| **Cards** | The card border (or background color) creates a region that groups title, image, description, and actions into one unit. |
| **Form fieldsets** | A bordered `<fieldset>` groups related form fields (e.g., "Shipping Address") within a visible boundary. |
| **Toolbars** | A background color or border behind toolbar buttons groups them into a single functional unit. |
| **Table rows** | Alternating row background colors (zebra striping) create common regions that make it easier to track data across wide tables. |
| **Tabs** | The active tab shares a background color with the content panel below it, creating a common region that connects the tab label to its content. |

---

### Gestalt Principles Summary

| Principle | Grouping Mechanism | Strength | Primary CSS Lever |
|-----------|-------------------|----------|-------------------|
| Proximity | Spatial closeness | Very strong | `margin`, `gap`, `padding` |
| Similarity | Shared visual attributes | Strong | `color`, `font-size`, `border-radius` |
| Continuity | Alignment along a path | Moderate | `flex-direction`, alignment, borders |
| Closure | Pattern completion | Moderate | Partial borders, clipping, ellipsis |
| Figure-Ground | Depth/layer separation | Very strong | `box-shadow`, `z-index`, overlay opacity |
| Common Fate | Coordinated motion | Strong | `transition`, `animation`, `transform` |
| Common Region | Shared boundary | Very strong | `border`, `background-color`, `outline` |

```mermaid
flowchart TD
    A["Visual Input<br/>(pixels on screen)"] --> B["Gestalt Processing<br/>(automatic, instant)"]
    B --> C["Perceived Structure<br/>(groups, hierarchy, relationships)"]
    C --> D["Cognitive Interpretation<br/>(meaning, function, affordance)"]
    D --> E["User Action<br/>(click, scroll, type)"]

    style A fill:#e06c75,stroke:#333,color:#fff
    style B fill:#e89a9f,stroke:#333,color:#fff
    style C fill:#e89a9f,stroke:#333,color:#fff
    style D fill:#e89a9f,stroke:#333,color:#fff
    style E fill:#61afef,stroke:#333,color:#fff
```

---

## Cognitive Load Theory

Cognitive load theory, developed by John Sweller in 1988, describes the total amount of
mental effort being used in working memory. The central insight for interface design is
that **working memory is limited**, and when an interface demands too much of it, users
make mistakes, slow down, or give up entirely.

Think of working memory as a small desk. You can only spread so many papers across it before
things start falling off the edges. Every interface element, every choice, every piece of
text competes for space on that desk.

### The Three Types of Cognitive Load

```mermaid
flowchart LR
    subgraph "Total Cognitive Load"
        A["Intrinsic Load<br/>──────────<br/>Inherent complexity<br/>of the task"]
        B["Extraneous Load<br/>──────────<br/>Unnecessary complexity<br/>from bad design"]
        C["Germane Load<br/>──────────<br/>Effort spent building<br/>understanding"]
    end

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#e06c75,stroke:#333,color:#fff
    style C fill:#98c379,stroke:#333,color:#fff
```

| Load Type | Definition | Interface Example | Designer's Goal |
|-----------|-----------|-------------------|-----------------|
| **Intrinsic** | The inherent complexity of the task itself. Filing taxes is complex; toggling a light switch is simple. | A mortgage application form has inherently high intrinsic load -- there are many required fields because mortgages are genuinely complex. | You cannot eliminate intrinsic load (the task is what it is), but you can *manage* it by breaking complex tasks into smaller steps. |
| **Extraneous** | Unnecessary mental effort caused by poor design. This is the "noise" that does not help the user accomplish their goal. | A form that requires users to enter their phone number in a specific format (`(555) 555-5555`) instead of accepting any format adds extraneous load. Confusing icons, unclear labels, and inconsistent layouts all add extraneous load. | **Eliminate extraneous load ruthlessly.** This is the primary lever designers control. |
| **Germane** | Mental effort devoted to building understanding and forming schemas. This is the "good" kind of cognitive effort. | A well-designed onboarding tutorial that helps users build a mental model of the application is germane load. It takes effort, but that effort pays off. | Redirect freed-up capacity (from reducing extraneous load) toward germane load -- helping users build lasting understanding. |

### Minimizing Cognitive Load in Interfaces

**Strategy 1: Reduce visual noise**

Every decorative element, every unnecessary border, every piece of text that does not serve
the user's goal adds extraneous load. Audit your interfaces and ask: "If I removed this
element, would the user still be able to accomplish their goal?" If yes, consider removing
it.

**Strategy 2: Use progressive disclosure**

Do not show everything at once. Reveal information as it becomes relevant. Gmail's compose
window starts with just To, Subject, and Body fields. The CC, BCC, and formatting options
are hidden until explicitly requested. This reduces the initial cognitive load from "I see
20 options" to "I see 3 fields."

**Strategy 3: Leverage recognition over recall**

Dropdown menus, autocomplete suggestions, and visible navigation items all reduce cognitive
load by showing options rather than requiring users to remember them. (More on this in the
Memory section below.)

**Strategy 4: Provide sensible defaults**

Every decision the user does not have to make is cognitive load saved. If 90% of users
choose "United States" as their country, pre-select it. If most users want standard
shipping, make it the default.

**Strategy 5: Use consistent patterns**

When every page of your application uses the same layout, the same button styles, and the
same interaction patterns, users build mental models that transfer across pages. They only
need to learn the pattern once.

**Strategy 6: Chunk information**

Group related information into digestible clusters. A settings page with 40 individual
toggles is overwhelming. The same 40 toggles organized into 6 labeled categories
(Notifications, Privacy, Display, Account, Security, Accessibility) is manageable.

```mermaid
flowchart TD
    A["High Total Cognitive Load"] --> B{"Diagnosis"}
    B -->|"Task is genuinely complex"| C["High Intrinsic Load<br/>──────────<br/>Break task into steps<br/>Use wizards/multi-step forms"]
    B -->|"Design adds unnecessary friction"| D["High Extraneous Load<br/>──────────<br/>Simplify UI<br/>Remove clutter<br/>Improve labels"]
    B -->|"User cannot build understanding"| E["Low Germane Load<br/>──────────<br/>Add onboarding<br/>Use familiar patterns<br/>Provide contextual help"]

    style A fill:#e06c75,stroke:#333,color:#fff
    style C fill:#61afef,stroke:#333,color:#fff
    style D fill:#e06c75,stroke:#333,color:#fff
    style E fill:#98c379,stroke:#333,color:#fff
```

---

## Attention and Pre-attentive Processing

Attention is the cognitive process of selectively focusing on one aspect of the environment
while ignoring others. In interface design, attention is the most precious resource you
compete for. Users do not read interfaces -- they scan them. Understanding how scanning
works gives you the power to guide users' eyes exactly where you want them.

### Pre-attentive Visual Attributes

Pre-attentive processing happens in less than 250 milliseconds -- before conscious attention
kicks in. Certain visual attributes are processed pre-attentively, meaning the brain detects
them instantly and effortlessly, without needing to scan element by element.

| Attribute | Description | UI Example |
|-----------|-------------|------------|
| **Color (hue)** | A single red item among blue items pops out instantly. | Error messages in red, success messages in green. |
| **Color (intensity/saturation)** | A bright item among muted items draws the eye. | A vibrant CTA button against a muted background. |
| **Size** | A larger item among smaller items is noticed first. | Headlines vs. body text. A large "Add to Cart" button. |
| **Orientation** | A tilted item among upright items stands out. | A diagonal "SALE" badge on a product card. |
| **Shape** | A circle among squares (or vice versa) pops out. | A circular notification badge on a square icon. |
| **Motion** | Any movement in a static field captures attention. | A pulsing notification dot, a loading spinner. |
| **Position** | Items at certain positions (top-left, center) are noticed first due to reading patterns. | Primary navigation at the top, logo at the top-left. |
| **Enclosure** | An item with a border or background stands out from unenclosed items. | A highlighted table row, a selected menu item. |

### Visual Pop-Out

Visual pop-out occurs when a target element differs from surrounding elements along a single
pre-attentive dimension. The key insight: **pop-out only works when one attribute is
unique.** If multiple elements compete for attention using different pre-attentive
attributes, none of them pop out -- the result is visual noise.

```mermaid
flowchart LR
    subgraph "Effective Pop-Out"
        A["One red button<br/>among gray buttons"]
    end

    subgraph "Failed Pop-Out"
        B["Red button +<br/>Large button +<br/>Animated icon +<br/>Bold text = Noise"]
    end

    style A fill:#98c379,stroke:#333,color:#fff
    style B fill:#e06c75,stroke:#333,color:#fff
```

**Design Implication:** If everything is emphasized, nothing is emphasized. A page where
every element is bold, colorful, large, or animated has zero visual hierarchy. Be selective.
Choose one element per viewport to receive primary emphasis, and use a single pre-attentive
attribute to make it stand out.

### Selective Attention

Selective attention is the ability to focus on relevant information while ignoring
irrelevant information. The classic demonstration is the "invisible gorilla" experiment
(Simons & Chabris, 1999), where participants counting basketball passes failed to notice
a person in a gorilla suit walking through the scene.

**UI Implications:**

- Users focused on a task will not notice peripheral changes. If you update a notification
  count in the corner while the user is filling out a form, they likely will not see it.
- In-context feedback (showing an error message next to the field that caused it) is far
  more effective than out-of-context feedback (showing a generic error at the top of the
  page).
- Important state changes need to be communicated in the user's current focus area, not in
  a distant corner of the screen.

### Change Blindness

Change blindness is the failure to notice changes in a visual scene when the change occurs
during a disruption (such as a page reload, a brief flash, or an eye movement). This is
closely related to selective attention.

**UI Implications:**

| Scenario | Problem | Solution |
|----------|---------|----------|
| Form validation on page reload | User submits a form, the page reloads, and an error message appears at the top. The user does not scroll up to see it. | Validate inline, next to each field. Use scroll-to-error on submission. |
| Cart item count update | User adds an item to cart. The cart icon in the header updates from "2" to "3," but the user does not notice. | Use a brief animation (scale bounce, color flash) on the cart icon to draw attention to the change. |
| Status updates in dashboards | A metric changes from green to red, but the user is focused on a different part of the dashboard. | Use motion (a brief pulse or highlight) to flag the change. Consider an inline notification. |

### Banner Blindness

Banner blindness is the phenomenon where users unconsciously ignore content that looks like
an advertisement, regardless of whether it actually *is* an advertisement. First documented
by Benway and Lane (1998), this effect is so strong that users will miss important
information if it is styled in a way that resembles an ad.

**What triggers banner blindness:**

- Rectangular shapes in typical ad positions (top of page, right sidebar)
- Bright, saturated colors that contrast sharply with the rest of the page
- Stock photography, especially with overlaid text
- Animation or flashing content
- Content separated from the main body by visible borders

**UI Implications:**

- Important notifications should not look like banner ads. A full-width, colorful bar at
  the top of the page may be ignored precisely because it resembles an ad banner.
- Promotional content within your own product should be integrated into the natural content
  flow, not isolated in ad-like containers.
- Help text and important disclaimers should be inline with the content they relate to,
  not in sidebar callout boxes that users have learned to ignore.

```mermaid
flowchart TD
    A["Visual Element on Screen"]
    A --> B{"Does it look<br/>like an ad?"}
    B -->|"Yes: colorful banner,<br/>sidebar rectangle,<br/>stock photo"| C["Brain ignores it<br/>(Banner Blindness)"]
    B -->|"No: inline text,<br/>natural styling,<br/>contextual placement"| D["Brain processes it"]

    style C fill:#e06c75,stroke:#333,color:#fff
    style D fill:#98c379,stroke:#333,color:#fff
```

---

## Memory in Interface Design

Human memory is not a hard drive. It does not store perfect copies of information for
reliable later retrieval. It is a reconstructive, lossy, capacity-limited system that
profoundly shapes how users interact with interfaces. Designing with memory constraints
in mind is essential.

### Miller's 7 Plus or Minus 2

In 1956, George Miller published one of the most cited papers in psychology: "The Magical
Number Seven, Plus or Minus Two." He argued that working memory can hold approximately 7
(plus or minus 2) chunks of information at a time.

**Important nuance:** Modern research (Cowan, 2001) suggests the true limit is closer to
4 plus or minus 1 chunks when rehearsal is prevented. The "7" figure persists in popular
culture, but for design purposes, **err on the conservative side and target 4-5 items.**

**UI Implications:**

| Application | Guideline |
|-------------|-----------|
| **Navigation items** | Top-level navigation should have 5-7 items maximum. More than that, and users cannot hold the full menu structure in working memory while deciding where to go. |
| **Form fields per page** | Multi-step forms should have 3-5 fields per step. A single page with 15 fields overwhelms working memory. |
| **Options in a dropdown** | If a dropdown has more than 7-10 items, consider adding search/filter functionality. Beyond this point, users cannot effectively scan and compare options. |
| **Steps in a process** | Wizards and multi-step flows should have 3-5 steps. More steps mean users lose track of where they are in the process. |
| **Dashboard widgets** | A dashboard with 4-6 key metrics is digestible. A dashboard with 20 metrics requires the user to decide which ones matter, adding cognitive load. |

### Chunking

Chunking is the process of combining individual pieces of information into larger,
meaningful units. It is the brain's compression algorithm. A 10-digit phone number
(2125551234) is 10 chunks. Formatted as (212) 555-1234, it becomes 3 chunks.

**UI Examples of Effective Chunking:**

| Raw Data | Chunked Presentation | Chunks Reduced From/To |
|----------|---------------------|----------------------|
| `4532015112830366` | `4532 0151 1283 0366` | 16 digits to 4 groups |
| `2025-03-15T14:30:00Z` | `March 15, 2025 at 2:30 PM` | Opaque timestamp to natural language |
| `192.168.1.1` | Already chunked by convention | 12 digits to 4 octets |
| Social Security Number | `XXX-XX-XXXX` | 9 digits to 3 groups |
| Long paragraphs | Bulleted lists with bold key terms | Continuous text to scannable points |

**Implementation Tip:** Always format data for human consumption. Use `toLocaleString()`
for numbers, format phone numbers and credit card numbers with spaces, and convert
timestamps to relative or natural language when possible ("3 hours ago" vs.
"2025-03-15T11:30:00Z").

### Recognition vs Recall

Recognition is easier than recall. Recognizing a face in a crowd is easier than describing
that face from memory. Recognizing a word on a list is easier than generating it from
nothing. This asymmetry has profound implications for interface design.

```mermaid
flowchart LR
    subgraph "Recall (Hard)"
        A["Empty text field:<br/>'Enter command...'"]
    end
    subgraph "Recognition (Easy)"
        B["Dropdown menu:<br/>- Copy<br/>- Paste<br/>- Delete<br/>- Rename"]
    end

    style A fill:#e06c75,stroke:#333,color:#fff
    style B fill:#98c379,stroke:#333,color:#fff
```

| Design Pattern | Recognition-Based (Preferred) | Recall-Based (Avoid When Possible) |
|---------------|------------------------------|-----------------------------------|
| **Navigation** | Visible menu with labeled items | URL-based navigation requiring users to remember paths |
| **Commands** | Toolbar buttons with icons and labels | Command-line interface requiring memorized commands |
| **Search** | Autocomplete suggestions, recent searches | Empty search box with no suggestions |
| **Settings** | Descriptive labels with current values shown | Requiring users to remember what each setting does |
| **Undo** | Visible undo button with description ("Undo: Delete email") | Keyboard shortcut only (Ctrl+Z) |
| **File management** | Visual file browser with thumbnails | Requiring users to type file paths |

**Exception:** Power users often prefer recall-based interfaces (keyboard shortcuts, command
palettes) because recall, once established, is faster than recognition. The best interfaces
support both: visible menus for discovery, keyboard shortcuts for efficiency. VS Code's
Command Palette is a hybrid -- it is recall-based (you type a command name) but augmented
with recognition (it shows matching commands as you type).

### The Serial Position Effect

The serial position effect, documented by Hermann Ebbinghaus, describes how the position of
an item in a sequence affects how well it is remembered. It has two components:

- **Primacy effect:** Items at the *beginning* of a list are remembered better because they
  receive more rehearsal in working memory.
- **Recency effect:** Items at the *end* of a list are remembered better because they are
  still in working memory when recall is tested.
- **Items in the middle are remembered worst.**

```mermaid
xychart-beta
    title "Serial Position Effect"
    x-axis "Position in List" ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    y-axis "Recall Probability (%)" 0 --> 100
    line [85, 70, 55, 45, 40, 38, 40, 45, 65, 90]
```

**UI Implications:**

| Application | Guideline |
|-------------|-----------|
| **Navigation bars** | Place the most important items at the beginning (left) and end (right) of the navigation bar. Less critical items go in the middle. |
| **Mobile tab bars** | iOS and Android tab bars typically place the most-used item first (leftmost) and the profile/settings item last (rightmost). The middle tabs are for less frequently used features. |
| **Pricing tables** | When showing 3 pricing tiers, the recommended plan should be either first or last (not buried in the middle). Many sites place it in the middle but use visual emphasis (larger size, highlight color) to compensate. |
| **Lists and menus** | If order is not determined by other factors (alphabetical, chronological), place the most important actions at the top and bottom of lists. |
| **Onboarding flows** | The first and last screens of an onboarding sequence are remembered most vividly. Make the first screen set a strong impression and the last screen deliver a clear call to action. |

---

## Mental Models

### What Mental Models Are

A mental model is a user's internal representation of how a system works. It is not a
complete or accurate model -- it is a simplified simulation that the user runs in their head
to predict system behavior. When a user thinks "clicking this button will save my document,"
they are using a mental model.

Mental models are:
- **Incomplete:** Users do not understand every aspect of a system. They understand enough
  to accomplish their goals.
- **Unstable:** They can change and evolve as users gain experience.
- **Personal:** Different users may have different mental models of the same system.
- **Based on analogies:** Users often understand new systems by analogy to familiar ones
  (the "desktop" metaphor, the "shopping cart," the "folder").

```mermaid
flowchart TD
    subgraph "Three Models (Don Norman)"
        A["Design Model<br/>──────────<br/>How the designer<br/>intended it to work"]
        B["System Image<br/>──────────<br/>What the interface<br/>actually communicates"]
        C["User's Model<br/>──────────<br/>How the user thinks<br/>it works"]
    end

    A -->|"Designer creates"| B
    B -->|"User interprets"| C

    D{"Design Model<br/>= User's Model?"}
    C --> D
    D -->|"Yes"| E["Intuitive Experience"]
    D -->|"No"| F["Confusion & Errors"]

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#e89a9f,stroke:#333,color:#fff
    style C fill:#98c379,stroke:#333,color:#fff
    style E fill:#98c379,stroke:#333,color:#fff
    style F fill:#e06c75,stroke:#333,color:#fff
```

### How Mental Models Form

Users build mental models through several channels:

1. **Prior experience with similar systems.** A user who has used Microsoft Word has a mental
   model for "document editing" that they will apply to Google Docs. If Google Docs violates
   that model, the user will feel confused.

2. **Exploration and experimentation.** Users try things and observe what happens. If
   clicking a trash icon deletes an item, the user's mental model incorporates "trash icon =
   delete."

3. **Instruction and documentation.** Onboarding flows, tooltips, and help documentation
   explicitly teach users how the system works, shaping their mental models.

4. **Cultural conventions and metaphors.** A magnifying glass means "search." A gear icon
   means "settings." A heart icon means "favorite" or "like." These conventions are
   cultural, not universal -- they are learned through repeated exposure.

5. **Affordances and signifiers.** A raised button looks "pressable." An underlined blue
   text looks "clickable." These visual cues signal how elements should be interacted with,
   shaping the user's model of the interaction.

### Aligning Interfaces with Mental Models

The goal is to make the system image (what the interface communicates) match the user's
existing mental model as closely as possible.

| Strategy | Description | Example |
|----------|-------------|---------|
| **Use familiar metaphors** | Leverage existing mental models from the physical world or other software. | A "shopping cart" in e-commerce, a "desktop" in operating systems, "folders" for file organization. |
| **Follow platform conventions** | iOS users expect swipe-to-delete; Android users expect long-press for context menus. Follow the conventions of the platform you are building for. | Navigation drawer on Android, tab bar on iOS. |
| **Provide feedback** | Every action should have a visible result so users can verify their mental model against reality. | A button changes color when pressed. A saved file shows a confirmation message. A sent email moves to the Sent folder. |
| **Use progressive disclosure** | Reveal complexity gradually so users can build their mental model incrementally rather than being overwhelmed with a complete but incomprehensible system all at once. | A photo editor that starts with basic tools and reveals advanced tools as the user demonstrates proficiency. |
| **Maintain consistency** | Consistent behavior across the application reinforces the user's mental model. If "swipe left" means "delete" on one screen, it should not mean "archive" on another. | The same icon always performs the same action throughout the app. |

### When Interfaces Violate Mental Models

Mental model violations are the root cause of most usability problems. They manifest as:

| Violation Type | Example | User Experience |
|---------------|---------|-----------------|
| **Inconsistent behavior** | The back button sometimes goes to the previous page and sometimes closes a modal. | User cannot predict what the back button will do, leading to anxiety and hesitation. |
| **Broken metaphors** | A "recycle bin" that permanently deletes items instead of holding them for recovery. | User loses data because their mental model (recycle bin = recoverable) was violated. |
| **Hidden state** | A toggle that looks "off" but is actually "on" because of a non-standard visual design. | User thinks they have disabled a feature but it remains active. |
| **Unexpected side effects** | Clicking "Save" also publishes the document publicly. | User unknowingly shares private content because their model of "Save" did not include "Publish." |
| **Novel interaction patterns** | A scroll-jacking website where scrolling triggers animations instead of moving the page down. | User feels disoriented because the most fundamental interaction (scrolling = vertical movement) has been subverted. |

**Critical Lesson:** Innovation in interaction design is not always good. When you invent a
new interaction pattern, you are asking every user to build a new mental model from scratch.
Sometimes this is justified (the iPhone's multi-touch gestures were genuinely better than
stylus-based input). But often, sticking with established patterns -- even if they seem
"boring" -- produces better usability outcomes because users already have the correct mental
model.

```mermaid
flowchart TD
    A["User Encounters<br/>New Interface"] --> B{"Does it match<br/>existing mental model?"}
    B -->|"Yes"| C["Immediate<br/>Comprehension"]
    B -->|"Partially"| D["Exploration &<br/>Adjustment"]
    B -->|"No"| E["Confusion &<br/>Frustration"]

    C --> F["High Task<br/>Completion Rate"]
    D --> G{"Good Feedback<br/>& Signifiers?"}
    G -->|"Yes"| H["Builds New<br/>Mental Model"]
    G -->|"No"| I["Persists in<br/>Incorrect Model"]
    E --> J["Abandons Task<br/>or System"]

    H --> F
    I --> K["Repeated Errors"]

    style C fill:#98c379,stroke:#333,color:#fff
    style F fill:#98c379,stroke:#333,color:#fff
    style E fill:#e06c75,stroke:#333,color:#fff
    style J fill:#e06c75,stroke:#333,color:#fff
    style K fill:#e06c75,stroke:#333,color:#fff
```

---

## Key Takeaways

1. **Gestalt principles are not guidelines -- they are descriptions of how perception works.**
   Your users' brains will group, separate, and organize visual elements according to these
   rules whether you design for them or not. Use proximity, similarity, and common region
   intentionally to create clear visual hierarchies.

2. **Cognitive load is the hidden cost of every design decision.** Every element, every
   option, every piece of text consumes working memory. Eliminate extraneous load ruthlessly,
   manage intrinsic load through chunking and progressive disclosure, and invest freed
   capacity in germane load (helping users build understanding).

3. **Pre-attentive attributes are your most powerful tool for directing attention.** Color,
   size, motion, and position can guide the user's eye in under 250 milliseconds. But if
   everything is emphasized, nothing is -- be selective.

4. **Design for recognition, not recall.** Show options instead of requiring users to
   remember them. Use visible navigation, autocomplete, recent items, and descriptive labels.
   Reserve recall-based interactions (keyboard shortcuts, command lines) as power-user
   accelerators, not primary interfaces.

5. **Working memory holds 4-7 items.** Chunk information, limit navigation items, break
   long forms into steps, and group related settings into categories.

6. **The serial position effect means position matters.** Put the most important items at the
   beginning and end of lists, navigation bars, and sequences. Do not bury critical content
   in the middle.

7. **Mental models determine whether an interface feels intuitive or broken.** Align with
   users' existing models through familiar metaphors, platform conventions, consistent
   behavior, and clear feedback. When you must violate expectations, provide explicit guidance
   to help users build a new model.

---

## References

1. Wertheimer, M. (1923). *Untersuchungen zur Lehre von der Gestalt II.* Psychologische
   Forschung, 4(1), 301-350.
   [https://doi.org/10.1007/BF00410640](https://doi.org/10.1007/BF00410640)

2. Koffka, K. (1935). *Principles of Gestalt Psychology.* Harcourt, Brace.

3. Palmer, S.E. (1992). Common region: A new principle of perceptual grouping. Cognitive
   Psychology, 24(3), 436-447.
   [https://doi.org/10.1016/0010-0285(92)90014-S](https://doi.org/10.1016/0010-0285(92)90014-S)

4. Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. Cognitive
   Science, 12(2), 257-285.
   [https://doi.org/10.1207/s15516709cog1202_4](https://doi.org/10.1207/s15516709cog1202_4)

5. Miller, G.A. (1956). The magical number seven, plus or minus two: Some limits on our
   capacity for processing information. Psychological Review, 63(2), 81-97.
   [https://doi.org/10.1037/h0043158](https://doi.org/10.1037/h0043158)

6. Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental
   storage capacity. Behavioral and Brain Sciences, 24(1), 87-114.
   [https://doi.org/10.1017/S0140525X01003922](https://doi.org/10.1017/S0140525X01003922)

7. Simons, D.J., & Chabris, C.F. (1999). Gorillas in our midst: Sustained inattentional
   blindness for dynamic events. Perception, 28(9), 1059-1074.
   [https://doi.org/10.1068/p281059](https://doi.org/10.1068/p281059)

8. Benway, J.P., & Lane, D.M. (1998). Banner blindness: Web searchers often miss "obvious"
   links. Internetworking, 1(3).

9. Norman, D.A. (2013). *The Design of Everyday Things: Revised and Expanded Edition.* Basic
   Books. [https://www.nngroup.com/books/design-everyday-things-revised/](https://www.nngroup.com/books/design-everyday-things-revised/)

10. Ebbinghaus, H. (1885). *Memory: A Contribution to Experimental Psychology.*
    [https://doi.org/10.1037/10011-000](https://doi.org/10.1037/10011-000)

11. Johnson-Laird, P.N. (1983). *Mental Models: Towards a Cognitive Science of Language,
    Inference, and Consciousness.* Harvard University Press.

12. Healey, C.G., & Enns, J.T. (2012). Attention and visual memory in visualization and
    computer graphics. IEEE Transactions on Visualization and Computer Graphics, 18(7),
    1170-1188.
    [https://doi.org/10.1109/TVCG.2011.127](https://doi.org/10.1109/TVCG.2011.127)

13. Nielsen, J. (2006). F-Shaped Pattern For Reading Web Content. Nielsen Norman Group.
    [https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/)

14. Treisman, A.M., & Gelade, G. (1980). A feature-integration theory of attention.
    Cognitive Psychology, 12(1), 97-136.
    [https://doi.org/10.1016/0010-0285(80)90005-5](https://doi.org/10.1016/0010-0285(80)90005-5)

---

[Back to Section Overview](./README.md) | [Next: Decision Making in Design](./decision-making-in-design.md)
