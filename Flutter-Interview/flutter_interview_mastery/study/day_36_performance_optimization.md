# Day 36 — Performance Profiling & Optimization

**40-Day Flutter Mastery Course** · **Day 36 of 40**  
**Phase:** Phase 5 — Enterprise & Interview (Days 35–40)  
**Time:** 4–5 hours · **Prerequisites:** [Day 35](day_35_devtools_debugging.md)  
**Canonical Q-IDs:** `FF-I3`

---

## Learning objectives

- Profile frame times in DevTools
- Use const constructors
- Prefer ListView.builder for long lists
- Cache images and heavy layouts

---

## Topic Overview & Deep Engineering Theory

### 1. Frame budget and jank

Jank is missed frames from expensive build/layout/paint on UI thread.

**Engineering why:** 60fps means ~16ms per frame on UI isolate.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Optimizing without measuring.
### 2. const constructors

Canonical const instances are compile-time constants reused across rebuilds.

**Engineering why:** const widgets skip rebuild work when parent rebuilds.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Removing const for no reason.
### 3. ListView.builder for long lists

Builder creates visible children only — O(visible) not O(n).

**Engineering why:** Eager children allocate memory and layout cost.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Column with 1000 children.
### 4. Image cache and RepaintBoundary

cacheWidth/cacheHeight decode smaller bitmaps; RepaintBoundary isolates repaint.

**Engineering why:** Images and repaints dominate GPU work.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Huge full-res images in list tiles.


---

## Production-Grade Runnable Code Example

Copy into `day_36_lab.dart` (Days 1–10) or `lib/day_36_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: FrameBudgetUi()));
class FrameBudgetUi extends StatelessWidget { const FrameBudgetUi({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('16ms budget')), body: ListView.builder(itemCount: 100,
    itemBuilder: (_, i) => ListTile(title: Text('Optimized row $i'))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: ConstDemo()));
class ConstDemo extends StatelessWidget { const ConstDemo({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('const')), body: Column(children: const [
    Text('Static label'), SizedBox(height: 8), Icon(Icons.check),
  ])); }}
```

**Run:**

```bash
flutter create day_36_lab && cd day_36_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Frame budget and jank (Tier-1 frequency)

**Question:** How does **Frame budget and jank** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I profile before optimizing — DevTools shows whether Build or Raster dominates.

**Interviewer mindset:** Profile in profile mode not debug.
### Q2. const constructors (Tier-1 frequency)

**Question:** How does **const constructors** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I const Text, SizedBox, Padding when values fixed — reduces element update cost.

**Interviewer mindset:** const constructor requires all fields const.
### Q3. ListView.builder for long lists (Tier-1 frequency)

**Question:** How does **ListView.builder for long lists** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Feeds with hundreds of items use builder with itemExtent when row height fixed.

**Interviewer mindset:** itemExtent skips layout measurement.
### Q4. Image cache and RepaintBoundary (Tier-1 frequency)

**Question:** How does **Image cache and RepaintBoundary** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I set memCacheWidth on NetworkImage and wrap animated subtrees in RepaintBoundary.

**Interviewer mindset:** Use cached_network_image for disk+mem cache.
### Q5. Frame budget ms?

**Senior answer:** ~16ms for 60fps on UI thread.
### Q6. ListView.builder why?

**Senior answer:** Lazy build — constant visible work.
### Q7. const widget benefit?

**Senior answer:** Skipped rebuild when configuration unchanged.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Frame budget ms?

<details>
<summary>Click to reveal answer & explanation</summary>

~16ms for 60fps on UI thread.

</details>

**2.** ListView.builder why?

<details>
<summary>Click to reveal answer & explanation</summary>

Lazy build — constant visible work.

</details>

**3.** const widget benefit?

<details>
<summary>Click to reveal answer & explanation</summary>

Skipped rebuild when configuration unchanged.

</details>

**4.** RepaintBoundary?

<details>
<summary>Click to reveal answer & explanation</summary>

Isolates repaint to subtree.

</details>

**5.** cacheWidth on Image?

<details>
<summary>Click to reveal answer & explanation</summary>

Decodes smaller resolution saving memory.

</details>

**6.** DevTools Performance?

<details>
<summary>Click to reveal answer & explanation</summary>

Shows frame chart and timeline tracks.

</details>

**7.** What causes jank?

<details>
<summary>Click to reveal answer & explanation</summary>

Long sync work on UI isolate during frame.

</details>

**8.** ShrinkWrap cost?

<details>
<summary>Click to reveal answer & explanation</summary>

Layouts all children — expensive.

</details>

**9.** Opacity vs AnimatedOpacity perf?

<details>
<summary>Click to reveal answer & explanation</summary>

AnimatedOpacity cheaper than Opacity animating.

</details>

**10.** Profile before optimize?

<details>
<summary>Click to reveal answer & explanation</summary>

Measure — avoid premature micro-opts.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 37: CI/CD Pipelines for Flutter](day_37_cicd_pipelines.md)** (Continue the path.)
