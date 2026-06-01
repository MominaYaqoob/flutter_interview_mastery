# Day 13 — StatefulWidget Lifecycle & setState

**40-Day Flutter Mastery Course** · **Day 13 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 12](day_12_three_trees.md)  
**Canonical Q-IDs:** `FF-B3`

---

## Learning objectives

- Order initState/dispose correctly
- Explain when setState rebuilds
- Lift state when siblings need data
- Avoid async setState after dispose

---

## Topic Overview & Deep Engineering Theory

### 1. initState and dispose order

initState runs once when State inserted; dispose runs when removed permanently. Never call setState after dispose.

**Engineering why:** Lifecycle bugs from async callbacks are interview favorites.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Subscribing in build instead of initState.
### 2. When setState rebuilds

setState marks element dirty and schedules rebuild of this State's build method subtree.

**Engineering why:** Understanding rebuild scope prevents performance issues.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** setState in parent when only child data changed — lift carefully.
### 3. Lifting state up

When two widgets display/edit same value, move state to nearest common ancestor and pass callbacks down.

**Engineering why:** Sibling widgets sharing data require common ancestor State or model.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Global mutable singleton for UI state.
### 4. mounted guard after async

Async gaps between await and setState may outlive widget. mounted is false after dispose.

**Engineering why:** setState after dispose causes exceptions and flaky tests.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using context after await without mounted check.


---

## Production-Grade Runnable Code Example

Copy into `day_13_lab.dart` (Days 1–10) or `lib/day_13_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: RebuildScope()));
class RebuildScope extends StatefulWidget { const RebuildScope({super.key}); @override State<RebuildScope> createState() => _RebuildScopeState(); }
class _RebuildScopeState extends State<RebuildScope> {
  int _a = 0;
  @override Widget build(BuildContext context) {
    debugPrint('parent build');
    return Scaffold(appBar: AppBar(title: const Text('Rebuild scope')), body: Column(children: [
      Text('Counter $_a'),
      const _StaticChild(),
      ElevatedButton(onPressed: () => setState(() => _a++), child: const Text('Increment')),
    ]));
  }
}
class _StaticChild extends StatelessWidget { const _StaticChild(); @override Widget build(BuildContext context) { debugPrint('static child build'); return const Text('Static sibling'); }}
```

**Run:**

```bash
flutter create day_13_lab && cd day_13_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. initState and dispose order (Tier-1 frequency)

**Question:** How does **initState and dispose order** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I start listeners and Timers in initState, cancel in dispose, and guard async completions with if (!mounted) return.

**Interviewer mindset:** didChangeDependencies runs when InheritedWidget deps change.
### Q2. When setState rebuilds (Tier-1 frequency)

**Question:** How does **When setState rebuilds** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Only the subtree below this State rebuilds — parent and sibling States stay intact unless their build reads changed InheritedWidget.

**Interviewer mindset:** const widgets skip rebuild work when parent rebuilds.
### Q3. Lifting state up (Tier-1 frequency)

**Question:** How does **Lifting state up** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I lift to parent StatefulWidget or provider rather than duplicating controllers in siblings.

**Interviewer mindset:** Provider/Riverpod avoid deep callback drilling.
### Q4. mounted guard after async (Tier-1 frequency)

**Question:** How does **mounted guard after async** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** After every await I check if (!mounted) return before setState or context use.

**Interviewer mindset:** Use cancel tokens for long operations.
### Q5. initState rules?

**Senior answer:** super first; no setState; subscribe once.
### Q6. dispose rules?

**Senior answer:** Cancel timers/streams; super last.
### Q7. setState effect?

**Senior answer:** Marks State dirty; schedules build.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** initState rules?

<details>
<summary>Click to reveal answer & explanation</summary>

super first; no setState; subscribe once.

</details>

**2.** dispose rules?

<details>
<summary>Click to reveal answer & explanation</summary>

Cancel timers/streams; super last.

</details>

**3.** setState effect?

<details>
<summary>Click to reveal answer & explanation</summary>

Marks State dirty; schedules build.

</details>

**4.** mounted property?

<details>
<summary>Click to reveal answer & explanation</summary>

False after dispose — guard async setState.

</details>

**5.** didUpdateWidget?

<details>
<summary>Click to reveal answer & explanation</summary>

Compare oldWidget when config changes.

</details>

**6.** deactivate vs dispose?

<details>
<summary>Click to reveal answer & explanation</summary>

deactivate temporary; dispose permanent removal.

</details>

**7.** Why lift state?

<details>
<summary>Click to reveal answer & explanation</summary>

Share mutable data between sibling widgets.

</details>

**8.** Ephemeral vs app state?

<details>
<summary>Click to reveal answer & explanation</summary>

Ephemeral local UI; app state in model layer.

</details>

**9.** BuildContext after async?

<details>
<summary>Click to reveal answer & explanation</summary>

Unsafe if widget unmounted — check mounted.

</details>

**10.** TickerProvider in initState?

<details>
<summary>Click to reveal answer & explanation</summary>

Create controllers after super.initState.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 14: Layout Constraints & Flex](day_14_layout_constraints.md)** (Continue the path.)
