# Navigation & Responsive Design

> **TL;DR**
>
> Navigation is the skeleton of your application -- it determines how users move through content,
> find features, and build a mental model of your product's structure. Navigation models
> (hierarchical, flat, hub-and-spoke, matrix) should match the information architecture, not be
> chosen for aesthetics. Top navigation works for shallow structures; side navigation scales for
> deep, feature-rich applications; bottom navigation owns mobile because it lives in the thumb
> zone. Search is not a fallback for bad navigation -- it is a first-class navigation channel,
> especially in content-rich products. Command palettes (Cmd+K) are the power user's shortcut
> to everything. Responsive design is mobile-first, breakpoint-driven, and increasingly
> container-query-enabled. Touch targets must be at least 44x44 CSS pixels (48x48dp on Android).
> Progressive enhancement ensures that every user gets a functional experience, and users with
> capable devices get an enhanced one.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Navigation Models](#navigation-models)
  - [Hierarchical Navigation](#hierarchical-navigation)
  - [Flat Navigation](#flat-navigation)
  - [Hub-and-Spoke](#hub-and-spoke)
  - [Matrix / Full Mesh](#matrix--full-mesh)
  - [Choosing a Model](#choosing-a-model)
- [Navigation Patterns](#navigation-patterns)
  - [Top Navigation](#top-navigation)
  - [Side Navigation](#side-navigation)
  - [Bottom Navigation (Mobile)](#bottom-navigation-mobile)
  - [Breadcrumbs](#breadcrumbs)
  - [Tabs](#tabs)
  - [Pagination vs Infinite Scroll](#pagination-vs-infinite-scroll)
- [Search as Navigation](#search-as-navigation)
  - [Search UX Principles](#search-ux-principles)
  - [Command Palettes](#command-palettes)
  - [Autocomplete and Suggestions](#autocomplete-and-suggestions)
- [Deep Linking and URL Design](#deep-linking-and-url-design)
- [Responsive Design](#responsive-design)
  - [Mobile-First Strategy](#mobile-first-strategy)
  - [Breakpoint Philosophy](#breakpoint-philosophy)
  - [Responsive Layout Patterns](#responsive-layout-patterns)
  - [Container Queries](#container-queries)
  - [Responsive Images](#responsive-images)
  - [Responsive Typography](#responsive-typography)
- [Touch vs Pointer Input](#touch-vs-pointer-input)
  - [Touch Target Sizing](#touch-target-sizing)
  - [Gesture Design](#gesture-design)
  - [Pointer Media Queries](#pointer-media-queries)
- [Progressive Enhancement](#progressive-enhancement)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Navigation and responsive design are the infrastructure of user experience. Visual design
determines how an interface *looks*; navigation determines how it *works*. A beautifully
designed application with poor navigation is like a gorgeous building with no hallways -- you
can admire it, but you cannot use it.

The stakes are high:

- **Navigation failures are the top usability problem.** The Nielsen Norman Group's analysis of
  over 500 usability studies found that navigation and information architecture issues account
  for more usability problems than any other category.
- **53% of mobile users abandon sites that take over 3 seconds to load** (Google, 2018). Responsive
  design directly affects performance: unoptimized images, unnecessary layout complexity, and
  viewport misconfiguration are the most common culprits.
- **The average user visits 6.5 pages per session** (Contentsquare, 2023). If navigation adds
  friction to every page transition, that friction compounds across the entire session.
- **Mobile traffic exceeds 60% globally.** If your navigation does not work on a 375px-wide
  screen with a thumb as the primary input device, it does not work for the majority of your
  users.

This page bridges the micro-interaction concepts from the previous page with the structural
decisions that determine how your application *flows* across devices and screen sizes.

---

## Navigation Models

A navigation model is the structural pattern that organizes how users move through your
application. It is the architecture, not the UI component. Choosing the right model is a
fundamental decision that precedes any visual design work.

### Hierarchical Navigation

```mermaid
flowchart TD
    R["Root"]
    style R fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    A["Category A"]
    B["Category B"]
    C["Category C"]
    style A fill:#afd49a,stroke:#333,color:#333
    style B fill:#afd49a,stroke:#333,color:#333
    style C fill:#afd49a,stroke:#333,color:#333

    R --> A
    R --> B
    R --> C

    A1["Item A1"]
    A2["Item A2"]
    B1["Item B1"]
    B2["Item B2"]
    B3["Item B3"]
    C1["Item C1"]
    style A1 fill:#c8e6c9,stroke:#333,color:#333
    style A2 fill:#c8e6c9,stroke:#333,color:#333
    style B1 fill:#c8e6c9,stroke:#333,color:#333
    style B2 fill:#c8e6c9,stroke:#333,color:#333
    style B3 fill:#c8e6c9,stroke:#333,color:#333
    style C1 fill:#c8e6c9,stroke:#333,color:#333

    A --> A1
    A --> A2
    B --> B1
    B --> B2
    B --> B3
    C --> C1

    A1 --> A1a["Detail A1a"]
    A1 --> A1b["Detail A1b"]
    style A1a fill:#e8f5e9,stroke:#333,color:#333
    style A1b fill:#e8f5e9,stroke:#333,color:#333
```

**How it works:** Users drill down from a root level through categories to subcategories to
detail views. At each level, they choose from a set of options that narrows the scope.
Navigation is primarily vertical -- deeper into the hierarchy.

**Characterized by:**
- Parent-child relationships at every level
- "Back" navigation to return to parent
- Breadcrumbs to show position in the hierarchy
- Progressively more specific content at each level

**Best for:** Settings apps, file managers, e-commerce catalogs, documentation sites,
organizational hierarchies.

**Real-world examples:** iOS Settings (Settings > General > About > Name), Amazon product
navigation (Home > Electronics > Computers > Laptops > Gaming Laptops).

**Limitation:** Deep hierarchies (more than 3--4 levels) create excessive drilling. If users
routinely need to access deeply nested content, consider flattening the hierarchy or providing
shortcut paths (search, favorites, recent items).

### Flat Navigation

```mermaid
flowchart LR
    A["Section A"]
    B["Section B"]
    C["Section C"]
    D["Section D"]
    E["Section E"]
    style A fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style B fill:#afd49a,stroke:#333,color:#333
    style C fill:#afd49a,stroke:#333,color:#333
    style D fill:#afd49a,stroke:#333,color:#333
    style E fill:#afd49a,stroke:#333,color:#333

    A <--> B
    B <--> C
    C <--> D
    D <--> E
    A <--> C
    A <--> D
    A <--> E
    B <--> D
    B <--> E
    C <--> E
```

**How it works:** All primary sections are accessible from a single navigation level. Users
move laterally between sections without drilling down. Each section is a peer, not a parent
or child.

**Characterized by:**
- Tab bars or top navigation showing all sections simultaneously
- No drilling -- each section is one tap/click away
- Sections are independent and do not require visiting in order

**Best for:** Apps with 3--5 equally important sections (social media, music players, fitness
trackers). Ideal when users switch between sections frequently within a single session.

**Real-world examples:** Instagram (Home, Search, Reels, Shop, Profile), Spotify (Home,
Search, Library), iOS Clock (World Clock, Alarm, Stopwatch, Timer).

**Limitation:** Flat navigation does not scale beyond 5--6 sections. Adding more tabs makes
each one smaller and harder to tap. If your product grows beyond 5 primary sections, consider
a hybrid model (flat top-level with hierarchical sub-navigation).

### Hub-and-Spoke

```mermaid
flowchart TD
    H["Hub<br/>(Home)"]
    style H fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    S1["Spoke 1<br/>(Feature A)"]
    S2["Spoke 2<br/>(Feature B)"]
    S3["Spoke 3<br/>(Feature C)"]
    S4["Spoke 4<br/>(Feature D)"]
    style S1 fill:#afd49a,stroke:#333,color:#333
    style S2 fill:#afd49a,stroke:#333,color:#333
    style S3 fill:#afd49a,stroke:#333,color:#333
    style S4 fill:#afd49a,stroke:#333,color:#333

    H --> S1
    H --> S2
    H --> S3
    H --> S4
    S1 --> H
    S2 --> H
    S3 --> H
    S4 --> H
```

**How it works:** A central hub (home screen) links to independent "spoke" experiences. Users
always return to the hub before navigating to a different spoke. Spokes do not link to each
other directly.

**Characterized by:**
- Central dashboard or home screen
- Each spoke is a focused, self-contained workflow
- Return-to-hub after completing a task in a spoke
- Spokes can have their own internal navigation (hierarchical or flat)

**Best for:** Multi-tool platforms where features are independent (Apple Watch, smart home
dashboards, early iPhone OS before multitasking), kiosk interfaces, onboarding sequences.

**Real-world examples:** Apple Watch home screen (each app is a spoke), early iPhone (press
home to return to hub), ATM interfaces (select transaction type, complete, return to menu).

**Limitation:** Inefficient when users need to move between spokes frequently. Returning to
the hub between every task adds friction. Modern implementations often add cross-spoke
shortcuts to mitigate this.

### Matrix / Full Mesh

```mermaid
flowchart LR
    A["Page A"]
    B["Page B"]
    C["Page C"]
    D["Page D"]
    style A fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style B fill:#afd49a,stroke:#333,color:#333
    style C fill:#afd49a,stroke:#333,color:#333
    style D fill:#afd49a,stroke:#333,color:#333

    A <--> B
    A <--> C
    A <--> D
    B <--> C
    B <--> D
    C <--> D
```

**How it works:** Every page can link to every other page. There is no strict hierarchy or
hub. Users navigate associatively, following links that connect related content.

**Characterized by:**
- Dense interlinking between pages
- No single "correct" path through the content
- Multiple entry points to the same content
- Reliance on search and contextual links rather than hierarchical menus

**Best for:** Wikis, knowledge bases, social networks, content-driven websites where the
relationship between content is more important than a fixed hierarchy.

**Real-world examples:** Wikipedia, internal knowledge bases, social media feeds with
cross-linked profiles/posts/topics.

**Limitation:** Easy to get lost. Without clear hierarchy or breadcrumbs, users struggle to
build a mental model of where they are. Requires strong search and "you are here" indicators.

### Choosing a Model

| Factor | Hierarchical | Flat | Hub-and-Spoke | Matrix |
|--------|-------------|------|---------------|--------|
| **Content structure** | Tree-shaped, nested | Few equal sections | Independent tools | Highly interconnected |
| **Depth** | 2--4+ levels | 1 level | 1 + internal | Unpredictable |
| **Section count** | Unlimited | 3--5 max | 5--10 typical | Unlimited |
| **Cross-section movement** | Low | High | Low (via hub) | Very high |
| **User orientation** | Breadcrumbs, back button | Tab indicator | Hub return | Search, links |
| **Scalability** | Excellent | Poor | Good | Excellent |
| **Cognitive load** | Low per level, cumulative | Low (all visible) | Low (focused spoke) | High (no structure) |

---

## Navigation Patterns

### Top Navigation

Top navigation (horizontal navigation bar at the top of the page) is the most common pattern
on desktop web. It takes advantage of the wide viewport to display multiple navigation items
in a single row.

**When to use:**
- Desktop-primary web applications with 4--8 primary sections
- Marketing websites and landing pages
- Content sites with clear top-level categories

**Implementation considerations:**

```css
/* Responsive top navigation */
.top-nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  height: 64px;
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  position: sticky;
  top: 0;
  z-index: 100;
}

.top-nav__links {
  display: flex;
  gap: 8px;
}

.top-nav__link {
  padding: 8px 16px;
  border-radius: 6px;
  color: var(--color-on-surface);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  transition: background-color 150ms ease-out;
}

.top-nav__link:hover {
  background: var(--color-surface-hover);
}

.top-nav__link[aria-current="page"] {
  background: var(--color-primary-subtle);
  color: var(--color-primary);
}

/* Collapse to hamburger on mobile */
@media (max-width: 768px) {
  .top-nav__links {
    display: none;
  }

  .top-nav__links.open {
    display: flex;
    flex-direction: column;
    position: absolute;
    top: 64px;
    left: 0;
    right: 0;
    background: var(--color-surface);
    border-bottom: 1px solid var(--color-border);
    padding: 16px;
  }
}
```

**Sticky vs static:** Sticky top navigation (using `position: sticky`) keeps navigation
accessible as users scroll. Use sticky navigation for application-type products where users
frequently switch sections. Use static navigation for content-reading experiences where
vertical space is precious.

### Side Navigation

Side navigation (vertical navigation in a sidebar) is the standard for complex applications,
admin panels, and tools with many sections.

**When to use:**
- Applications with 8+ primary sections
- Products with nested navigation (categories with subcategories)
- Desktop-first applications where sidebar width is affordable
- Admin dashboards and enterprise tools

```css
/* Collapsible side navigation */
.sidebar {
  width: 260px;
  height: 100vh;
  position: sticky;
  top: 0;
  overflow-y: auto;
  background: var(--color-surface);
  border-right: 1px solid var(--color-border);
  padding: 16px 0;
  transition: width 200ms ease-out;
}

.sidebar.collapsed {
  width: 64px;
}

.sidebar__item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 16px;
  color: var(--color-on-surface);
  text-decoration: none;
  font-size: 14px;
  border-radius: 6px;
  margin: 0 8px;
  transition: background-color 150ms ease-out;
}

.sidebar__item:hover {
  background: var(--color-surface-hover);
}

.sidebar__item[aria-current="page"] {
  background: var(--color-primary-subtle);
  color: var(--color-primary);
  font-weight: 600;
}

.sidebar__icon {
  width: 20px;
  height: 20px;
  flex-shrink: 0;
}

.sidebar.collapsed .sidebar__label {
  display: none;
}
```

**Collapsible sidebar pattern:** Many applications allow the sidebar to collapse to
icon-only mode (typically 64px wide), giving users more content area when needed. The
collapse should persist across sessions (store preference in localStorage or user settings).
Tooltip labels should appear on hover when the sidebar is collapsed.

### Bottom Navigation (Mobile)

Bottom navigation is the dominant mobile pattern because it places navigation in the
**thumb zone** -- the area of the screen most easily reachable with one-handed operation.

```mermaid
flowchart TD
    subgraph "Thumb Zone (Right Hand)"
        EZ["Easy Zone<br/>Bottom center + right"]
        OK["OK Zone<br/>Middle band"]
        HZ["Hard Zone<br/>Top left corner"]
    end

    style EZ fill:#27ae60,stroke:#333,color:#fff
    style OK fill:#f39c12,stroke:#333,color:#fff
    style HZ fill:#e74c3c,stroke:#333,color:#fff
```

**Guidelines for bottom navigation:**

| Guideline | Detail |
|-----------|--------|
| **Item count** | 3--5 items maximum. Fewer than 3 does not justify a bar; more than 5 makes targets too small. |
| **Labels** | Always include text labels. Icon-only bottom navigation causes guessing. |
| **Active indicator** | Use color, weight, or filled vs outlined icons to show the active tab. |
| **Badge count** | Show notification counts on relevant tabs (e.g., unread messages). |
| **Persistence** | The bar should be visible on all primary screens. Hide it during immersive experiences (video playback, full-screen editing). |
| **Safe area** | On devices with gesture navigation or home indicators (iPhone X+), respect the safe area inset. |

```css
/* Bottom navigation with safe area respect */
.bottom-nav {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  justify-content: space-around;
  align-items: center;
  height: 56px;
  background: var(--color-surface);
  border-top: 1px solid var(--color-border);
  padding-bottom: env(safe-area-inset-bottom);
  z-index: 100;
}

.bottom-nav__item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  padding: 6px 12px;
  min-width: 64px;
  text-decoration: none;
  color: var(--color-on-surface-secondary);
  font-size: 12px;
  -webkit-tap-highlight-color: transparent;
}

.bottom-nav__item[aria-current="page"] {
  color: var(--color-primary);
}

.bottom-nav__icon {
  width: 24px;
  height: 24px;
}
```

### Breadcrumbs

Breadcrumbs show the user's position in a hierarchical structure and provide one-click access
to parent levels. They are essential for hierarchical navigation models.

**When to use breadcrumbs:**
- Hierarchical navigation with 3+ levels
- E-commerce product catalogs
- Documentation and knowledge base sites
- Any structure where users arrive via search and need to understand context

**When NOT to use breadcrumbs:**
- Flat navigation (there is no hierarchy to show)
- Mobile screens (they consume precious vertical space; use a back button instead)
- Single-level structures

```html
<!-- Accessible breadcrumb markup -->
<nav aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/electronics">Electronics</a></li>
    <li><a href="/electronics/laptops">Laptops</a></li>
    <li><a href="/electronics/laptops/gaming" aria-current="page">Gaming Laptops</a></li>
  </ol>
</nav>
```

### Tabs

Tabs organize content into mutually exclusive panels within a single view. They are
appropriate when the user needs to switch between related but distinct content without
leaving the current context.

| Tab Type | Behavior | Best For |
|----------|----------|---------|
| **Content tabs** | Each tab shows a different content panel | Settings pages, profile sections, dashboard views |
| **Filter tabs** | Each tab filters the same content | "All / Active / Completed" in a todo list |
| **Step tabs** | Tabs represent steps in a sequence | Multi-step forms, wizards (though steppers are often better) |

**Tab accessibility requirements:**
- Use `role="tablist"`, `role="tab"`, and `role="tabpanel"`
- Arrow keys navigate between tabs; Tab key moves into the active panel
- `aria-selected="true"` on the active tab
- `aria-controls` links each tab to its panel
- `aria-labelledby` links each panel back to its tab

### Pagination vs Infinite Scroll

| Aspect | Pagination | Infinite Scroll |
|--------|-----------|----------------|
| **User control** | High -- user decides when to see more | Low -- content loads without consent |
| **Position awareness** | Clear -- "page 3 of 12" | Unclear -- how far down am I? |
| **Back button behavior** | Returns to exact page | Often loses position |
| **Footer accessibility** | Footer is reachable | Footer is unreachable (more content keeps loading) |
| **Performance** | Predictable -- fixed page size | Risky -- DOM grows indefinitely |
| **Engagement** | Lower scroll depth | Higher scroll depth (addictive pattern) |
| **Best for** | Search results, e-commerce, tables | Social feeds, image galleries, news feeds |

**The hybrid approach:** "Load more" buttons combine the benefits of both. The user sees a
page of content and can choose to load more. This preserves user control while avoiding the
cognitive overhead of navigating between pages.

```mermaid
flowchart LR
    P["Pagination<br/>Discrete pages<br/>User navigates"]
    LM["Load More Button<br/>Hybrid approach<br/>User triggers load"]
    IS["Infinite Scroll<br/>Continuous stream<br/>Auto-loads"]

    P -->|"More control"| LM
    LM -->|"More convenience"| IS

    style P fill:#98c379,stroke:#333,color:#fff
    style LM fill:#afd49a,stroke:#333,color:#333
    style IS fill:#c8e6c9,stroke:#333,color:#333
```

**Virtualization for long lists:** When displaying hundreds or thousands of items (whether
paginated or infinite scroll), use list virtualization (also called "windowing"). Libraries
like `react-window`, `@tanstack/virtual`, and `vue-virtual-scroller` render only the items
currently visible in the viewport, keeping DOM size constant regardless of list length.

---

## Search as Navigation

### Search UX Principles

Search is not a fallback for when navigation fails -- it is a primary navigation channel for
many users. Nielsen Norman Group research shows that approximately 50% of users are
"search-dominant," meaning they go directly to search rather than browsing navigation.

**The search experience lifecycle:**

```mermaid
flowchart LR
    I["Intent<br/>User has a goal"]
    Q["Query<br/>User types/speaks"]
    R["Results<br/>System responds"]
    S["Selection<br/>User chooses"]
    D["Destination<br/>User arrives"]

    I --> Q --> R --> S --> D

    Q -->|"Suggestions"| Q
    R -->|"Refine"| Q

    style I fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style Q fill:#afd49a,stroke:#333,color:#333
    style R fill:#afd49a,stroke:#333,color:#333
    style S fill:#afd49a,stroke:#333,color:#333
    style D fill:#c8e6c9,stroke:#333,color:#333
```

| Principle | Implementation |
|-----------|---------------|
| **Visible and accessible** | Search should be prominent, not hidden behind an icon on first visit. A search input in the header or a prominent search button. |
| **Forgiving** | Handle typos, synonyms, and partial matches. "colur" should return "color" results. |
| **Fast** | Results should appear within 200ms for typed queries. Debounce input at 150--300ms. |
| **Scoped** | Allow users to narrow search scope ("search within this section"). |
| **Rich results** | Show enough context in results (title, snippet, category, date) for users to evaluate without clicking. |
| **No dead ends** | If no results are found, suggest alternatives, corrections, or popular searches. Never show a blank page. |
| **Recent and suggested** | Show recent searches and popular/suggested searches when the search field is focused but empty. |

### Command Palettes

Command palettes (triggered by Cmd+K or Ctrl+K) are the power-user navigation pattern of
the 2020s. They combine search, navigation, and action execution in a single keyboard-first
interface.

```mermaid
flowchart TD
    CP["Command Palette<br/>(Cmd+K)"]
    style CP fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    N["Navigate<br/>'Go to Settings'"]
    A["Actions<br/>'Create new project'"]
    S["Search<br/>'Find a user'"]
    T["Theme<br/>'Switch to dark mode'"]
    style N fill:#afd49a,stroke:#333,color:#333
    style A fill:#afd49a,stroke:#333,color:#333
    style S fill:#afd49a,stroke:#333,color:#333
    style T fill:#afd49a,stroke:#333,color:#333

    CP --> N
    CP --> A
    CP --> S
    CP --> T
```

**Key characteristics:**
- **Keyboard-first:** Opened with a keyboard shortcut, navigated with arrow keys, selected
  with Enter
- **Fuzzy matching:** "sett" matches "Settings," "usr prof" matches "User Profile"
- **Categorized results:** Group results by type (Pages, Actions, Users, Settings)
- **Recency bias:** Recently accessed items appear higher in results
- **Contextual:** Available actions change based on the current page or selection

**Products that have popularized command palettes:** VS Code, Figma, Linear, Notion,
GitHub, Slack, Raycast, Spotlight.

```css
/* Command palette overlay */
.command-palette-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  padding-top: 20vh;
  z-index: 1000;
}

.command-palette {
  width: 100%;
  max-width: 640px;
  max-height: 60vh;
  background: var(--color-surface);
  border-radius: 12px;
  box-shadow: 0 16px 48px rgba(0, 0, 0, 0.2);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.command-palette__input {
  padding: 16px 20px;
  font-size: 16px;
  border: none;
  border-bottom: 1px solid var(--color-border);
  outline: none;
  background: transparent;
  width: 100%;
}

.command-palette__results {
  overflow-y: auto;
  padding: 8px;
}

.command-palette__item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 8px;
  cursor: pointer;
}

.command-palette__item[aria-selected="true"],
.command-palette__item:hover {
  background: var(--color-surface-hover);
}
```

### Autocomplete and Suggestions

Autocomplete bridges the gap between a blank search field and results. As the user types,
the system suggests completions, popular searches, or matching items.

| Pattern | Behavior | Best For |
|---------|----------|---------|
| **Type-ahead suggestions** | Completes the query as user types | Search engines, address fields |
| **Result previews** | Shows matching results below input | E-commerce search, documentation |
| **Category suggestions** | Groups suggestions by type | Multi-content-type platforms |
| **Recent searches** | Shows user's search history | Any frequently used search |
| **Trending searches** | Shows popular queries | Public-facing content platforms |

**Debounce strategy:** Do not fire an API call on every keystroke. Debounce at 150--300ms.
For local search (client-side filtering), 100ms is sufficient because there is no network
latency.

---

## Deep Linking and URL Design

URLs are not just technical routing -- they are a navigation tool. A well-designed URL
structure lets users bookmark specific states, share links to exact content, and navigate by
editing the URL directly.

**URL design principles:**

| Principle | Good Example | Bad Example |
|-----------|-------------|-------------|
| **Human-readable** | `/products/laptops/macbook-pro` | `/p?id=382&cat=7` |
| **Hierarchical** | `/settings/notifications/email` | `/settings-notifications-email` |
| **Stable** | `/blog/2024/design-systems` | `/blog/post/73829` (breaks if IDs change) |
| **Predictable** | `/users/jane/projects` | `/u/j/p` |
| **Lowercase** | `/about-us` | `/About-Us` |
| **Hyphenated** | `/design-systems` | `/design_systems` or `/designSystems` |

**State in URLs:** For client-side applications (SPAs), critical UI state should be reflected
in the URL. If a user applies filters, opens a modal, or navigates to a specific tab, the
URL should update so that:
- The state survives a page refresh
- The state can be shared via link
- The browser's back/forward buttons work correctly

```javascript
// Update URL with filter state without page reload
function updateFilters(filters) {
  const params = new URLSearchParams(filters);
  const newUrl = `${window.location.pathname}?${params.toString()}`;
  window.history.pushState({ filters }, '', newUrl);
}

// Restore state from URL on page load
function restoreFilters() {
  const params = new URLSearchParams(window.location.search);
  return Object.fromEntries(params.entries());
}
```

---

## Responsive Design

### Mobile-First Strategy

Mobile-first design starts with the smallest viewport and progressively enhances for larger
screens. It is not just a CSS technique -- it is a content strategy that forces you to
prioritize.

```mermaid
flowchart LR
    M["Mobile<br/>(320-480px)<br/>Core content +<br/>essential actions"]
    T["Tablet<br/>(481-1024px)<br/>+ secondary content<br/>+ multi-column"]
    D["Desktop<br/>(1025px+)<br/>+ full navigation<br/>+ data density<br/>+ hover states"]

    M --> T --> D

    style M fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style T fill:#afd49a,stroke:#333,color:#333
    style D fill:#c8e6c9,stroke:#333,color:#333
```

**Why mobile-first:**
1. **Performance** -- Mobile CSS is smaller because it is the default; desktop enhancements
   are additive. Desktop-first CSS loads all desktop styles and then overrides them on mobile,
   which is wasteful.
2. **Prioritization** -- The mobile constraint (small screen, touch input, variable
   connectivity) forces you to decide what truly matters. Features that survive the mobile
   constraint are genuinely important.
3. **Progressive enhancement** -- Mobile-first CSS uses `min-width` media queries that add
   complexity for capable devices. The base experience works everywhere.

```css
/* Mobile-first responsive CSS */

/* Base: mobile (no media query needed) */
.grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
  padding: 16px;
}

/* Tablet: 2 columns */
@media (min-width: 768px) {
  .grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
    padding: 24px;
  }
}

/* Desktop: 3 columns with max width */
@media (min-width: 1024px) {
  .grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 32px;
    max-width: 1200px;
    margin: 0 auto;
  }
}

/* Large desktop: 4 columns */
@media (min-width: 1440px) {
  .grid {
    grid-template-columns: repeat(4, 1fr);
  }
}
```

### Breakpoint Philosophy

Breakpoints should be defined by **content needs**, not by device names. "The iPad breakpoint"
is a myth -- there are dozens of tablet sizes, and new devices emerge constantly. Instead,
set breakpoints where your content breaks.

| Approach | Philosophy | Recommendation |
|----------|-----------|----------------|
| **Device-based** | "iPad is 768px, so break at 768px" | Avoid -- devices change |
| **Content-based** | "This card grid looks cramped below 640px" | Preferred -- based on your actual content |
| **Common ranges** | Widely used ranges that cover most devices | Practical starting points |

**Common practical breakpoints:**

| Name | Width | Typical Devices |
|------|-------|----------------|
| **Small** | 0--639px | Phones (portrait) |
| **Medium** | 640--1023px | Phones (landscape), small tablets |
| **Large** | 1024--1439px | Tablets (landscape), laptops |
| **Extra large** | 1440px+ | Desktops, external monitors |

**The key insight:** These are starting points, not rules. Add breakpoints where your content
needs them. If a data table becomes unreadable at 900px, add a breakpoint at 900px. Do not
force it to wait until your "standard" 1024px breakpoint.

### Responsive Layout Patterns

Five foundational responsive patterns handle the majority of layout needs:

```mermaid
flowchart TD
    RP["Responsive<br/>Layout Patterns"]
    style RP fill:#98c379,stroke:#333,color:#fff,font-weight:bold

    P1["Mostly Fluid"]
    P2["Column Drop"]
    P3["Layout Shifter"]
    P4["Tiny Tweaks"]
    P5["Off Canvas"]
    style P1 fill:#afd49a,stroke:#333,color:#333
    style P2 fill:#afd49a,stroke:#333,color:#333
    style P3 fill:#afd49a,stroke:#333,color:#333
    style P4 fill:#afd49a,stroke:#333,color:#333
    style P5 fill:#afd49a,stroke:#333,color:#333

    RP --> P1
    RP --> P2
    RP --> P3
    RP --> P4
    RP --> P5
```

| Pattern | Behavior | Example |
|---------|----------|---------|
| **Mostly Fluid** | Multi-column on large screens, stacks to single column on small screens. Content reflows with minor margin adjustments. | Blog layouts, marketing pages |
| **Column Drop** | Columns drop below each other as the viewport narrows. First column stays full-width; additional columns stack below. | Dashboard widgets, card grids |
| **Layout Shifter** | The most adaptable pattern. Different layouts at different breakpoints -- elements may reorder, change position, or change container. | Complex app layouts, email clients |
| **Tiny Tweaks** | Single-column layout with minor adjustments (font size, padding, image size) at each breakpoint. | Single-column articles, landing pages |
| **Off Canvas** | Secondary content (navigation, panels) slides in from off-screen when triggered, overlaying or pushing the primary content. | Mobile navigation drawers, filter panels |

### Container Queries

Container queries represent a paradigm shift in responsive design. Instead of responding to
the **viewport** width, components respond to the width of their **container** -- the parent
element they live inside.

**Why this matters:** A card component in a full-width main area needs a different layout
than the same card component in a narrow sidebar. With viewport-based media queries, you
cannot distinguish between these contexts. With container queries, the card itself adapts to
its available space.

```css
/* Define a container */
.card-container {
  container-type: inline-size;
  container-name: card;
}

/* Base: compact card layout */
.card {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

/* When container is 400px or wider: horizontal layout */
@container card (min-width: 400px) {
  .card {
    flex-direction: row;
    gap: 16px;
  }

  .card__image {
    width: 200px;
    flex-shrink: 0;
  }
}

/* When container is 700px or wider: featured layout */
@container card (min-width: 700px) {
  .card {
    flex-direction: column;
  }

  .card__image {
    width: 100%;
    aspect-ratio: 16 / 9;
  }

  .card__title {
    font-size: 1.5rem;
  }
}
```

**Container queries vs media queries:**

| Aspect | Media Queries | Container Queries |
|--------|-------------|-------------------|
| **Responds to** | Viewport width | Parent container width |
| **Scope** | Global | Local (per component) |
| **Component reusability** | Component cannot adapt to different contexts | Same component works in sidebar, main area, modal |
| **Nesting** | Not affected by nesting | Naturally handles nested containers |
| **Browser support** | Universal | Modern browsers (Chrome 105+, Safari 16+, Firefox 110+) |

### Responsive Images

Images are typically the heaviest assets on a page. Responsive image techniques ensure that
devices download only the image data they need.

```html
<!-- srcset with width descriptors -->
<img
  src="hero-800.jpg"
  srcset="
    hero-400.jpg 400w,
    hero-800.jpg 800w,
    hero-1200.jpg 1200w,
    hero-1600.jpg 1600w
  "
  sizes="
    (max-width: 640px) 100vw,
    (max-width: 1024px) 50vw,
    33vw
  "
  alt="Product hero image"
  loading="lazy"
  decoding="async"
/>

<!-- Art direction with picture element -->
<picture>
  <source
    media="(max-width: 640px)"
    srcset="hero-mobile.jpg"
  />
  <source
    media="(max-width: 1024px)"
    srcset="hero-tablet.jpg"
  />
  <img
    src="hero-desktop.jpg"
    alt="Product hero image"
    loading="lazy"
  />
</picture>
```

| Technique | Purpose | Use When |
|-----------|---------|----------|
| **`srcset` + `sizes`** | Let the browser choose the best resolution | Same image crop, different resolutions |
| **`<picture>` + `<source>`** | Art direction -- different crops at different sizes | Image composition changes at different breakpoints |
| **`loading="lazy"`** | Defer loading images below the fold | Any image not visible on initial load |
| **`decoding="async"`** | Non-blocking image decode | All images (no downside) |
| **Modern formats (WebP, AVIF)** | Smaller file sizes with equivalent quality | All images; use `<picture>` with format fallback |

### Responsive Typography

Typography should scale smoothly across viewports. There are three approaches:

| Approach | Technique | Pros | Cons |
|----------|-----------|------|------|
| **Fixed scale + media queries** | Change `font-size` at each breakpoint | Simple, predictable | Jumps between breakpoints; many rules to maintain |
| **Viewport units** | `font-size: 4vw` | Scales continuously | Too small on phones, too large on desktops; breaks zoom |
| **Fluid type (clamp)** | `font-size: clamp(min, preferred, max)` | Smooth scaling within bounds; respects zoom | Slightly more complex syntax |

**The recommended approach -- `clamp()`:**

```css
/* Fluid type scale */
:root {
  --text-xs: clamp(0.75rem, 0.7rem + 0.25vw, 0.875rem);
  --text-sm: clamp(0.875rem, 0.8rem + 0.35vw, 1rem);
  --text-base: clamp(1rem, 0.9rem + 0.5vw, 1.125rem);
  --text-lg: clamp(1.125rem, 1rem + 0.6vw, 1.25rem);
  --text-xl: clamp(1.25rem, 1rem + 1.25vw, 1.75rem);
  --text-2xl: clamp(1.5rem, 1rem + 2.5vw, 2.5rem);
  --text-3xl: clamp(1.875rem, 1rem + 4vw, 3.5rem);
}

h1 { font-size: var(--text-3xl); }
h2 { font-size: var(--text-2xl); }
h3 { font-size: var(--text-xl); }
p  { font-size: var(--text-base); }
```

`clamp(min, preferred, max)` ensures that text never goes below the minimum (legible on
small screens) or above the maximum (not absurdly large on ultrawide monitors), while scaling
fluidly in between. It works with browser zoom (unlike pure viewport units), making it
the accessibility-friendly choice.

---

## Touch vs Pointer Input

### Touch Target Sizing

Touch targets must be large enough for users to activate reliably with a finger. The
industry standards:

| Standard | Minimum Size | Recommended Size | Source |
|----------|-------------|-----------------|--------|
| **WCAG 2.2 (AAA)** | 44 x 44 CSS pixels | -- | W3C |
| **Apple HIG** | 44 x 44 points | -- | Apple |
| **Material Design** | 48 x 48 dp | 56 x 56 dp for primary actions | Google |
| **Microsoft Fluent** | 40 x 40 px | 48 x 48 px recommended | Microsoft |

**Common mistakes:**

- Icon buttons with a visible 24px icon but no padding extending the tap area. The **visible**
  element can be small; the **tappable** area must be large.
- Inline text links in body content. These are fine for mouse users but difficult for touch.
  Consider adding padding or using a larger link format on touch devices.
- Close buttons on modals and toasts placed in tight corners. The `X` icon may be 16px, but
  the tap target should be at least 44x44px.

```css
/* Touch target that is larger than the visible icon */
.icon-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 44px;   /* minimum touch target */
  height: 44px;
  padding: 10px; /* pads the 24px icon to 44px */
  border-radius: 50%;
  background: transparent;
  border: none;
  cursor: pointer;
  -webkit-tap-highlight-color: transparent;
}

.icon-button__icon {
  width: 24px;  /* visible icon size */
  height: 24px;
}
```

### Gesture Design

Gestures extend navigation beyond tap targets. Common gesture patterns:

| Gesture | Action | Standard Use | Discoverability |
|---------|--------|-------------|-----------------|
| **Tap** | Primary action | Select, navigate, toggle | High (visible target) |
| **Double-tap** | Secondary action | Zoom, like (Instagram) | Medium |
| **Long press** | Context menu | Copy, share, delete options | Low (no visual cue) |
| **Swipe horizontal** | Page/tab navigation, reveal actions | Tab switching, delete/archive | Medium (requires hint) |
| **Swipe vertical** | Scroll, pull-to-refresh | Content scrolling | High (natural) |
| **Pinch** | Zoom | Maps, images, documents | Medium |
| **Drag** | Move, reorder | Rearranging items, sliders | Low (requires handle cue) |

**Gesture design principles:**
1. **Never rely on gestures alone.** Every gesture-accessible action must have a visible
   button alternative.
2. **Use standard gestures for standard actions.** Swipe-to-delete, pull-to-refresh, and
   pinch-to-zoom are established conventions. Do not repurpose them.
3. **Provide visual hints for non-obvious gestures.** A slight peek of the action behind a
   swipeable row hints at the swipe gesture.
4. **Handle gesture conflicts.** Horizontal swipe on a vertically scrolling list can conflict.
   Use directional lock (determine primary axis from the first few pixels of motion).

### Pointer Media Queries

CSS pointer media queries let you adapt interfaces based on the user's primary input
mechanism:

```css
/* Coarse pointer (touch devices) -- larger targets, more spacing */
@media (pointer: coarse) {
  .button {
    min-height: 48px;
    padding: 12px 24px;
  }

  .list-item {
    padding: 16px;
  }

  .link {
    padding: 8px 0;
  }
}

/* Fine pointer (mouse/trackpad) -- tighter spacing, hover states */
@media (pointer: fine) {
  .button {
    min-height: 36px;
    padding: 8px 16px;
  }

  .list-item {
    padding: 8px 16px;
  }

  .list-item:hover {
    background: var(--color-surface-hover);
  }
}

/* Hover capability detection */
@media (hover: hover) {
  /* Only add hover effects when the device supports hover */
  .card:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    transform: translateY(-2px);
  }
}

@media (hover: none) {
  /* Touch devices: use active state instead */
  .card:active {
    transform: scale(0.98);
  }
}
```

---

## Progressive Enhancement

Progressive enhancement is the principle that every user should get a functional experience,
and users with more capable browsers/devices/connections get an enhanced experience.

```mermaid
flowchart BT
    L1["Core Content<br/>Semantic HTML, text, images<br/>Works in any browser"]
    L2["Layout & Presentation<br/>CSS Grid, Flexbox, custom fonts<br/>Modern browsers"]
    L3["Interaction & Enhancement<br/>JavaScript, animations, transitions<br/>Capable devices"]
    L4["Performance Features<br/>Service Workers, prefetching, caching<br/>Optimal experience"]

    L1 --> L2 --> L3 --> L4

    style L1 fill:#98c379,stroke:#333,color:#fff,font-weight:bold
    style L2 fill:#afd49a,stroke:#333,color:#333
    style L3 fill:#c8e6c9,stroke:#333,color:#333
    style L4 fill:#e8f5e9,stroke:#333,color:#333
```

**Progressive enhancement in practice:**

| Layer | Technique | Example |
|-------|-----------|---------|
| **HTML** | Semantic structure works without CSS or JS | Navigation is an `<nav>` with `<a>` links; forms use native `<form>` + `<input>` |
| **CSS** | Use `@supports` for advanced features | `@supports (container-type: inline-size)` for container queries; fallback to media queries |
| **JavaScript** | Enhance HTML with JS, not replace it | Links navigate with `<a href>`; JS adds client-side routing on top |
| **Images** | `<picture>` with format fallback | AVIF > WebP > JPEG fallback chain |
| **Motion** | Respect reduced motion | Full animations by default; `prefers-reduced-motion` provides gentle alternative |

```css
/* @supports progressive enhancement */

/* Base: works everywhere */
.grid {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
}

/* Enhancement: CSS Grid if supported */
@supports (display: grid) {
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  }
}

/* Enhancement: container queries if supported */
@supports (container-type: inline-size) {
  .card-wrapper {
    container-type: inline-size;
  }

  @container (min-width: 400px) {
    .card {
      flex-direction: row;
    }
  }
}

/* Enhancement: subgrid if supported */
@supports (grid-template-rows: subgrid) {
  .card-grid .card {
    display: grid;
    grid-template-rows: subgrid;
    grid-row: span 3;
  }
}
```

---

## Key Takeaways

1. **Choose your navigation model before your navigation UI.** Hierarchical, flat,
   hub-and-spoke, and matrix models solve different structural problems. The model determines
   what UI patterns are possible.

2. **Bottom navigation owns mobile.** It lives in the thumb zone, supports 3--5 tabs, and
   should always include text labels alongside icons. Hide it only during immersive
   experiences.

3. **Search is a first-class navigation channel**, not a fallback. Half of users are
   search-dominant. Invest in fast, forgiving, suggestion-rich search experiences.

4. **Command palettes are the power user's fast lane.** Cmd+K combines navigation, search,
   and actions. Every feature-rich web application should offer one.

5. **Start mobile-first.** Write CSS for the smallest viewport first, then enhance with
   `min-width` media queries. This produces smaller, faster CSS and forces content
   prioritization.

6. **Set breakpoints where your content breaks**, not at device boundaries. Content-driven
   breakpoints are more resilient than device-specific ones.

7. **Container queries are the future of component-level responsive design.** They let
   components adapt to their container width, making them truly reusable across different
   layout contexts.

8. **Touch targets must be at least 44x44 CSS pixels.** The visible element can be smaller;
   the tappable area cannot. Use padding to extend tap areas beyond visible boundaries.

9. **Progressive enhancement ensures universal access.** Build core functionality in semantic
   HTML, layer on CSS layout and styling, then enhance with JavaScript interaction. Each layer
   is additive; no layer is required for the previous one to function.

10. **URLs are a navigation tool.** Reflect UI state in URLs so that bookmarking, sharing,
    back/forward navigation, and direct linking all work correctly. Human-readable,
    hierarchical URL structures improve both usability and SEO.

---

## References

- Nielsen Norman Group -- "Navigation: You Are Here."
  [https://www.nngroup.com/articles/navigation-you-are-here/](https://www.nngroup.com/articles/navigation-you-are-here/)

- Google -- "Speed Matters: How Mobile Page Speed Impacts Publisher Revenue."
  [https://www.thinkwithgoogle.com/marketing-strategies/app-and-mobile/mobile-page-speed-new-industry-benchmarks/](https://www.thinkwithgoogle.com/marketing-strategies/app-and-mobile/mobile-page-speed-new-industry-benchmarks/)

- Apple Human Interface Guidelines -- Navigation.
  [https://developer.apple.com/design/human-interface-guidelines/navigation](https://developer.apple.com/design/human-interface-guidelines/navigation)

- Material Design 3 -- Navigation.
  [https://m3.material.io/components/navigation-bar/overview](https://m3.material.io/components/navigation-bar/overview)

- MDN Web Docs -- Container Queries.
  [https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries)

- MDN Web Docs -- Responsive Images.
  [https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images](https://developer.mozilla.org/en-US/docs/Learn/HTML/Multimedia_and_embedding/Responsive_images)

- Web.dev -- Responsive Web Design Basics.
  [https://web.dev/responsive-web-design-basics/](https://web.dev/responsive-web-design-basics/)

- WCAG 2.2 -- Target Size (Enhanced).
  [https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html](https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced.html)

- Scott Hurff -- "How to Design for Thumbs in the Era of Huge Screens."
  [https://scotthurff.com/posts/how-to-design-for-thumbs-in-the-era-of-huge-screens/](https://scotthurff.com/posts/how-to-design-for-thumbs-in-the-era-of-huge-screens/)

- Luke Wroblewski -- *Mobile First.* A Book Apart, 2011.
  [https://abookapart.com/products/mobile-first](https://abookapart.com/products/mobile-first)

- Ethan Marcotte -- *Responsive Web Design.* A Book Apart, 2011.
  [https://abookapart.com/products/responsive-web-design](https://abookapart.com/products/responsive-web-design)

- CSS-Tricks -- "A Complete Guide to CSS Container Queries."
  [https://css-tricks.com/css-container-queries/](https://css-tricks.com/css-container-queries/)

- Utopia -- Fluid Type Scale Calculator.
  [https://utopia.fyi/type/calculator/](https://utopia.fyi/type/calculator/)

- WAI-ARIA Authoring Practices -- Tabs Pattern.
  [https://www.w3.org/WAI/ARIA/apg/patterns/tabs/](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)
