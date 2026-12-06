# Apple iOS Human Interface Guidelines (App Rules)

Core platform rules for SwiftUI, UIKit, React Native (iOS), and Flutter (Cupertino/iOS) apps.

## 1. Navigation & Structure
- **Tab Bar (`TabView`):** Use for 3–5 top-level destinations; never exceed 5 tabs on iPhone or hide critical navigation behind hamburger menus.
- **Hierarchical Push (`NavigationStack`):** Preserve the native leading edge-swipe back gesture (`interactivePopGestureRecognizer`); avoid custom full-screen gestures that block it.
- **Modality & Sheets:** Use `.sheet` with detents (`.medium`, `.large`) for focused sub-tasks; always provide a clear dismiss affordance (Close/Cancel or drag indicator).

## 2. Typography & Dynamic Type
- **Semantic Text Styles:** Use system text styles (`.largeTitle`, `.title`, `.headline`, `.body`, `.callout`, `.caption`) rather than fixed pixel sizes so Dynamic Type scales cleanly up to `AX5` / `200%+`.
- **No Clipping:** Stack horizontal rows vertically or wrap text when `DynamicTypeSize.isAccessibilitySize` is active instead of truncating with `...`.

## 3. Color, Materials & Dark Mode
- **Semantic System Colors:** Prefer adaptive colors (`Color.primary`, `Color.secondary`, `.background`, `.secondarySystemBackground`) or explicit Light + Dark asset pairs—never invert light palettes mechanically.
- **Vibrancy & Materials:** Use native materials (`.regularMaterial`, `.thinMaterial`) for floating chrome over scrolling content rather than opaque heavy shadows.

## 4. Accessibility & Haptics
- **VoiceOver Labels:** Every icon-only `Button` or custom control must have `.accessibilityLabel(...)` (and `.accessibilityHint` when the outcome is non-obvious).
- **Reduce Motion:** Respect `@Environment(\.accessibilityReduceMotion)`—replace spring/scale/parallax transitions with simple opacity fades.
- **Tactile Feedback:** Use `.sensoryFeedback` (SwiftUI) or `UINotificationFeedbackGenerator` for key completions, warnings, and errors.

---
*Distilled with reference to Apple HIG and `ehmo/platform-design-skills` (MIT).*
