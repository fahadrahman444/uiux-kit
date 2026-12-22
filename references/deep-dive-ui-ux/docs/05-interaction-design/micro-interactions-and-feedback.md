# Micro-Interactions & Feedback

> **TL;DR** -- Micro-interactions are the small, contained moments where a user and an
> interface exchange information: toggling a switch, pulling to refresh, watching a heart
> animate on a like. They follow Dan Saffer's four-part structure (trigger, rules, feedback,
> loops & modes). Animation in UI should follow Disney's 12 principles adapted for screens,
> use appropriate easing curves (never linear for UI motion), stay within 100--500ms
> durations, and respect `prefers-reduced-motion`. Feedback patterns span visual (color,
> scale, opacity), loading (skeleton screens > spinners for most cases), success/error
> (inline validation, toasts), haptic, and audio. Optimistic UI updates the interface before
> server confirmation and rolls back on failure. State transitions between pages and
> components should use GPU-accelerated properties (`transform`, `opacity`) and follow a
> spatial model that helps users maintain orientation. Performance-conscious animation avoids
> layout thrashing and leverages the FLIP technique for smooth 60fps motion.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Micro-Interactions](#micro-interactions)
  - [Dan Saffer's Framework](#dan-saffers-framework)
  - [Types of Triggers](#types-of-triggers)
  - [Common Micro-Interactions](#common-micro-interactions)
  - [Examples from Real Products](#examples-from-real-products)
- [Animation Principles](#animation-principles)
  - [Disney's 12 Principles Applied to UI](#disneys-12-principles-applied-to-ui)
  - [CSS/JS Easing Functions](#cssjs-easing-functions)
  - [Duration Guidelines](#duration-guidelines)
  - [The FLIP Technique](#the-flip-technique)
  - [Reduced Motion](#reduced-motion)
- [Feedback Patterns](#feedback-patterns)
  - [Visual Feedback](#visual-feedback)
  - [Loading States](#loading-states)
  - [Success and Error States](#success-and-error-states)
  - [Haptic Feedback](#haptic-feedback)
  - [Audio Feedback](#audio-feedback)
  - [Optimistic UI](#optimistic-ui)
- [State Transitions](#state-transitions)
  - [Page Transitions](#page-transitions)
  - [Component State Machines](#component-state-machines)
  - [Meaningful Transitions](#meaningful-transitions)
  - [Performance](#performance)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Users do not experience interfaces as static snapshots. They experience them as a continuous
stream of interactions -- tap, response, transition, result. The quality of that stream
determines whether an app feels "snappy" or "sluggish," "polished" or "janky," "alive" or
"dead." Research by Google's RAIL performance model shows that users perceive delays as short
as 100ms, and anything over 300ms starts to feel like the interface is not responding. A
study by the Baymard Institute found that 69% of users abandon shopping carts, with "process
was too long/complicated" cited as a top reason -- a problem that well-designed
micro-interactions directly address by providing continuous feedback about progress and state.

Micro-interactions are not decoration. They are functional communication. A loading spinner
tells the user "I heard you, I am working on it." An inline validation error tells them
"fix this before you continue." A heart animation tells them "your action registered, and
here is something delightful to acknowledge it." Without these signals, users are left
guessing whether their input was received, whether the system is broken, or whether they
should try again.

For developers, understanding interaction design directly impacts code architecture. You
need state machines to manage component states. You need to choose between CSS transitions
and JavaScript animations. You need to handle optimistic updates and rollbacks. These are
not styling concerns -- they are engineering decisions with real performance and UX
consequences.

---

## Micro-Interactions

### Dan Saffer's Framework

Dan Saffer, in his foundational book *Microinteractions: Designing with Details* (2013),
defines a micro-interaction as a contained product moment that revolves around a single use
case. Every micro-interaction consists of four parts:

```mermaid
flowchart LR
    T["Trigger"] --> R["Rules"]
    R --> F["Feedback"]
    F --> LM["Loops &<br/>Modes"]

    style T fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style R fill:#afd49a,stroke:#333,color:#333
    style F fill:#afd49a,stroke:#333,color:#333
    style LM fill:#afd49a,stroke:#333,color:#333
```

| Component | Definition | Example (Volume Control) |
|-----------|-----------|--------------------------|
| **Trigger** | What initiates the micro-interaction | User presses the volume-up button |
| **Rules** | What happens once triggered; the logic | Volume increases by one increment, max 100 |
| **Feedback** | How the user knows what is happening | Volume slider animates, number updates, sound plays |
| **Loops & Modes** | What happens over time or in special conditions | Holding the button continuously increases volume; mute mode zeroes volume |

**Trigger** -- The entry point. Triggers can be explicit (user taps a button) or implicit
(the system detects a condition, like low battery). Good triggers are discoverable -- users
should not have to guess that an interaction exists.

**Rules** -- The invisible logic that governs the interaction. Rules determine the
boundaries: What is the minimum/maximum value? What happens at the edges? Can the action be
undone? Rules are invisible to the user but define the entire behavioral contract.

**Feedback** -- The perceptible response. Feedback must be immediate (within 100ms of the
trigger), proportional (a small action gets a small response; a destructive action gets a
larger confirmation), and multimodal when possible (visual + haptic for mobile, visual +
audio for desktop).

**Loops & Modes** -- How the interaction evolves over time. A loop defines repetition (does
the interaction reset? does it escalate?). A mode is a fork in behavior (the same trigger
does something different depending on current state -- e.g., a long press vs a tap on the
same element).

### Types of Triggers

Triggers fall into two categories:

```mermaid
flowchart TD
    T["Triggers"]
    style T fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    U["User-Initiated"]
    S["System-Initiated"]
    style U fill:#afd49a,stroke:#333,color:#333
    style S fill:#afd49a,stroke:#333,color:#333

    T --> U
    T --> S

    U1["Tap / Click"]
    U2["Swipe / Drag"]
    U3["Long Press"]
    U4["Hover"]
    U5["Keyboard Shortcut"]
    U6["Voice Command"]
    U7["Scroll Position"]
    style U1 fill:#c8e6c9,stroke:#333,color:#333
    style U2 fill:#c8e6c9,stroke:#333,color:#333
    style U3 fill:#c8e6c9,stroke:#333,color:#333
    style U4 fill:#c8e6c9,stroke:#333,color:#333
    style U5 fill:#c8e6c9,stroke:#333,color:#333
    style U6 fill:#c8e6c9,stroke:#333,color:#333
    style U7 fill:#c8e6c9,stroke:#333,color:#333

    U --> U1
    U --> U2
    U --> U3
    U --> U4
    U --> U5
    U --> U6
    U --> U7

    S1["Time-Based"]
    S2["Location-Based"]
    S3["Data Condition"]
    S4["Error Detection"]
    S5["Connectivity Change"]
    style S1 fill:#c8e6c9,stroke:#333,color:#333
    style S2 fill:#c8e6c9,stroke:#333,color:#333
    style S3 fill:#c8e6c9,stroke:#333,color:#333
    style S4 fill:#c8e6c9,stroke:#333,color:#333
    style S5 fill:#c8e6c9,stroke:#333,color:#333

    S --> S1
    S --> S2
    S --> S3
    S --> S4
    S --> S5
```

**User-initiated triggers** respond to deliberate user actions. They must feel immediate and
provide clear affordances (the user should know the trigger exists before activating it).
The most common are tap/click, but swipe, long press, hover, and keyboard shortcuts are
equally important. Voice commands and scroll-position triggers (e.g., sticky headers
appearing after scrolling past a threshold) are increasingly common.

**System-initiated triggers** fire based on conditions the system detects. A notification
arrives because new data matches a rule. A session timeout warning appears because a timer
expired. An offline banner shows because connectivity dropped. System triggers should be
non-intrusive -- they interrupt the user's flow, so they must earn that interruption with
genuinely useful information.

### Common Micro-Interactions

| Micro-Interaction | Trigger | Rules | Feedback | Loops & Modes |
|--------------------|---------|-------|----------|---------------|
| **Toggle switch** | Tap | Binary on/off state | Thumb slides, track color changes, optional haptic | None (single state flip) |
| **Pull-to-refresh** | Drag down from top | Threshold distance activates refresh | Spinner appears, content reloads, spinner disappears | Loop: repeated pulls restart the cycle |
| **Like/Heart animation** | Tap on icon | Toggles liked/unliked; increments/decrements count | Icon scales up, color fills, particle burst; reverse on unlike | Mode: double-tap on content triggers same interaction |
| **Swipe action** | Horizontal swipe on list item | Reveals action buttons; velocity determines commit vs cancel | Background color reveals, action icons slide in | Mode: swipe left vs right reveals different actions |
| **Long press** | Press and hold >500ms | Opens context menu or enters selection mode | Haptic pulse at threshold, element scales subtly | Mode: switches from tap behavior to selection behavior |
| **Hover reveal** | Cursor enters element | Shows additional information or controls | Tooltip fades in, action buttons appear | Loop: cursor leaving triggers reverse animation |
| **Password strength** | Keypress in password field | Evaluates entropy, length, character diversity | Color-coded bar fills, text label updates | Loop: re-evaluates on every keystroke |
| **Character counter** | Keypress in text field | Counts remaining characters | Counter updates, turns red near limit | Mode: at limit, input may be blocked or warning shown |

### Examples from Real Products

**Twitter/X Heart Animation.** When a user taps the heart icon, the interaction follows
Saffer's model precisely. The trigger is a tap. The rules toggle the liked state and
increment/decrement the count. The feedback is a multi-stage animation: the heart icon
scales down slightly (anticipation), then scales up while filling with red, accompanied by a
burst of colored particles that radiate outward. The animation uses ease-out timing and
completes in roughly 400ms. On unlike, the heart simply deflates back to its outline state
with a simpler, faster animation -- asymmetric feedback that makes the positive action feel
more rewarding than the negative one.

**Facebook Reactions.** The trigger is a long press (mobile) or hover (desktop) on the like
button. The rules present six reaction options (Like, Love, Haha, Wow, Sad, Angry). The
feedback is layered: emojis pop up with staggered spring animations, each one growing from a
seed size. Hovering over an option scales it up with a label. Selecting one replaces the
like button with the chosen reaction. The animation uses spring physics for a playful,
organic feel. The loop allows changing the reaction by repeating the trigger.

**Slack Emoji Reactions.** The trigger is clicking the emoji icon on a message or using the
`+:emoji:` shortcut. The rules add the reaction to the message with a count. The feedback is
minimal but effective: the emoji appears with a subtle scale-up animation and the count
increments. If the same emoji is already present from other users, the count simply
increments and the user's avatar is added to the tooltip. The interaction prioritizes speed
and unobtrusiveness over delight, appropriate for a productivity tool.

**iOS Swipe-to-Delete.** The trigger is a left swipe on a table row. The rules reveal a red
"Delete" button; the swipe velocity determines whether the row commits to deletion
automatically (fast swipe) or reveals the button for confirmation (slow swipe). The feedback
is spatial: the row slides left, revealing the destructive action behind it. The red color
serves as an emotional signal of permanence. The loop allows the user to swipe back to
cancel, and the mode distinguishes between partial swipe (reveal buttons) and full swipe
(commit action).

**Android Material Ripple.** The trigger is any tap on an interactive element. The rules
create a circular ripple that radiates from the touch point. The feedback is a semi-
transparent circle that expands outward from the exact pixel where the finger touched,
connecting the cause (touch) to the effect (ripple) spatially. The ripple uses ease-out
timing and fades in opacity as it expands. The loop handles rapid taps by spawning
overlapping ripples rather than canceling previous ones.

---

## Animation Principles

### Disney's 12 Principles Applied to UI

Walt Disney Studios developed 12 principles of animation in the 1930s, codified by Frank
Thomas and Ollie Johnston in *The Illusion of Life* (1981). These principles were designed
for character animation, but they translate powerfully to UI motion design. Not all 12 apply
equally to interfaces -- the following table maps each principle to its UI relevance.

| # | Principle | Original Purpose | UI Application | Relevance |
|---|-----------|-----------------|----------------|-----------|
| 1 | **Squash & Stretch** | Give objects weight and flexibility | Buttons that compress on press, elastic overscroll, bouncy modal entrances | High |
| 2 | **Anticipation** | Prepare the audience for an action | Slight pull-back before a card flies off screen, button press-down before action | High |
| 3 | **Staging** | Direct attention to what matters | Dimming background when a modal opens, spotlight effect on onboarding steps | High |
| 4 | **Straight Ahead / Pose to Pose** | Two approaches to creating animation | CSS keyframes (pose to pose) vs. physics-based JS (straight ahead) | Medium |
| 5 | **Follow-Through & Overlapping** | Secondary elements continue moving after primary stops | Menu items that arrive with staggered delays, header that bounces after scroll-stop | High |
| 6 | **Slow In & Slow Out** | Natural acceleration and deceleration | Ease-in-out curves for transitions; elements accelerate from rest and decelerate to rest | Critical |
| 7 | **Arcs** | Natural motion follows curved paths | Floating action button expanding along an arc, shared element transitions following curves | Medium |
| 8 | **Secondary Action** | Supporting animations that reinforce the primary | Confetti after a purchase, subtle background blur during a modal transition | Medium |
| 9 | **Timing** | Number of frames determines speed and weight | 100ms for instant feedback, 200-300ms for standard transitions, 500ms max for complex motion | Critical |
| 10 | **Exaggeration** | Amplify actions for clarity | Pull-to-refresh stretching beyond natural limits, error shake animation being wider than real movement | Medium |
| 11 | **Solid Drawing** | Maintain volume and weight in 3D | Preserve element proportions during scale transforms; 3D card flips maintaining perspective | Low |
| 12 | **Appeal** | Make characters engaging | Friendly bounce on success, playful loading animations, personality in empty states | Medium |

The two most critical principles for UI are **Slow In & Slow Out** (principle 6) and
**Timing** (principle 9). Every UI animation must ease naturally and complete within
appropriate durations. An animation with linear timing feels robotic. An animation that
takes too long feels sluggish. These two principles alone will improve 80% of UI animations.

### CSS/JS Easing Functions

Easing functions define the acceleration curve of an animation. They determine how an
animated value changes over time -- whether it starts slow and speeds up (ease-in), starts
fast and slows down (ease-out), or follows a custom curve.

```mermaid
flowchart TD
    E["Easing Functions"]
    style E fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    CSS["CSS Built-in"]
    JS["JavaScript / Physics"]
    style CSS fill:#afd49a,stroke:#333,color:#333
    style JS fill:#afd49a,stroke:#333,color:#333

    E --> CSS
    E --> JS

    L["linear"]
    EE["ease"]
    EI["ease-in"]
    EO["ease-out"]
    EIO["ease-in-out"]
    CB["cubic-bezier()"]
    style L fill:#c8e6c9,stroke:#333,color:#333
    style EE fill:#c8e6c9,stroke:#333,color:#333
    style EI fill:#c8e6c9,stroke:#333,color:#333
    style EO fill:#c8e6c9,stroke:#333,color:#333
    style EIO fill:#c8e6c9,stroke:#333,color:#333
    style CB fill:#c8e6c9,stroke:#333,color:#333

    CSS --> L
    CSS --> EE
    CSS --> EI
    CSS --> EO
    CSS --> EIO
    CSS --> CB

    SP["Spring Physics"]
    RF["requestAnimationFrame"]
    WA["Web Animations API"]
    style SP fill:#c8e6c9,stroke:#333,color:#333
    style RF fill:#c8e6c9,stroke:#333,color:#333
    style WA fill:#c8e6c9,stroke:#333,color:#333

    JS --> SP
    JS --> RF
    JS --> WA
```

| Easing | CSS Value | Cubic Bezier | Best For |
|--------|-----------|-------------|----------|
| **Linear** | `linear` | `cubic-bezier(0, 0, 1, 1)` | Color fades, opacity changes only; avoid for spatial motion |
| **Ease** | `ease` | `cubic-bezier(0.25, 0.1, 0.25, 1)` | General-purpose default; slightly fast start, gentle end |
| **Ease-in** | `ease-in` | `cubic-bezier(0.42, 0, 1, 1)` | Elements exiting the screen (accelerating away from user) |
| **Ease-out** | `ease-out` | `cubic-bezier(0, 0, 0.58, 1)` | Elements entering the screen (decelerating toward user); most common UI easing |
| **Ease-in-out** | `ease-in-out` | `cubic-bezier(0.42, 0, 0.58, 1)` | Elements that start and end on screen (state changes, repositioning) |
| **Custom** | `cubic-bezier(x1, y1, x2, y2)` | Any four values | Brand-specific curves, Material Design's `cubic-bezier(0.4, 0, 0.2, 1)` |

**Spring physics** simulate real-world mass-and-spring systems. Instead of defining a
duration and curve, you define stiffness, damping, and mass. The animation runs until the
spring settles. Libraries like Framer Motion, React Spring, and GSAP provide spring
implementations. Springs feel more natural than cubic beziers for interactive elements
because they respond to interruption gracefully -- if you reverse a spring animation mid-
flight, it naturally reverses without a jarring discontinuity.

```css
/* CSS easing examples */
.fade-in {
  transition: opacity 200ms ease-out;
}

.slide-up {
  transition: transform 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.bounce-in {
  animation: bounceIn 400ms cubic-bezier(0.34, 1.56, 0.64, 1);
}

@keyframes bounceIn {
  from { transform: scale(0); }
  to   { transform: scale(1); }
}
```

```javascript
// Spring physics with Framer Motion (React)
<motion.div
  animate={{ scale: 1 }}
  initial={{ scale: 0 }}
  transition={{
    type: "spring",
    stiffness: 300,
    damping: 20,
    mass: 1
  }}
/>
```

### Duration Guidelines

Animation duration is not arbitrary. Research from the Nielsen Norman Group and Google's
Material Design team provides evidence-based guidelines:

| Duration | Perception | Use Case | Example |
|----------|------------|----------|---------|
| **0--100ms** | Instantaneous | Direct response to input | Button color change on press, checkbox toggle, ripple start |
| **100--200ms** | Fast, but noticeable | Simple transitions | Tooltip appearance, dropdown opening, icon state change |
| **200--300ms** | Standard transition | Most UI transitions | Modal open/close, page slide, card expand, menu fly-out |
| **300--500ms** | Deliberate motion | Complex or large-scale transitions | Full-screen transitions, shared element animations, onboarding sequences |
| **500--700ms** | Slow; use sparingly | Decorative or celebratory animations | Confetti burst on purchase, complex illustration animation |
| **>700ms** | Too slow | Never for functional UI | User perceives the interface as unresponsive; break up into stages |

**Rule of thumb:** Smaller elements and simpler changes need shorter durations. Larger
elements traversing more screen distance need longer durations. A tooltip appearing is a
small, local change (100--200ms). A full-screen page transition is a large, global change
(300--500ms).

**Asymmetric durations.** Elements entering the screen should generally be slightly slower
than elements leaving. Entrances need to be noticed (200--300ms); exits should get out of
the way (150--250ms). Material Design recommends that exits be approximately 30% faster
than entrances.

### The FLIP Technique

FLIP (First, Last, Invert, Play) is a performance technique created by Paul Lewis (Google)
for creating smooth layout animations that would otherwise require expensive layout
recalculations every frame.

```mermaid
flowchart LR
    F["First<br/>Record start<br/>position"]
    L["Last<br/>Apply final<br/>layout"]
    I["Invert<br/>Calculate delta,<br/>apply inverse<br/>transform"]
    P["Play<br/>Remove inverse<br/>transform with<br/>transition"]

    F --> L --> I --> P

    style F fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style L fill:#afd49a,stroke:#333,color:#333
    style I fill:#afd49a,stroke:#333,color:#333
    style P fill:#afd49a,stroke:#333,color:#333
```

**How it works:**

1. **First** -- Record the element's current position and size using
   `getBoundingClientRect()`.
2. **Last** -- Apply the DOM change that puts the element in its final position (e.g., move
   it to a different container, reorder a list). Let the browser calculate the new layout.
3. **Invert** -- Calculate the difference between the first and last positions. Apply a
   `transform` that moves the element back to where it started. This is a GPU-accelerated
   operation that does not trigger layout.
4. **Play** -- Remove the transform with a CSS transition. The element animates smoothly
   from its "inverted" old position to its natural new position, using only `transform` and
   `opacity` (both GPU-accelerated).

```javascript
// FLIP technique implementation
function flipAnimate(element, applyChange) {
  // FIRST: record current position
  const first = element.getBoundingClientRect();

  // Apply the DOM change (LAST position is calculated by browser)
  applyChange();

  // LAST: record new position
  const last = element.getBoundingClientRect();

  // INVERT: calculate the delta and apply inverse transform
  const deltaX = first.left - last.left;
  const deltaY = first.top - last.top;
  const deltaW = first.width / last.width;
  const deltaH = first.height / last.height;

  element.style.transform =
    `translate(${deltaX}px, ${deltaY}px) scale(${deltaW}, ${deltaH})`;
  element.style.transformOrigin = 'top left';

  // PLAY: remove the transform with a transition
  requestAnimationFrame(() => {
    element.style.transition = 'transform 300ms ease-in-out';
    element.style.transform = 'none';

    element.addEventListener('transitionend', () => {
      element.style.transition = '';
      element.style.transformOrigin = '';
    }, { once: true });
  });
}
```

The FLIP technique is the foundation of libraries like Framer Motion's `layoutId`, Vue's
`<TransitionGroup>`, and the browser-native View Transitions API.

### Reduced Motion

Approximately 35% of adults over 40 experience some form of vestibular dysfunction, and
many others experience motion sensitivity. The `prefers-reduced-motion` media query allows
users to signal that they prefer minimized non-essential motion.

```css
/* Default: full animations */
.card {
  transition: transform 300ms ease-in-out;
}

.card:hover {
  transform: scale(1.05);
}

/* Reduced motion: remove or simplify */
@media (prefers-reduced-motion: reduce) {
  .card {
    transition: opacity 200ms ease-out;
  }

  .card:hover {
    transform: none;
    opacity: 0.8;
  }
}
```

**What to reduce vs. what to remove:**

| Animation Type | Reduce | Remove |
|----------------|--------|--------|
| Decorative parallax scrolling | -- | Remove entirely |
| Page transitions (slide/fly) | Replace with simple fade | -- |
| Loading spinners | Keep (functional information) | -- |
| Auto-playing video/animation | -- | Remove or require opt-in |
| Hover scale effects | Replace with opacity change | -- |
| Notification entrance | Replace with instant appearance | -- |
| Progress bars | Keep (functional information) | -- |
| Infinite looping animations | -- | Remove or allow single play |
| Scroll-triggered animations | Replace with instant appearance | -- |

**The principle:** Reduce motion, not information. A loading spinner communicates "the
system is working" -- that information is essential. Replace it with a pulsing opacity
change rather than removing it entirely. A parallax background communicates nothing
functional -- remove it entirely.

```javascript
// JavaScript detection
const prefersReducedMotion =
  window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// React hook
function usePrefersReducedMotion() {
  const [prefersReduced, setPrefersReduced] = useState(
    window.matchMedia('(prefers-reduced-motion: reduce)').matches
  );

  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    const handler = (event) => setPrefersReduced(event.matches);
    mediaQuery.addEventListener('change', handler);
    return () => mediaQuery.removeEventListener('change', handler);
  }, []);

  return prefersReduced;
}
```

---

## Feedback Patterns

### Visual Feedback

Visual feedback is the most universal feedback channel. It works across all devices and
requires no special hardware. The four primary tools are color, border, scale, and opacity.

| Feedback Type | Implementation | When to Use | Example |
|---------------|---------------|-------------|---------|
| **Color change** | `background-color` or `color` transition | State changes (hover, active, focus, selected) | Button background darkens on hover |
| **Border highlight** | `box-shadow` or `outline` transition | Focus indication, selection, validation | Input field gets blue border on focus |
| **Scale transform** | `transform: scale()` | Press feedback, emphasis, selection | Card scales to 0.98 on press, 1.02 on hover |
| **Opacity change** | `opacity` transition | Disabled states, de-emphasis, ghost elements | Disabled button at 0.5 opacity |
| **Icon swap** | Replacing icon SVG/class | Binary state toggle | Bookmark outline becomes filled bookmark |
| **Checkmark / Badge** | Injecting an element | Confirmation, completion, notification count | Green checkmark after successful upload |

```css
/* Comprehensive button feedback */
.button {
  background: #4a90d9;
  color: #fff;
  transform: scale(1);
  transition:
    background-color 150ms ease-out,
    transform 100ms ease-out,
    box-shadow 150ms ease-out;
}

.button:hover {
  background: #3a7bc8;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.button:active {
  background: #2d6ab5;
  transform: scale(0.97);
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.button:focus-visible {
  outline: 2px solid #4a90d9;
  outline-offset: 2px;
}

.button:disabled {
  background: #a0a0a0;
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}
```

### Loading States

Loading is the most critical feedback moment. When the user waits, the interface must
communicate that something is happening. The three primary patterns are skeleton screens,
spinners, and progress bars.

```mermaid
flowchart TD
    LS["Loading State<br/>Patterns"]
    style LS fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    SK["Skeleton<br/>Screens"]
    SP["Spinners"]
    PB["Progress<br/>Bars"]
    style SK fill:#afd49a,stroke:#333,color:#333
    style SP fill:#afd49a,stroke:#333,color:#333
    style PB fill:#afd49a,stroke:#333,color:#333

    LS --> SK
    LS --> SP
    LS --> PB

    SK1["Best for content<br/>with known layout"]
    SK2["Reduces perceived<br/>load time by ~15%"]
    SK3["Used by Facebook,<br/>LinkedIn, YouTube"]

    SP1["Best for unknown<br/>duration, unknown layout"]
    SP2["Use when content<br/>structure is unpredictable"]
    SP3["Avoid for loads<br/>>3 seconds"]

    PB1["Best for operations<br/>with measurable progress"]
    PB2["File uploads,<br/>downloads, installations"]
    PB3["Show percentage<br/>or step count"]

    SK --> SK1
    SK --> SK2
    SK --> SK3

    SP --> SP1
    SP --> SP2
    SP --> SP3

    PB --> PB1
    PB --> PB2
    PB --> PB3

    style SK1 fill:#c8e6c9,stroke:#333,color:#333
    style SK2 fill:#c8e6c9,stroke:#333,color:#333
    style SK3 fill:#c8e6c9,stroke:#333,color:#333
    style SP1 fill:#c8e6c9,stroke:#333,color:#333
    style SP2 fill:#c8e6c9,stroke:#333,color:#333
    style SP3 fill:#c8e6c9,stroke:#333,color:#333
    style PB1 fill:#c8e6c9,stroke:#333,color:#333
    style PB2 fill:#c8e6c9,stroke:#333,color:#333
    style PB3 fill:#c8e6c9,stroke:#333,color:#333
```

**Skeleton screens** replace content with placeholder shapes that mirror the layout of the
content that will eventually load. They work because they give the user a preview of the
page structure, reducing uncertainty and perceived wait time. Research by Bill Chung at
Google found that skeleton screens were perceived as loading approximately 15% faster than
spinners for the same actual load time. Facebook, LinkedIn, YouTube, and Slack all use
skeleton screens for their primary content feeds.

```css
/* Skeleton screen pulse animation */
.skeleton {
  background: linear-gradient(
    90deg,
    #e0e0e0 25%,
    #f0f0f0 50%,
    #e0e0e0 75%
  );
  background-size: 200% 100%;
  animation: skeleton-pulse 1.5s ease-in-out infinite;
  border-radius: 4px;
}

@keyframes skeleton-pulse {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}

.skeleton-text {
  height: 16px;
  margin-bottom: 8px;
}

.skeleton-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
}
```

**Spinners** are appropriate when the content structure is unknown or when the load time is
expected to be very short (under 2 seconds). For loads over 3 seconds, spinners create
anxiety because they provide no progress information. Consider switching to a progress bar
or adding a text message ("Loading your dashboard...") to set expectations.

**Progress bars** are essential when the operation has measurable progress (file upload,
multi-step process, installation). Show a percentage or step indicator. A progress bar that
appears stuck is worse than no progress bar -- if progress stalls, show an indeterminate
state or explain the delay.

**Perceived performance techniques:**

| Technique | How It Works |
|-----------|-------------|
| Optimistic rendering | Show the result immediately, confirm with server in background |
| Progressive loading | Load above-the-fold content first, then load rest |
| Skeleton shimmer | Animated gradient on skeleton creates impression of activity |
| Staggered reveal | Content blocks appear one by one rather than all at once |
| Instant navigation | Preload linked pages on hover (using `<link rel="prefetch">`) |

### Success and Error States

Feedback after an action completes is just as important as feedback during the action.
Success and error states must be clear, specific, and actionable.

**Inline validation** provides feedback at the field level, immediately after the user
interacts with a form field. It is the most effective validation pattern because it catches
errors at the point of entry rather than after form submission.

| Validation Timing | Description | Pros | Cons |
|-------------------|-------------|------|------|
| **On blur** | Validate when user leaves the field | Does not interrupt typing; natural pause point | User has to leave and return to see result |
| **On change (debounced)** | Validate after typing pauses (~300ms) | Real-time feedback without per-keystroke noise | Can feel intrusive for slow typists |
| **On submit** | Validate when form is submitted | Simple to implement; no premature errors | User discovers all errors at once; frustrating |
| **Hybrid** | On blur for first validation; on change for subsequent | Best of both: no premature error, real-time correction | More complex to implement |

The hybrid approach is considered the gold standard. Do not show an error while the user is
still typing in a field for the first time (they have not finished yet). Once a field has
been validated and found invalid, switch to on-change validation so the user sees the error
clear as they correct it.

**Toast notifications** are small, temporary messages that appear at the edge of the screen.

| Aspect | Guideline |
|--------|-----------|
| Duration | 3--5 seconds for informational; persistent until dismissed for errors |
| Position | Top-right (desktop) or bottom-center (mobile) |
| Stacking | Maximum 3 visible; queue additional toasts |
| Actions | Include an undo action for destructive operations |
| Accessibility | Use `role="status"` for info, `role="alert"` for errors; ensure screen reader announces |

**Confirmation screens** are appropriate only for destructive or irreversible actions. Do
not ask "Are you sure?" for actions that can be undone -- provide undo instead. Reserve
confirmation dialogs for account deletion, payment submission, data export, and other
high-stakes operations.

### Haptic Feedback

Haptic feedback uses vibration or physical sensation to communicate through touch. On mobile
devices, it adds a tactile dimension that visual feedback alone cannot provide.

| Pattern | iOS API | Android API | Use Case |
|---------|---------|-------------|----------|
| **Light tap** | `UIImpactFeedbackGenerator(.light)` | `HapticFeedbackConstants.KEYBOARD_TAP` | Toggle switches, selections, keyboard |
| **Medium impact** | `UIImpactFeedbackGenerator(.medium)` | `HapticFeedbackConstants.CONTEXT_CLICK` | Snapping to position, completing a drag |
| **Heavy impact** | `UIImpactFeedbackGenerator(.heavy)` | `HapticFeedbackConstants.LONG_PRESS` | Errors, significant state changes |
| **Success** | `UINotificationFeedbackGenerator(.success)` | Custom pattern | Task completion, successful submission |
| **Warning** | `UINotificationFeedbackGenerator(.warning)` | Custom pattern | Approaching limit, caution state |
| **Error** | `UINotificationFeedbackGenerator(.error)` | Custom pattern | Validation failure, blocked action |
| **Selection change** | `UISelectionFeedbackGenerator()` | `HapticFeedbackConstants.CLOCK_TICK` | Scrolling through picker, stepping through values |

**3D Touch / Force Touch / Haptic Touch:** Apple introduced pressure-sensitive touch (3D
Touch) on iPhone 6S and later replaced it with Haptic Touch (long press with haptic
feedback) on iPhone 11 and later. The interaction shifted from pressure-based to
duration-based, but the feedback model remains: a firm press or long press reveals a
contextual preview or additional actions. The Taptic Engine provides precise, localized
vibration patterns that feel like physical clicks rather than phone-buzzing.

**Guidelines for haptic feedback:**

- Use haptic feedback to confirm actions, not to decorate them. Every vibration should
  communicate something.
- Match haptic intensity to action significance. A toggle switch gets a light tap; an error
  gets a heavy buzz.
- Never use haptic feedback for passive content display (scrolling through a feed, reading
  text).
- Test on physical devices. Simulators do not convey haptic feedback.

### Audio Feedback

Audio feedback is the most overlooked feedback channel. When used well, it adds richness and
confirms actions without requiring visual attention. When used poorly, it is annoying and
intrusive.

| Guideline | Details |
|-----------|---------|
| **Subtlety** | UI sounds should be short (<300ms), soft, and non-musical. Think "click" or "pop," not "jingle." |
| **Semantic meaning** | Different sounds for different actions: send (whoosh), receive (ping), error (thunk), success (chime). |
| **Volume** | Always respect the system volume. Never override system mute. |
| **Frequency** | Rare actions can have sounds. Frequent actions (typing, scrolling) should be silent. |
| **Opt-in/out** | Always provide a setting to disable sounds. Many users work in shared environments. |
| **Accessibility** | Audio must never be the sole feedback channel. Always pair with visual feedback. Screen reader users have their own audio feedback system; do not conflict with it. |

Notable examples: Slack's notification sound (a distinctive "knock" that is recognizable but
not annoying), iMessage's send sound (a brief "swoosh" that confirms the message was sent),
and macOS's Trash sound (crumpling paper that reinforces the metaphor).

### Optimistic UI

Optimistic UI is a pattern where the interface updates immediately as if the server request
succeeded, then reconciles with the actual server response when it arrives.

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Interface
    participant S as Server

    U->>UI: Taps "Like" button
    UI->>UI: Immediately shows liked state<br/>(heart fills, count increments)
    UI->>S: Sends like request
    alt Success
        S-->>UI: 200 OK
        UI->>UI: No change needed<br/>(already showing correct state)
    else Failure
        S-->>UI: Error
        UI->>UI: Rolls back to unliked state<br/>(heart unfills, count decrements)
        UI->>U: Shows error toast:<br/>"Could not complete action"
    end
```

**When to use optimistic UI:**

| Use Optimistic UI | Do Not Use Optimistic UI |
|-------------------|--------------------------|
| Social actions (like, follow, bookmark) | Financial transactions (payments, transfers) |
| Chat messages (show "sent" immediately) | Data deletion (cannot easily undo) |
| Toggle settings (dark mode, notifications) | Form submissions with validation (need server-side checks) |
| Drag-and-drop reordering | Account creation / authentication |
| Adding items to a cart | Operations that affect other users immediately |

**Rollback strategies:**

1. **Simple revert:** On failure, silently revert the UI to its previous state and show an
   error message. This is sufficient for most cases.
2. **Retry with backoff:** On transient errors (network timeout), automatically retry 2--3
   times before reverting. Show a subtle "retrying..." indicator.
3. **Queue and sync:** For offline-capable apps, queue the action and sync when connectivity
   returns. Show a "pending" state (e.g., a clock icon on unsent messages).
4. **Conflict resolution:** When multiple users can modify the same data, optimistic updates
   may conflict. Resolve by last-write-wins, or prompt the user to reconcile.

```javascript
// Optimistic update pattern in React with error rollback
async function handleLike(postId) {
  // Optimistically update local state
  const previousState = posts.get(postId);
  setPosts(prev => prev.map(post =>
    post.id === postId
      ? { ...post, liked: true, likeCount: post.likeCount + 1 }
      : post
  ));

  try {
    await api.likePost(postId);
  } catch (error) {
    // Rollback on failure
    setPosts(prev => prev.map(post =>
      post.id === postId ? previousState : post
    ));
    showToast('Could not like post. Please try again.');
  }
}
```

---

## State Transitions

### Page Transitions

Page transitions connect screens in a spatial model, helping users understand where they
are and where they came from. The browser-native View Transitions API (available in
Chromium browsers since 2023) makes these dramatically easier to implement.

| Transition Type | Effect | Use Case |
|----------------|--------|----------|
| **Fade** | Content fades out, new content fades in | Default transition; works universally |
| **Slide** | Content slides horizontally or vertically | Navigating forward/back in a hierarchy; tab switching |
| **Shared Element** | An element morphs from its position on one page to its position on the next | Clicking a card to open its detail view; image gallery to full-screen |
| **Scale** | Content scales up from a point or down to a point | Opening a detail view from a list item; closing back to list |
| **Crossfade** | Old and new content overlap with opposing opacity transitions | Swapping content within the same container |

**View Transitions API:**

```javascript
// Using the View Transitions API
document.startViewTransition(async () => {
  // Update the DOM (e.g., replace page content)
  await updatePageContent(newUrl);
});
```

```css
/* Customize the transition */
::view-transition-old(root) {
  animation: fade-out 200ms ease-in;
}

::view-transition-new(root) {
  animation: fade-in 300ms ease-out;
}

/* Shared element transition */
.card-image {
  view-transition-name: hero-image;
}

::view-transition-old(hero-image) {
  animation: none;
}

::view-transition-new(hero-image) {
  animation: none;
}
```

### Component State Machines

Every interactive component has multiple states. Managing these states as an explicit state
machine prevents impossible states and ensures every transition is intentional.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Hover: mouseenter
    Hover --> Idle: mouseleave
    Hover --> Focus: focus
    Hover --> Active: mousedown
    Idle --> Focus: focus / tab
    Focus --> Idle: blur
    Focus --> Active: enter / click
    Active --> Loading: async action
    Loading --> Success: resolved
    Loading --> Error: rejected
    Success --> Idle: timeout / dismiss
    Error --> Idle: retry / dismiss
    Idle --> Disabled: disable()
    Disabled --> Idle: enable()
```

| State | Visual Indicators | Interaction |
|-------|-------------------|-------------|
| **Idle** | Default appearance | All interactions available |
| **Hover** | Subtle background change, cursor pointer, elevation | Visual preview of interactivity |
| **Focus** | Visible focus ring (outline or box-shadow) | Keyboard users can see current position |
| **Active** | Pressed appearance (scale down, darker background) | Confirms the click/tap registered |
| **Disabled** | Reduced opacity, no cursor change | No interactions available; explain why if possible |
| **Loading** | Spinner replacing label or inline with label | No additional interactions until resolved |
| **Error** | Red border/text, error icon, error message | Allow retry; explain what went wrong |
| **Success** | Green checkmark, success message, temporary | Auto-dismiss after 2--3 seconds |

**Why state machines matter:** Without an explicit state model, developers end up with
boolean soup -- `isLoading`, `isError`, `isDisabled`, `isHovered`, `isSuccess` -- where
impossible combinations (loading AND error) can occur. A state machine guarantees that
only valid transitions happen. Libraries like XState formalize this pattern.

### Meaningful Transitions

Transitions should reinforce the spatial model of the application. When a user taps a card
to open its detail view, the card should expand into the detail view -- not disappear and
be replaced by a new screen. This creates a sense of place and helps users build a mental
map of the interface.

**Spatial model principles:**

```mermaid
flowchart TD
    SM["Spatial Model<br/>Principles"]
    style SM fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    P1["Forward = Right/Down<br/>Backward = Left/Up"]
    P2["Parent = Behind/Above<br/>Child = In Front/Below"]
    P3["Related screens<br/>share elements"]
    P4["Transitions reveal<br/>spatial relationships"]
    style P1 fill:#afd49a,stroke:#333,color:#333
    style P2 fill:#afd49a,stroke:#333,color:#333
    style P3 fill:#afd49a,stroke:#333,color:#333
    style P4 fill:#afd49a,stroke:#333,color:#333

    SM --> P1
    SM --> P2
    SM --> P3
    SM --> P4
```

- **Hierarchical navigation:** Moving deeper into a hierarchy slides content from right to
  left (forward). Moving back slides from left to right (backward). iOS uses this model
  pervasively.
- **Peer navigation:** Moving between sibling screens (tabs) slides content in the
  direction of the tab. Tab 1 to Tab 3 slides left; Tab 3 to Tab 1 slides right.
- **Hero animations:** When an element exists on both the source and destination screens
  (e.g., a product image), animate it from its position on the source to its position on the
  destination. This creates continuity and reduces cognitive load.
- **Container transforms:** Material Design's container transform pattern morphs a source
  container (e.g., a list item or FAB) into a destination container (e.g., a detail page or
  dialog). The source element's shape, position, and content smoothly transform into the
  destination.

### Performance

Animation performance is non-negotiable. A janky animation (dropping below 60fps / 16.6ms
per frame) is worse than no animation at all. It signals a lack of polish and creates a
subconscious impression of low quality.

**GPU-accelerated properties:** Only two CSS properties are composited on the GPU without
triggering layout or paint: `transform` and `opacity`. Whenever possible, express your
animations using only these two properties.

| Property | Layout | Paint | Composite | Performance |
|----------|--------|-------|-----------|-------------|
| `transform` | No | No | Yes | Excellent -- use this |
| `opacity` | No | No | Yes | Excellent -- use this |
| `filter` | No | Yes | No | Good for static, avoid in animation |
| `background-color` | No | Yes | No | Acceptable for simple transitions |
| `width` / `height` | Yes | Yes | No | Avoid in animation -- triggers layout |
| `top` / `left` | Yes | Yes | No | Avoid -- use `transform: translate()` instead |
| `margin` / `padding` | Yes | Yes | No | Never animate these |
| `box-shadow` | No | Yes | No | Expensive to paint; avoid complex shadows in animation |

**`will-change` hints:**

```css
/* Tell the browser to optimize for upcoming transform changes */
.animated-element {
  will-change: transform, opacity;
}

/* Remove will-change after animation completes to free GPU memory */
.animated-element.animation-complete {
  will-change: auto;
}
```

**Cautions with `will-change`:**

- Do not apply `will-change` to too many elements. Each one allocates GPU memory.
- Apply it just before the animation starts, not permanently.
- Remove it after the animation completes.
- Modern browsers are increasingly smart about promotion; you may not need it at all.

**Avoiding layout thrash:** Layout thrash occurs when JavaScript reads layout properties
(offsetWidth, getBoundingClientRect) and then writes style changes in an interleaved
pattern, forcing the browser to recalculate layout multiple times per frame.

```javascript
// BAD: layout thrash (read-write-read-write)
elements.forEach(el => {
  const height = el.offsetHeight;       // read (forces layout)
  el.style.height = height * 2 + 'px';  // write (invalidates layout)
});

// GOOD: batch reads, then batch writes
const heights = elements.map(el => el.offsetHeight);  // all reads
elements.forEach((el, i) => {
  el.style.height = heights[i] * 2 + 'px';            // all writes
});
```

Use `requestAnimationFrame` to batch DOM writes into the next paint cycle, and
`IntersectionObserver` to avoid animating off-screen elements.

---

## Key Takeaways

1. **Every micro-interaction has four parts:** trigger, rules, feedback, and loops & modes.
   Designing all four explicitly prevents incomplete interactions.

2. **Ease-out is the default easing for UI.** Elements entering the screen decelerate
   toward the user. Use ease-in only for elements exiting the screen. Never use linear
   for spatial motion.

3. **Duration matters more than easing.** Keep most transitions between 200--300ms. Never
   exceed 700ms for functional UI animation. Asymmetric timing (slower entrance, faster
   exit) feels natural.

4. **Skeleton screens outperform spinners** for perceived performance in most content-
   loading scenarios. Use spinners only when the content structure is unknown.

5. **Optimistic UI is essential for responsive-feeling apps** but must include rollback
   strategies. Never use optimistic updates for financial or irreversible actions.

6. **Respect `prefers-reduced-motion`.** Reduce motion, not information. Replace
   decorative animation with fades or instant state changes; keep functional indicators
   (loading, progress) intact.

7. **Animate only `transform` and `opacity`** for 60fps performance. Use the FLIP technique
   to convert layout changes into transform animations. Avoid animating `width`, `height`,
   `top`, `left`, `margin`, or `padding`.

8. **Model component states as explicit state machines** (idle, hover, focus, active,
   loading, error, success, disabled) to prevent impossible states and ensure every
   transition is intentional.

9. **Transitions should reinforce spatial models.** Forward motion goes right/down; backward
   goes left/up. Shared elements create continuity between screens. Hero animations reduce
   cognitive load during navigation.

10. **Feedback must be immediate, proportional, and multimodal.** Respond within 100ms.
    Small actions get small feedback; destructive actions get large confirmations. Combine
    visual + haptic on mobile for the richest experience.

---

## References

- Saffer, Dan. *Microinteractions: Designing with Details.* O'Reilly Media, 2013.
  [https://www.oreilly.com/library/view/microinteractions/9781449342760/](https://www.oreilly.com/library/view/microinteractions/9781449342760/)

- Thomas, Frank and Johnston, Ollie. *The Illusion of Life: Disney Animation.* Disney
  Editions, 1981.
  [https://en.wikipedia.org/wiki/The_Illusion_of_Life](https://en.wikipedia.org/wiki/The_Illusion_of_Life)

- Google Material Design -- Motion.
  [https://m3.material.io/styles/motion/overview](https://m3.material.io/styles/motion/overview)

- Apple Human Interface Guidelines -- Motion.
  [https://developer.apple.com/design/human-interface-guidelines/motion](https://developer.apple.com/design/human-interface-guidelines/motion)

- Nielsen Norman Group -- Response Times: The 3 Important Limits.
  [https://www.nngroup.com/articles/response-times-3-important-limits/](https://www.nngroup.com/articles/response-times-3-important-limits/)

- Paul Lewis -- FLIP Your Animations.
  [https://aerotwist.com/blog/flip-your-animations/](https://aerotwist.com/blog/flip-your-animations/)

- MDN Web Docs -- View Transitions API.
  [https://developer.mozilla.org/en-US/docs/Web/API/View_Transitions_API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transitions_API)

- MDN Web Docs -- prefers-reduced-motion.
  [https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion)

- Web.dev -- Animations and Performance.
  [https://web.dev/animations-guide/](https://web.dev/animations-guide/)

- Framer Motion Documentation.
  [https://www.framer.com/motion/](https://www.framer.com/motion/)

- XState -- State Machines for JavaScript.
  [https://xstate.js.org/](https://xstate.js.org/)

- CSS Easing Functions Visualizer.
  [https://easings.net/](https://easings.net/)

- Baymard Institute -- Cart Abandonment Rate Statistics.
  [https://baymard.com/lists/cart-abandonment-rate](https://baymard.com/lists/cart-abandonment-rate)

- Web Animations API -- MDN.
  [https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)

- React Spring Documentation.
  [https://www.react-spring.dev/](https://www.react-spring.dev/)
