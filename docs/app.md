## How to use this guide

Every substantive recommendation is labeled:

| Label | Meaning |
|---|---|
| **【Standard】** | A formal requirement (WCAG success criterion, platform API contract). Non-compliance is a defect. |
| **【Platform】** | Guidance from Apple HIG or Material Design. Follow unless there is a documented reason not to. |
| **【Heuristic】** | A contextual design principle. Requires judgment; validate with users. |

Sections 1–2 establish foundations. Sections 3–5 cover structural decisions. Sections 6–8 cover accessibility, lifecycle, and validation. Sections 9–10 are diagnostic and practical. Section 11 covers engineering-adjacent concerns. Section 12 is the reference library.

---

## 1. Foundational principles

### 1.1 Laws and heuristics

| Principle | Core idea | Mobile implication | Type |
|---|---|---|---|
| **Fitts's Law** | Acquisition time depends on distance and target size. | Primary actions in comfortable reach; touch targets large enough for a finger. | Heuristic |
| **Hick's Law** | Decision time rises with choice count and complexity. | Progressive disclosure; clear hierarchy; avoid option dumping. | Heuristic |
| **Gestalt principles** | People perceive grouped elements as wholes. | Proximity, similarity, common region in lists and forms. | Heuristic |
| **Jakob's Law** | Users expect familiar patterns. | Follow platform conventions; innovate only where the gain outweighs relearning cost. | Heuristic |
| **Tesler's Law** | Complexity is conserved; it lives in the system or the user. | Decide deliberately where complexity sits. Absorb it into the system when possible. | Heuristic |
| **Doherty Threshold** | Productivity rises when system response stays under ~400 ms. | Perceived responsiveness matters; design feedback loops, not just raw speed. *It is not a spinner deadline.* | Heuristic |
| **Direct manipulation** | Users interact with objects directly. | Gestures should feel physical; every gesture needs a visible affordance or non-gesture alternative. | Heuristic |
| **Visibility of system status** | Users need to know what is happening. | Loading, sync, progress, and error states are trust infrastructure. | Heuristic |
| **Error prevention and recovery** | Preventing errors beats reporting them; recovery must be possible. | Confirmation or undo for destructive actions; inline validation; graceful denial handling. | Heuristic |
| **Recognition over recall** | Users should not have to remember across screens. | Keep context in place; avoid memorized codes, paths, or prior selections. | Heuristic |
| **User control and freedom** | Users need a clear exit from unwanted states. | Predictable back; dismissible modals; no dead ends. | Heuristic |

**On Tesler's Law:** The strong formulation is that every application has an irreducible core of complexity. The designer decides whether the *system* absorbs it (automation, defaults, progressive disclosure) or the *user* bears it (manual configuration, multi-step flows). Mobile design should push complexity into the system wherever the trade-off is acceptable.

### 1.2 Cognitive constraints

Mobile users operate under divided attention, one-handed use, variable lighting, unreliable connectivity, and frequent interruption.

**Design for the distracted user:** chunk information; avoid sustained focus for routine tasks; preserve state automatically; reduce memory load by keeping context visible.

---

## 2. Mobile ergonomics and input

### 2.1 Thumb reach

The thumb zone is an **ergonomic model, not a fixed screen map**. Reachability depends on:

- Dominant hand (left vs. right).
- Device dimensions (phones now routinely exceed 6.5 in.).
- Hand and thumb size.
- Grip and posture.
- Whether the phone is held in one or both hands.

**Guidance 【Heuristic】:** Place frequently used actions in comfortable reach zones for the *target user population*. Validate layouts with both left-handed and right-handed users. Do not treat bottom-left as universally easiest. Remove the "used more than once per session" absolute — frequency, importance, task context, and reachability collectively determine placement.

### 2.2 Touch target sizing

Separate the three standards clearly:

| Source | Minimum | Level / type | Notes |
|---|---|---|---|
| **Apple HIG** | 44 × 44 pt | Platform recommendation | Touch-control guidance, not a WCAG criterion. |
| **Material Design 3** | 48 × 48 dp | Platform recommendation | Accessibility recommendation. |
| **WCAG 2.2 SC 2.5.8** | 24 × 24 CSS px | **Level AA** (minimum) | Includes a spacing exception; targets with sufficient spacing are exempt. |
| **WCAG 2.2 SC 2.5.5** | 44 × 44 CSS px | **Level AAA** (enhanced) | Enhanced target size criterion. |

**Units matter.** pt, dp, and CSS px are different. They do not convert 1:1.

**Spacing 【Heuristic】:** 8–16 px between adjacent targets is a reasonable starting point. It is not a compliance requirement. Expand hit areas with invisible padding rather than enlarging icons.

### 2.3 Gesture accessibility and discoverability

Split the section into two concerns.

**Accessibility requirements 【Standard — WCAG 2.2】:**

- **SC 2.5.1 Pointer Gestures:** multipoint and path-based gestures require a single-pointer alternative.
- **SC 2.5.7 Dragging Movements:** drag-only functionality requires a non-drag alternative (e.g., tap-to-move, move up/down buttons).
- **SC 2.5.2 Pointer Cancellation:** activation occurs on the up-event, not the down-event, unless essential.

Long press is a usability recommendation in most cases; it is not automatically covered by 2.5.1.

**Discoverability 【Heuristic】:** gestures without affordances are invisible. Pair them with visible cues (partial reveals, drag handles, onboarding hints), and never rely on the cue as the sole access method.

**Web vs. native:** WCAG's pointer-gesture criteria apply to web content interpreting pointer actions. Native apps should apply the *spirit* through platform accessibility actions (iOS accessibility actions; Android accessibility actions) but are not bound by SC 2.5.1 as a legal standard in the same way.

### 2.4 Safe areas, orientation, and adaptation

- **Safe areas 【Platform】:** inset critical content and controls. Bottom navigation extends to the edge but pads its content above the home indicator.
- **Orientation 【Platform】:** decide deliberately; test that keyboard, camera, and video flows remain usable.
- **Large screens and foldables 【Platform】:** use adaptive layouts (navigation rails, list-detail splits) rather than stretched phone layouts.

### 2.5 Haptics 【Heuristic】

Haptic feedback should **confirm** or **warn**; it should not decorate. Appropriate uses:

- Completion of a meaningful action (payment, send, save).
- Confirmation before or after a destructive action (platform-convention dependent).
- Physical metaphors (snap, detent, toggle).

Avoid haptics for routine taps, scrolling, and navigation. Always pair with visual or auditory feedback. Haptics should never be the sole channel.

**Platform note:** "Warn before destructive action" is **not** a universal convention. iOS typically uses haptics on confirmation and completion; Android's haptic patterns are documented in the Material guidance and vary by action type. Follow the platform's convention for the specific action rather than inventing a universal rule.

---

## 3. Navigation and information architecture

### 3.1 Navigation selection framework

Destination count is necessary but not sufficient. Choose based on **five** factors:

1. **Count** of top-level destinations.
2. **Frequency** of access per destination.
3. **Hierarchy** — are they at the same level?
4. **Switching** — does the user move between them frequently?
5. **Window size** — phone, foldable, tablet.

| Situation | Pattern | Notes |
|---|---|---|
| 3–5 top-level, similar frequency, frequent switching | Bottom navigation / tab bar | Each tab preserves its own back stack. |
| 3–7 top-level on larger windows | Navigation rail (Material) or adaptive tab bar (iOS) | Expanded rail replaces drawer where appropriate — but not automatically in every case. |
| Many destinations, secondary features | Drawer (phone) or rail (large) | Use window size and hierarchy, not count alone. |
| Single linear flow | Stack only | Checkout, setup, multi-step forms. |
| Contextual actions without leaving the screen | Bottom sheet | Modal or non-modal — see 3.6. |
| Focused task requiring full attention | Full-screen modal | Complex forms, media capture, immersive. |

### 3.2 Bottom navigation

**Use when:** 3–5 top-level, equal-importance destinations; frequent switching; independent navigation stacks per tab.

**Avoid when:** more than 5 destinations; clear hierarchy exists; destinations are used very unequally; content is sequential.

**Critical behavior:** preserve each tab's stack. Resetting a tab's state on switch is one of the most common and most damaging navigation mistakes.

**Platform:**
- iOS tab bar is a **floating Liquid Glass element** managed by the system (iOS 26+). **Do not hard-code 49/83 pt.** Use the native component and let the OS manage dimensions, safe areas, and adaptive presentation. The 49 pt content height is a historical reference point, not a current universal spec.
- Android bottom navigation: 3–5 items ideal, pill-shaped active indicator.

### 3.3 Stack navigation and back

**Back is layered, not a single action.** Resolve in order:

1. Dismiss open keyboard or temporary overlay.
2. Close a modal or bottom sheet.
3. Navigate to the previous screen in the current task.
4. Return to a previous activity/task.
5. Exit the app when no in-app destination remains (system handles this).

**Rules 【Platform】:**
- Back should follow the user's expected hierarchy.
- Do not hijack back for unrelated behavior.
- Deep links must produce a coherent back traversal (synthetic back stacks where needed).
- Confirm before discarding unsaved data.

**Platform divergence:**
- **iOS:** edge-swipe from the left is the system back gesture. Nav-bar back button is optional.
- **Android:** system back button/gesture. Predictive back (Android 14+) previews the destination.

### 3.4 Modal vs. push

- **Push:** hierarchical navigation. Back returns to the previous screen.
- **Modal:** focused task that interrupts. Dismissed by close or completion.

The mental models differ. Do not use modals for hierarchical navigation, and do not use pushes for self-contained tasks.

### 3.5 Navigation drawer

**Use when:** many top-level or secondary destinations; complex apps; phone-sized windows where a drawer is acceptable.

**Avoid when:** primary navigation is simple enough for a tab bar. Hiding primary destinations behind a hamburger reduces discoverability.

**Do not** treat the expanded navigation rail as an automatic replacement for every drawer. Choose based on window size, hierarchy, and which destinations are frequently used.

### 3.6 Bottom sheets

Two distinct variants:

- **Modal sheet** — interrupts; supports tap-outside and swipe-to-dismiss; blocks interaction behind it.
- **Non-modal / persistent sheet** — coexists with content; usually does not support tap-outside dismissal (dismiss via explicit close or drag handle).

Use for filters, sort, contextual actions, quick forms, previews. Avoid for complex multi-step flows or long reading. Provide a visible drag handle. Do not cover critical content behind the sheet.

### 3.7 Deep linking

Every notification, web link, and cross-app entry point is a deep link. Design requirements:

- Coherent back path (synthetic stack if needed).
- Ability to navigate up the hierarchy, not just exit.
- Consistent behavior whether arriving cold-start or warm-start.

---

## 4. State design

### 4.1 State categories

There are **five core states**, with variations:

1. **Loading**
2. **Success / populated**
3. **Empty** (first-use, cleared, no-results)
4. **Error** (load failure, save failure)
5. **Offline** (no connectivity, partial / stale data)

Plus cross-cutting variations: **partial results, stale content, permission-denied, sync conflict.**

Not every screen needs every state. The applicable states depend on the feature.

| State | Design requirement |
|---|---|
| First-use empty | Explain value; offer a clear first action. |
| Cleared empty | Acknowledge completion; offer a way to add more. |
| No-results empty | Explain why; suggest broadening or clearing filters. |
| Error | Plain-language explanation; provide retry. |
| Loading | Immediate feedback. Skeletons for predictable layouts; spinners for short, unknown waits. Test which actually improves the experience. |
| Offline | Preserve cached content; explain what is unavailable; offer retry on reconnect. |
| Partial / stale | Show what is available; mark stale content; do not block the whole screen. |
| Permission-denied | Explain what is unavailable and how to restore it; provide a fallback path. |

### 4.2 Perceived performance and feedback

- **Provide immediate feedback to user actions.**
- Show loading indicators when an operation takes long enough that the user needs reassurance — *not* because a 400 ms threshold has elapsed. The Doherty Threshold is about interaction responsiveness, not a spinner deadline.
- **Skeletons vs. spinners:** skeletons suit predictable layouts; spinners suit short or unknown waits. Do not assume skeletons are universally better. Test.
- **Optimistic UI** for low-risk actions (likes, saves, toggles), with background reconciliation.
- **Never leave a screen silent.** An unchanging screen reads as a broken app.

### 4.3 State preservation

Preservation must cover:

- Navigation (back stack, tab stacks).
- Backgrounding and resumption.
- Process termination (state restoration).
- Session expiration.
- Interrupted tasks (phone call, permission prompt, system dialog).

---

## 5. Platform design systems

### 5.1 Apple Human Interface Guidelines

**Current design principles (HIG):** Apple's current principle set is organized around **Purpose, Agency, Responsibility, Familiarity, Simplicity, and Craft** — reflecting an update that reintroduced and expanded the design principles page.

"Clarity, deference, and depth" remains a useful framing for the *visual* language (and is associated with the Liquid Glass aesthetic introduced with iOS 26), but it is not the current high-level principle set.

**Accessibility-first requirements 【Platform】:**
- 44 × 44 pt touch targets.
- VoiceOver labels, traits, actions on all meaningful elements.
- Respect Reduce Transparency and Reduce Motion — do not bypass system accessibility settings with custom opacity or motion.
- Ensure legibility against translucent backgrounds.

**Navigation:** Tab bar on iPhone; adaptive presentation on iPad; sidebars on macOS. The iOS 26 tab bar is a floating Liquid Glass capsule that sits above content and is managed by the system.

### 5.2 Material Design 3

M3 components are organized into six categories: action, containment, communication, navigation, selection, text input. The 2025 M3 Expressive update extends the expressive component set.

**Accessibility 【Platform】:**
- 48 × 48 dp touch targets.
- 4.5:1 text contrast; 3:1 contrast for interactive elements and focus indicators.
- Visible focus; keyboard operability; accessibility semantics.
- Disabled states: 38% content opacity, 12% background opacity.

**Navigation:** Bottom navigation (3–5) on phones; navigation rail (3–7) on larger windows; expanded navigation rail replaces drawer where appropriate. Navigation rails are designed for medium, expanded, large, or extra-large window sizes and can contain 3–7 destinations plus an optional FAB.

### 5.3 Key divergences

| Area | iOS | Android |
|---|---|---|
| Back | Edge-swipe from left; layered handling per section 3.3 | System back; predictive back (14+) |
| Touch minimum | 44 × 44 pt | 48 × 48 dp |
| Top-level nav | Floating tab bar (Liquid Glass) | Bottom navigation / rail |
| Modal | Sheet or full-screen cover | Bottom sheet or full activity |
| Active indicator | Tint | Pill + filled icon |
| Text scaling | Dynamic Type | Nonlinear font scaling (14+) |

---

## 6. Accessibility

### 6.1 Contrast 【Standard】

| Element | Minimum ratio |
|---|---|
| Normal text (< 18 pt) | 4.5:1 |
| Large text (≥ 18 pt or 14 pt bold) | 3:1 |
| UI components and focus indicators | 3:1 |

Never use color alone to convey information.

### 6.2 Text scaling 【Platform + Standard】

- **Native (iOS, Android):** support platform-native text scaling and test at the largest available accessibility settings. Android 14+ supports nonlinear font scaling up to 200%. iOS uses Dynamic Type. There is no universal "250%" native requirement.
- **Web content within an app (web views):** validate WCAG 2.2's **200% text resize** requirement (SC 1.4.4).

Avoid clipping, overlapping, hidden controls, or loss of functionality at larger text sizes.

### 6.3 Motor accessibility

- Minimum touch targets (Section 2.2).
- Gesture alternatives per WCAG 2.5.1 and 2.5.7, adapted through platform accessibility actions.
- Adequate spacing.
- Switch access and external keyboard support where feasible.

### 6.4 Cognitive accessibility

- Plain language; avoid jargon; label icons.
- Linear, predictable flows.
- Clear error messages explaining what happened and what to do.
- Extend or remove time limits where possible.

### 6.5 Motion and sensory accessibility

- Respect **Reduce Motion**; replace large transitions with cross-fades or instant changes.
- No autoplay video with sound.
- Haptics never the sole channel.
- Flashing content within safe thresholds.

### 6.6 Accessibility semantics by platform

**ARIA is a web standard.** Native apps must use platform APIs:

| Platform | Mechanism |
|---|---|
| iOS | VoiceOver accessibility labels, traits, actions, hints |
| Android | Accessibility semantics, content descriptions, custom accessibility actions |
| Web / web view | ARIA roles, accessible names, states where appropriate |

Do not describe ARIA as a general native-app requirement.

---

## 7. Product and lifecycle UX

### 7.1 Onboarding

- **Show value before asking for commitment.** Do not gate the first experience behind sign-up or a tutorial.
- **Teach in context**, not in skipped carousels.
- **End onboarding with a meaningful first action**, not a "Get Started" tap.
- **Allow skipping.**

### 7.2 Permissions

**Corrected rule:** Avoid permission requests without a clear user need. Request permissions when the relevant feature requires them — **unless the permission is essential to the app's initial functionality**, in which case a launch-time request is legitimate on both iOS and Android.

**Framework:** before the system prompt, explain:
1. **What** you want to access.
2. **Why** now — in the context of what the user is doing.
3. **What you will not do** with it.

**Timing:**
- Prime when the user attempts the relevant action.
- Do not request "Always" location upfront; ask for "While Using."
- Provide "Not Now."
- Match the OS wording; avoid vague phrasing.

**Denial handling:** distinguish two cases.
- **App can continue without the permission:** offer a "Continue without" path; explain how to restore access later in Settings.
- **App cannot function without the permission:** explain clearly and provide a path to Settings; do not pretend the feature exists.

**Pre-permission priming screens** generally improve grant rates compared with cold prompts. Treat "dramatically increase" as a directional claim; effectiveness depends on copy, timing, and context. Cite specific research when making quantitative claims.

**iOS note:** Provisional notification authorization (iOS 12+) delivers quietly without a prompt. Consider whether quiet delivery is acceptable before building a priming screen for notifications.

### 7.3 Notifications and privacy

- Notifications are a permission and a retention channel — design both.
- Group, prioritize, and support user control over frequency and type.
- Privacy-sensitive content should be hidden on the lock screen by default where appropriate.
- Do not use notifications for growth hacks that erode trust.

---

## 8. Research and validation

### 8.1 Method selection

| Method | Participants | Best for | Speed | Cost |
|---|---|---|---|---|
| Moderated remote | 5–8 per segment | Complex tasks; understanding *why* | 1–2 weeks | Medium |
| Unmoderated remote | 10–50 | Quick validation; quantitative signals | Days | Low |
| Guerrilla | 3–10 | Early concepts; real-world context | Hours | Very low |
| In-person lab | 5–8 | High-fidelity observation | 2–4 weeks | High |

No single method covers everything. Combine a qualitative method (to find comprehension and motor failures) with a quantitative method (to size the problem).

### 8.2 Sample size — corrected

**Qualitative usability testing:** Five participants is a useful *starting point* for iterative qualitative usability studies, letting you find almost as many usability problems as you would with many more test participants. Recruit additional participants when user groups have meaningfully different needs or behaviors. Five participants is **not** a guarantee of 85% problem coverage across all populations.

**Quantitative testing and A/B tests:** sample size depends on:

- Baseline conversion or task success rate.
- Minimum detectable effect.
- Significance threshold (α).
- Statistical power (1 − β).
- Number of variants.
- Experiment design.

There is no universal range. A small effect requires thousands per variant; a large effect may require far fewer. Use a sample-size calculator and state assumptions.

### 8.3 What to test on mobile

- Thumb reach (one-handed, both hands).
- Touch accuracy in realistic conditions (walking, sunlight, gloves).
- Back behavior across push, modal, deep link.
- State recovery: error, offline, denial.
- First-launch experience: is value clear before commitment?

### 8.4 Beyond usability testing

- Analytics: funnel, drop-off, adoption.
- A/B testing: quantitative comparison; not a substitute for *why*.
- Diary studies: behavior over time and in context.
- Accessibility audits: VoiceOver, TalkBack, large text, reduced motion, switch access.
- Performance measurement: startup, frame rate, interaction latency, crashes.

---

## 9. Anti-patterns

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| Touch targets below platform minimum | Miss, mistap, abandonment | 44 pt / 48 dp minimum; expand hit areas |
| Hamburger for primary navigation | Hides core destinations | Bottom navigation for 3–5 top-level |
| Permission request with no context | Denial spikes; trust erodes | Prime in context; offer "Not Now" |
| Silent screens | Reads as broken | Loading state, skeleton, or progress |
| Resetting tab state on switch | Users lose their place | Preserve each tab's stack |
| Hijacking back for unrelated behavior | Violates expectation | Follow layered back model |
| Modal overload | Interrupts context | Modals only for focused tasks |
| Ignoring safe areas | Content obscured | Inset critical content |
| Color-only status | Excludes colorblind users | Pair with icon, label, pattern |
| Tiny text at default | Unreadable for large populations | Support native text scaling |
| No offline/error state | App appears broken | Design offline and error states |
| Hard-coded platform dimensions | Breaks across OS versions | Use native components |

---

## 10. Audit toolkit

### 10.1 Checklist

**Ergonomics and input**
- [ ] Primary actions in comfortable reach for target users (test both hands).
- [ ] Touch targets meet platform minimums, with expanded hit areas where needed.
- [ ] Spacing between targets prevents accidental activation.
- [ ] Every gesture has a visible affordance and a non-gesture alternative.

**Navigation**
- [ ] Top-level destinations are visible (not behind a hamburger).
- [ ] Back follows the layered model; no unrelated business logic in back handlers.
- [ ] Tab state preserved on switch.
- [ ] Deep links produce coherent back traversal.
- [ ] Modals used only for focused tasks.

**State**
- [ ] Loading, empty, error, offline designed for every data-driven screen.
- [ ] Partial and stale data handled gracefully.
- [ ] Denied permissions have a documented fallback path.
- [ ] State survives backgrounding and process termination.

**Accessibility**
- [ ] Text contrast ≥ 4.5:1 / 3:1.
- [ ] Interactive elements ≥ 3:1.
- [ ] Layout usable at maximum native text scaling.
- [ ] VoiceOver / TalkBack labels on all meaningful elements.
- [ ] Reduce Motion and Reduce Transparency respected.

**Platform and adaptation**
- [ ] Safe areas respected; content not obscured.
- [ ] Orientation behavior deliberate and tested.
- [ ] Layouts adapt to tablets and foldables (rails, list-detail).
- [ ] Native components used for navigation, sheets, and system controls.

**Lifecycle and product**
- [ ] Onboarding shows value before asking for commitment.
- [ ] Permissions requested in context, with priming and denial handling.
- [ ] First-launch experience does not gate value behind sign-up.
- [ ] Notifications designed for control, not just delivery.

### 10.2 Exercises

1. **Thumb reach audit (both hands).** Map a daily-use screen to reach zones with the phone in the left and right hand. Identify one action to move.
2. **Touch target measurement.** Measure five controls against platform minimums and WCAG 2.5.8. Note any units confusion.
3. **State inventory.** Design first-use empty, no-results, error, and offline for one screen. Do not skip any.
4. **Back stack mapping.** Draw the back path for a deep-linked arrival and for a normal arrival. Check both traverse coherently.
5. **Permission priming redesign.** Find an app that asks for a permission cold. Redesign the flow to request in context with a "Not Now" and a documented denial path.
6. **Five-person guerrilla test.** Run a 5-person test focused on one-handed use and touch accuracy. Categorize failures as comprehension vs. motor.
7. **Accessibility pass.** Enable VoiceOver/TalkBack, maximum text size, and Reduce Motion. Complete the primary task.

---

## 11. Mobile-specific engineering considerations

### 11.1 Network and data constraints

- Slow and unstable networks are the norm, not the exception.
- Support offline-first where the feature allows; cache and reconcile.
- Retry with backoff; expose retry to the user.
- Respect metered connections for large downloads; offer preferences.
- Design for partial data (some loaded, some failed).

### 11.2 Mobile form UX

- Use the correct keyboard type for each field (email, number, decimal, URL).
- Support autofill and password managers.
- Validate inline, not only on submit.
- Preserve entered data across navigation and interruption.
- Use input masking only where it does not impede typing.
- Support paste for codes and one-time passwords.

### 11.3 Localization

- Design for text expansion (German and Finnish typically expand 30%+).
- Support RTL mirroring for layout, icons, and gesture direction.
- Localize date, time, number, and currency formats.
- Avoid embedding text in images.

### 11.4 App lifecycle

- Backgrounding: save state, pause media, release resources.
- Process termination: restore session and navigation state on relaunch.
- Session expiration: handle gracefully, with re-authentication that does not lose work.
- Interrupted tasks: phone call, permission dialog, OS update — resume without data loss.

### 11.5 Performance measurement

- **Startup time:** cold, warm, hot launch.
- **Frame rate:** dropped frames and jank on target devices.
- **Interaction latency:** tap-to-response and tap-to-result.
- **Crash rate and ANR rate.**
- **Network failures and retries.**
- Measure on real devices and real networks, not only simulators.

---

## 12. Reference library and glossary

### 12.1 Primary references

**Apple**
- Human Interface Guidelines — Design principles: `https://developer.apple.com/design/human-interface-guidelines/design-principles`
- Human Interface Guidelines — Tab bars: `https://developer.apple.com/design/human-interface-guidelines/tab-bars`
- Human Interface Guidelines — Accessibility: `https://developer.apple.com/design/human-interface-guidelines/accessibility`

**Android / Material**
- Material Design 3: `https://m3.material.io/`
- Navigation rail: `https://m3.material.io/components/navigation-rail`
- Layout and navigation patterns: `https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns`
- Runtime permissions: `https://developer.android.com/training/permissions/requesting`
- Navigation 3: `https://developer.android.com/jetpack/androidx/releases/navigation3`

**Standards**
- WCAG 2.2: `https://www.w3.org/TR/WCAG22/`
  - SC 2.5.1 Pointer Gestures
  - SC 2.5.5 Target Size (Enhanced) — AAA
  - SC 2.5.7 Dragging Movements
  - SC 2.5.8 Target Size (Minimum) — AA
  - SC 1.4.4 Resize Text — 200%
  - SC 1.4.11 Non-text Contrast

**Research**
- Nielsen Norman Group — How many test users: `https://www.nngroup.com/articles/how-many-test-users/`
- Nielsen, J. & Landauer, T. K. (1993). A mathematical model of the finding of usability problems. *CHI '93.*

**Primary sources for claims in this guide**

| Claim | Source |
|---|---|
| Apple design principles (Purpose, Agency, Responsibility, Familiarity, Simplicity, Craft) | Apple HIG — Design principles (2026 update) |
| iOS tab bar as floating Liquid Glass element | Apple HIG — Tab bars; iOS 26 design |
| 44 × 44 pt iOS minimum | Apple HIG — Layout / Touch |
| 48 × 48 dp Android minimum | Material Design 3 — Accessibility |
| 24 × 24 CSS px (AA) / 44 × 44 (AAA) | WCAG 2.2 SC 2.5.8 / 2.5.5 |
| Navigation rail 3–7 destinations | Material Design 3 — Navigation rail |
| Layered back handling | Android Developers — Back navigation |
| Nonlinear font scaling up to 200% | Android 14 release notes / Android Developers |
| Five-user heuristic (5 is a starting point, not a guarantee) | NN/g — How Many Test Users |
| Doherty Threshold | *Laws of UX* (Yablonski) |

### 12.2 Glossary

| Term | Definition |
|---|---|
| **Back stack** | Ordered list of screens the user has visited. |
| **Bottom sheet** | Surface that slides up from the bottom edge for contextual content/actions. |
| **Deep link** | Link that opens a specific screen inside an app, potentially via a synthetic back stack. |
| **Dynamic Type** | iOS system for user-controlled text scaling. |
| **Expanded navigation rail** | Material 3 navigation component for large screens. |
| **Hit area** | Tappable region, potentially larger than the visible bounds. |
| **Modal** | Presentation that interrupts context and must be dismissed. |
| **Nonlinear font scaling** | Android 14+ scaling that avoids clipping at large sizes. |
| **Predictive back** | Android 14+ preview of the back destination. |
| **Pre-permission priming** | Screen or message shown before the OS permission dialog. |
| **Progressive disclosure** | Revealing advanced options only when relevant. |
| **Safe area** | Screen region not obscured by hardware or system UI. |
| **Skeleton screen** | Placeholder layout shown while content loads. |
| **Thumb zone** | Ergonomic model of comfortably reachable screen area — not a fixed map. |
| **WCAG 2.2** | Web Content Accessibility Guidelines, v2.2. |
| **Synthetic back stack** | Constructed back history for deep-linked arrivals. |

---

## 13. The web-vs-app distinction, corrected

The distinction is real, but it is between **runtime environments, lifecycle models, and interaction conventions** — not absolute capabilities.

| Dimension | Typical web | Typical native app | Nuance |
|---|---|---|---|
| Input | Mouse, keyboard | Thumb, finger, gesture, voice | Web on mobile also uses touch. |
| Navigation | URL-driven, browser history | Stack, explicit routing | SPAs often manage navigation state explicitly; native apps can rely on system back conventions. |
| State | Session-based, reload-driven | Persistent, backgrounded | Native apps can lose in-memory state on process termination; PWAs can support offline. |
| Permissions | Browser prompts | OS runtime permissions | Both can defer or request in context. |
| Connectivity | Often assumed reliable | Unreliable is common | PWAs and many websites support offline. |
| Feedback | Visual and textual | Visual, haptic, auditory | Native has richer feedback channels. |
| Distribution | Search, links | App stores, review cycles | Review cycles add latency and fragmentation. |

The practical implication remains: designing a mobile *app* requires thinking about states, gestures, permissions, interruptions, and lifecycle from the start — not as adaptations layered on top of a web layout. But do not overstate the contrast: PWAs and modern web apps share many of these concerns.

---

## 14. Summary of corrections from the prior edition

1. Thumb zone reframed as an ergonomic model, not a fixed map; handedness and device size matter.
2. WCAG AA (24×24 CSS px) vs. AAA (44×44 CSS px) separated; spacing recast as heuristic.
3. Gesture section split into accessibility (2.5.1, 2.5.7) and discoverability; long press no longer implied to be covered by 2.5.1.
4. Back navigation corrected to the layered model (keyboard → overlay → screen → activity → system → exit).
5. iOS tab bar dimensions removed; native Liquid Glass component recommended.
6. Apple design principles updated to Purpose, Agency, Responsibility, Familiarity, Simplicity, Craft.
7. ARIA reframed as web-specific; native accessibility APIs given per platform.
8. 200%/250% text scaling separated into WCAG (web) and platform-native scaling (Android 14 nonlinear, up to 200%).
9. Five-user rule and A/B sample-size claims corrected to reflect effect size, power, and significance.
10. Doherty Threshold no longer framed as a spinner deadline.
11. State inventory corrected: five core states with variations.
12. Drawer recommendation no longer driven by destination count alone.
13. Permission timing corrected: avoid context-free requests, but allow launch-time when essential.
14. Haptics rule no longer presented as a universal platform convention.
15. Web-vs-app distinction nuanced (SPAs, PWAs, offline, process termination).
16. Document structure extended to 12 sections, including engineering considerations and a reference library.
17. Guidance labeled as **Standard**, **Platform**, or **Heuristic** throughout.
18. Material 3 navigation rail range (3–7) verified and cited.

---

