# Common UI Patterns

> **TL;DR**
>
> This page catalogs the recurring interface patterns that appear in virtually every
> application: forms, navigation, data display, modals and overlays, search, notifications,
> content loading, and selection controls. For each pattern, you will learn when to use it,
> the accessibility requirements, the implementation trade-offs, and the common pitfalls.
> These are not theoretical concepts -- they are the building blocks you will assemble
> hundreds of times throughout your career. Knowing the established patterns and their
> trade-offs prevents you from reinventing the wheel (badly).

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [Form Design Patterns](#form-design-patterns)
  - [Input Types and When to Use Them](#input-types-and-when-to-use-them)
  - [Labels and Helper Text](#labels-and-helper-text)
  - [Validation Strategies](#validation-strategies)
  - [Error Messages](#error-messages)
  - [Multi-Step Forms](#multi-step-forms)
  - [Autofill and Browser Integration](#autofill-and-browser-integration)
  - [Progressive Forms](#progressive-forms)
- [Navigation Patterns](#navigation-patterns)
  - [Top Navigation](#top-navigation)
  - [Side Navigation](#side-navigation)
  - [Bottom Navigation (Mobile)](#bottom-navigation-mobile)
  - [Breadcrumbs](#breadcrumbs)
  - [Tabs](#tabs)
  - [Mega Menus](#mega-menus)
  - [Command Palettes](#command-palettes)
- [Data Display Patterns](#data-display-patterns)
  - [Tables](#tables)
  - [Cards](#cards)
  - [Lists](#lists)
  - [Data Grids](#data-grids)
  - [Pagination vs Infinite Scroll vs Virtual Scrolling](#pagination-vs-infinite-scroll-vs-virtual-scrolling)
  - [Empty States](#empty-states)
  - [Loading Skeletons](#loading-skeletons)
- [Modals and Overlays](#modals-and-overlays)
  - [Modals and Dialogs](#modals-and-dialogs)
  - [Drawers (Slide-Over Panels)](#drawers-slide-over-panels)
  - [Popovers and Tooltips](#popovers-and-tooltips)
  - [Toast Notifications](#toast-notifications)
  - [Focus Trapping](#focus-trapping)
  - [When NOT to Use Modals](#when-not-to-use-modals)
- [Search Patterns](#search-patterns)
  - [Search Bars](#search-bars)
  - [Autocomplete](#autocomplete)
  - [Faceted Search and Filters](#faceted-search-and-filters)
  - [Recent Searches](#recent-searches)
  - [Search Result Highlighting](#search-result-highlighting)
- [Notification Patterns](#notification-patterns)
  - [Toast Notifications](#toast-notifications-1)
  - [Badges](#badges)
  - [Banners](#banners)
  - [Alert Dialogs](#alert-dialogs)
  - [Notification Centers](#notification-centers)
  - [Push Notifications](#push-notifications)
- [Content Loading Patterns](#content-loading-patterns)
  - [Skeleton Screens](#skeleton-screens)
  - [Spinners](#spinners)
  - [Progress Bars](#progress-bars)
  - [Optimistic UI](#optimistic-ui)
  - [Stale-While-Revalidate](#stale-while-revalidate)
- [Selection Patterns](#selection-patterns)
  - [Checkboxes and Radio Buttons](#checkboxes-and-radio-buttons)
  - [Toggles (Switches)](#toggles-switches)
  - [Dropdowns and Select Menus](#dropdowns-and-select-menus)
  - [Multi-Select and Chips/Tags](#multi-select-and-chipstags)
  - [Color Pickers](#color-pickers)
  - [Date Pickers](#date-pickers)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Every application, regardless of domain, uses the same fundamental patterns: users fill out
forms, navigate between sections, view data in tables or cards, interact with modals,
search for content, receive notifications, wait for things to load, and make selections.

The difference between a competent interface and a frustrating one often comes down to the
details of these patterns. Does the form validate inline or on submit? Does the table
paginate or infinite scroll? Does the modal trap focus correctly? Does the search show
results as you type?

These are not original design problems. They have been solved thousands of times, and a
body of best practices has emerged. Learning these patterns -- and more importantly, learning
*when* to use each variant -- saves you from rediscovering known pitfalls and gives your
users an interface that behaves the way they expect.

---

## Form Design Patterns

Forms are the primary mechanism for collecting user input. They are also the most common
source of user frustration when implemented poorly.

### Input Types and When to Use Them

HTML provides a rich set of input types that trigger platform-appropriate keyboards,
validation, and autofill behavior. Using the correct type is a zero-cost accessibility and
UX improvement.

| Input Type | Use Case | Mobile Keyboard | Built-in Validation |
|-----------|----------|-----------------|---------------------|
| `text` | General single-line text | Standard | None |
| `email` | Email addresses | Keyboard with @ and . | Email format |
| `password` | Passwords | Standard (masked) | None |
| `tel` | Phone numbers | Numeric keypad | None (format varies) |
| `url` | URLs | Keyboard with / and .com | URL format |
| `number` | Numeric values | Numeric keypad | Min, max, step |
| `search` | Search queries | Standard with clear button | None |
| `date` | Date selection | Native date picker | Date format |
| `time` | Time selection | Native time picker | Time format |
| `datetime-local` | Date and time | Native picker | Datetime format |
| `range` | Numeric range (slider) | N/A | Min, max, step |
| `color` | Color selection | Native color picker | Hex format |
| `file` | File upload | System file picker | Accept attribute filtering |
| `textarea` | Multi-line text | Standard | None |

### Labels and Helper Text

Every input must have a visible label. This is not a suggestion -- it is an accessibility
requirement (WCAG 2.1 Success Criterion 1.3.1).

```mermaid
flowchart TD
    subgraph "Correct Label Patterns"
        direction TB
        A["<label> with 'for' attribute<br/>matching input 'id'"]
        B["<label> wrapping the input<br/>(implicit association)"]
        C["aria-labelledby pointing<br/>to visible text element"]
    end

    subgraph "Incorrect Patterns"
        direction TB
        D["Placeholder as only label<br/>(disappears on focus)"]
        E["Label visually present<br/>but not programmatically<br/>associated"]
        F["No label at all<br/>(icon-only input)"]
    end

    style A fill:#98d8c8,stroke:#333,color:#333
    style B fill:#98d8c8,stroke:#333,color:#333
    style C fill:#98d8c8,stroke:#333,color:#333
    style D fill:#e06c75,stroke:#333,color:#fff
    style E fill:#e06c75,stroke:#333,color:#fff
    style F fill:#e06c75,stroke:#333,color:#fff
```

**Helper text** appears below the input and provides additional context: format
requirements, character limits, or examples. Helper text should use `aria-describedby` to
associate it with the input for screen readers.

```html
<div class="form-field">
  <label for="username">Username</label>
  <input
    id="username"
    type="text"
    aria-describedby="username-help username-error"
    aria-invalid="false"
  />
  <p id="username-help" class="helper-text">
    3-20 characters, letters and numbers only
  </p>
  <p id="username-error" class="error-text" role="alert" hidden>
    Username must be at least 3 characters
  </p>
</div>
```

### Validation Strategies

There are three primary validation strategies, each with distinct trade-offs.

```mermaid
flowchart LR
    subgraph "Inline (On Blur)"
        IB["User leaves field"] --> IV["Validate immediately"]
        IV --> IE["Show error below field"]
    end

    subgraph "On Submit"
        OS["User clicks Submit"] --> OV["Validate all fields"]
        OV --> OE["Show error summary<br/>+ inline errors"]
    end

    subgraph "Real-Time (On Change)"
        RT["User types"] --> RV["Validate on<br/>every keystroke"]
        RV --> RE["Show/hide error<br/>in real time"]
    end

    style IB fill:#98d8c8,stroke:#333,color:#333
    style IV fill:#98d8c8,stroke:#333,color:#333
    style IE fill:#98d8c8,stroke:#333,color:#333
    style OS fill:#7cc4f5,stroke:#333,color:#fff
    style OV fill:#7cc4f5,stroke:#333,color:#fff
    style OE fill:#7cc4f5,stroke:#333,color:#fff
    style RT fill:#f7dc6f,stroke:#333,color:#333
    style RV fill:#f7dc6f,stroke:#333,color:#333
    style RE fill:#f7dc6f,stroke:#333,color:#333
```

| Strategy | Pros | Cons | Best For |
|----------|------|------|----------|
| **Inline (on blur)** | Immediate feedback; errors corrected before submission; does not interrupt typing | Can feel aggressive for optional fields; may confuse if validation runs before user finishes | Required fields, format validation |
| **On submit** | Non-intrusive while filling; validates all at once | Delayed feedback; user may need to scroll back to find errors | Short forms, forms with cross-field validation |
| **Real-time (on change)** | Instant feedback; great for password strength | Can be annoying for partially entered values; performance cost | Password creation, character counters |
| **Hybrid** | Validate on blur for first error, then real-time until corrected | More complex to implement | Most production forms (recommended) |

The **recommended hybrid approach**: Do not show errors until the user has interacted with
a field (blur). Once an error is shown, validate in real-time so the user sees the error
disappear the moment they correct it.

### Error Messages

Good error messages are specific, actionable, and placed near the problem.

| Bad Error Message | Good Error Message | Why |
|---|---|---|
| "Invalid input" | "Email must include an @ symbol" | Specific about what is wrong |
| "Error" | "Password must be at least 8 characters" | Tells the user what to do |
| "Field required" | "Please enter your first name" | Identifies which field and uses polite language |
| "Format error" | "Phone number must be 10 digits (e.g., 555-123-4567)" | Provides an example of the correct format |

Accessibility requirements for error messages:

- Use `aria-invalid="true"` on the input when in error state
- Use `role="alert"` or `aria-live="assertive"` on the error message container so screen
  readers announce it
- Associate the error message with the input using `aria-describedby`
- Do not use color alone to indicate errors (add an icon or text)

### Multi-Step Forms

Multi-step forms (wizards) break a long form into manageable chunks. They reduce cognitive
load but introduce navigation complexity.

```mermaid
flowchart LR
    S1["Step 1<br/>Personal Info"] --> S2["Step 2<br/>Address"]
    S2 --> S3["Step 3<br/>Payment"]
    S3 --> S4["Step 4<br/>Review & Submit"]

    style S1 fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style S2 fill:#7cc4f5,stroke:#333,color:#fff
    style S3 fill:#7cc4f5,stroke:#333,color:#fff
    style S4 fill:#98d8c8,stroke:#333,color:#333
```

Best practices for multi-step forms:

1. **Show a progress indicator** -- stepper, progress bar, or "Step 2 of 4" text
2. **Allow backward navigation** -- users should be able to go back and edit previous steps
3. **Validate per step** -- do not let users proceed with invalid data
4. **Persist data** -- if the user refreshes, do not lose their input (use sessionStorage
   or server-side state)
5. **Summarize before submission** -- show a review step with all entered data
6. **Keep steps balanced** -- each step should take roughly the same amount of effort

### Autofill and Browser Integration

Browsers can autofill forms using stored user data, but only if the HTML is structured
correctly. Use the `autocomplete` attribute to guide autofill behavior.

| Attribute Value | Purpose |
|----------------|---------|
| `name` | Full name |
| `given-name` | First name |
| `family-name` | Last name |
| `email` | Email address |
| `tel` | Phone number |
| `street-address` | Street address |
| `address-level2` | City |
| `address-level1` | State/province |
| `postal-code` | Zip/postal code |
| `country` | Country |
| `cc-number` | Credit card number |
| `cc-exp` | Credit card expiry |
| `cc-csc` | Credit card security code |
| `new-password` | New password (triggers password generator) |
| `current-password` | Existing password (triggers password manager) |

### Progressive Forms

Progressive forms reveal fields incrementally based on previous answers. This reduces
initial visual complexity and can improve completion rates.

```mermaid
flowchart TD
    Q1["What type of account?"] -->|Personal| P1["Name + Email"]
    Q1 -->|Business| B1["Company Name +<br/>Tax ID + Email"]
    P1 --> Q2["How did you hear about us?"]
    B1 --> Q3["Company size?"]
    Q3 -->|"< 10"| S1["Self-serve plan options"]
    Q3 -->|"10+"| S2["Enterprise contact form"]

    style Q1 fill:#61afef,stroke:#333,color:#fff
    style P1 fill:#7cc4f5,stroke:#333,color:#fff
    style B1 fill:#7cc4f5,stroke:#333,color:#fff
    style Q2 fill:#98d8c8,stroke:#333,color:#333
    style Q3 fill:#98d8c8,stroke:#333,color:#333
    style S1 fill:#f7dc6f,stroke:#333,color:#333
    style S2 fill:#f7dc6f,stroke:#333,color:#333
```

Progressive forms work well for signup flows, onboarding questionnaires, and configuration
wizards where the next question depends on the previous answer.

---

## Navigation Patterns

Navigation is the skeleton of an application. It defines how users understand the
structure and move between sections.

### Top Navigation

The horizontal navigation bar is the most common pattern for marketing sites and simple
applications.

| Aspect | Recommendation |
|--------|---------------|
| **Max items** | 5-7 primary items (Hick's Law) |
| **Responsive behavior** | Collapse to hamburger menu below tablet breakpoint |
| **Active state** | Visually distinct (underline, background color, bold text) |
| **Accessibility** | Use `<nav>` element with `aria-label="Main navigation"` |
| **Dropdown behavior** | Open on click (not hover) for accessibility and mobile |

### Side Navigation

Vertical navigation in a sidebar is the standard for complex applications (dashboards,
admin panels, SaaS products).

| Aspect | Recommendation |
|--------|---------------|
| **Width** | 240-280px expanded; 56-64px collapsed (icon only) |
| **Hierarchy** | Support nested items with collapsible sections |
| **Active state** | Highlight current item and its parent section |
| **Responsive** | Overlay on mobile, persistent on desktop |
| **Collapse** | Allow users to collapse to icon-only mode to reclaim space |
| **Accessibility** | `<nav aria-label="Sidebar navigation">` with `aria-expanded` on collapsible sections |

```mermaid
flowchart LR
    subgraph "Desktop: Persistent Sidebar"
        direction TB
        SIDE["Sidebar (240px)<br/>Always visible"]
        MAIN["Main Content<br/>Fills remaining width"]
    end

    subgraph "Mobile: Overlay Sidebar"
        direction TB
        HAMBURGER["Hamburger button<br/>triggers overlay"]
        OVERLAY["Sidebar overlays<br/>content with backdrop"]
    end

    style SIDE fill:#61afef,stroke:#333,color:#fff
    style MAIN fill:#7cc4f5,stroke:#333,color:#fff
    style HAMBURGER fill:#98d8c8,stroke:#333,color:#333
    style OVERLAY fill:#f7dc6f,stroke:#333,color:#333
```

### Bottom Navigation (Mobile)

Bottom navigation bars place 3-5 primary destinations at the bottom of the screen, within
thumb reach. This is the standard mobile navigation pattern for apps with 3-5 top-level
sections.

| Aspect | Recommendation |
|--------|---------------|
| **Max items** | 3-5 (more than 5 becomes cramped) |
| **Icons** | Required; labels are strongly recommended |
| **Active state** | Filled icon + accent color + label |
| **Scrolling behavior** | Hide on scroll down, show on scroll up (optional) |
| **Accessibility** | `role="navigation"`, each item is a link or button |

### Breadcrumbs

Breadcrumbs show the user's location within a hierarchical structure and provide upward
navigation. They are essential for e-commerce, documentation sites, and any deep hierarchy.

```
Home > Products > Electronics > Headphones > Sony WH-1000XM5
```

- Use `<nav aria-label="Breadcrumb">` with an `<ol>` inside
- The current page should be the last item, with `aria-current="page"`
- Use a separator character (>, /, or a chevron icon) between items
- Do not make the current page a link
- On mobile, consider showing only "< Back to [parent]" instead of the full breadcrumb

### Tabs

Tabs organize content into panels, showing one panel at a time. They are appropriate when
the content sections are at the same level of hierarchy and users do not need to compare
across tabs.

```mermaid
flowchart TD
    subgraph "When to Use Tabs"
        T1["Parallel content sections<br/>(e.g., Overview / Specs / Reviews)"]
        T2["Settings categories<br/>(e.g., Profile / Security / Billing)"]
        T3["Code examples in<br/>different languages"]
    end

    subgraph "When NOT to Use Tabs"
        N1["Sequential content<br/>(use stepper instead)"]
        N2["Users need to see<br/>multiple sections<br/>(use accordion)"]
        N3["More than 6-8 tabs<br/>(use sidebar nav)"]
    end

    style T1 fill:#98d8c8,stroke:#333,color:#333
    style T2 fill:#98d8c8,stroke:#333,color:#333
    style T3 fill:#98d8c8,stroke:#333,color:#333
    style N1 fill:#e06c75,stroke:#333,color:#fff
    style N2 fill:#e06c75,stroke:#333,color:#fff
    style N3 fill:#e06c75,stroke:#333,color:#fff
```

Accessibility requirements for tabs:

- Tab list: `role="tablist"`
- Each tab: `role="tab"`, `aria-selected="true/false"`, `aria-controls="panel-id"`
- Each panel: `role="tabpanel"`, `aria-labelledby="tab-id"`
- Keyboard: Arrow keys move between tabs, Enter/Space activates a tab
- Focus management: Tabbing from the tab list moves focus into the active panel

### Mega Menus

Mega menus are large dropdown panels that display multiple columns of navigation options.
They are common on e-commerce sites and enterprise applications with large information
architectures.

| Aspect | Recommendation |
|--------|---------------|
| **Trigger** | Click on desktop, tap on mobile (never hover-only) |
| **Layout** | Multi-column grid with category headings |
| **Content** | Navigation links, featured items, promotional images |
| **Dismiss** | Click outside, Escape key, or explicit close button |
| **Mobile adaptation** | Full-screen overlay with back navigation |
| **Accessibility** | `aria-expanded` on trigger, focus management within menu |

### Command Palettes

Command palettes (Cmd+K / Ctrl+K) provide keyboard-driven search across navigation,
actions, and content. They have become a standard pattern in developer tools and
productivity apps (VS Code, GitHub, Slack, Linear, Notion, Figma).

```mermaid
flowchart TD
    TRIGGER["User presses<br/>Cmd+K / Ctrl+K"] --> OPEN["Palette opens<br/>with empty input"]
    OPEN --> TYPE["User types query"]
    TYPE --> RESULTS["Results appear<br/>categorized:<br/>- Pages<br/>- Actions<br/>- Recent<br/>- Settings"]
    RESULTS --> SELECT["User selects with<br/>arrow keys + Enter<br/>or clicks"]
    SELECT --> EXECUTE["Action executed<br/>or page navigated"]

    style TRIGGER fill:#61afef,stroke:#333,color:#fff
    style OPEN fill:#7cc4f5,stroke:#333,color:#fff
    style TYPE fill:#7cc4f5,stroke:#333,color:#fff
    style RESULTS fill:#98d8c8,stroke:#333,color:#333
    style SELECT fill:#98d8c8,stroke:#333,color:#333
    style EXECUTE fill:#f7dc6f,stroke:#333,color:#333
```

Implementation considerations:

- **Fuzzy matching** -- users expect typo tolerance (use libraries like Fuse.js or uFuzzy)
- **Categorized results** -- group by type (Pages, Actions, Settings, Recent)
- **Keyboard navigation** -- arrow keys to move, Enter to select, Escape to close
- **Recent items** -- show recently accessed items when the palette opens with an empty query
- **Keyboard shortcuts** -- show shortcut hints next to actions (e.g., "New File  Ctrl+N")
- **Extensibility** -- allow plugins or modules to register their own commands

---

## Data Display Patterns

How you present data determines whether users can find, understand, and act on information
efficiently.

### Tables

Tables are the correct pattern for displaying structured, comparable data with multiple
attributes per item.

| Feature | Implementation Notes |
|---------|---------------------|
| **Sortable columns** | Click column header to sort; show sort direction with arrow icon; `aria-sort="ascending/descending"` |
| **Resizable columns** | Drag handle on column border; persist widths in localStorage |
| **Sticky header** | `position: sticky; top: 0` on `<thead>` |
| **Sticky first column** | `position: sticky; left: 0` with z-index for horizontal scroll |
| **Row selection** | Checkbox column; Shift+click for range selection |
| **Row actions** | Actions column with icon buttons or overflow menu |
| **Responsive** | Horizontal scroll on mobile; or card layout transformation |
| **Accessibility** | Use semantic `<table>`, `<thead>`, `<th scope="col">`, `<tbody>`, `<tr>`, `<td>` |

### Cards

Cards are self-contained content containers. They work well for browsing and scanning
collections of items that are not directly comparable.

| Use Cards When | Use Tables When |
|---------------|-----------------|
| Items have different structures | Items have uniform attributes |
| Visual content (images) is important | Text/numeric data dominates |
| Browsing/exploring behavior | Comparing/analyzing behavior |
| Grid or masonry layout is desired | Rows and columns are natural |
| Mobile-first responsive needed | Desktop-primary with dense data |

### Lists

Lists present items in a vertical stack. They sit between cards and tables in terms of
density and are appropriate for homogeneous items that do not need columnar comparison.

Common list variants:

- **Simple list** -- text only, one line per item
- **Two-line list** -- primary text + secondary text
- **Three-line list** -- primary text + secondary text + tertiary text
- **Interactive list** -- clickable items that navigate or expand
- **Grouped list** -- items organized under section headers

### Data Grids

Data grids are spreadsheet-like components for power users who need to view, edit, sort,
filter, and aggregate large datasets. They differ from tables in that they support inline
editing, cell selection, copy/paste, and column/row pinning.

| Feature | Basic Table | Data Grid |
|---------|-------------|-----------|
| Sorting | Column click | Multi-column sort |
| Filtering | External controls | Inline column filters |
| Editing | Navigate to detail view | Inline cell editing |
| Selection | Row checkboxes | Cell, row, and range selection |
| Virtualization | Typically not | Required for performance |
| Copy/paste | Not supported | Spreadsheet-like |
| Column pinning | Sticky first column | Pin any column left/right |
| Export | Custom implementation | Built-in CSV/Excel export |

Popular data grid libraries: AG Grid, TanStack Table, Handsontable, React Data Grid.

### Pagination vs Infinite Scroll vs Virtual Scrolling

```mermaid
flowchart TD
    Q["How much data?<br/>What is the use case?"]

    Q -->|"< 100 items"| NONE["No pagination needed<br/>Render all items"]
    Q -->|"100-1000 items<br/>users browse linearly"| IS["Infinite Scroll<br/>Load more on scroll"]
    Q -->|"100-1000 items<br/>users jump around"| PG["Pagination<br/>Numbered pages"]
    Q -->|"1000+ items"| VS["Virtual Scrolling<br/>Only render visible rows"]

    style Q fill:#61afef,stroke:#333,color:#fff,font-weight:bold
    style NONE fill:#98d8c8,stroke:#333,color:#333
    style IS fill:#7cc4f5,stroke:#333,color:#fff
    style PG fill:#f7dc6f,stroke:#333,color:#333
    style VS fill:#e06c75,stroke:#333,color:#fff
```

| Approach | Pros | Cons | Best For |
|----------|------|------|----------|
| **Pagination** | Predictable; shareable URLs; lightweight | Requires page navigation; breaks flow | Search results, admin tables, documentation |
| **Infinite scroll** | Seamless browsing; engagement-maximizing | No footer access; hard to bookmark; memory leaks | Social feeds, image galleries, news feeds |
| **Virtual scrolling** | Handles massive datasets; constant memory | Complex implementation; scroll position issues | Data grids, long lists (1000+ items), IDE file trees |
| **Load more button** | User-controlled; simpler than infinite scroll | Extra click required | Product listings, comment threads |

### Empty States

Empty states occur when there is no data to display. They are an opportunity to guide users
rather than showing a blank screen or a confusing "No results" message.

Types of empty states:

| Type | Example | Content Strategy |
|------|---------|-----------------|
| **First-use** | New user with no projects | Welcome message + primary action CTA ("Create your first project") |
| **No results** | Search with no matches | Suggest alternative queries, check spelling, broaden filters |
| **Error** | Failed to load data | Explain what happened + retry button |
| **Completed** | All tasks done | Celebratory message + suggestion for next action |
| **Permission** | Content requires upgrade | Explain what they would see + upgrade CTA |

### Loading Skeletons

Skeleton screens show a placeholder layout that mimics the shape of the actual content
before it loads. They are preferred over spinners for content-heavy pages because they
reduce perceived loading time and prevent layout shift.

```
// Instead of a spinner:
[    Loading...    ]

// Use a skeleton that matches the content layout:
[████████████████████]   ← heading placeholder
[██████████ ]            ← subtitle placeholder
[                    ]
[████████████████████]   ← paragraph line 1
[████████████████ ]      ← paragraph line 2
[████████████████████]   ← paragraph line 3
```

Implementation tips:

- Match the skeleton shape to the actual content dimensions
- Use a subtle animation (pulse or shimmer) to indicate loading
- Transition smoothly from skeleton to real content (avoid flash)
- Do not show skeletons for content that loads in under 200ms (use a delay)

---

## Modals and Overlays

Overlays are UI elements that appear on top of the main content, demanding or requesting
the user's attention.

### Modals and Dialogs

Modals are the most common overlay pattern. They dim the background, center a panel on
screen, and require the user to interact before returning to the main content.

```mermaid
flowchart TD
    subgraph "Modal Anatomy"
        BACKDROP["Backdrop<br/>(semi-transparent overlay)"]
        CONTAINER["Modal Container<br/>(centered panel)"]
        HEADER["Header<br/>(title + close button)"]
        BODY["Body<br/>(content area)"]
        FOOTER["Footer<br/>(action buttons)"]

        BACKDROP --> CONTAINER
        CONTAINER --> HEADER
        CONTAINER --> BODY
        CONTAINER --> FOOTER
    end

    style BACKDROP fill:#61afef,stroke:#333,color:#fff
    style CONTAINER fill:#7cc4f5,stroke:#333,color:#fff
    style HEADER fill:#98d8c8,stroke:#333,color:#333
    style BODY fill:#98d8c8,stroke:#333,color:#333
    style FOOTER fill:#98d8c8,stroke:#333,color:#333
```

Accessibility requirements:

| Requirement | Implementation |
|-------------|---------------|
| Focus trap | Focus must cycle within the modal; Tab from last element goes to first |
| Initial focus | Move focus to the first interactive element (or the close button) |
| Return focus | When modal closes, return focus to the element that opened it |
| Escape key | Close the modal on Escape key press |
| ARIA attributes | `role="dialog"`, `aria-modal="true"`, `aria-labelledby` pointing to title |
| Background scroll | Prevent body scrolling while modal is open (`overflow: hidden` on body) |
| Screen reader | Announce modal content when opened |

### Drawers (Slide-Over Panels)

Drawers slide in from an edge of the screen (typically right or left). They are a good
alternative to modals for content that the user may need to reference alongside the main
content, or for forms and detail views.

| Aspect | Left Drawer | Right Drawer | Bottom Drawer |
|--------|-------------|-------------|---------------|
| **Common use** | Navigation menu | Detail panel, forms | Mobile actions, filters |
| **Width** | 240-320px | 320-480px | Full width, variable height |
| **Dismiss** | Click outside, swipe, Escape | Click outside, swipe, Escape | Swipe down, click outside |
| **Accessibility** | Same as modal (focus trap, ARIA) | Same as modal | Same as modal |

### Popovers and Tooltips

Popovers and tooltips are non-modal overlays that provide contextual information.

| Aspect | Tooltip | Popover |
|--------|---------|---------|
| **Trigger** | Hover or focus | Click |
| **Content** | Plain text (1-2 lines) | Rich content (text, links, forms) |
| **Interactive** | No (disappears on mouse leave) | Yes (persists until dismissed) |
| **Purpose** | Label or description | Supplementary information or actions |
| **ARIA** | `role="tooltip"`, `aria-describedby` | Custom role, `aria-expanded` on trigger |
| **Dismiss** | Mouse leave or blur | Click outside, Escape, or close button |

Positioning: Use a positioning library (Floating UI, formerly Popper.js) to handle
collision detection and automatic repositioning when the popover would overflow the
viewport.

### Toast Notifications

Toasts are brief, non-blocking messages that appear temporarily to confirm an action or
report status. They appear at a screen edge (typically bottom-right or top-center) and
auto-dismiss after a few seconds.

| Aspect | Recommendation |
|--------|---------------|
| **Duration** | 3-5 seconds for success; persist for errors until dismissed |
| **Position** | Consistent location (bottom-right is common) |
| **Stacking** | Stack vertically with newest on top or bottom |
| **Actions** | Optional action button (e.g., "Undo") |
| **Dismiss** | Auto-dismiss + manual close button |
| **Accessibility** | `role="status"` with `aria-live="polite"` (or `"assertive"` for errors) |
| **Animation** | Slide in from edge; fade out on dismiss |

### Focus Trapping

Focus trapping is a critical accessibility pattern for modal overlays. When a modal is open,
pressing Tab should cycle through interactive elements *within the modal only*, not escape
to the background content.

```mermaid
flowchart LR
    subgraph "Focus Trap Cycle"
        A["Close Button<br/>(first focusable)"] --> B["Form Input"]
        B --> C["Cancel Button"]
        C --> D["Submit Button<br/>(last focusable)"]
        D -->|"Tab wraps"| A
        A -->|"Shift+Tab wraps"| D
    end

    style A fill:#61afef,stroke:#333,color:#fff
    style B fill:#7cc4f5,stroke:#333,color:#fff
    style C fill:#7cc4f5,stroke:#333,color:#fff
    style D fill:#98d8c8,stroke:#333,color:#333
```

Implementation approaches:

- **focus-trap** (npm package) -- lightweight, framework-agnostic
- **React Focus Lock** -- React-specific with portal support
- **Native `inert` attribute** -- mark background content as `inert` (modern browsers)
- **Manual implementation** -- query all focusable elements, handle Tab keydown

The `inert` HTML attribute is the modern, standards-based approach. Apply `inert` to the
main content container when a modal is open, and the browser handles focus trapping, screen
reader hiding, and click blocking automatically.

### When NOT to Use Modals

Modals are overused. They interrupt the user's flow and should be reserved for situations
that truly require immediate attention.

| Situation | Instead of a Modal, Use... |
|-----------|--------------------------|
| Displaying supplementary info | Inline expansion, tooltip, or popover |
| Confirming a non-destructive action | Toast notification after the action |
| Showing a long form | Dedicated page or drawer |
| Displaying success messages | Toast or inline success state |
| Showing errors | Inline error messages |
| Content the user may need to reference | Drawer or side panel |
| Complex multi-step workflows | Dedicated page with stepper |

Use modals for: destructive action confirmation ("Delete this permanently?"), critical
system alerts, and focused tasks that benefit from isolation (composing a message, editing
a record).

---

## Search Patterns

Search is often the primary way users find content in information-rich applications.

### Search Bars

| Aspect | Recommendation |
|--------|---------------|
| **Placement** | Top of page, centered or right-aligned in header |
| **Width** | At least 300px on desktop; full width on mobile |
| **Placeholder** | "Search [content type]..." (e.g., "Search products...") |
| **Icon** | Magnifying glass icon on the left |
| **Clear button** | Show "X" button when input has text |
| **Submit behavior** | Submit on Enter; optionally show results as user types |
| **Accessibility** | `role="search"` on the containing form; `<label>` for the input |

### Autocomplete

Autocomplete shows suggestions as the user types, reducing the effort to complete a search
query.

```mermaid
flowchart TD
    TYPE["User types 'run'"] --> DEBOUNCE["Debounce<br/>(200-300ms)"]
    DEBOUNCE --> QUERY["Query API<br/>or local index"]
    QUERY --> RESULTS["Show suggestions:<br/>- running shoes<br/>- running shorts<br/>- running watch"]
    RESULTS --> SELECT["User selects<br/>with arrow keys<br/>+ Enter"]
    SELECT --> NAVIGATE["Navigate to<br/>results page"]

    style TYPE fill:#61afef,stroke:#333,color:#fff
    style DEBOUNCE fill:#7cc4f5,stroke:#333,color:#fff
    style QUERY fill:#7cc4f5,stroke:#333,color:#fff
    style RESULTS fill:#98d8c8,stroke:#333,color:#333
    style SELECT fill:#98d8c8,stroke:#333,color:#333
    style NAVIGATE fill:#f7dc6f,stroke:#333,color:#333
```

Implementation details:

- **Debounce** input to avoid excessive API calls (200-300ms is standard)
- **Minimum characters** -- require 2-3 characters before triggering suggestions
- **Keyboard navigation** -- arrow keys navigate suggestions, Enter selects, Escape closes
- **Highlight matching text** -- bold or highlight the portion of the suggestion that
  matches the query
- **ARIA** -- use `role="combobox"` with `aria-expanded`, `aria-activedescendant`, and
  `role="listbox"` on the suggestion list
- **Loading state** -- show a spinner inside the input while fetching suggestions
- **No results** -- show "No results for '[query]'" rather than an empty list

### Faceted Search and Filters

Faceted search allows users to narrow results by multiple dimensions simultaneously. It is
the standard pattern for e-commerce, job boards, and any content with structured metadata.

| Component | Purpose | Implementation |
|-----------|---------|---------------|
| **Facet panel** | Shows available filter categories | Sidebar on desktop, drawer on mobile |
| **Active filters** | Shows which filters are applied | Chips/tags above results with "X" to remove |
| **Result count** | Shows how many results match | Update in real time as filters change |
| **Clear all** | Removes all filters at once | Button above active filters |
| **URL state** | Persists filters in URL query params | Enables sharing and back-button navigation |

### Recent Searches

Showing recent and popular searches when the search input receives focus (but before the
user types) reduces friction and helps users resume interrupted searches.

- Store recent searches in localStorage (per user)
- Show the 5-8 most recent searches
- Allow clearing individual items or all history
- Optionally show trending or popular searches for new users
- Privacy consideration: never store sensitive queries (login, payment)

### Search Result Highlighting

When displaying search results, highlighting the matching terms helps users confirm that
the results are relevant and quickly find the matching content within each result.

- Bold or highlight the matching substring within result titles and snippets
- Show contextual snippets around the match, not just the full text
- Highlight all occurrences of all search terms
- Use `<mark>` element for semantic correctness and screen reader compatibility

---

## Notification Patterns

Notifications inform users about events, status changes, and required actions. The
challenge is communicating important information without overwhelming or interrupting.

### Toast Notifications

(See also: [Toast Notifications in Modals & Overlays](#toast-notifications))

Toasts are the workhorse notification pattern for confirming user-initiated actions.

```mermaid
flowchart LR
    subgraph "Toast Severity Levels"
        S["Success<br/>✓ Item saved"]
        I["Info<br/>ℹ New version available"]
        W["Warning<br/>⚠ Storage almost full"]
        E["Error<br/>✕ Failed to save"]
    end

    style S fill:#98d8c8,stroke:#333,color:#333
    style I fill:#7cc4f5,stroke:#333,color:#fff
    style W fill:#f7dc6f,stroke:#333,color:#333
    style E fill:#e06c75,stroke:#333,color:#fff
```

| Severity | Auto-dismiss | Duration | Use Case |
|----------|-------------|----------|----------|
| **Success** | Yes | 3-5 seconds | Action completed (save, delete, send) |
| **Info** | Yes | 5-7 seconds | Informational update (new feature, sync complete) |
| **Warning** | Optional | 7-10 seconds | Potential issue (storage low, expiring session) |
| **Error** | No | Until dismissed | Action failed (save error, network failure) |

### Badges

Badges are small indicators (typically numeric or dot) attached to icons or navigation
items. They signal that there is new or unread content.

| Type | Visual | Use Case |
|------|--------|----------|
| **Numeric badge** | Red circle with number (e.g., "3") | Unread messages, pending tasks |
| **Dot badge** | Small colored dot | New content available (no count) |
| **Text badge** | Label with text (e.g., "New", "Beta") | Feature status, version labels |

Accessibility: Use `aria-label` or visually hidden text to convey the badge meaning.
For example: `<span aria-label="3 unread notifications">3</span>`.

### Banners

Banners are persistent, page-level notifications that span the full width of the content
area (or the entire viewport). They are appropriate for system-wide announcements.

| Type | Position | Dismissible | Use Case |
|------|----------|-------------|----------|
| **Info banner** | Top of page | Yes | Announcements, maintenance notices |
| **Warning banner** | Top of page | No | Service degradation, upcoming changes |
| **Error banner** | Top of page | No | System outage, critical errors |
| **Cookie consent** | Bottom of page | Requires action | GDPR compliance |
| **Promotional** | Top or bottom | Yes | Sales, new features |

### Alert Dialogs

Alert dialogs are modal overlays for critical messages that require explicit
acknowledgment. Unlike regular modals, alert dialogs use `role="alertdialog"` and
should have:

- A clear, concise title describing the situation
- A description explaining the consequences
- At least one action button (Acknowledge/OK) or two (Cancel/Confirm)
- Focus should move to the least destructive action by default

Use alert dialogs for:

- Confirming destructive actions ("Are you sure you want to delete all data?")
- Communicating critical errors that prevent further use
- Required legal acknowledgments

### Notification Centers

A notification center aggregates all notifications in a centralized panel (bell icon with
dropdown or slide-over). This pattern is standard in social platforms, SaaS products, and
mobile apps.

```mermaid
flowchart TD
    BELL["Bell Icon<br/>+ Badge Count"] --> PANEL["Notification Panel"]
    PANEL --> GROUPS["Grouped by:<br/>- Today<br/>- This Week<br/>- Earlier"]
    GROUPS --> ITEM["Each notification:<br/>- Icon/avatar<br/>- Title + description<br/>- Timestamp<br/>- Read/unread state<br/>- Action (optional)"]
    ITEM --> ACTIONS["Actions:<br/>- Mark as read<br/>- Mark all as read<br/>- Delete<br/>- Settings"]

    style BELL fill:#61afef,stroke:#333,color:#fff
    style PANEL fill:#7cc4f5,stroke:#333,color:#fff
    style GROUPS fill:#98d8c8,stroke:#333,color:#333
    style ITEM fill:#98d8c8,stroke:#333,color:#333
    style ACTIONS fill:#f7dc6f,stroke:#333,color:#333
```

### Push Notifications

Push notifications reach users when they are not actively using your application. They
require explicit user permission and should be used sparingly.

| Principle | Rationale |
|-----------|-----------|
| **Ask permission in context** | Do not ask on first visit. Wait until the user takes an action that benefits from notifications. |
| **Explain the value** | "Get notified when someone replies to your comment" is better than "Allow notifications?" |
| **Allow granular control** | Let users choose which types of notifications they receive. |
| **Include an action** | Push notifications with an action button (e.g., "Reply") have higher engagement. |
| **Respect time zones** | Do not send non-urgent push notifications at 3 AM. |
| **Provide unsubscribe** | Make it easy to turn off notifications from settings. |

---

## Content Loading Patterns

How you handle loading states significantly affects perceived performance and user trust.

### Skeleton Screens

Skeleton screens are the preferred loading indicator for content-heavy pages. They show
placeholder shapes that approximate the layout of the actual content.

```mermaid
flowchart LR
    subgraph "Loading States Spectrum"
        BLANK["Blank Screen<br/>(worst)"]
        SPINNER["Spinner<br/>(basic)"]
        SKELETON["Skeleton<br/>(good)"]
        OPTIMISTIC["Optimistic UI<br/>(best)"]
    end

    BLANK --> SPINNER --> SKELETON --> OPTIMISTIC

    style BLANK fill:#e06c75,stroke:#333,color:#fff
    style SPINNER fill:#f7dc6f,stroke:#333,color:#333
    style SKELETON fill:#98d8c8,stroke:#333,color:#333
    style OPTIMISTIC fill:#61afef,stroke:#333,color:#fff
```

| Aspect | Recommendation |
|--------|---------------|
| **Shape** | Match the actual content layout (rectangles for text, circles for avatars) |
| **Animation** | Pulse (opacity change) or shimmer (gradient sweep) |
| **Duration threshold** | Show skeleton after 200ms; if content loads faster, skip skeleton entirely |
| **Transition** | Fade from skeleton to real content; avoid layout shift |
| **Quantity** | Show a realistic number of items (not just one placeholder row) |

### Spinners

Spinners are appropriate for small, focused loading states (loading a single component,
submitting a form). They are less appropriate for page-level loading because they provide
no information about what is loading.

| Use Spinners For | Do Not Use Spinners For |
|-----------------|------------------------|
| Button loading state ("Saving...") | Page-level loading (use skeleton) |
| Inline data refresh | Initial page load (use skeleton) |
| Small component loading | Long operations > 10s (use progress bar) |
| Overlay on a specific region | Background operations (use toast on complete) |

### Progress Bars

Progress bars show determinate progress for operations where the completion percentage is
known.

| Type | Use Case |
|------|----------|
| **Determinate** | File upload, multi-step process, download |
| **Indeterminate** | Unknown duration but want to show activity (less useful than spinner) |
| **Segmented** | Multi-step wizard progress |
| **Circular** | Compact spaces, file upload percentage |

Accessibility: Use `role="progressbar"` with `aria-valuenow`, `aria-valuemin`, and
`aria-valuemax`. Include `aria-label` to describe what is loading.

### Optimistic UI

Optimistic UI immediately reflects a change in the UI before the server confirms it,
assuming the operation will succeed. This eliminates perceived latency for common
operations.

```mermaid
flowchart TD
    ACTION["User clicks 'Like'"] --> UPDATE["UI immediately<br/>shows liked state"]
    UPDATE --> REQUEST["API request<br/>sent in background"]
    REQUEST -->|"Success"| DONE["No change needed<br/>(UI already correct)"]
    REQUEST -->|"Failure"| REVERT["Revert UI +<br/>show error toast"]

    style ACTION fill:#61afef,stroke:#333,color:#fff
    style UPDATE fill:#98d8c8,stroke:#333,color:#333
    style REQUEST fill:#7cc4f5,stroke:#333,color:#fff
    style DONE fill:#98d8c8,stroke:#333,color:#333
    style REVERT fill:#e06c75,stroke:#333,color:#fff
```

| When to Use Optimistic UI | When NOT to Use Optimistic UI |
|--------------------------|-------------------------------|
| Like/favorite actions (high success rate) | Payment processing (must confirm) |
| Toggling settings | Destructive actions (delete) |
| Sending messages in chat | Operations requiring server-side validation |
| Drag-and-drop reordering | Actions with low reliability (poor network) |
| Adding items to a list | Complex multi-step operations |

### Stale-While-Revalidate

Stale-while-revalidate (SWR) is a caching strategy that returns cached (stale) data
immediately while fetching fresh data in the background. When the fresh data arrives, the
UI updates seamlessly.

```mermaid
flowchart LR
    REQ["User requests<br/>data"] --> CACHE["Return cached<br/>(stale) data<br/>immediately"]
    CACHE --> DISPLAY["UI renders<br/>with cached data"]
    REQ --> FETCH["Fetch fresh<br/>data in background"]
    FETCH -->|"Data changed"| RERENDER["UI re-renders<br/>with fresh data"]
    FETCH -->|"Same data"| NOP["No update needed"]

    style REQ fill:#61afef,stroke:#333,color:#fff
    style CACHE fill:#98d8c8,stroke:#333,color:#333
    style DISPLAY fill:#98d8c8,stroke:#333,color:#333
    style FETCH fill:#7cc4f5,stroke:#333,color:#fff
    style RERENDER fill:#f7dc6f,stroke:#333,color:#333
    style NOP fill:#f7dc6f,stroke:#333,color:#333
```

Libraries implementing this pattern: SWR (Vercel), TanStack Query (formerly React Query),
Apollo Client (for GraphQL). The key benefit is that navigation between pages feels instant
because cached data is available immediately.

---

## Selection Patterns

Selection controls let users make choices from a set of options.

### Checkboxes and Radio Buttons

```mermaid
flowchart LR
    subgraph "Checkbox"
        CB["Multiple selections<br/>from a list"]
        CB1["☑ Option A"]
        CB2["☐ Option B"]
        CB3["☑ Option C"]
    end

    subgraph "Radio Button"
        RB["Single selection<br/>from a list"]
        RB1["◉ Option X"]
        RB2["○ Option Y"]
        RB3["○ Option Z"]
    end

    style CB fill:#7cc4f5,stroke:#333,color:#fff
    style RB fill:#98d8c8,stroke:#333,color:#333
```

| Aspect | Checkbox | Radio Button |
|--------|----------|--------------|
| **Selection** | Multiple (0 to all) | Exactly one |
| **Default** | Can be all unchecked | One should be pre-selected |
| **Use when** | 2+ independent options | 2-7 mutually exclusive options |
| **Indeterminate** | Supported (parent checkbox for groups) | Not applicable |
| **Alternative** | Toggle (for binary), multi-select list | Dropdown (for 7+ options), segmented control |

### Toggles (Switches)

Toggles represent an on/off state and take effect immediately (no form submission needed).

| Use Toggles For | Use Checkboxes For |
|----------------|-------------------|
| Settings that apply immediately | Options that require form submission |
| Binary on/off states | Selecting from a list of items |
| Mobile-friendly interaction | Desktop forms with many options |

Accessibility: Toggles should use `role="switch"` with `aria-checked="true/false"`.

### Dropdowns and Select Menus

Native `<select>` elements are accessible by default but have limited styling options.
Custom dropdowns require careful accessibility implementation.

| Native Select | Custom Dropdown |
|---------------|-----------------|
| Fully accessible by default | Must implement ARIA manually |
| Platform-native styling | Fully customizable styling |
| Mobile: native picker wheel | Mobile: custom overlay |
| Keyboard: type to filter (browser-native) | Keyboard: must implement |
| Limited: cannot show icons, descriptions, or groups | Flexible: icons, descriptions, headers, search |

When building a custom dropdown:

- Use `role="listbox"` for the options container
- Use `role="option"` for each option
- Support keyboard navigation (arrow keys, Enter, Escape, type-ahead)
- Manage focus correctly (focus stays on the trigger, `aria-activedescendant` tracks
  selection)
- Use Floating UI or similar for positioning

### Multi-Select and Chips/Tags

Multi-select allows users to choose multiple items from a larger list. Selected items are
typically displayed as chips (tags) that can be individually removed.

```mermaid
flowchart TD
    INPUT["Multi-select input<br/>'Add tags...'"]
    INPUT --> DROPDOWN["Dropdown with<br/>available options"]
    DROPDOWN --> SELECT["User selects<br/>an option"]
    SELECT --> CHIP["Selected item appears<br/>as chip/tag"]
    CHIP --> REMOVE["User clicks 'X'<br/>to remove chip"]
    REMOVE --> INPUT

    style INPUT fill:#61afef,stroke:#333,color:#fff
    style DROPDOWN fill:#7cc4f5,stroke:#333,color:#fff
    style SELECT fill:#98d8c8,stroke:#333,color:#333
    style CHIP fill:#f7dc6f,stroke:#333,color:#333
    style REMOVE fill:#e06c75,stroke:#333,color:#fff
```

Implementation considerations:

- Show selected items as removable chips above or inside the input
- Filter the dropdown to exclude already-selected items
- Support keyboard: Backspace removes the last chip, arrow keys navigate chips
- Allow free-text entry for creating new tags (if appropriate)
- Set a maximum selection limit if needed

### Color Pickers

Color pickers range from simple preset swatches to full HSL/RGB editors. Choose the
complexity level based on your users' needs.

| Complexity | Components | Use Case |
|-----------|------------|----------|
| **Simple** | Grid of preset color swatches | Theme selection, category colors |
| **Medium** | Preset swatches + hex input | Brand color configuration |
| **Full** | Spectrum + HSL/RGB sliders + hex + opacity | Design tools, advanced customization |

Accessibility: Color pickers must include a text input for entering hex/RGB values directly,
as the visual spectrum is not accessible to screen reader users or users with color vision
deficiencies.

### Date Pickers

Date pickers are among the most complex UI components. They must handle localization,
time zones, date ranges, disabled dates, and keyboard navigation.

| Type | Use Case | Complexity |
|------|----------|------------|
| **Text input with format hint** | Known date (birthday, reference number) | Low |
| **Calendar dropdown** | Selecting a date in the near future/past | Medium |
| **Date range picker** | Hotel booking, report date range | High |
| **Date + time picker** | Scheduling, event creation | High |

| Aspect | Recommendation |
|--------|---------------|
| **Locale** | Respect locale for first day of week (Sunday vs Monday), date format |
| **Keyboard** | Arrow keys navigate days, Page Up/Down for months, Enter selects |
| **Disabled dates** | Gray out and skip in keyboard navigation |
| **Min/max dates** | Prevent selection outside allowed range |
| **Text fallback** | Always allow manual text entry as alternative to calendar |
| **Accessibility** | Use `role="grid"` for calendar, `aria-label` each day cell with full date |
| **Time zones** | Display in user's local time; store in UTC |

Popular date picker libraries: react-day-picker, react-datepicker, date-fns, Flatpickr.

---

## Key Takeaways

1. **Use native HTML input types.** They provide free keyboard, validation, and autofill
   behavior that custom components must painstakingly recreate.

2. **Validate forms with the hybrid approach.** Show errors on blur; then validate in
   real-time until the error is corrected. Do not validate while the user is still typing.

3. **Match navigation complexity to information architecture.** Top nav for simple sites,
   side nav for complex apps, bottom nav for mobile apps with 3-5 top-level sections.

4. **Command palettes are the future of power-user navigation.** Implement Cmd+K as a
   keyboard-driven search across pages, actions, and settings.

5. **Choose the right data display pattern.** Tables for comparable structured data, cards
   for browsable visual content, data grids for power-user editing, lists for simple
   homogeneous items.

6. **Use pagination for search results, infinite scroll for feeds.** Virtual scrolling for
   datasets over 1000 items. "Load more" buttons when you want user-controlled loading.

7. **Modals are overused.** Reserve them for destructive confirmations and focused tasks.
   Use drawers, popovers, toasts, and inline UI for everything else.

8. **Focus trapping is not optional for modals.** Use the `inert` attribute, a library like
   focus-trap, or a headless UI library that handles it for you.

9. **Prefer skeletons over spinners for content loading.** They reduce perceived load time
   and prevent layout shift. Use optimistic UI and stale-while-revalidate for the best
   perceived performance.

10. **Build selection controls on accessible foundations.** Use `role="switch"` for toggles,
    `role="listbox"` for custom selects, `role="combobox"` for autocomplete, and
    `role="grid"` for date picker calendars.

---

## References

- [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) --
  The definitive reference for accessible UI patterns.
- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) -- Patterns and
  examples for accessible widgets including tabs, dialogs, menus, comboboxes, and grids.
- [Inclusive Components by Heydon Pickering](https://inclusive-components.design/) --
  Detailed, accessible implementations of common UI patterns.
- [Form Design Patterns by Adam Silver](https://formdesignpatterns.com/) -- A book
  dedicated entirely to designing and implementing accessible, user-friendly forms.
- [Floating UI](https://floating-ui.com/) -- The successor to Popper.js for positioning
  tooltips, popovers, and dropdowns relative to trigger elements.
- [SWR (Vercel)](https://swr.vercel.app/) -- React hooks for data fetching with
  stale-while-revalidate caching strategy.
- [TanStack Query](https://tanstack.com/query) -- Powerful data-fetching and caching
  library for React, Vue, Svelte, and Solid.
- [TanStack Table](https://tanstack.com/table) -- Headless table and data grid library
  for building custom table UIs.
- [AG Grid](https://www.ag-grid.com/) -- Enterprise-grade data grid with extensive features
  for sorting, filtering, grouping, and editing.
- [react-day-picker](https://daypicker.dev/) -- Accessible, customizable date picker
  component for React.
- [Fuse.js](https://www.fusejs.io/) -- Lightweight fuzzy search library for client-side
  search implementations.
- [cmdk (pacocoursey)](https://cmdk.paco.me/) -- Fast, composable command palette
  component for React, used in Vercel, Linear, and Raycast.
- [Downshift (PayPal)](https://www.downshift-js.com/) -- Headless autocomplete/combobox
  primitive for building accessible search and selection experiences.
- [focus-trap (npm)](https://github.com/focus-trap/focus-trap) -- Framework-agnostic
  focus trapping utility for modals and dialogs.
- [Nielsen Norman Group: Modal and Nonmodal Dialogs](https://www.nngroup.com/articles/modal-nonmodal-dialog/) --
  Research-based guidance on when to use modal vs non-modal overlays.
- [Nielsen Norman Group: Mega Menus](https://www.nngroup.com/articles/mega-menus-work-well/) --
  Usability research on mega menu navigation patterns.
- [Baymard Institute: Form Usability](https://baymard.com/blog/form-field-usability-matching-user-expectations) --
  Research-based form design recommendations from e-commerce usability studies.
- [Luke Wroblewski: Web Form Design](https://www.lukew.com/ff/entry.asp?1502) -- Classic
  research on form layout, label placement, and input design.
- [Skeleton Screens: A Better Loading Experience](https://uxdesign.cc/what-you-should-know-about-skeleton-screens-a820c45a571a) --
  Research and rationale behind skeleton screen loading patterns.
- [MDN: HTML autocomplete attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/autocomplete) --
  Complete reference for autocomplete attribute values and browser autofill behavior.
