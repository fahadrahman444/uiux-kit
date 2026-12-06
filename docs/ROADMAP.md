# SlopGuard Roadmap (`v1.6.1 → v2.0`)

## Release Sequence

1. **v1.7 — Mobile Foundation** *(In Progress)*
   - Explicit coverage classification (`static-ast`, `static-regex`, `heuristic-regex`) & [AUDIT_RULES.md](AUDIT_RULES.md).
   - Improved audit accuracy, `--list-rules`, and actionable reporting.
   - Mobile screen archetypes ([mobile-screen-templates.json](../skills/ui-ux-pro-max/data/mobile-screen-templates.json)).
   - Dedicated Jetpack Compose dataset ([jetpack-compose.csv](../skills/ui-ux-pro-max/data/stacks/jetpack-compose.csv)).
   - Native project platform detection (`swiftui`, `jetpack-compose`, `flutter`, `react-native`).

2. **v1.8 — Native Development Support**
   - Language-aware AST auditing for Swift, Kotlin, and Dart.
   - Native screen templates & reusable component blueprints (SwiftUI, Compose, RN/Expo, Flutter).
   - Cross-platform design token compiler.
   - Multi-platform project token/rules initialization.

3. **v1.9 — Automated Quality Assurance**
   - Maestro E2E integration & platform UI test harnesses (XCTest, Compose UI Test, Flutter Integration Test).
   - Runtime VoiceOver / TalkBack accessibility validation.
   - Visual regression, Dynamic Type / `fontScale` (100% / 150% / 200%), and device-size testing.

4. **v2.0 — Complete Mobile UX Engineering Toolkit**
   - Offline-state, sync-conflict, deep-link, and app-lifecycle validation.
   - Localization (i18n / RTL) testing.
   - Motion and haptic code generators.
   - Mobile performance benchmarking & App Store / Play Store compliance checks.
