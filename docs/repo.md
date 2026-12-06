### 📚 Guideline & Rule Repositories

These repos distill platform guidelines and UX principles into structured, often AI-agent-ready formats.

*   **`ehmo/platform-design-skills`**: A comprehensive skill pack containing **450+ rules** distilled from Apple HIG, Material Design 3, and WCAG 2.2. It covers iOS, iPadOS, macOS, watchOS, visionOS, tvOS, Android, and Web, making it useful for cross-platform projects.
*   **`sezaakgun/human-interface-guidelines`**: A platform-neutral guide with **18 chapters and ~580 rules** derived from Apple's HIG. It is designed to be practical for any interface and can also be used as a checklist during design work.
*   **`Meliwat/awesome-ios-design-md`**: This is slightly different—it contains **200 production-grade `DESIGN.md` files** reverse-engineered from the world's best apps (like Spotify). These files include exact hex codes, type ramps, and motion specs, and are structured so AI coding agents can generate pixel-matched UI.

### 🔍 Automated Audit Tools

These tools can help operationalize the audit checklist from your guide.

*   **`mobile-ux-audit`**: An agent-agnostic toolkit that scans a mobile codebase (React Native, Flutter, SwiftUI, etc.) and produces a prioritized, evidence-backed UX audit. It checks for touch targets, loading/empty/error states, accessibility, safe areas, navigation flow, and platform fit (HIG/Material).
*   **`mobile_audit.py` scripts**: Various repos contain Python scripts for automated mobile UX audits. For example, these scripts can check for issues like using an index as a key in a list (a performance bug) or detect custom fonts that deviate from native system fonts (SF Pro/Roboto).

### 🏗️ Design Systems & Component Specs

If you want production-ready component specifications, these repos are directly relevant.

*   **`promptdora/HIGDesign`**: A production-ready **SwiftUI design system** aligned with Apple HIG. It provides 35 components, design tokens, and themes for every Apple platform.
*   **`android/user-interface-samples`**: Official Android samples showing best practices for UI development. Note that this repository is **archived**, so it may not reflect the latest Material 3 Expressive updates.

### 🎯 Official Reference Implementations

*   **Material Design 3 (Official)**: The canonical source for Android design guidance, component specs, and implementation details is the official Material 3 site (`m3.material.io`). It is not a GitHub repo, but it is the primary reference your guide cites.
*   **Apple HIG (Official)**: The Apple Human Interface Guidelines are hosted on Apple's developer site (`developer.apple.com/design/human-interface-guidelines`), not GitHub. The repos above (like `platform-design-skills`) often scrape and structure this content for easier consumption.

