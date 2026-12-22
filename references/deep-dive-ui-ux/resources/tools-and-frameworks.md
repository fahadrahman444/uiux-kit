# Tools & Frameworks: A UI/UX Reference Guide

> The UI/UX tool landscape is vast and constantly shifting. This reference guide organizes the most relevant tools and frameworks into categories, providing a quick-reference for designers and developers who need to choose the right tool for the job. Every entry includes a brief description of what it does and why it matters.

---

## Table of Contents

- [Design Tools](#design-tools)
  - [UI Design](#ui-design)
  - [Prototyping](#prototyping)
  - [Diagramming & Whiteboarding](#diagramming--whiteboarding)
  - [Handoff & Inspection](#handoff--inspection)
- [CSS Frameworks & Libraries](#css-frameworks--libraries)
  - [Utility-First CSS](#utility-first-css)
  - [Component Libraries](#component-libraries)
  - [CSS-in-JS](#css-in-js)
  - [Animation](#animation)
- [Accessibility Tools](#accessibility-tools)
  - [Testing & Auditing](#testing--auditing)
  - [Development Libraries](#development-libraries)
  - [Screen Readers](#screen-readers)
- [UX Research Tools](#ux-research-tools)
  - [Usability Testing](#usability-testing)
  - [Analytics & Session Replay](#analytics--session-replay)
  - [Surveys](#surveys)
  - [A/B Testing & Experimentation](#ab-testing--experimentation)
- [Design System Tools](#design-system-tools)
  - [Documentation & Development Environment](#documentation--development-environment)
  - [Design Tokens](#design-tokens)
  - [Version Control for Design](#version-control-for-design)
- [Color Tools](#color-tools)
  - [Palette Generators](#palette-generators)
  - [Contrast Checkers](#contrast-checkers)
  - [Color Blindness Simulators](#color-blindness-simulators)
- [Typography Tools](#typography-tools)
  - [Font Pairing & Discovery](#font-pairing--discovery)
  - [Variable Fonts](#variable-fonts)
  - [Type Scale & Fluid Typography](#type-scale--fluid-typography)
- [How to Choose](#how-to-choose)

---

## Design Tools

### UI Design

These are the primary applications where interfaces are designed. The industry has largely consolidated around Figma, but alternatives serve important niches.

| Tool | Category | Description |
|------|----------|-------------|
| [Figma](https://www.figma.com/) | UI Design | The industry-standard collaborative design tool. Browser-based with real-time multiplayer editing, robust component systems, auto layout, variables, and an extensive plugin ecosystem. The default choice for most teams. |
| [Sketch](https://www.sketch.com/) | UI Design | The macOS-native design tool that pioneered modern UI design workflows. Still strong for symbol-based design systems and teams that prefer a native app experience. Mac only. |
| [Adobe XD](https://www.adobe.com/products/xd.html) | UI Design | Adobe's UI design tool with tight integration into the Creative Cloud ecosystem. Note: Adobe has shifted focus to Figma after the acquisition attempt; XD is in maintenance mode as of late 2023. |
| [Penpot](https://penpot.app/) | UI Design | The leading open-source design tool. Self-hostable, SVG-based, and built on open standards. An excellent choice for teams that need data sovereignty or want to avoid vendor lock-in. |
| [Framer](https://www.framer.com/) | UI Design / Site Builder | A design tool that doubles as a production site builder. Designs in Framer can be published directly as responsive websites, blurring the line between design and development. |

### Prototyping

Prototyping tools let you simulate interactions before writing production code, enabling faster validation and stakeholder alignment.

| Tool | Category | Description |
|------|----------|-------------|
| [Figma Prototyping](https://www.figma.com/prototyping/) | Prototyping | Built into Figma with support for transitions, smart animate, variables-driven logic, and component-level interactions. Sufficient for most prototyping needs without leaving the design tool. |
| [Principle](https://principleformac.com/) | Prototyping | A macOS app for designing animated and interactive interfaces. Excels at timeline-based animation design with a simple, focused interface. |
| [ProtoPie](https://www.protopie.io/) | Prototyping | Advanced prototyping with sensor input support (tilt, sound, camera), multi-device interaction, and conditional logic. Best for high-fidelity prototypes that simulate complex interactions. |
| [Framer](https://www.framer.com/) | Prototyping | Component-based prototyping with real React components, animations, and interactive logic. Prototypes feel production-quality because they use real code under the hood. |
| [InVision](https://www.invisionapp.com/) | Prototyping | A pioneer in cloud-based prototyping and collaboration. Note: InVision has significantly scaled back operations as of 2024; its Freehand product continues but the core prototyping tool is largely sunset. |
| [Play](https://www.createwithplay.com/) | Prototyping | Mobile-first prototyping directly on your phone. Design and test touch interactions natively on the device where they will be used. |

### Diagramming & Whiteboarding

These tools support the thinking, planning, and communication that happens before and alongside visual design.

| Tool | Category | Description |
|------|----------|-------------|
| [FigJam](https://www.figma.com/figjam/) | Whiteboarding | Figma's built-in whiteboarding tool for brainstorming, affinity mapping, user journey mapping, and workshops. Integrates directly with Figma design files. |
| [Miro](https://miro.com/) | Whiteboarding | The enterprise whiteboarding standard with hundreds of templates, voting, timers, and integrations. Best for cross-functional collaboration and workshop facilitation. |
| [Whimsical](https://whimsical.com/) | Diagramming | Clean, opinionated diagramming tool for flowcharts, wireframes, mind maps, and docs. Its constraints (limited styling options) are a feature — they keep diagrams focused. |
| [Excalidraw](https://excalidraw.com/) | Diagramming | Open-source, hand-drawn-style diagramming tool. Its sketch aesthetic communicates "this is a draft" and discourages premature critique of visual details. Runs entirely in the browser. |
| [tldraw](https://www.tldraw.com/) | Diagramming | An open-source infinite canvas with a hand-drawn aesthetic. Lightweight, fast, and embeddable in other applications. Free and extensible via its SDK. |
| [Lucidchart](https://www.lucidchart.com/) | Diagramming | Enterprise-grade diagramming with strong support for technical diagrams, flowcharts, org charts, and data-linked visuals. Integrates with major productivity suites. |

### Handoff & Inspection

Tools that bridge the gap between design and development by providing specifications, assets, and code references.

| Tool | Category | Description |
|------|----------|-------------|
| [Figma Dev Mode](https://www.figma.com/dev-mode/) | Handoff | Figma's built-in developer handoff mode. Provides CSS/iOS/Android code snippets, measurements, design token values, and component properties in a developer-oriented view. |
| [Zeplin](https://zeplin.io/) | Handoff | Dedicated handoff platform that generates style guides, specs, and code snippets from design files. Supports Figma, Sketch, and Adobe XD as sources. |
| [Storybook](https://storybook.js.org/) | Component Development | An open-source tool for building, documenting, and testing UI components in isolation. The standard for component-driven development across React, Vue, Angular, and web components. |
| [Supernova](https://supernova.io/) | Handoff / Design Systems | Converts design system data from Figma into documentation sites, code, and tokens. Automates the translation from design to development artifacts. |

---

## CSS Frameworks & Libraries

### Utility-First CSS

Utility-first frameworks provide low-level CSS classes that compose directly in HTML/JSX, trading traditional separation of concerns for colocation and speed.

| Tool | Category | Description |
|------|----------|-------------|
| [Tailwind CSS](https://tailwindcss.com/) | Utility-First CSS | The dominant utility-first CSS framework. Provides a design system as a set of constrained utility classes, purges unused CSS at build time, and supports arbitrary values when needed. Version 4 introduced a CSS-first configuration model. |
| [UnoCSS](https://unocss.dev/) | Utility-First CSS | An instant, on-demand atomic CSS engine. Fully customizable and framework-agnostic with presets that can emulate Tailwind, Windi, and other utility systems. Fastest build performance in class. |
| [Windi CSS](https://windicss.org/) | Utility-First CSS | A Tailwind-compatible utility framework with on-demand generation. Note: Windi CSS is no longer actively maintained as of 2023; its innovations (on-demand mode, attributify) were adopted by Tailwind and UnoCSS. |

### Component Libraries

Pre-built component libraries provide accessible, styled (or unstyled) UI components that accelerate development. They range from headless (logic only) to fully themed.

| Tool | Category | Description |
|------|----------|-------------|
| [shadcn/ui](https://ui.shadcn.com/) | Component Library | Not a package — a collection of copy-pasteable, customizable components built on Radix UI and Tailwind CSS. You own the code, so there is no dependency to manage. The most popular approach in the React/Next.js ecosystem. |
| [Radix UI](https://www.radix-ui.com/) | Headless Components | Unstyled, accessible component primitives for React. Provides the behavior and accessibility of complex components (dialogs, dropdowns, tooltips) without imposing any visual design. |
| [Headless UI](https://headlessui.com/) | Headless Components | Unstyled, accessible components from the Tailwind CSS team. Covers common patterns (menus, listboxes, dialogs, tabs) with full keyboard navigation and ARIA support. Supports React and Vue. |
| [Chakra UI](https://chakra-ui.com/) | Component Library | A modular, accessible component library for React with a well-designed theme system and style props API. Good balance between ease of use and customizability. |
| [Ant Design](https://ant.design/) | Component Library | A comprehensive design system and React component library from Alibaba. Excels at data-heavy enterprise applications with tables, forms, and complex layouts. |
| [MUI (Material UI)](https://mui.com/) | Component Library | The most widely used React component library, implementing Google's Material Design. Extensive component set with a powerful theming engine and both styled and unstyled options. |
| [Mantine](https://mantine.dev/) | Component Library | A full-featured React component library with 100+ hooks and components, built-in dark mode, and excellent TypeScript support. Known for its extensive hook library. |
| [Ariakit](https://ariakit.org/) | Headless Components | Low-level, accessible component primitives for React that emphasize composability and small bundle size. Designed to be the foundation layer for building custom component libraries. |
| [React Aria](https://react-spectrum.adobe.com/react-aria/) | Headless Components | Adobe's library of accessible component hooks for React. Provides behavior, accessibility, and internationalization — you provide the rendering. Part of the React Spectrum ecosystem. |
| [Ark UI](https://ark-ui.com/) | Headless Components | Framework-agnostic headless components from the creators of Chakra UI. Built on state machines for predictable behavior across React, Vue, and Solid. |
| [Park UI](https://park-ui.com/) | Component Library | Pre-styled components built on Ark UI and Panda CSS. Provides the visual layer on top of Ark UI's headless primitives. |
| [daisyUI](https://daisyui.com/) | Component Library | A Tailwind CSS plugin that provides component classes (btn, card, modal). Adds semantic class names to Tailwind without JavaScript, supporting any framework. |

### CSS-in-JS

CSS-in-JS solutions colocate styles with components, enabling dynamic styling, scoping, and integration with component props.

| Tool | Category | Description |
|------|----------|-------------|
| [Styled Components](https://styled-components.com/) | CSS-in-JS (Runtime) | The original CSS-in-JS library for React. Uses tagged template literals to write actual CSS in JavaScript. Runtime-based with dynamic styling support. |
| [Emotion](https://emotion.sh/) | CSS-in-JS (Runtime) | A performant CSS-in-JS library supporting both styled components and css prop patterns. Used as the styling engine for MUI and Chakra UI. |
| [Vanilla Extract](https://vanilla-extract.style/) | CSS-in-JS (Zero-Runtime) | Write styles in TypeScript with zero runtime cost — all CSS is extracted at build time. Type-safe theming and sprinkles (utility-class-like API) included. |
| [Panda CSS](https://panda-css.com/) | CSS-in-JS (Zero-Runtime) | A zero-runtime CSS-in-JS engine from the Chakra UI team. Combines the developer experience of CSS-in-JS with the performance of static CSS extraction. Supports utility patterns, recipes, and design tokens natively. |
| [StyleX](https://stylexjs.com/) | CSS-in-JS (Zero-Runtime) | Meta's CSS-in-JS solution used at scale across Facebook and Instagram. Compiles to atomic CSS classes for optimal deduplication and performance. Designed for large-scale applications. |
| [Linaria](https://linaria.dev/) | CSS-in-JS (Zero-Runtime) | Zero-runtime CSS-in-JS with a styled-components-like API. Styles are extracted to CSS files at build time, combining DX with performance. |
| [Pigment CSS](https://github.com/mui/pigment-css) | CSS-in-JS (Zero-Runtime) | MUI's zero-runtime CSS-in-JS library, designed as a replacement for Emotion in MUI v6+. Built on top of WyW-in-JS (What you Write in JS). |

### Animation

Tools and libraries for adding motion and animation to interfaces, from micro-interactions to complex choreographed sequences.

| Tool | Category | Description |
|------|----------|-------------|
| [Framer Motion](https://www.framer.com/motion/) | Animation (React) | The most popular React animation library. Declarative API for layout animations, gestures, shared layout transitions, and scroll-linked animations. Now called Motion. |
| [GSAP](https://gsap.com/) | Animation (Vanilla) | The GreenSock Animation Platform — a professional-grade JavaScript animation library that works everywhere. Unmatched performance and timeline sequencing for complex animations. |
| [Lottie](https://airbnb.io/lottie/) | Animation (After Effects) | Renders After Effects animations natively on web, iOS, and Android. Designers create animations in After Effects; developers play them back using the Lottie runtime. |
| [View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) | Animation (Native) | A browser-native API for animating transitions between DOM states or pages. Enables smooth page transitions in MPAs and SPAs without JavaScript animation libraries. |
| [CSS Animations & Transitions](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_animations) | Animation (Native) | Built-in browser capabilities for keyframe animations and property transitions. Often sufficient for simple micro-interactions without adding a dependency. |
| [Motion One](https://motion.dev/) | Animation (Vanilla) | A small, performant animation library built on the Web Animations API. Provides a simple API for complex animations with hardware acceleration. |
| [AutoAnimate](https://auto-animate.formkit.com/) | Animation (Framework-Agnostic) | A zero-config animation library that automatically animates DOM changes (additions, removals, moves). Drop it in and elements animate without explicit configuration. |
| [React Spring](https://www.react-spring.dev/) | Animation (React) | A physics-based animation library for React. Animations feel natural because they use spring physics rather than duration-based easing curves. |
| [Rive](https://rive.app/) | Animation (Interactive) | A design and animation tool for creating interactive, real-time animations that run natively on web, mobile, and games. State machines enable interactive animations without code. |

---

## Accessibility Tools

### Testing & Auditing

Tools for finding and reporting accessibility issues in existing interfaces.

| Tool | Category | Description |
|------|----------|-------------|
| [axe DevTools](https://www.deque.com/axe/devtools/) | Browser Extension | The gold standard for automated accessibility testing. Available as a browser extension, CLI, and CI integration. Powers accessibility auditing in many other tools. |
| [WAVE](https://wave.webaim.org/) | Browser Extension | A visual accessibility evaluation tool from WebAIM that overlays icons and indicators directly on the page, making issues easy to locate and understand. |
| [Lighthouse](https://developer.chrome.com/docs/lighthouse/) | Built-in (Chrome) | Google's built-in auditing tool that includes accessibility checks alongside performance, SEO, and best practices. Uses axe-core under the hood. Available in Chrome DevTools and as a CLI. |
| [Pa11y](https://pa11y.org/) | CLI / CI | An open-source command-line accessibility testing tool. Designed for CI/CD pipelines to catch accessibility regressions automatically on every deploy. |
| [Accessibility Insights](https://accessibilityinsights.io/) | Browser Extension | Microsoft's accessibility testing tool with guided manual assessments (FastPass) and automated checks. The guided flow helps testers who are new to accessibility. |
| [Stark](https://www.getstark.co/) | Plugin (Figma/Browser) | Accessibility tools integrated into the design workflow. Contrast checking, vision simulation, and WCAG compliance reporting directly in Figma and the browser. |
| [ARC Toolkit](https://www.tpgi.com/arc-platform/arc-toolkit/) | Browser Extension | A professional accessibility testing toolkit from TPGi. Provides detailed, standard-referenced reports for WCAG conformance evaluation. |

### Development Libraries

Libraries and tools that help developers build accessible components from the start.

| Tool | Category | Description |
|------|----------|-------------|
| [eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) | Linter Plugin | ESLint rules for accessibility in JSX. Catches common mistakes like missing alt text, invalid ARIA attributes, and non-interactive elements with click handlers at development time. |
| [React Aria](https://react-spectrum.adobe.com/react-aria/) | Component Hooks | Adobe's collection of React hooks that provide accessible behavior for UI components. Handles keyboard navigation, focus management, ARIA attributes, and internationalization. |
| [Radix Primitives](https://www.radix-ui.com/primitives) | Component Primitives | Unstyled, fully accessible UI component primitives. Each component handles complex accessibility requirements (focus trapping, ARIA, keyboard nav) so you can focus on styling. |
| [Ariakit](https://ariakit.org/) | Component Primitives | Accessible component primitives for React with a focus on composability. Provides hooks and components that handle ARIA patterns correctly out of the box. |
| [Downshift](https://www.downshift-js.com/) | Component Primitive | A set of primitives for building accessible combobox, select, and autocomplete components. Manages ARIA attributes and keyboard interactions for these notoriously complex patterns. |
| [@axe-core/react](https://github.com/dequelabs/axe-core-npm/tree/develop/packages/react) | Runtime Auditing | Logs accessibility violations to the browser console during development. Catches issues in the rendered DOM that static analysis cannot detect. |

### Screen Readers

Screen readers are assistive technologies that read the content of a screen aloud. Testing with them is essential for verifying real-world accessibility.

| Tool | Category | Description |
|------|----------|-------------|
| [VoiceOver](https://www.apple.com/accessibility/vision/) | Screen Reader (macOS/iOS) | Apple's built-in screen reader, available on macOS, iOS, and iPadOS at no cost. The primary screen reader for testing on Apple platforms. Activated with Cmd+F5 on Mac. |
| [NVDA](https://www.nvaccess.org/) | Screen Reader (Windows) | A free, open-source screen reader for Windows. The most popular free screen reader and a critical testing tool for Windows-based accessibility testing. |
| [JAWS](https://www.freedomscientific.com/products/software/jaws/) | Screen Reader (Windows) | The most widely used commercial screen reader. Industry standard in enterprise and government environments. Important to test with because it has unique behaviors. |
| [TalkBack](https://support.google.com/accessibility/android/answer/6283677) | Screen Reader (Android) | Google's built-in screen reader for Android. Essential for testing mobile accessibility on Android devices. Activated via Settings > Accessibility. |
| [Narrator](https://support.microsoft.com/en-us/windows/complete-guide-to-narrator-e4397a0d-ef4f-b386-d8ae-c172f109bdb1) | Screen Reader (Windows) | Microsoft's built-in screen reader for Windows. Less feature-rich than JAWS or NVDA but useful for quick testing since it requires no installation. |
| [Orca](https://wiki.gnome.org/Projects/Orca) | Screen Reader (Linux) | The default screen reader for the GNOME desktop environment on Linux. Important for testing on Linux-based systems. |

---

## UX Research Tools

### Usability Testing

Platforms for conducting moderated and unmoderated usability tests with real users.

| Tool | Category | Description |
|------|----------|-------------|
| [UserTesting](https://www.usertesting.com/) | Usability Testing | The enterprise standard for unmoderated remote usability testing. Access to a large participant panel with video recordings, transcription, and highlight reels. |
| [Maze](https://maze.co/) | Usability Testing | Rapid, unmoderated testing integrated with Figma, Sketch, and InVision prototypes. Provides quantitative metrics (success rate, misclick rate, time on task) alongside qualitative feedback. |
| [Lookback](https://lookback.io/) | Usability Testing | Moderated and unmoderated remote research with live observation, note-taking, and timestamped highlights. Strong support for mobile testing. |
| [Optimal Workshop](https://www.optimalworkshop.com/) | IA Research | A suite of information architecture research tools including card sorting (OptimalSort), tree testing (Treejack), first-click testing (Chalkmark), and surveys (Questions). |
| [Lyssna](https://www.lyssna.com/) | Usability Testing | Remote research platform (formerly UsabilityHub) for quick design validation through five-second tests, preference tests, click tests, and navigation tests. |
| [Dovetail](https://dovetail.com/) | Research Repository | A research repository and analysis platform for organizing, tagging, and synthesizing qualitative research data across studies. |
| [EnjoyHQ](https://www.enjoyhq.com/) | Research Repository | Centralized research repository for aggregating insights from multiple sources. Helps teams avoid repeating research and surface existing findings. |

### Analytics & Session Replay

Tools for understanding user behavior through quantitative data and visual replays.

| Tool | Category | Description |
|------|----------|-------------|
| [Amplitude](https://amplitude.com/) | Product Analytics | Event-based product analytics focused on user journeys, retention, and feature adoption. Powerful segmentation and funnel analysis for understanding how users navigate products. |
| [Mixpanel](https://mixpanel.com/) | Product Analytics | Event-based analytics with strong focus on user behavior tracking, cohort analysis, and funnel conversion. Self-serve analytics with a visual query builder. |
| [PostHog](https://posthog.com/) | Product Analytics | An open-source product analytics suite including event tracking, session replay, feature flags, A/B testing, and surveys. Can be self-hosted for full data control. |
| [Hotjar](https://www.hotjar.com/) | Heatmaps / Session Replay | Visual behavior analytics with heatmaps (click, scroll, move), session recordings, and feedback widgets. Reveals what users actually do versus what analytics numbers suggest. |
| [FullStory](https://www.fullstory.com/) | Session Replay | Enterprise-grade session replay with frustration detection (rage clicks, dead clicks, error clicks), funnel analysis, and DX data integration. |
| [Microsoft Clarity](https://clarity.microsoft.com/) | Heatmaps / Session Replay | A free session replay and heatmap tool from Microsoft. No traffic limits, no sampling. An excellent starting point for teams without a budget for commercial analytics tools. |
| [Plausible](https://plausible.io/) | Web Analytics | A lightweight, privacy-focused, open-source alternative to Google Analytics. No cookies, GDPR-compliant by default, and simple to understand. |
| [Heap](https://www.heap.io/) | Product Analytics | Auto-captures every user interaction without manual event instrumentation. Retroactively define events and funnels on data you already collected. |

### Surveys

Tools for collecting structured feedback from users at scale.

| Tool | Category | Description |
|------|----------|-------------|
| [Typeform](https://www.typeform.com/) | Survey | Conversational, one-question-at-a-time surveys that achieve high completion rates through thoughtful design. Logic jumps and integrations make it versatile. |
| [Google Forms](https://docs.google.com/forms/) | Survey | Free, simple survey creation integrated with Google Sheets for response collection. No frills, but effective for internal research and quick feedback. |
| [SurveyMonkey](https://www.surveymonkey.com/) | Survey | The enterprise survey platform with advanced question types, branching logic, benchmarking, and statistical analysis. Large template library for standard research needs. |
| [Tally](https://tally.so/) | Survey | A free, minimalist form builder with a Notion-like interface. Supports conditional logic, file uploads, and payments without requiring a paid plan. |
| [Sprig](https://sprig.com/) | In-Product Survey | In-product surveys triggered by user behavior. Captures contextual feedback at the moment of experience rather than after the fact. |

### A/B Testing & Experimentation

Platforms for running controlled experiments to validate design decisions with data.

| Tool | Category | Description |
|------|----------|-------------|
| [Optimizely](https://www.optimizely.com/) | Experimentation | The enterprise experimentation platform supporting A/B testing, multivariate testing, and feature experimentation across web, mobile, and server-side. |
| [LaunchDarkly](https://launchdarkly.com/) | Feature Flags | A feature management platform that enables gradual rollouts, A/B testing, and kill switches. Decouples deployment from release, enabling safe experimentation in production. |
| [Statsig](https://statsig.com/) | Experimentation | A modern experimentation platform with automated statistical analysis, feature gates, and dynamic config. Strong free tier for startups. Built by ex-Facebook engineers. |
| [Google Optimize](https://marketingplatform.google.com/about/optimize/) | Experimentation | **Sunset in September 2023.** Google's free A/B testing tool has been discontinued. Teams using it have migrated to Optimizely, VWO, or AB Tasty. Mentioned here because it appears in many existing guides. |
| [VWO](https://vwo.com/) | Experimentation | A conversion optimization platform with visual editor-based A/B testing, multivariate testing, split URL testing, and session recordings. |
| [AB Tasty](https://www.abtasty.com/) | Experimentation | An experimentation and personalization platform supporting A/B testing, feature flags, and AI-driven personalization. Strong in the European market. |
| [GrowthBook](https://www.growthbook.io/) | Experimentation | An open-source A/B testing and feature flagging platform. Connects to your existing data warehouse (BigQuery, Snowflake, etc.) for experiment analysis. Self-hostable. |

---

## Design System Tools

### Documentation & Development Environment

Tools for documenting, developing, and testing design system components.

| Tool | Category | Description |
|------|----------|-------------|
| [Storybook](https://storybook.js.org/) | Component Workshop | The industry standard for developing, documenting, and testing UI components in isolation. Supports React, Vue, Angular, Svelte, and web components. Addons ecosystem for accessibility testing, visual regression, and design tokens. |
| [Docusaurus](https://docusaurus.io/) | Documentation Site | Meta's open-source documentation framework built on React. Used by many design systems (including Chakra UI, Jest, and React Native) for building searchable, versioned documentation sites. |
| [Chromatic](https://www.chromatic.com/) | Visual Testing | A visual regression testing platform from the Storybook team. Captures screenshots of every component state and flags visual changes for review. Integrates directly with Storybook. |
| [Ladle](https://ladle.dev/) | Component Workshop | A lightweight, fast alternative to Storybook for React components. Built on Vite for near-instant startup and hot module replacement. |
| [Histoire](https://histoire.dev/) | Component Workshop | A Storybook alternative built for Vite-based projects (Vue, Svelte). Offers a clean, modern interface with fast build times and native framework integration. |
| [Astro Starlight](https://starlight.astro.build/) | Documentation Site | A documentation framework built on Astro. Fast by default, accessible, and designed specifically for technical documentation. Growing choice for design system docs. |
| [Zeroheight](https://zeroheight.com/) | Design System Docs | A dedicated design system documentation platform that syncs with Figma, Storybook, and code repositories. Designed specifically for design system documentation rather than general-purpose docs. |

### Design Tokens

Tools for defining, transforming, and distributing design decisions (colors, spacing, typography) as platform-agnostic tokens.

| Tool | Category | Description |
|------|----------|-------------|
| [Style Dictionary](https://amzn.github.io/style-dictionary/) | Token Transformation | Amazon's open-source build system for design tokens. Transforms tokens from a single source definition into platform-specific formats (CSS custom properties, iOS, Android, etc.). The most widely adopted token build tool. |
| [Figma Variables](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma) | Token Management | Figma's native variable system for defining colors, numbers, strings, and booleans with modes (light/dark, responsive breakpoints). The source of truth for tokens in design. |
| [Tokens Studio](https://tokens.studio/) | Token Management | A Figma plugin (formerly Figma Tokens) for managing design tokens in Figma with Git sync. Bridges the gap between design token definitions in Figma and code repositories. |
| [Theo](https://github.com/salesforce-ux/theo) | Token Transformation | Salesforce's design token transformation tool. Converts token definitions into multiple platform formats. Predates Style Dictionary and is used in the Lightning Design System. |
| [DTCG Format](https://tr.designtokens.org/format/) | Token Specification | The Design Tokens Community Group specification for a standard token file format. Not a tool but a specification that tools are converging on for interoperability. |
| [Cobalt UI](https://cobalt-ui.pages.dev/) | Token Transformation | A modern design token build tool that natively supports the DTCG format. Outputs CSS, Sass, JS/TS tokens from a single source. |

### Version Control for Design

Tools for managing design file versions, branching, and review workflows.

| Tool | Category | Description |
|------|----------|-------------|
| [Figma Branching](https://help.figma.com/hc/en-us/articles/360063144053-Create-branches-and-merge-changes) | Design Version Control | Figma's built-in branching feature for creating parallel versions of a design file. Supports branch reviews and merging, analogous to Git branches for code. |
| [Abstract](https://www.abstract.com/) | Design Version Control | **Significantly reduced operations as of 2023.** Previously the leading Git-for-design tool (Sketch-focused). Mentioned because it pioneered the concept of design version control with branches, commits, and merge requests. |
| [Figma Version History](https://help.figma.com/hc/en-us/articles/360038006754-View-a-file-s-version-history) | Version History | Figma's built-in auto-save with version history. Every change is tracked, and you can name versions, restore previous states, and compare changes over time. |

---

## Color Tools

### Palette Generators

Tools for creating harmonious, accessible color palettes.

| Tool | Category | Description |
|------|----------|-------------|
| [Coolors](https://coolors.co/) | Palette Generator | A fast, intuitive color palette generator. Lock colors you like and generate complementary ones. Supports palette extraction from images and accessibility checking. |
| [Adobe Color](https://color.adobe.com/) | Palette Generator | Adobe's color wheel tool with harmony rules (complementary, analogous, triadic), palette extraction from images, and a community library of curated palettes. |
| [Realtime Colors](https://www.realtimecolors.com/) | Palette Visualizer | Instantly visualize your color palette on a realistic website mockup. See how your colors work for text, backgrounds, buttons, and accents in context. |
| [Huemint](https://huemint.com/) | AI Palette Generator | An AI-powered palette generator that applies colors to realistic mockups (websites, logos, graphics) so you can evaluate them in context rather than as abstract swatches. |
| [Leonardo](https://leonardocolor.io/) | Palette Generator | Adobe's open-source tool for generating accessible color palettes based on desired contrast ratios. Ensures every generated color meets WCAG contrast requirements. |
| [Palette](https://palette.fm/) | AI Palette | AI-powered color palette generation from natural language descriptions. Describe a mood or concept and get a palette that matches. |
| [Happy Hues](https://www.happyhues.co/) | Palette Inspiration | A curated collection of color palettes applied to a real website layout. Demonstrates how palettes work in practice, not just as swatches. |
| [Color Hunt](https://colorhunt.co/) | Palette Community | A community-driven collection of hand-curated color palettes. Good for quick inspiration when you need a starting point. |

### Contrast Checkers

Tools for verifying that text and UI elements meet accessibility contrast requirements.

| Tool | Category | Description |
|------|----------|-------------|
| [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Contrast Checker | The most widely referenced contrast checking tool. Enter foreground and background colors to check WCAG AA and AAA compliance for normal and large text. |
| [Polypane Color Contrast](https://polypane.app/color-contrast/) | Contrast Checker | A modern contrast checker that supports both WCAG 2 and APCA (the proposed successor algorithm). Shows results for all WCAG levels simultaneously. |
| [APCA Contrast Calculator](https://www.myndex.com/APCA/) | Contrast Checker | The Accessible Perceptual Contrast Algorithm — a modern replacement for WCAG 2's contrast ratio formula. Accounts for font size, weight, and polarity (light text on dark vs. dark on light). Expected to be adopted in WCAG 3. |
| [Contrast](https://usecontrast.com/) | Contrast Checker (macOS) | A macOS menu bar app for quick contrast checking. Pick any two colors from your screen with a color picker and see instant WCAG results. |
| [Who Can Use](https://www.whocanuse.com/) | Contrast Simulator | Shows how a color combination appears to people with different types of vision deficiencies, along with the percentage of the population affected by each. |

### Color Blindness Simulators

Tools for simulating how designs appear to people with color vision deficiencies.

| Tool | Category | Description |
|------|----------|-------------|
| [Sim Daltonism](https://michelf.ca/projects/sim-daltonism/) | Color Blindness Simulator | A macOS/iOS app that simulates eight types of color blindness in real time. Hover over any part of your screen to see how it appears to color-blind users. |
| [Chrome DevTools](https://developer.chrome.com/docs/devtools/rendering/emulate-css/) | Color Blindness Simulator | Built into Chrome DevTools under Rendering > Emulate vision deficiencies. Simulates blurred vision, protanopia, deuteranopia, tritanopia, and achromatopsia directly in the browser. |
| [Stark](https://www.getstark.co/) | Color Blindness Simulator | An accessibility plugin for Figma that includes color blindness simulation, contrast checking, and vision simulation directly in the design tool. |
| [Pilestone Color Blind Simulator](https://pilestone.com/pages/color-blindness-simulator-1) | Color Blindness Simulator | Upload images to see how they appear under different types of color blindness. Useful for checking marketing materials and images. |

---

## Typography Tools

### Font Pairing & Discovery

Tools for finding, comparing, and pairing typefaces.

| Tool | Category | Description |
|------|----------|-------------|
| [Fontjoy](https://fontjoy.com/) | Font Pairing | An AI-powered font pairing tool that generates harmonious font combinations using deep learning. Adjust the contrast slider to control how similar or different the paired fonts are. |
| [Google Fonts](https://fonts.google.com/) | Font Library | The largest free, open-source font library with 1,500+ families. Includes variable fonts, a built-in type tester, and knowledge articles about typography best practices. |
| [Typewolf](https://www.typewolf.com/) | Font Inspiration | A curated gallery of fonts in use on real websites. The "Site of the Day" feature showcases excellent typography, and the font recommendations are consistently high quality. |
| [Font In Use](https://fontsinuse.com/) | Font Inspiration | An archive of typography in real-world applications across print, web, and signage. Useful for seeing how specific typefaces perform in different contexts. |
| [Fontshare](https://www.fontshare.com/) | Font Library | A free font service by Indian Type Foundry with high-quality, professionally designed typefaces. A more curated alternative to Google Fonts. |
| [Font Squirrel](https://www.fontsquirrel.com/) | Font Library | A curated collection of free, commercially licensed fonts. Includes a Webfont Generator for optimizing font files for web use. |
| [Fontpair](https://www.fontpair.co/) | Font Pairing | A collection of hand-curated Google Font pairings organized by pairing type (serif + sans, sans + sans, etc.). Each pairing is shown in a realistic layout. |

### Variable Fonts

Tools for exploring and working with variable fonts, which contain multiple styles in a single file.

| Tool | Category | Description |
|------|----------|-------------|
| [v-fonts.com](https://v-fonts.com/) | Variable Font Directory | A simple directory of variable fonts you can try in the browser. Filter by axes (weight, width, slant, optical size) and preview how fonts respond to variation. |
| [Wakamai Fondue](https://wakamaifondue.com/) | Font Inspector | Drag any font file onto this tool to discover what is inside it — axes, instances, OpenType features, character set, and CSS code for using it. The name means "What can my font do?" |
| [Axis-Praxis](https://www.axis-praxis.org/) | Variable Font Playground | An interactive playground for manipulating variable font axes in real time. Useful for understanding what each axis does and finding the right combination of values. |
| [Font Variation Description](https://variablefonts.io/) | Variable Font Resource | An educational resource explaining variable font technology, registered axes, and how to use variable fonts in CSS. |

### Type Scale & Fluid Typography

Tools for establishing consistent, mathematically harmonious type scales and fluid sizing.

| Tool | Category | Description |
|------|----------|-------------|
| [Type Scale](https://typescale.com/) | Type Scale Generator | A visual calculator for type scales by Jeremy Church. Choose a base size and ratio (major third, perfect fourth, golden ratio) and see the resulting scale with live preview. |
| [Utopia](https://utopia.fyi/) | Fluid Type & Space | A tool for generating fluid type scales and spacing scales that interpolate smoothly between viewport sizes using CSS clamp(). Eliminates breakpoint-based type size jumps. |
| [Fluid Type Scale Calculator](https://www.fluid-type-scale.com/) | Fluid Type Generator | Generates fluid typography CSS using clamp() with customizable min/max viewport widths and type scale ratios. Outputs ready-to-use CSS custom properties. |
| [Modular Scale](https://www.modularscale.com/) | Type Scale Calculator | Scott Kellum's modular scale calculator. Combine multiple ratios and bases to create complex, harmonious scales for typography and layout. |
| [Archetype](https://archetypeapp.com/) | Font Styling | An interactive tool for styling text with real-time adjustments to font size, line height, letter spacing, and other typographic properties. Outputs CSS. |

---

## How to Choose

Selecting tools depends on your team's size, technical stack, and priorities. Here is a decision framework:

### For a Solo Developer / Small Project

| Need | Recommended |
|------|-------------|
| Design | Figma (free tier) or Penpot |
| CSS Framework | Tailwind CSS |
| Components | shadcn/ui (React) or daisyUI (any framework) |
| Animation | CSS Animations + Framer Motion for complex needs |
| Analytics | PostHog (free tier) or Microsoft Clarity (free) |
| Accessibility | axe DevTools + Chrome DevTools |
| Color | Realtime Colors + WebAIM Contrast Checker |
| Typography | Google Fonts + Type Scale |

### For a Team / Production Application

| Need | Recommended |
|------|-------------|
| Design | Figma (paid) |
| CSS Framework | Tailwind CSS or Vanilla Extract |
| Components | Radix UI + custom styling, or MUI/Chakra UI |
| Design System Docs | Storybook + Chromatic |
| Tokens | Style Dictionary + Tokens Studio |
| Animation | Framer Motion + GSAP for complex sequences |
| Analytics | Amplitude or Mixpanel + Hotjar or FullStory |
| Experimentation | LaunchDarkly or Statsig |
| Accessibility | axe DevTools + eslint-plugin-jsx-a11y + manual screen reader testing |
| Research | Maze + Dovetail |

### For Enterprise / Large Design System

| Need | Recommended |
|------|-------------|
| Design | Figma (Enterprise) with branching |
| Components | Custom headless primitives (React Aria or Radix) with branded theme |
| Design System Docs | Storybook + Zeroheight or Supernova |
| Tokens | Style Dictionary + Figma Variables + DTCG format |
| Animation | GSAP (licensed) + Rive for interactive animations |
| Analytics | Amplitude + FullStory |
| Experimentation | Optimizely or Statsig |
| Accessibility | axe DevTools + Stark + regular JAWS/NVDA/VoiceOver audits |
| Research | UserTesting + Dovetail + Optimal Workshop |

> **Note:** The tool landscape changes rapidly. Tools sunset (Google Optimize, InVision, Abstract), new categories emerge (AI design tools, zero-runtime CSS), and incumbents shift (Figma's acquisition dynamics). Revisit your tool choices annually and avoid deep vendor lock-in where possible.
