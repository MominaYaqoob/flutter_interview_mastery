# Day 19 — setState Mechanics & Rebuild Scope

**40-Day Flutter Mastery Course** · **Day 19 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 18](day_18_material3_theming.md)  
**Canonical Q-IDs:** `FF-B2`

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


---

## Production-Grade Runnable Code Example

Copy into `day_19_lab.dart` (Days 1–10) or `lib/day_19_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: LifecycleLab()));
class LifecycleLab extends StatefulWidget { const LifecycleLab({super.key}); @override State<LifecycleLab> createState() => _LifecycleLabState(); }
class _LifecycleLabState extends State<LifecycleLab> {
  int _ticks = 0;
  @override void initState() { super.initState(); debugPrint('initState'); }
  @override void dispose() { debugPrint('dispose'); super.dispose(); }
  @override Widget build(BuildContext context) {
    return Scaffold(appBar: AppBar(title: const Text('Lifecycle')), body: Center(child: Text('Ticks $_ticks')),
      floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _ticks++), child: const Icon(Icons.add)));
  }
}
```

**Run:**

```bash
flutter create day_19_lab && cd day_19_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. initState and dispose order (Tier-1 frequency)

**Question:** How does **initState and dispose order** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I start listeners and Timers in initState, cancel in dispose, and guard async completions with if (!mounted) return.

**Interviewer mindset:** didChangeDependencies runs when InheritedWidget deps change.
### Q2. initState rules?

**Senior answer:** super first; no setState; subscribe once.
### Q3. dispose rules?

**Senior answer:** Cancel timers/streams; super last.
### Q4. setState effect?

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

→ **[Day 20: InheritedWidget & Dependency Propagation](day_20_inherited_widget.md)** (Continue the path.)
