# Information Architecture

> **TL;DR**
>
> Information architecture (IA) is the practice of organizing, structuring, and labeling content
> so that users can find what they need and understand where they are. It rests on four
> interdependent systems: **organization** (how content is grouped), **labeling** (what things
> are called), **navigation** (how users move between groups), and **search** (how users query
> for specific content). Card sorting and tree testing are the primary research methods for
> validating IA decisions with real users. Sitemaps and content models are the documentation
> artifacts that communicate IA to teams. Content strategy ensures that the right content exists,
> is maintained, and serves both user needs and business goals. Good IA is invisible -- users
> do not notice it. Bad IA is immediately obvious: users cannot find what they need, use the
> wrong terms, and build incorrect mental models of the product.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [The Four Systems of IA](#the-four-systems-of-ia)
- [Organization Systems](#organization-systems)
  - [Exact Organization Schemes](#exact-organization-schemes)
  - [Ambiguous Organization Schemes](#ambiguous-organization-schemes)
  - [Hybrid Schemes](#hybrid-schemes)
  - [Organizational Structures](#organizational-structures)
- [Labeling Systems](#labeling-systems)
  - [Principles of Effective Labels](#principles-of-effective-labels)
  - [Label Testing](#label-testing)
  - [Common Labeling Mistakes](#common-labeling-mistakes)
- [Navigation Systems](#navigation-systems)
  - [Global Navigation](#global-navigation)
  - [Local Navigation](#local-navigation)
  - [Contextual Navigation](#contextual-navigation)
  - [Supplemental Navigation](#supplemental-navigation)
- [Search Systems](#search-systems)
  - [When Search Matters Most](#when-search-matters-most)
  - [Search Interface Design](#search-interface-design)
  - [Search Results Design](#search-results-design)
  - [Faceted Search](#faceted-search)
- [Card Sorting](#card-sorting)
  - [Open Card Sort](#open-card-sort)
  - [Closed Card Sort](#closed-card-sort)
  - [Hybrid Card Sort](#hybrid-card-sort)
  - [Running a Card Sort](#running-a-card-sort)
  - [Analyzing Card Sort Results](#analyzing-card-sort-results)
- [Tree Testing](#tree-testing)
  - [How Tree Testing Works](#how-tree-testing-works)
  - [Key Metrics](#key-metrics)
  - [Interpreting Results](#interpreting-results)
- [Sitemaps and Content Models](#sitemaps-and-content-models)
  - [Sitemaps](#sitemaps)
  - [Content Models](#content-models)
  - [Page Tables and Content Inventories](#page-tables-and-content-inventories)
- [Content Strategy](#content-strategy)
  - [Content Principles](#content-principles)
  - [Content Lifecycle](#content-lifecycle)
  - [Governance and Maintenance](#governance-and-maintenance)
- [IA for Complex Applications](#ia-for-complex-applications)
  - [Enterprise and SaaS IA Challenges](#enterprise-and-saas-ia-challenges)
  - [Cross-Referencing and Polyhierarchy](#cross-referencing-and-polyhierarchy)
  - [IA and Permissions](#ia-and-permissions)
  - [Scaling IA Over Time](#scaling-ia-over-time)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

Peter Morville and Louis Rosenfeld, in their foundational text *Information Architecture for
the World Wide Web* (often called "the polar bear book"), define information architecture as
the structural design of shared information environments. Their definition hints at the
core challenge: IA is not about organizing information the way *you* understand it -- it is
about organizing it the way *your users* understand it.

The gap between internal mental models (how the product team thinks about the product) and
external mental models (how users think about it) is the fundamental IA problem. Engineers
organize by technical modules. Business stakeholders organize by departments. Users organize
by tasks they want to complete. When the product's structure reflects the engineering or
business model instead of the user's mental model, findability collapses.

**The cost of poor IA:**

- **Search abandonment** -- Users who cannot find what they need through navigation turn to
  search. If search also fails, they leave. Forrester Research found that 43% of visitors to a
  website go immediately to the search box.
- **Support burden** -- "Where do I find X?" is one of the most common support questions. Every
  IA failure generates recurring support cost.
- **Feature invisibility** -- Teams build features that users never discover because they are
  buried in the wrong part of the navigation. A feature no one can find is a feature that does
  not exist.
- **Redesign cost** -- IA is structural. Changing it after launch is like moving load-bearing
  walls in a building. It affects navigation, URLs, search indexing, help documentation, and
  user muscle memory.

---

## The Four Systems of IA

```mermaid
flowchart TD
    IA["Information<br/>Architecture"]
    style IA fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    O["Organization<br/>Systems"]
    L["Labeling<br/>Systems"]
    N["Navigation<br/>Systems"]
    S["Search<br/>Systems"]
    style O fill:#f5a962,stroke:#d48b3a,color:#fff
    style L fill:#f5a962,stroke:#d48b3a,color:#fff
    style N fill:#f5a962,stroke:#d48b3a,color:#fff
    style S fill:#f5a962,stroke:#d48b3a,color:#fff

    IA --> O
    IA --> L
    IA --> N
    IA --> S

    O --> O1["How is content<br/>grouped?"]
    L --> L1["What are things<br/>called?"]
    N --> N1["How do users<br/>move between groups?"]
    S --> S1["How do users<br/>find specific items?"]

    style O1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style L1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style N1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style S1 fill:#f7c99b,stroke:#d48b3a,color:#333

    O1 -.->|"Groups need names"| L
    L1 -.->|"Names appear in nav"| N
    N1 -.->|"Nav failures drive<br/>search usage"| S
    S1 -.->|"Search results reveal<br/>organization gaps"| O
```

These four systems are interdependent. An organization change affects labels, which affect
navigation, which affects search behavior. You cannot redesign one system in isolation.

---

## Organization Systems

Organization systems define how content is grouped and classified. There are two fundamental
types of organization schemes: exact and ambiguous.

### Exact Organization Schemes

Exact schemes organize by objectively verifiable criteria. There is one correct place for
each item, and users can predict where an item belongs without ambiguity.

| Scheme | Organizing Principle | Example |
|--------|---------------------|---------|
| **Alphabetical** | A--Z ordering | Contact lists, glossaries, directories |
| **Chronological** | Time-based ordering | News feeds, blog archives, version histories |
| **Geographical** | Location-based grouping | Store locators, regional content, weather |
| **Numerical** | Number-based ordering | Zip codes, product SKUs, sizing charts |

**Strengths:** Unambiguous. Users know exactly where to look.
**Weaknesses:** Require the user to know the item's name, date, location, or number. Useless
for exploratory browsing ("I don't know what it's called, but I know I need it").

### Ambiguous Organization Schemes

Ambiguous schemes organize by subjectively interpreted criteria. They are harder to design
but more useful for browsing and discovery because they group items by meaning rather than
by arbitrary attribute.

| Scheme | Organizing Principle | Example |
|--------|---------------------|---------|
| **Topic** | Subject matter | News categories (Politics, Tech, Sports), e-commerce departments |
| **Task** | What the user wants to do | "Pay a bill," "Transfer money," "Open an account" |
| **Audience** | Who the user is | "For developers," "For designers," "For managers" |
| **Metaphor** | Conceptual analogy | Desktop metaphor (files, folders, trash), shopping cart metaphor |

**Task-based organization** is often the most user-friendly because it maps directly to user
goals. Instead of organizing a banking app by product type (Checking, Savings, Credit Card,
Loans), organize by task (Pay, Transfer, Invest, Borrow). Users come to accomplish tasks,
not to explore product categories.

### Hybrid Schemes

Most real products use hybrid schemes that combine exact and ambiguous organization:

- **E-commerce:** Topic-based departments (ambiguous) with alphabetical and price sorting
  within each department (exact)
- **Documentation:** Task-based sections (ambiguous) with alphabetical API reference
  (exact)
- **Music apps:** Algorithmic playlists by mood (ambiguous) + alphabetical artist listings
  (exact)

### Organizational Structures

Beyond the scheme (how items are classified), you must choose the structure (how groups
relate to each other):

```mermaid
flowchart LR
    subgraph Hierarchy["Hierarchy (Tree)"]
        H1["Parent"] --> H2["Child A"]
        H1 --> H3["Child B"]
        H2 --> H4["Grandchild"]
    end

    subgraph Database["Database (Table)"]
        D1["Item 1: A, B, C"]
        D2["Item 2: A, D, E"]
        D3["Item 3: B, C, F"]
    end

    subgraph Hypertext["Hypertext (Network)"]
        N1["Node A"] <--> N2["Node B"]
        N2 <--> N3["Node C"]
        N1 <--> N3
    end

    style H1 fill:#f39c12,stroke:#333,color:#fff
    style H2 fill:#f5a962,stroke:#333,color:#fff
    style H3 fill:#f5a962,stroke:#333,color:#fff
    style H4 fill:#f7c99b,stroke:#333,color:#333
    style D1 fill:#f5a962,stroke:#333,color:#fff
    style D2 fill:#f5a962,stroke:#333,color:#fff
    style D3 fill:#f5a962,stroke:#333,color:#fff
    style N1 fill:#f5a962,stroke:#333,color:#fff
    style N2 fill:#f5a962,stroke:#333,color:#fff
    style N3 fill:#f5a962,stroke:#333,color:#fff
```

| Structure | Description | Best For |
|-----------|-------------|---------|
| **Hierarchy** | Parent-child tree. Each item has one parent. | Primary structure for most websites and apps. Simple, intuitive, scalable. |
| **Database** | Items have multiple attributes that can be sorted, filtered, and faceted. | Product catalogs, directories, any content with structured metadata. |
| **Hypertext** | Items link to each other freely with no hierarchical constraint. | Wikis, knowledge bases, content networks. |

Most complex products use **all three**: a hierarchy for primary navigation, a database
structure for search and filtering, and hypertext links for contextual cross-referencing.

---

## Labeling Systems

Labels are the words you use to represent content. They are the interface between the user's
vocabulary and the product's structure. A misnamed label is as bad as a missing feature --
if users do not recognize the word, they will not click it.

### Principles of Effective Labels

| Principle | Description | Example |
|-----------|-------------|---------|
| **Use user language** | Labels should use words your users use, not internal jargon | "Help Center" not "Knowledge Base Management Portal" |
| **Be specific** | Vague labels force users to click and check | "Billing History" not "Account" |
| **Be consistent** | Use the same word for the same concept everywhere | If "Settings" is in the nav, don't call it "Preferences" in the footer |
| **Be concise** | Shorter labels scan faster in navigation | "Notifications" not "Notification Preferences and Settings" |
| **Be mutually exclusive** | Categories should not overlap | "Shoes" and "Boots" overlap; better: "Shoes" with "Boots" as a subcategory |
| **Front-load keywords** | The first word should be the most descriptive | "Keyboard Shortcuts" not "Shortcuts for Keyboard" |

### Label Testing

Test labels before committing to them:

| Method | How It Works | What It Reveals |
|--------|-------------|-----------------|
| **Highlighter test** | Show users a screenshot with labels highlighted; ask them to predict what each section contains | Whether labels communicate the right meaning |
| **Card sorting** | Users group items and name the groups | What terms users naturally use |
| **Tree testing** | Users navigate a text-only hierarchy to find items | Whether labels enable wayfinding in context |
| **First-click testing** | Show a page and ask "Where would you click to do X?" | Whether the right label attracts clicks for the right tasks |
| **A/B testing** | Deploy two label variants and measure click-through | Which label performs better with real traffic |

### Common Labeling Mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| **Internal jargon** | "Deal Flow Pipeline" means nothing to users outside your org | User-test the label; replace with plain language |
| **Ambiguous scope** | "Resources" could mean anything -- help docs, downloads, team members | Use specific labels: "Help Center," "Downloads," "Team" |
| **Inconsistent terminology** | "Projects" in nav, "Workspaces" in settings, "Jobs" in search | Audit all labels; create a terminology glossary |
| **Clever over clear** | Branded section names that sacrifice clarity for personality | "The Lab" is memorable but uninformative; add a descriptor |
| **Duplicate paths** | Two different labels that lead to the same content | Remove the duplicate; redirect if needed |

---

## Navigation Systems

IA defines four types of navigation that serve different roles:

### Global Navigation

Global navigation is present on every page and provides access to the top-level sections.
It is the structural backbone of the site.

- **Typical implementation:** Top navigation bar, sidebar, or bottom tab bar
- **Content:** 4--8 primary sections
- **Behavior:** Consistent across all pages; shows current section
- **Key requirement:** Must be visible and accessible without scrolling

### Local Navigation

Local navigation provides movement within a section. It appears only within its parent
section and reflects the internal structure of that area.

- **Typical implementation:** Sidebar sub-navigation, section tabs, in-page table of contents
- **Content:** Sub-pages or sub-sections within the current area
- **Behavior:** Changes based on the global section you are in
- **Key requirement:** Must clearly indicate its relationship to the global section

### Contextual Navigation

Contextual navigation connects related content across sections. It appears inline within
content and enables associative browsing.

- **Typical implementation:** "Related articles," "See also," inline links, tags
- **Content:** Items related by topic, user behavior, or metadata
- **Behavior:** Varies by page content
- **Key requirement:** Must be genuinely relevant (not random)

### Supplemental Navigation

Supplemental navigation provides alternative ways to access content that complement the
primary navigation.

| Type | Implementation | Purpose |
|------|---------------|---------|
| **Sitemaps** | Page listing the entire site structure | Alternative to navigation for orientation |
| **Indexes** | A--Z listing of all content | Finding items when you know the name |
| **Guides** | Step-by-step paths through content | Directing users through a learning sequence |
| **Recent / Favorites** | User-specific history and bookmarks | Quick access to frequently used items |
| **Popular / Trending** | Algorithmically ranked content | Social proof and discovery |

---

## Search Systems

### When Search Matters Most

Search is critical when:

- The content volume is large (hundreds or thousands of pages/items)
- Users arrive with specific targets (looking for a known item)
- Users cannot predict which category holds their target
- The organization scheme is ambiguous and content spans multiple categories
- Users are expert or power users who prefer search to browsing

Search is less critical when:

- The content is small and easily browsable (fewer than 50 items)
- All users navigate the same linear path (onboarding, wizards)
- The product is task-oriented with few pages

### Search Interface Design

```mermaid
flowchart TD
    SI["Search Interface<br/>Components"]
    style SI fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    SB["Search Box"]
    SC["Scope<br/>Controls"]
    SG["Suggestions"]
    SF["Filters /<br/>Facets"]
    SR["Results<br/>Display"]
    style SB fill:#f5a962,stroke:#d48b3a,color:#fff
    style SC fill:#f5a962,stroke:#d48b3a,color:#fff
    style SG fill:#f5a962,stroke:#d48b3a,color:#fff
    style SF fill:#f5a962,stroke:#d48b3a,color:#fff
    style SR fill:#f5a962,stroke:#d48b3a,color:#fff

    SI --> SB
    SI --> SC
    SI --> SG
    SI --> SF
    SI --> SR
```

| Component | Guidelines |
|-----------|-----------|
| **Search box** | Visible, prominent, at least 27 characters wide (NNGroup). Use a text input with a search icon and/or "Search" label. |
| **Placeholder text** | Hint at search scope: "Search products..." not just "Search." Remove placeholder on focus. |
| **Scope controls** | Allow narrowing search to a section: "Search in Documentation" vs "Search Everything." Default to everything. |
| **Suggestions** | Show as user types: recent searches, popular queries, matching items. Limit to 5--8 suggestions. |
| **No results** | Never show a blank page. Offer: spelling corrections, related searches, popular items, help link. |

### Search Results Design

| Element | Purpose | Implementation |
|---------|---------|---------------|
| **Result count** | Sets expectations | "47 results for 'design tokens'" |
| **Query echo** | Confirms what was searched | Bold the search term in the results page header |
| **Snippet / Preview** | Provides context without clicking | 2--3 lines of text with the search term highlighted |
| **Categorization** | Groups results by type | "Documentation (12), Blog Posts (8), API Reference (27)" |
| **Sorting** | Controls result order | Relevance (default), Date, Alphabetical, Popularity |
| **Pagination** | Manages result sets | "Load more" button or pagination; show 10--20 results per page |

### Faceted Search

Faceted search (also called faceted navigation or guided search) allows users to filter results
by multiple dimensions simultaneously. Each dimension is a facet.

**Example: E-commerce product search**

```mermaid
flowchart TD
    Q["Search: 'running shoes'<br/>247 results"]
    style Q fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    F1["Brand<br/>Nike (89)<br/>Adidas (67)<br/>New Balance (42)<br/>..."]
    F2["Size<br/>7 (23)<br/>8 (45)<br/>9 (52)<br/>..."]
    F3["Price<br/>$50-100 (78)<br/>$100-150 (112)<br/>$150+ (57)"]
    F4["Color<br/>Black (94)<br/>White (76)<br/>Blue (42)<br/>..."]
    style F1 fill:#f5a962,stroke:#d48b3a,color:#fff
    style F2 fill:#f5a962,stroke:#d48b3a,color:#fff
    style F3 fill:#f5a962,stroke:#d48b3a,color:#fff
    style F4 fill:#f5a962,stroke:#d48b3a,color:#fff

    Q --> F1
    Q --> F2
    Q --> F3
    Q --> F4

    R["Filtered: Nike + Size 9 + $100-150<br/>18 results"]
    style R fill:#f7c99b,stroke:#d48b3a,color:#333

    F1 --> R
    F2 --> R
    F3 --> R
```

**Faceted search guidelines:**

- Show the count next to each facet value so users know how many results remain
- Allow multiple selections within a facet (OR logic: Nike OR Adidas)
- Apply AND logic between facets (Brand: Nike AND Size: 9 AND Price: $100-150)
- Show active filters prominently with clear "remove" controls
- Update results immediately (or with minimal delay) when a facet is toggled
- Do not show facet values with zero results (they are dead ends)

---

## Card Sorting

Card sorting is the primary research method for validating organization schemes. Users sort
content items into groups, revealing their mental model of how information relates.

### Open Card Sort

**How it works:** Users are given cards (each representing a content item) and asked to sort
them into groups of their own creation, then name each group.

**Reveals:** How users naturally categorize content; what labels they use; unexpected groupings
the team did not consider.

**Best for:** Early-stage IA work when you do not yet have a navigation structure.

### Closed Card Sort

**How it works:** Users are given cards and a set of predefined category names. They sort
cards into the existing categories.

**Reveals:** Whether users can correctly place items into your proposed categories; which
categories are ambiguous or confusing.

**Best for:** Validating an existing or proposed navigation structure.

### Hybrid Card Sort

**How it works:** Users sort into predefined categories but can also create new ones if they
feel an item does not fit anywhere.

**Reveals:** Both how well the proposed structure works and where it breaks down.

**Best for:** Iterating on a partially defined IA.

### Running a Card Sort

| Aspect | Guideline |
|--------|-----------|
| **Participants** | 15--30 for statistical confidence (can be remote) |
| **Card count** | 30--60 cards. Fewer is too simple; more causes fatigue. |
| **Card content** | Use real content titles, not abstractions. "Invoice History" not "Financial Sub-section 3." |
| **Moderation** | Unmoderated (remote, cheaper, more participants) or moderated (in-person, richer qualitative data) |
| **Tools** | Optimal Workshop, UserZoom, Maze, or physical index cards for in-person |
| **Duration** | 15--30 minutes per session |

### Analyzing Card Sort Results

```mermaid
flowchart TD
    CS["Card Sort<br/>Raw Data"]
    style CS fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    SM["Similarity<br/>Matrix"]
    DC["Dendrogram"]
    CA["Category<br/>Analysis"]
    style SM fill:#f5a962,stroke:#d48b3a,color:#fff
    style DC fill:#f5a962,stroke:#d48b3a,color:#fff
    style CA fill:#f5a962,stroke:#d48b3a,color:#fff

    CS --> SM
    CS --> DC
    CS --> CA

    SM1["Shows % of participants<br/>who grouped each pair<br/>of cards together"]
    DC1["Hierarchical cluster diagram<br/>showing which cards are<br/>most closely related"]
    CA1["For each category:<br/>agreement %, common labels,<br/>contentious cards"]

    SM --> SM1
    DC --> DC1
    CA --> CA1

    style SM1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style DC1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style CA1 fill:#f7c99b,stroke:#d48b3a,color:#333
```

**Similarity matrix:** A grid showing the percentage of participants who placed each pair of
cards in the same group. High similarity (>70%) means the items clearly belong together. Low
similarity (<30%) means the items are perceived as unrelated. Mid-range (30--70%) indicates
items that could go either way -- these are your design decisions to make.

**Dendrogram (cluster analysis):** A tree diagram that shows hierarchical clusters of related
cards. Cards that cluster tightly should likely be in the same category. Where you "cut" the
dendrogram determines how many categories you create.

**Interpreting contentious cards:** Some cards will be placed in different groups by different
participants. These cards often represent cross-cutting concerns (e.g., "Billing" could live
in "Account Settings" or "Payments"). For these, consider: (1) placing the item in the most
common group and cross-referencing from others, (2) creating a shortcut from both locations,
or (3) making the item findable through search.

---

## Tree Testing

Tree testing (also called "reverse card sorting") validates whether users can find items
within a proposed hierarchical structure. It strips away all visual design -- no colors, no
icons, no layout -- and tests the pure information architecture.

### How Tree Testing Works

1. Create a text-only representation of your proposed navigation hierarchy
2. Give participants a task: "Where would you find information about X?"
3. Participants navigate the text tree, expanding categories until they select an item
4. Record which path they took and whether they found the correct item

### Key Metrics

| Metric | Definition | Target |
|--------|-----------|--------|
| **Success rate** | % of participants who found the correct item | >70% |
| **Directness** | % of participants who navigated to the answer without backtracking | >50% |
| **Time to find** | Average time to locate the item | Varies by depth; compare across tasks |
| **First click correctness** | % who clicked the right top-level category first | >60% (strong predictor of success) |

### Interpreting Results

| Pattern | Diagnosis | Action |
|---------|-----------|--------|
| High success + high directness | IA works well for this task | No change needed |
| High success + low directness | Users find it, but wander first | Labels may be confusing; consider renaming |
| Low success + high first click | Right category, wrong sub-structure | Reorganize within the category |
| Low success + wrong first click | Category label is misleading | Rename the category or move the item |
| Split between two categories | Item could live in either place | Cross-reference or merge categories |

---

## Sitemaps and Content Models

### Sitemaps

A sitemap is a visual representation of the site's hierarchical structure. It is the primary
communication artifact between IA work and the development/design team.

```mermaid
flowchart TD
    HP["Home Page"]
    style HP fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold

    P["Products"]
    A["About"]
    B["Blog"]
    S["Support"]
    style P fill:#f5a962,stroke:#d48b3a,color:#fff
    style A fill:#f5a962,stroke:#d48b3a,color:#fff
    style B fill:#f5a962,stroke:#d48b3a,color:#fff
    style S fill:#f5a962,stroke:#d48b3a,color:#fff

    HP --> P
    HP --> A
    HP --> B
    HP --> S

    P1["Category A"]
    P2["Category B"]
    P3["Category C"]
    style P1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style P2 fill:#f7c99b,stroke:#d48b3a,color:#333
    style P3 fill:#f7c99b,stroke:#d48b3a,color:#333

    P --> P1
    P --> P2
    P --> P3

    P1a["Product Detail"]
    P1b["Product Detail"]
    style P1a fill:#fde8c8,stroke:#d48b3a,color:#333
    style P1b fill:#fde8c8,stroke:#d48b3a,color:#333

    P1 --> P1a
    P1 --> P1b

    A1["Team"]
    A2["Careers"]
    A3["Contact"]
    style A1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style A2 fill:#f7c99b,stroke:#d48b3a,color:#333
    style A3 fill:#f7c99b,stroke:#d48b3a,color:#333

    A --> A1
    A --> A2
    A --> A3

    S1["FAQ"]
    S2["Documentation"]
    S3["Contact Support"]
    style S1 fill:#f7c99b,stroke:#d48b3a,color:#333
    style S2 fill:#f7c99b,stroke:#d48b3a,color:#333
    style S3 fill:#f7c99b,stroke:#d48b3a,color:#333

    S --> S1
    S --> S2
    S --> S3
```

**Sitemap guidelines:**
- Show 2--3 levels of depth maximum. Deeper levels should be documented separately.
- Use consistent notation: solid lines for primary navigation, dashed lines for cross-links.
- Annotate page types (template pages, dynamic pages, external links).
- Version the sitemap and date it. IA evolves; outdated sitemaps cause confusion.

### Content Models

A content model defines the structure of each content type -- what fields it contains, what
relationships it has, and what rules govern its creation.

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| **Title** | Text (60 char max) | Yes | Display title |
| **Slug** | Auto-generated from title | Yes | URL path segment |
| **Body** | Rich text | Yes | Main content |
| **Author** | Relation (User) | Yes | Content creator |
| **Category** | Relation (Category) | Yes | Primary classification |
| **Tags** | Relation (Tag, many) | No | Secondary classifications |
| **Published Date** | DateTime | Yes | When content goes live |
| **Status** | Enum (Draft, Review, Published, Archived) | Yes | Publication state |
| **Featured Image** | Image | No | Hero/thumbnail image |
| **Related Content** | Relation (self, many) | No | Cross-references |

Content models ensure consistency across content created by different people over time. They
are the IA equivalent of a design system -- they define the structural "components" of your
content.

### Page Tables and Content Inventories

A **content inventory** catalogs every piece of content that currently exists. For each item,
record: URL, title, content type, owner, last updated date, traffic, and status (keep, revise,
remove, merge). This is the starting point for any IA redesign.

A **page table** specifies what appears on each page template:

| Element | Source | Priority | Notes |
|---------|--------|----------|-------|
| Page title | Content model: Title | Required | H1, max 60 chars |
| Hero image | Content model: Featured Image | Optional | 16:9 aspect ratio, fallback to category image |
| Body content | Content model: Body | Required | Rich text with headings, images, code blocks |
| Author byline | Content model: Author | Required | Name, avatar, link to profile |
| Publication date | Content model: Published Date | Required | Relative format ("3 days ago") |
| Related articles | Content model: Related Content | Optional | Max 3, card format |
| Category breadcrumb | Content model: Category | Required | "Blog > Category > Article Title" |
| Tags | Content model: Tags | Optional | Clickable, link to tag archive |

---

## Content Strategy

### Content Principles

Content strategy ensures that the right content exists, is findable, is useful, and is
maintained over time. Kristina Halvorson, in *Content Strategy for the Web*, defines it as
"planning for the creation, delivery, and governance of useful, usable content."

**Core content principles:**

| Principle | Description |
|-----------|-------------|
| **Useful** | Content must serve a user need or business goal. If it serves neither, remove it. |
| **Usable** | Content must be findable, readable, and actionable. Beautiful content that users cannot find is useless. |
| **Consistent** | Tone, terminology, and structure should be consistent across all content. |
| **Current** | Outdated content is worse than no content. It erodes trust and generates support tickets. |
| **Efficient** | One piece of content should serve its purpose once. Avoid duplicating content across sections. |

### Content Lifecycle

```mermaid
flowchart LR
    P["Plan<br/>Identify need,<br/>define requirements"]
    C["Create<br/>Write, review,<br/>approve"]
    PU["Publish<br/>Deploy,<br/>index, announce"]
    M["Maintain<br/>Update, monitor,<br/>measure"]
    A["Archive/Remove<br/>Retire outdated<br/>content"]

    P --> C --> PU --> M --> A
    M -->|"Content needs update"| C
    A -->|"New need identified"| P

    style P fill:#f39c12,stroke:#c47f10,color:#fff,font-weight:bold
    style C fill:#f5a962,stroke:#d48b3a,color:#fff
    style PU fill:#f5a962,stroke:#d48b3a,color:#fff
    style M fill:#f5a962,stroke:#d48b3a,color:#fff
    style A fill:#f7c99b,stroke:#d48b3a,color:#333
```

### Governance and Maintenance

Content governance defines who is responsible for content, what processes govern its
lifecycle, and how quality is maintained over time.

| Governance Element | Purpose | Example |
|-------------------|---------|---------|
| **Ownership** | Every piece of content has a named owner | "API docs: Engineering team lead" |
| **Review schedule** | Content is reviewed on a regular cadence | Quarterly review of all help articles |
| **Style guide** | Consistent voice, tone, and formatting rules | "Use active voice. Address the user as 'you.'" |
| **Terminology glossary** | Canonical terms for product concepts | "'Workspace' not 'project,' 'team,' or 'organization'" |
| **Sunset criteria** | When content should be archived | "If traffic < 10 views/month for 6 months, review for removal" |
| **Approval workflow** | Who must approve content before publication | "Draft > Tech review > Editorial review > Publish" |

---

## IA for Complex Applications

### Enterprise and SaaS IA Challenges

Complex applications face IA challenges that simple websites do not:

| Challenge | Description | Strategy |
|-----------|-------------|----------|
| **Feature growth** | New features added every sprint; navigation grows unbounded | Regular IA audits; limit top-level items to 7±2; use progressive disclosure |
| **Role-based views** | Different users need different subsets of features | Adaptive navigation based on role; show only relevant items |
| **Multi-tenancy** | Different customers configure the product differently | Allow navigation customization; provide sensible defaults |
| **Deep hierarchies** | Enterprise data has many levels (org > team > project > task > subtask) | Use breadcrumbs, search, and shortcuts to prevent deep drilling |
| **Cross-domain workflows** | Tasks that span multiple sections (e.g., "create invoice" touches Clients, Products, and Billing) | Contextual navigation and wizards that pull from multiple domains |

### Cross-Referencing and Polyhierarchy

In a strict hierarchy, each item has exactly one parent. In real products, items often
belong to multiple categories. A "Bluetooth Speaker" could live in "Electronics > Audio" and
"Gifts > Under $50."

**Solutions:**

1. **Primary placement + cross-references:** Place the item in its most natural category and
   add "See also" links from other relevant categories.
2. **Faceted classification:** Use metadata (tags, attributes) to allow items to appear under
   multiple facets without duplicating them in the hierarchy.
3. **Search compensation:** Accept that the hierarchy cannot represent every access path, and
   invest in search that surfaces items regardless of where they live in the tree.

### IA and Permissions

In products with role-based access control, the IA must account for content and features that
not all users can access.

| Approach | Behavior | When to Use |
|----------|----------|-------------|
| **Hide inaccessible items** | Navigation items the user cannot access are not shown | Simplifies the interface; user only sees what is relevant |
| **Disable inaccessible items** | Items are visible but grayed out / non-interactive | User knows the feature exists; useful for upselling |
| **Show with upgrade prompt** | Items are visible; clicking shows an upgrade message | SaaS products with tiered pricing |

**The risk of hiding:** If navigation items are hidden based on role, different users see
different navigation structures. This makes it harder to provide support ("Click Settings, then
Billing" -- but the user does not see Billing because they lack the permission). Document
role-specific navigation views and ensure support teams know which roles see which items.

### Scaling IA Over Time

As products grow, their IA must evolve. The key strategies:

1. **Regular IA audits.** Every 6--12 months, inventory all navigation items, measure usage
   (analytics), and identify items that are rarely accessed.
2. **Progressive disclosure.** Show only the most important items at the top level; reveal
   secondary items on hover, expand, or via "More" menus.
3. **Personalized navigation.** Use analytics to surface the sections each user accesses most
   frequently. "Recent" and "Favorites" sections adapt to individual usage patterns.
4. **Search as the scaling mechanism.** When navigation items exceed what a hierarchy can
   reasonably contain, invest in powerful search (command palettes, fuzzy matching,
   contextual suggestions).

---

## Key Takeaways

1. **IA rests on four interdependent systems:** organization, labeling, navigation, and search.
   You cannot redesign one without affecting the others.

2. **Task-based organization is usually the most user-friendly.** Users come to accomplish
   tasks, not to explore your product's internal structure. Organize by what users want to do.

3. **Labels are the interface between users and structure.** Use user language, not internal
   jargon. Test labels with card sorting, tree testing, and A/B tests.

4. **Card sorting reveals how users think; tree testing reveals whether your structure works.**
   Do card sorting first (to build the IA), then tree testing (to validate it).

5. **The similarity matrix is your most powerful card sort artifact.** High agreement (>70%)
   confirms groupings. Low agreement (<30%) confirms separations. Mid-range items are your
   design decisions.

6. **First-click correctness is the strongest predictor of task success.** If users click the
   right top-level category first, they will almost always find what they need. If they click
   wrong, they rarely recover.

7. **Content models are the design system of your content.** They ensure structural consistency
   across content created by different people over time.

8. **Content governance prevents content rot.** Assign owners, schedule reviews, define sunset
   criteria, and maintain a terminology glossary.

9. **Polyhierarchy is inevitable in complex products.** Accept that items will belong to
   multiple categories. Use cross-references, faceted classification, and search to handle it
   gracefully.

10. **IA must scale with the product.** Regular audits, progressive disclosure, personalized
    navigation, and investment in search keep IA manageable as features multiply.

---

## References

- Morville, Peter and Rosenfeld, Louis. *Information Architecture for the World Wide Web.* 3rd
  ed. O'Reilly Media, 2006.
  [https://www.oreilly.com/library/view/information-architecture-for/0596527349/](https://www.oreilly.com/library/view/information-architecture-for/0596527349/)

- Halvorson, Kristina and Rach, Melissa. *Content Strategy for the Web.* 2nd ed. New Riders,
  2012.
  [https://www.contentstrategy.com/](https://www.contentstrategy.com/)

- Spencer, Donna. *Card Sorting: Designing Usable Categories.* Rosenfeld Media, 2009.
  [https://rosenfeldmedia.com/books/card-sorting/](https://rosenfeldmedia.com/books/card-sorting/)

- Optimal Workshop -- Card Sorting and Tree Testing.
  [https://www.optimalworkshop.com/](https://www.optimalworkshop.com/)

- Nielsen Norman Group -- "Card Sorting: Uncover Users' Mental Models for Better Information
  Architecture."
  [https://www.nngroup.com/articles/card-sorting-definition/](https://www.nngroup.com/articles/card-sorting-definition/)

- Nielsen Norman Group -- "Tree Testing: Fast, Iterative Evaluation of Menu Labels and
  Categories."
  [https://www.nngroup.com/articles/tree-testing/](https://www.nngroup.com/articles/tree-testing/)

- Nielsen Norman Group -- "Faceted Search."
  [https://www.nngroup.com/articles/faceted-search/](https://www.nngroup.com/articles/faceted-search/)

- Kalbach, James. *Designing Web Navigation.* O'Reilly Media, 2007.
  [https://www.oreilly.com/library/view/designing-web-navigation/9780596528102/](https://www.oreilly.com/library/view/designing-web-navigation/9780596528102/)

- Covert, Abby. *How to Make Sense of Any Mess.* CreateSpace, 2014.
  [https://www.howtomakesenseofanymess.com/](https://www.howtomakesenseofanymess.com/)

- Krug, Steve. *Don't Make Me Think, Revisited.* New Riders, 2014.
  [https://sensible.com/dont-make-me-think/](https://sensible.com/dont-make-me-think/)

- Morville, Peter. "The User Experience Honeycomb."
  [https://semanticstudios.com/user_experience_design/](https://semanticstudios.com/user_experience_design/)

- Forrester Research -- "Must Search Be The Default Navigation Mechanism?"

- W3C -- "Web Content Accessibility Guidelines (WCAG) 2.1."
  [https://www.w3.org/TR/WCAG21/](https://www.w3.org/TR/WCAG21/)
