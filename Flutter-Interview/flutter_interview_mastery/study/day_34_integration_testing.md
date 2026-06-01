# Day 34 — Integration Tests & Mocking

**40-Day Flutter Mastery Course** · **Day 34 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 33](day_33_unit_widget_testing.md)  
**Canonical Q-IDs:** `TS-*` integration

---

## Learning objectives

- Write unit tests for pure Dart
- Widget test with pump/pumpAndSettle
- Mock dependencies
- Choose integration test scope

---

## Topic Overview & Deep Engineering Theory

### 1. Unit vs widget vs integration

Unit tests pure Dart logic; widget tests pump widgets; integration tests drive full app on device.

**Engineering why:** Test pyramid reduces flake and speeds CI.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** 100% integration coverage — slow CI.
### 2. WidgetTester pump

Widget tests use testWidgets and finders like find.text and find.byType.

**Engineering why:** pumpWidget builds tree; pumpAndSettle waits for animations.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Missing pump after setState in tests.
### 3. Mock dependencies

mockito or manual fakes implement repository interfaces.

**Engineering why:** Tests inject fakes instead of real HTTP/DB.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Hitting production API in unit tests.
### 4. Integration scope

integration_test drives real plugins and navigation stacks.

**Engineering why:** Integration tests validate end-to-end on device/emulator.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Duplicating every widget test as integration.


---

## Production-Grade Runnable Code Example

Copy into `day_34_lab.dart` (Days 1–10) or `lib/day_34_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: TestPyramid()));
int formatPrice(int cents) => String.fromCharCode(36) + (cents / 100).toStringAsFixed(2);
class TestPyramid extends StatelessWidget { const TestPyramid({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: Text(formatPrice(1999))), body: const Center(child: Text('Test pyramid'))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: TapCounter()));
class TapCounter extends StatefulWidget { const TapCounter({super.key}); @override State<TapCounter> createState() => _TapCounterState(); }
class _TapCounterState extends State<TapCounter> { int c = 0; @override Widget build(BuildContext context) {
  return Scaffold(body: Text('Count $c'), floatingActionButton: FloatingActionButton(onPressed: () => setState(() => c++), child: const Icon(Icons.add))); }}
```

**Run:**

```bash
flutter create day_34_lab && cd day_34_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Unit vs widget vs integration (Tier-1 frequency)

**Question:** How does **Unit vs widget vs integration** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Most tests unit+widget; few integration for critical flows.

**Interviewer mindset:** Name tests by behavior not implementation.
### Q2. WidgetTester pump (Tier-1 frequency)

**Question:** How does **WidgetTester pump** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I pumpWidget under test, tap buttons with tester.tap, then expect(find.text('Done'), findsOneWidget).

**Interviewer mindset:** Use Key for stable finders.
### Q3. Mock dependencies (Tier-1 frequency)

**Question:** How does **Mock dependencies** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I pass FakePostRepo returning fixed list — verify UI without network.

**Interviewer mindset:** Override providers/blocs in tests.
### Q4. Integration scope (Tier-1 frequency)

**Question:** How does **Integration scope** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Login→home smoke test on CI emulator catches plugin wiring bugs.

**Interviewer mindset:** Patrol/ integration_test for multi-step flows.
### Q5. Unit test target?

**Senior answer:** Pure functions and classes without Flutter binding.
### Q6. testWidgets?

**Senior answer:** Widget test entry with WidgetTester.
### Q7. find.text?

**Senior answer:** Finder matching Text widget data.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Unit test target?

<details>
<summary>Click to reveal answer & explanation</summary>

Pure functions and classes without Flutter binding.

</details>

**2.** testWidgets?

<details>
<summary>Click to reveal answer & explanation</summary>

Widget test entry with WidgetTester.

</details>

**3.** find.text?

<details>
<summary>Click to reveal answer & explanation</summary>

Finder matching Text widget data.

</details>

**4.** pump vs pumpAndSettle?

<details>
<summary>Click to reveal answer & explanation</summary>

Single frame vs idle animations.

</details>

**5.** Mock repository why?

<details>
<summary>Click to reveal answer & explanation</summary>

Isolate UI from IO in tests.

</details>

**6.** golden tests?

<details>
<summary>Click to reveal answer & explanation</summary>

Compare rendered pixels to baseline.

</details>

**7.** Coverage goal?

<details>
<summary>Click to reveal answer & explanation</summary>

High on domain logic; pragmatic on UI.

</details>

**8.** CI flutter test?

<details>
<summary>Click to reveal answer & explanation</summary>

Runs unit+widget headless.

</details>

**9.** Integration driver?

<details>
<summary>Click to reveal answer & explanation</summary>

integration_test + device/emulator.

</details>

**10.** Flaky test fix?

<details>
<summary>Click to reveal answer & explanation</summary>

pumpAndSettle, fake async, remove timers.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 35: DevTools & Production Debugging](day_35_devtools_debugging.md)** (Continue the path.)
