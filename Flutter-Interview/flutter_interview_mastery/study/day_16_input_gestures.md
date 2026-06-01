# Day 16 — Input, Focus & Gestures

**40-Day Flutter Mastery Course** · **Day 16 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 15](day_15_scrolling_slivers.md)  
**Canonical Q-IDs:** `FF-B` gestures

---

## Learning objectives

- Use GestureDetector vs InkWell
- Understand hit test behavior
- Combine pan/tap/long-press
- Relate gestures to accessibility

---

## Topic Overview & Deep Engineering Theory

### 1. GestureDetector vs InkWell

InkWell shows splash within Material; GestureDetector is lower-level with no visual feedback unless you add it.

**Engineering why:** Material touch feedback vs raw gesture handling is a frequent UI question.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** InkWell without Material — splash clipped or missing.
### 2. Hit testing behavior

Hit tests traverse render tree front-to-back; GestureArena resolves competing gestures on the same pointer.

**Engineering why:** Gesture arena and hit test order explain mysterious touch bugs.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Stack child order — last child wins hit test on overlap.
### 3. Combining pan, tap, long-press

HorizontalDragGestureRecognizer competes with TapGestureRecognizer; long press has a time threshold.

**Engineering why:** Custom interactions require knowing gesture disambiguation delays.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Competing parent and child both handling pan — use behavior: HitTestBehavior.
### 4. Gestures and accessibility

Semantics widgets expose actions to screen readers; minimum 48dp touch targets are Material guidance.

**Engineering why:** Touch targets and semantics must align for a11y compliance.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Icon-only buttons without semantic labels.


---

## Production-Grade Runnable Code Example

Copy into `day_16_lab.dart` (Days 1–10) or `lib/day_16_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: DragCounter()));

class DragCounter extends StatefulWidget {
  const DragCounter({super.key});
  @override
  State<DragCounter> createState() => _DragCounterState();
}

class _DragCounterState extends State<DragCounter> {
  double _dx = 0;
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Drag')),
      body: Center(
        child: GestureDetector(
          onHorizontalDragUpdate: (d) => setState(() => _dx += d.delta.dx),
          child: Transform.translate(
            offset: Offset(_dx, 0),
            child: Container(width: 120, height: 120, color: Colors.teal, child: const Center(child: Text('Drag me'))),
          ),
        ),
      ),
    );
  }
}
```

**Run:**

```bash
flutter create day_16_lab && cd day_16_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. GestureDetector vs InkWell (Tier-1 frequency)

**Question:** How does **GestureDetector vs InkWell** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use InkWell for tappable Material list tiles and GestureDetector when I need custom hit targets or combine gestures without Material ancestor.

**Interviewer mindset:** Material widget ancestor required for InkWell splash.
### Q2. Hit testing behavior (Tier-1 frequency)

**Question:** How does **Hit testing behavior** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** When taps fail I check Stack order, IgnorePointer/AbsorbPointer, and whether a transparent widget sits on top absorbing hits.

**Interviewer mindset:** Use Listener for raw pointer down/move/up without gesture disambiguation.
### Q3. Combining pan, tap, long-press (Tier-1 frequency)

**Question:** How does **Combining pan, tap, long-press** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For draggable cards I use onHorizontalDragUpdate; for double-tap zoom I ensure drag recognizers don’t win the arena incorrectly.

**Interviewer mindset:** RawGestureDetector for custom gesture factory composition.
### Q4. Gestures and accessibility (Tier-1 frequency)

**Question:** How does **Gestures and accessibility** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap interactive widgets with Semantics(button: true, label: ...) and ensure InkWell padding meets touch target size.

**Interviewer mindset:** Test with TalkBack/VoiceOver not just visual tap.
### Q5. InkWell vs GestureDetector?

**Senior answer:** InkWell Material splash; GestureDetector raw callbacks.
### Q6. Hit test order in Stack?

**Senior answer:** Last painted child typically wins on overlap.
### Q7. Gesture arena?

**Senior answer:** Competing recognizers resolve which gesture wins.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** InkWell vs GestureDetector?

<details>
<summary>Click to reveal answer & explanation</summary>

InkWell Material splash; GestureDetector raw callbacks.

</details>

**2.** Hit test order in Stack?

<details>
<summary>Click to reveal answer & explanation</summary>

Last painted child typically wins on overlap.

</details>

**3.** Gesture arena?

<details>
<summary>Click to reveal answer & explanation</summary>

Competing recognizers resolve which gesture wins.

</details>

**4.** onPan vs onHorizontalDrag?

<details>
<summary>Click to reveal answer & explanation</summary>

Pan any direction; horizontal drag axis-locked.

</details>

**5.** IgnorePointer?

<details>
<summary>Click to reveal answer & explanation</summary>

Subtree skips hit testing entirely.

</details>

**6.** AbsorbPointer?

<details>
<summary>Click to reveal answer & explanation</summary>

Stops hits from reaching widgets below.

</details>

**7.** Minimum touch target?

<details>
<summary>Click to reveal answer & explanation</summary>

Material recommends 48x48 logical pixels.

</details>

**8.** Semantics label purpose?

<details>
<summary>Click to reveal answer & explanation</summary>

Screen reader announcement text.

</details>

**9.** Long press delay?

<details>
<summary>Click to reveal answer & explanation</summary>

Platform-defined; competes with tap in arena.

</details>

**10.** HitTestBehavior.translucent?

<details>
<summary>Click to reveal answer & explanation</summary>

Widget receives hits but allows targets below too.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 17: CustomPainter & Custom Rendering](day_17_custom_paint.md)** (Continue the path.)
