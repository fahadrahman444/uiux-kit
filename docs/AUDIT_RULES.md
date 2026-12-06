# SlopGuard Audit Rule Catalog (`v1.6.1 → v1.7`)

Every rule in [scripts/audit_engine.py](../scripts/audit_engine.py) reports a `verificationScope` (`static-ast`, `static-regex`, or `heuristic-regex`) so teams can distinguish compiler-verified checks from regex heuristics.

> **Run CLI rule listing:** `python3 scripts/audit_engine.py --list-rules`

| Rule ID | Severity | Verification Scope | Platforms | Detection & Purpose | Known Limitations | Remediation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `A11Y-001` | Blocker | `static-ast` / CSS | TSX/JSX, CSS | Interactive target `< 24×24px` (WCAG 2.5.8). | Dynamic runtime styles not evaluated statically. | Use `min-h-[44px] min-w-[44px]` (`>= 24×24px`). |
| `A11Y-002` | Blocker | `static-ast` | TSX/JSX | Icon-only interactive button/wrapper missing `aria-label` or `sr-only`. | Cross-file wrapper resolution requires `typescript` AST mode. | Add `aria-label` or `<span className="sr-only">`. |
| `A11Y-003` | Blocker | `static-regex` | TSX/JSX, CSS | Text contrast ratio `< 4.5:1` against resolved surface token. | Resolves static CSS vars and Tailwind palette tokens only. | Use high-contrast semantic tokens (`>= 4.5:1`). |
| `A11Y-004` | Major | `static-ast` / CSS | TSX/JSX, CSS | Motion/animation missing `prefers-reduced-motion` or `useReducedMotion()`. | Custom animation libraries outside CSS/Framer Motion not tracked. | Add `motion-reduce:animate-none` or `useReducedMotion()`. |
| `A11Y-005` | Blocker | `static-ast` | TSX/JSX (Web) | Sticky/fixed bar paired with anchored section missing `scroll-mt-*`. | No-op on `.swift`, `.dart`, `.kt`. | Add `scroll-mt-20` to anchored sections. |
| `A11Y-006` | Major | `static-regex` | TSX/JSX, CSS | `outline-none` without `forced-colors:` fallback outline. | No-op on native `.swift`/`.dart`/`.kt`. | Add `focus-visible:outline-2` + `forced-colors:`. |
| `A11Y-007` | Major | `static-ast` | Multi-file TSX | Inconsistent Help/Support link order across routes (WCAG 3.2.6). | Requires AST mode across `>= 2` TSX files. | Keep help links in identical relative order. |
| `A11Y-008` | Major | `static-ast` | TSX/JSX | Multi-step form missing `autoComplete` attributes (WCAG 3.3.7). | Requires AST form + step heuristics. | Add `autoComplete` or pre-fill defaults. |
| `TOKEN-001` | Major | `static-regex` | TSX/JSX, CSS | Hardcoded hex/rgb color bypassing design tokens. | Skips token definition files (`tokens.*`). | Replace raw hex with semantic token. |
| `TOKEN-002` | Minor | `static-regex` | TSX/JSX, CSS | Non-4px/8px spacing or rigid `100vh`. | Tailwind arbitrary bracket values only. | Use 4px/8px scale or `100dvh`. |
| `PERF-001` | Blocker | `static-regex` | TSX/JSX, CSS | Animated opacity on `backdrop-blur` or `mousemove` state thrash. | Heuristic on nearby class/animation tokens. | Separate static blur from animated opacity. |
| `PERF-002` | Major | `static-regex` | TSX/JSX, HTML | Raw `<iframe>` without `loading="lazy"` or facade. | Does not yet inspect native `WebView` components. | Add `loading="lazy"` or click-to-load facade. |
| `PERF-003` | Major | `static-regex` | TSX/JSX, HTML | `<img>` missing `width`/`height`/`aspect-*`. | Does not inspect native `<Image>` / `AsyncImage`. | Provide explicit dimensions or aspect container. |
| `SLOP-001` | Blocker | `static-regex` | TSX/JSX, CSS | Banned purple/indigo radial blur glow blobs. | Targets common Tailwind/CSS glow patterns. | Use solid surface tokens and hairline borders. |
| `SLOP-002` | Blocker | `static-ast` | TSX/JSX | Emoji character inside interactive UI primitive. | AST-verified in JSX children when `typescript` installed. | Replace emoji with crisp vector icon (`aria-hidden`). |
| `SLOP-003` | Major | `heuristic-regex` | TSX/JSX, HTML | Hardcoded vanity metric without source/date citation. | Heuristic keyword proximity check. | Attach verified footnote, `sourceNote`, or `dateRange`. |
| `SLOP-004` | Minor | `static-regex` | TSX/JSX, HTML | More than 1 uppercase eyebrow label per view. | Counts `uppercase` utility occurrences. | Limit uppercase eyebrows to `<= 1` per screen. |
| `SLOP-005` | Major | `heuristic-regex` | TSX/JSX, HTML | Unjustified identical 3-card grid (`grid-cols-3`). | Heuristic check excluding pricing tiers. | Use bento asymmetry or reserve for pricing tiers. |
| `SLOP-006` | Minor | `heuristic-regex` | TSX/JSX, HTML | Single-word italic/gradient headline accent. | Checks `<h1>`–`<h3>` inline `<em>`/`<span>`. | Use uniform typographic weight and solid text color. |
| `MOB-001` | Major | `static-regex` | RN, Flutter | `ScrollView.map()`, `ListView.map()`, or `FlatList` array-index `keyExtractor`. | Regex-based; does not parse Dart/TSX variable aliases. | Use `FlatList`/`FlashList`/`ListView.builder` with stable `id`. |
| `MOB-002` | Blocker | `static-regex` | RN, SwiftUI, Compose | Icon-only `TouchableOpacity`/`Pressable`, SwiftUI `Button`, or Compose `IconButton` missing accessibility label. | Regex window scan; native AST planned for v1.8. | Add `accessibilityLabel` or `contentDescription`. |
| `MOB-003` | Major | `static-regex` | SwiftUI, Flutter, Compose | Touch target `< 44pt` (SwiftUI) or `< 48dp` (Flutter/Compose). | Checks literal numeric frame/size modifiers only. | Ensure `>= 44pt` (iOS) / `>= 48dp` (Android) or `hitSlop`. |
| `MOB-004` | Major | `static-regex` | React Native | `allowFontScaling={false}` disables OS Dynamic Type / fontScale. | Detects literal `allowFontScaling={false}` prop. | Remove prop so text scales to 200%. |
