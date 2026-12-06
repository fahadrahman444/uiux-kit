# Mobile App Design System Specification (`DESIGN.md`)

> Drop this file alongside `AGENTS.md` / `CLAUDE.md` so AI coding agents generate consistent, accessible, native-feeling mobile UI.

## 1. Visual Theme & Atmosphere
- **Platform Targets:** iOS (SwiftUI / Expo) · Android (Jetpack Compose / Flutter)
- **Density & Personality:** Grounded neutral surfaces, hairline separation, single primary action accent, zero glowing blur blobs.

## 2. Color Palette & Semantic Roles (Light & Dark)
| Semantic Role | Light Hex | Dark Hex | Usage |
| :--- | :--- | :--- | :--- |
| `surface.base` | `#FFFFFF` | `#0B0F17` | Primary screen canvas |
| `surface.raised` | `#F8FAFC` | `#131926` | Cards, grouped list rows, sheets |
| `surface.subtle` | `#F1F5F9` | `#1E293B` | Secondary pills, input fills |
| `text.primary` | `#0F172A` | `#F8FAFC` | Primary headings & body (`>= 7:1`) |
| `text.secondary` | `#475569` | `#CBD5E1` | Captions, metadata (`>= 4.5:1`) |
| `border.subtle` | `#E2E8F0` | `#273244` | Hairline dividers (`StyleSheet.hairlineWidth` / `1dp`) |
| `action.primary` | `#2563EB` | `#3B82F6` | Primary CTA fill |
| `action.primaryText` | `#FFFFFF` | `#FFFFFF` | Primary CTA label (`>= 4.5:1`) |
| `status.success` | `#059669` | `#10B981` | Confirmation & positive state |
| `status.warning` | `#D97706` | `#F59E0B` | Caution & pending state |
| `status.danger` | `#DC2626` | `#EF4444` | Destructive actions & errors |

## 3. Typography & Dynamic Type Scale
- **Font Family:** System native (`SF Pro` on iOS, `Roboto` on Android) to preserve legibility and Dynamic Type / `sp` scaling.
- **Type Ramp:**
  - `largeTitle` / `displaySmall`: `34pt` / `36sp` (Bold, line-height `1.15`)
  - `title1` / `headlineMedium`: `28pt` / `28sp` (Semibold, line-height `1.2`)
  - `headline` / `titleMedium`: `17pt` / `16sp` (Semibold, line-height `1.3`)
  - `body` / `bodyLarge`: `17pt` / `16sp` (Regular, line-height `1.45`)
  - `callout` / `bodyMedium`: `15pt` / `14sp` (Regular, line-height `1.4`)
  - `caption` / `labelMedium`: `12pt` / `12sp` (Medium, line-height `1.35`)
- **Scaling Guard:** Never disable `allowFontScaling` or truncate critical labels at `200%` text size; stack horizontal rows vertically when needed.

## 4. Component Stylings & States
- **Primary Button:** `minHeight: 48pt/dp` (minimum `44pt` iOS / `48dp` Android), `radius: 12`, `disabled` opacity `0.45`, loading spinner + `accessibilityState={{ busy: true }}`.
- **Input Field:** `minHeight: 48pt/dp`, `radius: 10`, visible label above field, inline error message below with `status.danger` + icon (never color alone).
- **Navigation Bar / Tab Bar:** 3–5 top-level destinations max; active indicator + text label (never icon-only tabs without labels).
- **Bottom Sheet / Modal:** Drag handle (`36×4pt`), safe-area bottom padding, swipe-to-dismiss + explicit Close button for VoiceOver/TalkBack.

## 5. Layout, Grid & Safe Areas
- **Spacing Scale:** `4pt` base (`4`, `8`, `12`, `16`, `20`, `24`, `32`, `48`).
- **Screen Gutters:** `16pt/dp` horizontal margin on compact phones, `24pt/dp` on tablets.
- **Safe Areas:** Always respect top status/Dynamic Island and bottom home-indicator insets (`SafeAreaView` / `WindowInsets.safeDrawing`).

## 6. Depth, Materials & Elevation
- **iOS:** Prefer subtle `1px` hairlines (`border.subtle`) and native blur materials (`.regularMaterial`) for floating bars.
- **Android (M3):** Use tonal surface elevation (`surface.raised` / `surfaceContainerLow..High`) over heavy dark-mode drop shadows.

## 7. Motion & Haptics
- **Motion Curves:** Short, compositor-safe transitions (`160–240ms` ease-out or damped spring); disable scale/parallax under `Reduce Motion`.
- **Haptics:**
  - `selection`: tab/segment/picker change
  - `impactLight`: toggle, pull-to-refresh threshold
  - `notificationSuccess` / `notificationError`: form submit, payment, destructive confirm

## 8. Do's and Don'ts
- **Do:** Virtualize all lists (`FlatList`/`FlashList`, `ListView.builder`, `LazyColumn`/`List`) with stable `id` keys; handle loading, empty, and error states on every screen.
- **Don't:** Use array index as list `key`, request permissions on cold launch, hardcode hex colors in components, or use raw emojis as UI icons.

## 9. Stack Token Mapping (Quick Reference)
- **SwiftUI:** `Color("SurfaceBase")`, `Font.body`, `.frame(minWidth: 44, minHeight: 44)`, `.sensoryFeedback(.success, trigger: ...)`
- **Expo / React Native:** `StyleSheet.create(...)`, `useSafeAreaInsets()`, `hitSlop={10}`, `Haptics.notificationAsync(...)`
- **Jetpack Compose:** `MaterialTheme.colorScheme.surface`, `MaterialTheme.typography.bodyLarge`, `Modifier.defaultMinSize(minWidth = 48.dp, minHeight = 48.dp)`
