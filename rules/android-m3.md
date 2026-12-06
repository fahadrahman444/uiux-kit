# Android Material Design 3 Guidelines (App Rules)

Core platform rules for Jetpack Compose, Android Views, React Native (Android), and Flutter (Material 3) apps.

## 1. Navigation & Predictive Back
- **Navigation Bar vs Rail:** Use `NavigationBar` (3–5 destinations) on compact phones (`< 600dp`), `NavigationRail` on medium/tablet widths, and `NavigationDrawer` for 6+ destinations.
- **Predictive Back & System Bar Insets:** Support Android predictive back animations and draw edge-to-edge (`enableEdgeToEdge()`) using `WindowInsets.safeDrawing` / `systemBarsPadding()` so content never collides with status or gesture bars.
- **Hardware Back Button (RN/Flutter):** Explicitly handle `BackHandler` / `PopScope` for multi-step flows, modals, and drawers.

## 2. Material You Color & Tonal Elevation
- **Color Roles:** Map UI to semantic Material 3 roles (`primary`, `onPrimary`, `primaryContainer`, `surface`, `surfaceContainerLow..High`, `onSurface`, `onSurfaceVariant`, `outline`, `error`).
- **Tonal Surface Hierarchy:** Express elevation through tonal surface containers (`surfaceContainerLow` → `surfaceContainerHigh`) rather than heavy drop shadows in dark theme.

## 3. Touch, Components & Typography
- **48×48dp Minimum Targets:** All interactive controls must occupy at least `48×48dp` touch area (`minimumInteractiveComponentSize()` in Compose).
- **M3 Type Scale:** Use `MaterialTheme.typography` roles (`display`, `headline`, `title`, `body`, `label`) and allow `sp` font scaling without fixed-height clipping.
- **Feedback:** Use `Snackbar` (with optional `Undo` action) for transient feedback, and `LocalHapticFeedback` for long-press/confirmations.

## 4. Accessibility (TalkBack)
- **Content Descriptions:** Provide `contentDescription` on all meaningful `Icon` / `Image` composables (`null` for purely decorative ones) and `semantics(mergeDescendants = true)` on compound list rows.

---
*Distilled with reference to Material Design 3 (`m3.material.io`) and `ehmo/platform-design-skills` (MIT).*
