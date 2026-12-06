# Mobile App Ergonomics, Gestures & Lifecycle Rules

Mobile interfaces must be engineered thumb-first, keyboard-safe, and platform-native across iOS, Android, React Native, and Flutter.

## 1. Thumb Zone & Touch Targets
- **Platform Minimums:**
  - **iOS (Apple HIG):** Minimum interactive target of `44×44pt`.
  - **Android (Material 3):** Minimum interactive target of `48×48dp` (even when visual icon is `24dp`).
  - **React Native / Flutter:** Expand small icon buttons with `hitSlop` (`{ top: 10, bottom: 10, left: 10, right: 10 }`) or `ConstrainedBox(minWidth: 48, minHeight: 48)` / `MaterialTapTargetSize.padded`.
- **Target Separation:** Maintain at least `8pt`/`8dp` spacing between adjacent interactive controls to prevent accidental taps.
- **Sticky Bottom Actions:** Place primary conversion or confirmation actions in the bottom thumb zone above safe-area insets (`SafeAreaView` / `useSafeAreaInsets().bottom` / `WindowInsets.navigationBars`).

## 2. Safe Areas, Notches & Keyboard Avoidance
- **Hardware Insets:** Never place interactive controls or critical text under the status bar, Dynamic Island, camera cutout, or gesture home indicator.
- **Keyboard Occlusion:** Wrap all form screens in `KeyboardAvoidingView` (RN), `Scaffold(resizeToAvoidBottomInset: true)` (Flutter), or `.ignoresSafeArea(.keyboard, edges: .bottom)` / `ScrollView` (SwiftUI) so focused inputs and submit buttons remain visible.
- **Input Ergonomics:**
  - Set semantic keyboard types (`email-address`, `number-pad`, `decimal-pad`) and `textContentType` / `autofillHints` (`oneTimeCode`, `email`, `password`).
  - Support `returnKeyType` chaining (`next` → `done`) and tap-outside / drag-to-dismiss keyboard (`keyboardDismissMode="interactive"`).

## 3. Gestures, Scrolling & Lists
- **Virtualized Lists:** Never render long or unbounded lists with `ScrollView` + `.map()`. Use `FlatList`/`FlashList` (RN), `ListView.builder` (Flutter), `LazyVStack`/`List` (SwiftUI), or `LazyColumn` (Compose) with stable item IDs (never array index).
- **Gesture Conflicts:** Do not place horizontal swipeable carousels at the leading screen edge where they conflict with iOS interactive pop (`edge-swipe back`) or Android predictive back.
- **Destructive Swipes:** Pair swipe-to-delete with an Undo snackbar/toast or confirmation dialog.

## 4. Permissions, Onboarding & Lifecycle
- **Just-in-Time Permission Priming:** Never request camera, location, or push notification permissions on cold launch. Show a clear pre-prompt explaining the user benefit first.
- **Empty, Loading & Error States:**
  - Every async screen must handle **loading** (skeleton matching final layout), **empty** (clear next-action CTA), and **error** (actionable retry without blame).
- **Interrupted Flow Persistence:** Persist form drafts and navigation state across app backgrounding and OS process death.
- **Haptics & Audio:** Pair meaningful state transitions (success, destructive confirm, toggle) with subtle platform haptics (`UIImpactFeedbackGenerator`, `HapticFeedback`, `expo-haptics`)—never spam haptics on every scroll tick.

---
*Adapted with reference to Apple HIG, Material Design 3, and CC BY 4.0 work in `sezaakgun/human-interface-guidelines`.*
