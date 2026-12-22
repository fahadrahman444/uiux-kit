# Decision Making in Design

> **TL;DR**
>
> Users do not rationally evaluate every option and pick the best one. They use shortcuts,
> are influenced by biases, avoid effort, and satisfice rather than optimize. This page
> covers the quantitative laws (Hick's Law, Fitts's Law) that predict decision time and
> motor performance, the psychological phenomena (Paradox of Choice, cognitive biases,
> dual-process theory) that shape how choices are perceived, and the design strategies
> (nudge theory, progressive disclosure) that help users make good decisions with minimal
> friction. Understanding these principles lets you design interfaces that feel effortless
> rather than exhausting.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Hick's Law](#hicks-law)
  - [The Formula](#the-formula)
  - [Implications for Interface Design](#implications-for-interface-design)
  - [Examples: Menu Design, Remote Controls, Feature Bloat](#examples-menu-design-remote-controls-feature-bloat)
  - [When Hick's Law Does Not Apply](#when-hicks-law-does-not-apply)
- [Fitts's Law](#fittss-law)
  - [The Formula](#the-formula-1)
  - [Implications for Interface Design](#implications-for-interface-design-1)
  - [Examples: Button Sizing, Touch Targets, Infinite Edges](#examples-button-sizing-touch-targets-infinite-edges)
- [The Paradox of Choice](#the-paradox-of-choice)
  - [Choice Overload](#choice-overload)
  - [Satisficers vs Maximizers](#satisficers-vs-maximizers)
  - [Reducing Decision Fatigue](#reducing-decision-fatigue)
- [Cognitive Biases in UI](#cognitive-biases-in-ui)
  - [Anchoring](#anchoring)
  - [Framing Effect](#framing-effect)
  - [Default Effect](#default-effect)
  - [Loss Aversion](#loss-aversion)
  - [The IKEA Effect](#the-ikea-effect)
  - [Status Quo Bias](#status-quo-bias)
  - [Social Proof](#social-proof)
  - [Scarcity](#scarcity)
- [Nudge Theory in UX](#nudge-theory-in-ux)
  - [Choice Architecture](#choice-architecture)
  - [Defaults](#defaults)
  - [Friction](#friction)
  - [Dark Patterns vs Ethical Nudges](#dark-patterns-vs-ethical-nudges)
- [Dual Process Theory](#dual-process-theory)
  - [System 1 vs System 2](#system-1-vs-system-2)
  - [Designing for System 1](#designing-for-system-1)
  - [Designing for System 2](#designing-for-system-2)
  - [When Systems Collide](#when-systems-collide)
- [Progressive Disclosure](#progressive-disclosure)
  - [The Principle](#the-principle)
  - [Levels of Disclosure](#levels-of-disclosure)
  - [Examples: Gmail Compose, Photoshop, and More](#examples-gmail-compose-photoshop-and-more)
  - [Implementation Patterns](#implementation-patterns)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Every interface is a decision-making environment. Users must decide where to look, what to
click, what to type, what to ignore, whether to continue, and whether to come back. A
typical e-commerce checkout flow involves dozens of micro-decisions: shipping method, payment
method, billing address, promo code, gift wrapping, newsletter signup, account creation.

The quality of these decisions -- and the user's experience of making them -- is shaped by
how the interface presents options. The same set of choices, presented differently, can feel
effortless or paralyzing. A restaurant menu with 12 carefully curated dishes feels exciting.
The same restaurant with 200 dishes feels overwhelming and suspect.

This page gives you the frameworks to understand why, and the tools to design decision
environments that help users act confidently and efficiently.

```mermaid
flowchart TD
    A["User Encounters<br/>a Decision Point"] --> B{"How many options?<br/>How are they framed?<br/>How much effort to act?"}

    B -->|"Few options, clear framing,<br/>low effort"| C["Quick, Confident<br/>Decision"]
    B -->|"Many options, unclear framing,<br/>high effort"| D["Decision Paralysis<br/>or Regret"]

    C --> E["Task Completion<br/>+ Satisfaction"]
    D --> F["Abandonment<br/>or Error"]

    style C fill:#98c379,stroke:#333,color:#fff
    style D fill:#e06c75,stroke:#333,color:#fff
    style E fill:#98c379,stroke:#333,color:#fff
    style F fill:#e06c75,stroke:#333,color:#fff
```

---

## Hick's Law

Hick's Law (also known as the Hick-Hyman Law) describes the relationship between the
number of choices and the time it takes to make a decision. It was formulated by British
psychologist William Edmund Hick and American psychologist Ray Hyman in 1952.

### The Formula

```
T = b * log2(n + 1)
```

Where:
- **T** = average reaction time to make a decision
- **b** = a constant determined empirically (depends on the task and the individual)
- **n** = number of equally probable choices
- The **+1** accounts for the option of not choosing (the "no-go" decision)

The logarithmic relationship is the key insight: **decision time increases logarithmically,
not linearly, with the number of options.** Going from 2 options to 4 options adds less
time than going from 0 to 2. But the cumulative effect still matters -- a menu with 50 items
takes meaningfully longer to navigate than one with 10.

```mermaid
xychart-beta
    title "Hick's Law: Decision Time vs Number of Options"
    x-axis "Number of Options" ["1", "2", "4", "8", "16", "32", "64"]
    y-axis "Relative Decision Time" 0 --> 7
    line [1, 1.6, 2.3, 3, 3.7, 4.3, 5]
```

### Implications for Interface Design

| Principle | Application |
|-----------|-------------|
| **Fewer choices = faster decisions** | Limit the number of options presented at any single decision point. If you must offer many options, organize them hierarchically. |
| **Categorization helps** | A flat list of 100 items is slower to navigate than 10 categories of 10 items each, because each decision point has fewer options. |
| **Highlighting a recommendation reduces effective choices** | Even if you show 5 pricing plans, highlighting one as "Most Popular" reduces the decision to "take the recommendation or not" -- effectively 2 choices. |
| **Search transforms selection into recall** | For very large option sets (countries, products), a search field converts the problem from selection (slow for large n) to recall + validation (fast). |
| **Familiarity reduces the effect** | Hick's Law applies most strongly to unfamiliar choices. A user who always picks the same item from a menu will not be slowed by additional options. |

### Examples: Menu Design, Remote Controls, Feature Bloat

**Menu Design**

Consider a restaurant website with a navigation menu:

| Design | Items Visible | Hick's Law Prediction |
|--------|--------------|----------------------|
| Flat menu: Home, About, Menu, Catering, Events, Gallery, Press, Blog, Contact, FAQ, Careers, Locations | 12 items | Slow -- user must scan and evaluate 12 options |
| Grouped menu: Home, About, [Dining: Menu / Catering / Events], [Media: Gallery / Press / Blog], Contact | 5 top-level items | Fast -- user evaluates 5 categories, then 2-3 items within the relevant category |

The grouped version requires two decisions but each decision is faster. The total time is
often less because `log2(5) + log2(3) < log2(12)`.

**Remote Controls**

The classic "bad design" example: a TV remote with 50+ buttons. Every time the user wants
to do anything, they must visually scan dozens of unlabeled buttons to find the right one.
The Apple TV remote dramatically reduced this to 6 interactive surfaces. The decision time
drops accordingly.

**Feature Bloat**

Software that adds features without curating the interface suffers from Hick's Law at every
level. Microsoft Word's ribbon interface was an explicit response to this problem -- instead
of a flat menu with hundreds of items, commands are organized into tabs (Home, Insert,
Layout, etc.), each containing grouped commands. The user first selects a category (fast,
few options), then finds the command within that category (fast, few options).

### When Hick's Law Does Not Apply

Hick's Law has important limitations:

| Scenario | Why Hick's Law Does Not Apply |
|----------|-------------------------------|
| **Expert users with memorized positions** | A pianist does not get slower with more keys. Users who know exactly where an item is (spatial memory) bypass the decision-making process entirely. |
| **Reading, not choosing** | Scanning a news feed is not a Hick's Law scenario -- the user is reading sequentially, not choosing among equally weighted options. |
| **Already-decided choices** | If the user opens a menu already knowing what they want, additional menu items do not slow them down significantly. |
| **Simple, well-organized lists** | An alphabetical contact list of 500 names does not follow Hick's Law because users use search strategies (jump to the letter "M") rather than evaluating all options. |

---

## Fitts's Law

Fitts's Law, formulated by Paul Fitts in 1954, predicts the time required to move to a
target area as a function of the distance to the target and the size of the target. It is
one of the most robust and well-validated laws in human-computer interaction.

### The Formula

```
T = a + b * log2(D/W + 1)
```

Where:
- **T** = average time to complete the movement
- **a** = start/stop time (device-dependent constant)
- **b** = inherent speed of the device (device-dependent constant)
- **D** = distance from the starting point to the center of the target
- **W** = width (size) of the target along the axis of motion

The key insight: **time to reach a target is a function of distance/size ratio.** Making a
target bigger OR bringing it closer both reduce acquisition time.

```mermaid
flowchart LR
    subgraph "Fast Acquisition"
        A["Large target<br/>close to cursor<br/>D/W is small"]
    end
    subgraph "Slow Acquisition"
        B["Small target<br/>far from cursor<br/>D/W is large"]
    end

    style A fill:#98c379,stroke:#333,color:#fff
    style B fill:#e06c75,stroke:#333,color:#fff
```

### Implications for Interface Design

| Principle | Application |
|-----------|-------------|
| **Make important targets large** | Primary action buttons should be significantly larger than secondary actions. The "Add to Cart" button should be bigger than the "Add to Wishlist" link. |
| **Reduce distance to targets** | Place actions near the content they act on. A "Delete" button next to each list item is faster to reach than a "Delete" button in a distant toolbar. |
| **Use the edges and corners of the screen** | Screen edges act as "infinitely deep" targets -- the cursor cannot overshoot them. This is why macOS places the menu bar at the top edge of the screen, and why Windows places the Start button in a corner. |
| **Consider touch target size** | Mobile touch targets should be at least 44x44 points (Apple) or 48x48dp (Google Material). Fingers are much less precise than mouse cursors. |
| **Group related actions** | Place related actions near each other to minimize cursor travel between them. |
| **Avoid tiny targets far from likely cursor positions** | A small "X" close button in the corner of a modal that the user was interacting with in the center of the screen is a Fitts's Law violation. |

### Examples: Button Sizing, Touch Targets, Infinite Edges

**Button Sizing**

| Button Design | Fitts's Law Analysis |
|--------------|---------------------|
| Small text link: `cancel` | Low W (small target), requires precise cursor control. Users may miss and need multiple attempts. |
| Standard button: `[ Cancel ]` with padding | Moderate W. The padding around the text increases the clickable area, improving acquisition time. |
| Full-width button: `[       Submit       ]` | Very high W. On mobile, a full-width button spanning the screen is extremely easy to tap. This is why mobile checkout buttons are often full-width. |

**Touch Targets**

| Platform | Minimum Touch Target | Recommendation |
|----------|---------------------|----------------|
| Apple (iOS) | 44 x 44 pt | 44 pt minimum, larger for primary actions |
| Google (Material Design) | 48 x 48 dp | 48 dp touch target, visual element can be smaller |
| WCAG 2.5.5 (AAA) | 44 x 44 CSS px | For accessibility compliance |
| WCAG 2.5.8 (AA) | 24 x 24 CSS px | Minimum for AA compliance |

**The invisible touch target:** Material Design allows the visual element (e.g., an icon)
to be smaller than 48dp, as long as the *touch target area* is at least 48dp. This means
you can have a visually compact 24dp icon with an invisible 48dp tap area around it.

**Infinite Edges and Corners**

The edges and corners of a screen have effectively infinite width because the cursor cannot
move past them. This makes them the easiest targets to hit.

```mermaid
flowchart TD
    subgraph "Screen"
        direction TB
        TL["Corner Target<br/>(Infinite W in 2 axes)<br/>EASIEST"]
        TE["Edge Target<br/>(Infinite W in 1 axis)<br/>EASY"]
        CE["Center Target<br/>(Finite W in all axes)<br/>NORMAL"]
    end

    style TL fill:#98c379,stroke:#333,color:#fff
    style TE fill:#61afef,stroke:#333,color:#fff
    style CE fill:#e89a9f,stroke:#333,color:#fff
```

| Platform | How It Uses Infinite Edges |
|----------|--------------------------|
| **macOS** | The menu bar is pinned to the top edge of the screen. You can fling your cursor upward without aiming -- it will always land on the menu bar. |
| **Windows** | The Start button occupies a corner. The taskbar spans the bottom edge. |
| **Web (full-screen apps)** | Web apps cannot leverage screen edges because they operate within a browser window, not at the screen boundary. This is one reason why web apps feel slightly less efficient than native apps for mouse-driven interactions. |
| **Scrollbars** | On operating systems where the scrollbar is at the screen edge, it is effectively an infinite-width target. |

---

## The Paradox of Choice

In 2004, psychologist Barry Schwartz published *The Paradox of Choice: Why More Is Less,*
arguing that while some choice is essential for autonomy and well-being, excessive choice
leads to anxiety, decision paralysis, and regret.

### Choice Overload

The seminal study by Iyengar and Lepper (2000) demonstrated this in a grocery store: a
display with 24 jam varieties attracted more browsers but resulted in fewer purchases (3%)
compared to a display with 6 varieties (30%). More options attracted attention but
*inhibited* action.

```mermaid
xychart-beta
    title "Choice Overload: Options vs Conversion"
    x-axis "Number of Options" ["3", "6", "10", "15", "24", "40"]
    y-axis "Conversion Rate (%)" 0 --> 35
    line [28, 30, 22, 14, 8, 3]
```

**Why does this happen?**

| Mechanism | Description |
|-----------|-------------|
| **Evaluation cost** | Each additional option requires mental effort to evaluate and compare. Beyond a threshold, the total effort exceeds what users are willing to invest. |
| **Opportunity cost** | With more options, the "road not taken" feels more significant. Choosing one of 3 options means missing out on 2. Choosing one of 30 means missing out on 29. |
| **Anticipated regret** | Users fear making the "wrong" choice. The more options there are, the more likely it seems that a better option exists. |
| **Elevated expectations** | With many options, users expect to find a perfect match. With few options, they expect to find a "good enough" match. The former standard is harder to satisfy. |

### Satisficers vs Maximizers

Schwartz identifies two decision-making strategies:

| Strategy | Description | Interface Implication |
|----------|-------------|---------------------|
| **Satisficers** | Accept the first option that meets their minimum criteria ("good enough"). They stop searching once they find an acceptable choice. | Satisficers benefit from filtered, curated options. Show them a few good choices and they will pick one quickly. |
| **Maximizers** | Exhaustively evaluate all options to find the objectively best one. They cannot stop searching until they have seen everything. | Maximizers benefit from comparison tools, sorting, and filtering. They need to feel they have done a thorough evaluation before they can commit. |

Most people are satisficers for most decisions. The interface should default to a satisficer-
friendly experience (curated, filtered, with recommendations) while offering maximizer
tools (advanced filters, comparison views, sort options) for those who want them.

### Reducing Decision Fatigue

| Strategy | Implementation | Example |
|----------|---------------|---------|
| **Curate options** | Reduce the number of visible choices to the most relevant. | Netflix shows ~40-75 titles per row, but there are algorithmic curation and categories to prevent a flat list of 10,000+ titles. |
| **Provide defaults** | Pre-select the most common or recommended option. | Shipping method defaults to "Standard." Users only change it if they actively want something different. |
| **Recommend** | Highlight one option as recommended, best value, or most popular. | Pricing pages that highlight the "Pro" plan as "Most Popular" convert better than pages with no recommendation. |
| **Category then item** | Break one big decision into two smaller ones. | Instead of choosing from 200 products, choose a category (10 options) then a product within it (20 options). |
| **Smart defaults with override** | Make intelligent assumptions that users can change. | A calendar app that defaults new events to 1 hour, starting at the next half-hour boundary. |
| **Progressive filtering** | Let users narrow options incrementally. | E-commerce filters that show result counts per filter value, letting users exclude irrelevant options before browsing. |

---

## Cognitive Biases in UI

Cognitive biases are systematic deviations from rational judgment. They are not design
flaws in the brain -- they are efficient heuristics that work well in most situations but
can be exploited (ethically or unethically) in interface design.

```mermaid
flowchart TD
    CB["Cognitive Biases<br/>in UI Design"]
    style CB fill:#e06c75,stroke:#333,color:#fff,font-weight:bold

    A["Anchoring"]
    B["Framing Effect"]
    C["Default Effect"]
    D["Loss Aversion"]
    E["IKEA Effect"]
    F["Status Quo Bias"]
    G["Social Proof"]
    H["Scarcity"]

    style A fill:#e89a9f,stroke:#333,color:#fff
    style B fill:#e89a9f,stroke:#333,color:#fff
    style C fill:#e89a9f,stroke:#333,color:#fff
    style D fill:#e89a9f,stroke:#333,color:#fff
    style E fill:#e89a9f,stroke:#333,color:#fff
    style F fill:#e89a9f,stroke:#333,color:#fff
    style G fill:#e89a9f,stroke:#333,color:#fff
    style H fill:#e89a9f,stroke:#333,color:#fff

    CB --> A
    CB --> B
    CB --> C
    CB --> D
    CB --> E
    CB --> F
    CB --> G
    CB --> H
```

### Anchoring

**Definition:** The tendency to rely heavily on the first piece of information encountered
(the "anchor") when making subsequent judgments.

**How it works in UI:**

| Technique | Example |
|-----------|---------|
| **Price anchoring** | Showing the original price ($99) crossed out next to the sale price ($49) makes $49 feel like a bargain. Without the anchor, $49 might seem expensive. |
| **Plan anchoring** | Showing an enterprise plan at $299/month before the professional plan at $49/month makes the latter feel affordable by comparison. |
| **Quantity anchoring** | "Limit: 12 per customer" anchors a purchase quantity expectation. Studies show that quantity limits *increase* average purchase quantities, even when the limit is higher than what customers would normally buy. |
| **Feature anchoring** | Listing a premium feature set first, then showing what the free tier lacks, anchors the user's expectations around the full feature set. |

**Ethical consideration:** Anchoring is a tool. Using a fake "original price" that was never
actually charged is deceptive. Using a genuine original price to contextualize a real
discount is helpful.

### Framing Effect

**Definition:** The way information is presented (framed) affects how it is perceived, even
when the underlying facts are identical.

| Framing A | Framing B | Same Fact? | User Perception |
|-----------|-----------|-----------|-----------------|
| "95% uptime" | "Down for 18 days per year" | Yes | Framing A sounds reliable; Framing B sounds unreliable. |
| "90% fat-free" | "Contains 10% fat" | Yes | Framing A sounds healthy; Framing B sounds unhealthy. |
| "Save $50" | "Pay only $149 (was $199)" | Yes | The dollar amount framing feels concrete; the percentage might feel abstract depending on the base price. |
| "Join 2 million users" | "Be part of our community" | No (different emphasis) | The number framing provides social proof; the community framing emphasizes belonging. |
| "Free trial, no credit card required" | "Start your trial" | Partially | The explicit no-credit-card framing removes a friction objection. |

**Design Implication:** Always frame information in the way that is most useful and
encouraging for the user. For error messages, frame them in terms of what to do ("Enter a
valid email address") rather than what went wrong ("Invalid input"). For progress, frame in
terms of completion ("3 of 5 steps complete") rather than remaining work ("2 steps left").

### Default Effect

**Definition:** People tend to accept the default option, even when alternatives might be
better for them. The default is perceived as the recommended or normal choice.

**Power of defaults:**

| Domain | Default | Adoption Rate |
|--------|---------|---------------|
| Organ donation (opt-in countries) | Not a donor | ~15% donation consent |
| Organ donation (opt-out countries) | Donor by default | ~90% donation consent |
| 401(k) enrollment (opt-in) | Not enrolled | ~49% enrollment |
| 401(k) enrollment (auto-enroll) | Enrolled by default | ~86% enrollment |

**UI Applications:**

- Pre-selecting the recommended plan on a pricing page.
- Default notification settings that balance engagement with user comfort.
- Pre-filled form fields (country, language, timezone based on IP geolocation).
- Default privacy settings (this is where ethical considerations become critical -- defaulting
  to maximum data collection is legal in many jurisdictions but exploits the default effect
  against user interests).

### Loss Aversion

**Definition:** People feel the pain of losing something more strongly than the pleasure of
gaining something of equal value. Losses are psychologically about twice as powerful as
gains (Kahneman & Tversky, 1979).

**How it works in UI:**

| Technique | Example |
|-----------|---------|
| **Trial expiration warnings** | "Your trial ends in 3 days. You'll lose access to all your projects." The loss framing is more motivating than "Upgrade to keep your projects." |
| **Cancellation flows** | "If you cancel, you'll lose: premium features, your saved preferences, your streak of 45 days." Listing what the user will lose is more effective than listing what they will gain by staying. |
| **Unsaved changes dialogs** | "You have unsaved changes. Leaving now means losing your work." This is both ethical (protecting user data) and leverages loss aversion. |
| **Progress indicators** | A profile "80% complete" bar leverages loss aversion -- the user has already "invested" 80% and does not want to "lose" that progress by not completing the remaining 20%. |

**Ethical boundary:** Loss aversion should be used to protect users from genuine losses
(unsaved work, missed deadlines), not to manipulate them into unwanted purchases or to make
cancellation emotionally painful.

### The IKEA Effect

**Definition:** People place disproportionately high value on things they have partially
created or customized, regardless of the quality of the end result.

Named after the Swedish furniture retailer where customers assemble their own furniture and
tend to value it more than equivalent pre-assembled furniture.

**UI Applications:**

| Application | How It Works |
|-------------|-------------|
| **Onboarding customization** | Having users choose their interests, themes, or avatar during onboarding creates a sense of ownership. The product feels "theirs." |
| **Customizable dashboards** | Users who arrange their own widgets value their dashboard configuration more than a default layout, even if the default is objectively better. |
| **User-generated content** | Users who create playlists (Spotify), boards (Pinterest), or collections (bookmarking apps) develop attachment to the product through their invested effort. |
| **Configuration wizards** | Enterprise software that walks users through initial setup (choosing modules, setting preferences) creates higher engagement than software that works "out of the box" with no setup. |

### Status Quo Bias

**Definition:** People prefer the current state of affairs. The current baseline is taken as
a reference point, and any change from it is perceived as a loss.

Status quo bias is closely related to loss aversion and the default effect, but it
specifically describes resistance to *change* from an established state.

**UI Applications:**

| Scenario | Status Quo Bias in Action |
|----------|--------------------------|
| **Redesigns** | Users almost always complain about redesigns, even when the new design is objectively better. They have invested effort in learning the old design, and any change feels like a loss of that investment. |
| **Feature removal** | Removing a feature that 2% of users rely on will generate disproportionate backlash from that 2%, because losing something they have feels worse than never having had it. |
| **Migration** | Moving users from one platform to another (even a better one) faces resistance because users prefer their current, familiar environment. |
| **Setting changes** | Users rarely change default settings, not because the defaults are optimal, but because change requires effort and feels risky. |

**Design strategy for change:** When you must change an interface, provide transition
support: side-by-side comparison of old and new, "where did X go?" documentation, option to
temporarily revert, and gradual rollout.

### Social Proof

**Definition:** People look to others' behavior to guide their own decisions, especially
in uncertain situations. If many others have done something, it must be the right thing
to do.

**UI Applications:**

| Type of Social Proof | Example |
|---------------------|---------|
| **User counts** | "Join 10 million users worldwide" |
| **Ratings and reviews** | Amazon's star ratings and review counts heavily influence purchase decisions. |
| **Testimonials** | Featuring quotes from identifiable, relatable users (not generic "John D.") |
| **Activity indicators** | "15 people are viewing this hotel right now" (Booking.com) |
| **Usage statistics** | "This article has been shared 5,000 times" |
| **Trust badges** | "Trusted by teams at Google, Amazon, and Microsoft" |
| **Real-time activity** | "Sarah from Denver just purchased this item" (use cautiously -- this can feel manipulative) |

**Nuance:** Social proof is most powerful when the "others" are perceived as similar to the
user. A testimonial from a Fortune 500 CTO is compelling to enterprise buyers but
irrelevant to individual consumers. A testimonial from "a parent like you" is compelling to
parents.

### Scarcity

**Definition:** People value things more when they are scarce or perceived as scarce. Limited
availability creates urgency and increases perceived value.

**UI Applications:**

| Technique | Example | Ethical? |
|-----------|---------|----------|
| **Genuine stock scarcity** | "Only 3 left in stock" when there are genuinely 3 left. | Yes |
| **Time-limited offers** | "Sale ends at midnight" for a real, time-bounded promotion. | Yes |
| **Capacity limits** | "Only 5 seats remaining for this webinar" when capacity is genuinely limited. | Yes |
| **Fake countdown timers** | A countdown timer that resets when it reaches zero. | No -- deceptive |
| **Artificial scarcity** | "Only 10 available!" when supply is unlimited. | No -- deceptive |
| **Fake activity** | "20 people are looking at this right now" when the number is fabricated. | No -- deceptive |

**The line:** Communicating genuine scarcity is informative and helpful. Fabricating scarcity
to create false urgency is manipulation. Users who discover fake scarcity lose trust
permanently.

---

## Nudge Theory in UX

Nudge theory, popularized by Richard Thaler and Cass Sunstein in their 2008 book *Nudge:
Improving Decisions about Health, Wealth, and Happiness*, proposes that choice environments
can be designed to make it easier for people to make decisions that are in their own best
interest, without restricting their freedom of choice.

### Choice Architecture

A choice architect is anyone who designs the environment in which people make decisions.
Every interface designer is a choice architect. The way you arrange options, what you
show first, what you hide, what you pre-select -- all of these are acts of choice
architecture.

```mermaid
flowchart TD
    A["Choice Architect<br/>(Designer)"] --> B["Designs the<br/>Decision Environment"]
    B --> C["Option Presentation<br/>Order, grouping, framing"]
    B --> D["Default Selection<br/>Pre-selected options"]
    B --> E["Friction Levels<br/>Easy paths vs. hard paths"]
    B --> F["Feedback Mechanisms<br/>What users see after acting"]

    C --> G["User Makes<br/>a Decision"]
    D --> G
    E --> G
    F --> G

    style A fill:#e06c75,stroke:#333,color:#fff
    style G fill:#61afef,stroke:#333,color:#fff
```

### Defaults

Defaults are the most powerful nudge. As shown in the Default Effect section, people
overwhelmingly accept defaults. This means the choice of default is one of the most
consequential design decisions you make.

**Principles for ethical defaults:**

1. **Default to what most users want.** If 85% of users choose standard shipping, make it
   the default.
2. **Default to the safest option.** Privacy settings should default to more protective,
   not less.
3. **Default to the reversible option.** If a decision is hard to undo, do not make it the
   default.
4. **Be transparent about defaults.** Make it clear that a default is selected and that
   alternatives are available.

### Friction

Friction is any aspect of the interface that makes an action harder to perform. Friction is
usually considered bad (and it often is), but *strategic friction* can be a powerful tool for
preventing harmful or irreversible actions.

| Friction Type | When to Remove It | When to Add It |
|--------------|-------------------|----------------|
| **Extra clicks** | On the happy path toward task completion. Checkout should be as few clicks as possible. | Before irreversible destructive actions. "Are you sure you want to delete your account?" |
| **Confirmation dialogs** | For routine, easily reversible actions (moving a file). | For actions with significant consequences (sending an email to 10,000 people). |
| **Required fields** | When the field is not actually required for the system to function. | When the data is genuinely necessary and its absence would cause problems downstream. |
| **CAPTCHAs** | Never ideal, but remove when possible through alternative bot detection. | When automated abuse is a genuine threat. |
| **Cooling-off periods** | For low-stakes decisions. | Before irreversible financial transactions or account closures. Gmail's "Undo Send" is a friction mechanism that gives users a window to reverse an action. |

```mermaid
flowchart LR
    subgraph "Remove Friction Here"
        A["Sign up flow"]
        B["Checkout process"]
        C["Core task completion"]
    end

    subgraph "Add Friction Here"
        D["Delete account"]
        E["Mass email send"]
        F["Irreversible data changes"]
    end

    style A fill:#98c379,stroke:#333,color:#fff
    style B fill:#98c379,stroke:#333,color:#fff
    style C fill:#98c379,stroke:#333,color:#fff
    style D fill:#e06c75,stroke:#333,color:#fff
    style E fill:#e06c75,stroke:#333,color:#fff
    style F fill:#e06c75,stroke:#333,color:#fff
```

### Dark Patterns vs Ethical Nudges

A dark pattern is a user interface design that tricks users into doing things they did not
intend, typically to the benefit of the company and the detriment of the user. The term was
coined by UX designer Harry Brignull in 2010.

| Dark Pattern | Ethical Nudge | Key Difference |
|-------------|---------------|----------------|
| Pre-checked "Subscribe to newsletter" checkbox buried in a form | Prominent, unchecked "Subscribe" checkbox with clear description | Dark: hidden opt-in. Ethical: explicit, informed choice. |
| "Confirm shaming": "No thanks, I don't want to save money" | "No thanks" as a neutral option | Dark: emotionally manipulative. Ethical: respects user autonomy. |
| Making cancellation require a phone call while signup is online | Making cancellation as easy as signup | Dark: asymmetric friction. Ethical: symmetric friction. |
| Fake urgency timers that reset | Genuine limited-time offers with real deadlines | Dark: deceptive. Ethical: honest information. |
| Hidden costs revealed at checkout | Full price transparency from the start | Dark: bait and switch. Ethical: honest pricing. |
| Misdirection: making the "accept all cookies" button prominent and the "manage preferences" link tiny | Equal visual weight for "accept" and "manage preferences" | Dark: exploits visual hierarchy against user interest. Ethical: fair presentation. |

**The test:** Ask yourself: "If my users fully understood what this design does, would they
thank me or resent me?" If the answer is "resent," it is a dark pattern.

```mermaid
flowchart TD
    A["Design Decision"] --> B{"Does it benefit<br/>the user?"}
    B -->|"Yes"| C{"Is the user<br/>aware and informed?"}
    B -->|"No, only benefits<br/>the company"| D["Likely a Dark Pattern"]

    C -->|"Yes"| E["Ethical Nudge"]
    C -->|"No, hidden or<br/>misleading"| F["Likely a Dark Pattern"]

    style E fill:#98c379,stroke:#333,color:#fff
    style D fill:#e06c75,stroke:#333,color:#fff
    style F fill:#e06c75,stroke:#333,color:#fff
```

---

## Dual Process Theory

Dual process theory, extensively developed by Daniel Kahneman in *Thinking, Fast and Slow*
(2011), describes two modes of thinking:

### System 1 vs System 2

| Characteristic | System 1 (Fast) | System 2 (Slow) |
|---------------|------------------|------------------|
| **Speed** | Fast, automatic | Slow, deliberate |
| **Effort** | Effortless | Effortful |
| **Awareness** | Unconscious | Conscious |
| **Capacity** | Parallel processing | Serial processing |
| **Accuracy** | Often correct, but prone to biases | More accurate, but easily overloaded |
| **Trigger** | Always "on," processes everything | Activated when System 1 encounters something unexpected or complex |
| **Examples** | Reading familiar words, recognizing faces, driving a familiar route, detecting that one object is farther than another | Doing mental arithmetic, comparing two insurance policies, filling out a tax form, parallel parking in a tight space |

```mermaid
flowchart TD
    A["Stimulus<br/>(User sees interface element)"] --> B["System 1<br/>Fast, automatic processing"]
    B --> C{"System 1<br/>can handle it?"}
    C -->|"Yes: familiar,<br/>simple, expected"| D["Automatic Response<br/>(click, scroll, ignore)"]
    C -->|"No: novel,<br/>complex, surprising"| E["System 2 Activated<br/>Slow, effortful thinking"]
    E --> F["Deliberate Response<br/>(read carefully, compare,<br/>calculate)"]

    style B fill:#98c379,stroke:#333,color:#fff
    style D fill:#98c379,stroke:#333,color:#fff
    style E fill:#e06c75,stroke:#333,color:#fff
    style F fill:#61afef,stroke:#333,color:#fff
```

### Designing for System 1

Most interface interactions should be System 1 tasks -- fast, effortless, and automatic.
Users should not need to "think" to use your basic navigation, recognize buttons, or
understand the layout.

| Strategy | Implementation |
|----------|---------------|
| **Use familiar patterns** | Standard navigation positions, conventional icons (hamburger menu, search magnifying glass, gear for settings). |
| **Leverage visual hierarchy** | Size, color, and position should make the primary action obvious without reading. |
| **Provide clear affordances** | Buttons should look clickable. Links should look like links. Draggable elements should look draggable. |
| **Use recognition over recall** | Show options, show recent items, show suggestions. |
| **Minimize text** | Use icons, visual cues, and spatial layout to communicate. System 1 processes images faster than text. |
| **Consistency** | Same action, same appearance, same position across the application. Once learned, interactions become automatic System 1 responses. |

### Designing for System 2

Some tasks genuinely require deliberation: choosing an insurance plan, configuring server
settings, reviewing a legal contract. For these, design the environment to support focused,
careful thinking.

| Strategy | Implementation |
|----------|---------------|
| **Remove distractions** | When a user is in a complex task (multi-step form, comparison shopping), minimize peripheral UI elements. Hide the navigation bar, reduce visual noise. |
| **Provide comparison tools** | Side-by-side comparison tables, feature matrices, and diff views help System 2 process complex information systematically. |
| **Allow saving and returning** | System 2 tasks are tiring. Let users save progress and return later. An insurance comparison that resets if you navigate away is hostile to System 2 processing. |
| **Chunk complexity** | Break complex decisions into smaller, sequential decisions. A wizard that asks one question per step is easier for System 2 than a single page with all questions. |
| **Provide contextual help** | Tooltips, inline explanations, and "learn more" links support System 2 by providing additional information exactly when it is needed. |
| **Use concrete numbers** | System 2 works better with specific, concrete information ("$49/month") than with abstract descriptions ("affordable pricing"). |

### When Systems Collide

Problems arise when an interface requires System 2 effort for what users expect to be a
System 1 task, or when System 1 biases lead to errors in a System 2 task.

| Collision | Example | Solution |
|-----------|---------|----------|
| **System 2 required for System 1 task** | A login form that requires solving a math CAPTCHA. Users expect login to be fast and automatic. | Use invisible CAPTCHA or alternative bot detection. |
| **System 1 bias in System 2 task** | An insurance comparison page where the visually largest plan (anchoring) is not the best value. System 1 anchoring biases the "slow" System 2 evaluation. | Ensure visual design supports, not undermines, deliberate comparison. Highlight relevant metrics, not just the biggest number. |
| **Unexpected System 2 demand** | A routine settings page that suddenly presents a complex privacy policy requiring careful reading before proceeding. | Separate routine settings from consequential decisions. Flag high-consequence decisions clearly. |
| **System 1 override** | A "Delete All" button placed where users habitually click "Save." Muscle memory (System 1) overrides the button's actual function. | Position destructive actions away from habitual click zones. Add friction (confirmation dialog). |

---

## Progressive Disclosure

### The Principle

Progressive disclosure is a design strategy that sequences information and actions across
several screens or interaction layers, showing only what is relevant at each stage. It is
the practical application of cognitive load theory: instead of presenting all complexity at
once, reveal it gradually as users need it.

```mermaid
flowchart LR
    A["Initial State<br/>──────────<br/>Essential information<br/>and actions only"] --> B["First Expansion<br/>──────────<br/>Additional options<br/>revealed on demand"] --> C["Full Complexity<br/>──────────<br/>All options available<br/>for power users"]

    style A fill:#98c379,stroke:#333,color:#fff
    style B fill:#61afef,stroke:#333,color:#fff
    style C fill:#e89a9f,stroke:#333,color:#fff
```

**The core tension:** Novice users want simplicity. Power users want capability. Progressive
disclosure resolves this tension by serving both audiences in the same interface -- novices
see a simple surface, and power users can drill deeper.

### Levels of Disclosure

| Level | Visibility | Audience | Example |
|-------|-----------|----------|---------|
| **Level 0: Always visible** | Shown by default, cannot be hidden | All users | The main search bar on Google.com |
| **Level 1: One click away** | Hidden but discoverable via clear affordance | Regular users who need more | "Advanced Search" link below the search bar |
| **Level 2: Buried but accessible** | Requires navigation or deliberate exploration | Power users | Google's search operators documentation |
| **Level 3: Expert-only** | Available through non-obvious mechanisms | Expert users | Chrome DevTools (right-click > Inspect) |

### Examples: Gmail Compose, Photoshop, and More

**Gmail Compose**

Gmail's compose window is a masterclass in progressive disclosure:

| Level | What Is Shown | Trigger to Expand |
|-------|--------------|-------------------|
| **Collapsed** | Floating button "Compose" in the lower-left corner | Click the button |
| **Basic compose** | To, Subject, Body, Send button | Click "Cc" or "Bcc" links |
| **Extended recipients** | To, Cc, Bcc, Subject, Body | Click formatting toolbar icon |
| **Rich formatting** | Font, size, bold, italic, color, alignment, lists, indentation | Click three-dot menu |
| **Additional options** | Confidential mode, label, plain text mode | Available in overflow menu |

A novice user sees three fields and a Send button. A power user can access confidential
mode, custom labels, and plain text mode. Both are served by the same interface.

**Adobe Photoshop**

Photoshop uses progressive disclosure through workspace configurations:

| Level | Audience | What Is Visible |
|-------|----------|----------------|
| **Essentials workspace** | Beginners | Basic tools, layers panel, properties panel |
| **Photography workspace** | Photographers | Histogram, adjustments, channels |
| **3D workspace** | 3D artists | 3D panel, mesh tools, lighting |
| **Custom workspace** | Power users | User-configured panels and tool arrangements |

**Amazon Product Pages**

| Level | What Is Shown |
|-------|--------------|
| **Above the fold** | Product image, title, price, rating, Prime badge, Add to Cart |
| **Below the fold** | Product description, feature bullets, comparison table |
| **Expandable sections** | Technical specifications, customer Q&A, detailed reviews |
| **Linked pages** | Full review pages, seller information, related products |

**Progressive disclosure in forms:**

| Approach | Description | When to Use |
|----------|-------------|-------------|
| **Multi-step wizard** | Break a long form into 3-5 steps, each on its own screen. Show a progress indicator. | Account setup, checkout flows, application forms. |
| **Accordion sections** | Show one section at a time within a single page. Clicking a section header expands it and collapses the others. | Settings pages, FAQ pages, detailed data entry. |
| **Optional fields on demand** | Show required fields by default. Show optional fields only when user clicks "Add more details." | Contact forms, support tickets, profile editing. |
| **Inline expansion** | A "Show more" link within a content area that reveals additional information without navigating away. | Product descriptions, review text, data tables. |
| **Contextual tool reveal** | Tools appear when relevant. Text formatting options appear when text is selected. Image editing tools appear when an image is selected. | Rich text editors, design tools, spreadsheets. |

### Implementation Patterns

```mermaid
flowchart TD
    A["Decide: Does the user<br/>need this right now?"]
    A -->|"Yes, always"| B["Show by default<br/>(Level 0)"]
    A -->|"Sometimes"| C["Show on demand<br/>with clear trigger<br/>(Level 1)"]
    A -->|"Rarely"| D["Hide in secondary UI<br/>menus, advanced sections<br/>(Level 2)"]
    A -->|"Almost never"| E["Available but not<br/>discoverable without<br/>documentation<br/>(Level 3)"]

    style B fill:#98c379,stroke:#333,color:#fff
    style C fill:#61afef,stroke:#333,color:#fff
    style D fill:#e89a9f,stroke:#333,color:#fff
    style E fill:#e06c75,stroke:#333,color:#fff
```

**Common mistakes in progressive disclosure:**

| Mistake | Problem | Solution |
|---------|---------|----------|
| **Hiding too much** | Users cannot find essential features. The simplicity becomes a barrier. | User test to determine what "essential" means for your audience. If most users need it, show it by default. |
| **No affordance for hidden content** | Users do not know more options exist. | Always provide a visible trigger: "Advanced options," "Show more," a chevron icon, etc. |
| **Inconsistent disclosure levels** | Similar features are at different disclosure levels on different pages. | Create a consistent information architecture. If "Advanced Settings" is a link on one page, it should be a link (not a menu item or a separate page) on all pages. |
| **Disclosure without context** | Revealing advanced options without explanation. Users see new fields but do not understand them. | Pair disclosure with contextual help: tooltips, inline descriptions, "What is this?" links. |

---

## Key Takeaways

1. **Hick's Law: More choices mean slower decisions.** Reduce options at each decision
   point. Organize large option sets hierarchically. Highlight recommendations to collapse
   the decision space. Remember: decision time increases logarithmically, not linearly, with
   the number of options.

2. **Fitts's Law: Bigger and closer targets are faster to hit.** Make primary action buttons
   large. Place actions near the content they act on. Leverage screen edges and corners for
   frequently used targets. Respect minimum touch target sizes on mobile (44-48pt minimum).

3. **The Paradox of Choice: Too many options cause paralysis, not empowerment.** Curate
   options, provide smart defaults, highlight recommendations, and enable progressive
   filtering. Design for satisficers by default; provide maximizer tools on demand.

4. **Cognitive biases are tools, not tricks.** Anchoring, framing, social proof, and
   scarcity can be used ethically (providing context, honest information, and genuine
   social validation) or unethically (manipulation, deception, false urgency). The test is
   whether the user would thank you if they fully understood the design.

5. **Nudge, do not manipulate.** Set ethical defaults, add friction before dangerous actions,
   remove friction from the happy path, and never use dark patterns. Choice architecture is
   power -- use it responsibly.

6. **Design for System 1 by default, System 2 when necessary.** Most interactions should
   be fast, automatic, and effortless (System 1). Complex, consequential decisions should
   have dedicated, distraction-free environments that support careful deliberation (System
   2). Never force System 2 effort for System 1 tasks.

7. **Progressive disclosure resolves the simplicity-capability tension.** Show essential
   information and actions by default. Reveal complexity on demand through clear, consistent
   affordances. Serve novices and power users in the same interface without compromising
   either experience.

---

## References

1. Hick, W.E. (1952). On the rate of gain of information. Quarterly Journal of Experimental
   Psychology, 4(1), 11-26.
   [https://doi.org/10.1080/17470215208416600](https://doi.org/10.1080/17470215208416600)

2. Hyman, R. (1953). Stimulus information as a determinant of reaction time. Journal of
   Experimental Psychology, 45(3), 188-196.
   [https://doi.org/10.1037/h0056940](https://doi.org/10.1037/h0056940)

3. Fitts, P.M. (1954). The information capacity of the human motor system in controlling
   the amplitude of movement. Journal of Experimental Psychology, 47(6), 381-391.
   [https://doi.org/10.1037/h0055392](https://doi.org/10.1037/h0055392)

4. Schwartz, B. (2004). *The Paradox of Choice: Why More Is Less.* Ecco/HarperCollins.
   [https://www.harpercollins.com/products/the-paradox-of-choice-barry-schwartz](https://www.harpercollins.com/products/the-paradox-of-choice-barry-schwartz)

5. Iyengar, S.S., & Lepper, M.R. (2000). When choice is demotivating: Can one desire too
   much of a good thing? Journal of Personality and Social Psychology, 79(6), 995-1006.
   [https://doi.org/10.1037/0022-3514.79.6.995](https://doi.org/10.1037/0022-3514.79.6.995)

6. Kahneman, D. (2011). *Thinking, Fast and Slow.* Farrar, Straus and Giroux.
   [https://us.macmillan.com/books/9780374533557/thinkingfastandslow](https://us.macmillan.com/books/9780374533557/thinkingfastandslow)

7. Kahneman, D., & Tversky, A. (1979). Prospect Theory: An analysis of decision under risk.
   Econometrica, 47(2), 263-292.
   [https://doi.org/10.2307/1914185](https://doi.org/10.2307/1914185)

8. Tversky, A., & Kahneman, D. (1981). The framing of decisions and the psychology of
   choice. Science, 211(4481), 453-458.
   [https://doi.org/10.1126/science.7455683](https://doi.org/10.1126/science.7455683)

9. Thaler, R.H., & Sunstein, C.R. (2008). *Nudge: Improving Decisions about Health, Wealth,
   and Happiness.* Yale University Press.
   [https://yalebooks.yale.edu/book/9780300122237/nudge/](https://yalebooks.yale.edu/book/9780300122237/nudge/)

10. Brignull, H. (2010). Dark Patterns: Deception vs. Honesty in UI Design.
    [https://www.darkpatterns.org/](https://www.darkpatterns.org/)

11. Johnson, E.J., & Goldstein, D. (2003). Do defaults save lives? Science, 302(5649),
    1338-1339.
    [https://doi.org/10.1126/science.1091721](https://doi.org/10.1126/science.1091721)

12. Norton, M.I., Mochon, D., & Ariely, D. (2012). The IKEA effect: When labor leads to
    love. Journal of Consumer Psychology, 22(3), 453-460.
    [https://doi.org/10.1016/j.jcps.2011.08.002](https://doi.org/10.1016/j.jcps.2011.08.002)

13. Cialdini, R.B. (2006). *Influence: The Psychology of Persuasion, Revised Edition.*
    Harper Business.
    [https://www.harpercollins.com/products/influence-robert-b-cialdini](https://www.harpercollins.com/products/influence-robert-b-cialdini)

14. Norman, D.A. (2013). *The Design of Everyday Things: Revised and Expanded Edition.*
    Basic Books.
    [https://www.nngroup.com/books/design-everyday-things-revised/](https://www.nngroup.com/books/design-everyday-things-revised/)

15. Nielsen, J. (2006). Progressive Disclosure. Nielsen Norman Group.
    [https://www.nngroup.com/articles/progressive-disclosure/](https://www.nngroup.com/articles/progressive-disclosure/)

16. Samuelson, W., & Zeckhauser, R. (1988). Status quo bias in decision making. Journal of
    Risk and Uncertainty, 1(1), 7-59.
    [https://doi.org/10.1007/BF00055564](https://doi.org/10.1007/BF00055564)

17. Apple Inc. Human Interface Guidelines: Layout.
    [https://developer.apple.com/design/human-interface-guidelines/layout](https://developer.apple.com/design/human-interface-guidelines/layout)

18. Google. Material Design: Accessibility.
    [https://m3.material.io/foundations/accessible-design/accessibility-basics](https://m3.material.io/foundations/accessible-design/accessibility-basics)

---

[Previous: Cognitive Principles](./cognitive-principles.md) | [Back to Section Overview](./README.md)
