# Day 17 — CustomPainter & Custom Rendering

**40-Day Flutter Mastery Course** · **Day 17 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 16](day_16_input_gestures.md)  
**Canonical Q-IDs:** `FF-I4`

---

## Learning objectives

- Drive animations with AnimationController
- Choose AnimatedBuilder vs listener
- Paint with CustomPainter basics
- Dispose controllers properly

---

## Topic Overview & Deep Engineering Theory

### 1. AnimationController lifecycle

AnimationController drives tickers via vsync from TickerProviderStateMixin. It must be disposed to release resources.

**Engineering why:** Forgotten dispose on controllers is a top memory-leak interview trap.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Multiple controllers on SingleTickerProviderStateMixin.
### 2. AnimatedBuilder vs listener

AnimatedBuilder rebuilds only its builder subtree when animation ticks. addListener(() => setState) rebuilds entire State widget.

**Engineering why:** Rebuild scope matters for animation performance.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** setState on every tick for whole page.
### 3. CustomPainter basics

CustomPainter.paint receives Canvas and Size; shouldRepaint controls repaint optimization.

**Engineering why:** Charts and custom shapes use Canvas draw calls.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** shouldRepaint always true — jank on static data.
### 4. Implicit vs explicit animations

AnimatedContainer, AnimatedOpacity, Hero are implicit — Flutter manages animation when properties change.

**Engineering why:** Simple UI motion may not need controllers.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** AnimationController for simple color tween.


---

## Production-Grade Runnable Code Example

Copy into `day_17_lab.dart` (Days 1–10) or `lib/day_17_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: PaintDemo()));
class PaintDemo extends StatelessWidget { const PaintDemo({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('CustomPaint')), body: CustomPaint(painter: _RingPainter(progress: 0.65), child: const SizedBox.expand()));
}}
class _RingPainter extends CustomPainter {
  _RingPainter({required this.progress}); final double progress;
  @override void paint(Canvas canvas, Size size) {
    final center = Offset(size.width / 2, size.height / 2);
    final r = size.shortestSide * 0.35;
    final paint = Paint()..style = PaintingStyle.stroke..strokeWidth = 12..color = const Color(0xFF6750A4);
    canvas.drawArc(Rect.fromCircle(center: center, radius: r), -1.57, 6.28 * progress, false, paint);
  }
  @override bool shouldRepaint(covariant _RingPainter old) => old.progress != progress;
}
```

**Run:**

```bash
flutter create day_17_lab && cd day_17_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. AnimationController lifecycle (Tier-1 frequency)

**Question:** How does **AnimationController lifecycle** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I mix in SingleTickerProviderStateMixin, create the controller in initState, dispose in dispose, and drive animations with AnimatedBuilder.

**Interviewer mindset:** One mixin ticker per controller.
### Q2. AnimatedBuilder vs listener (Tier-1 frequency)

**Question:** How does **AnimatedBuilder vs listener** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap the animated subtree in AnimatedBuilder so only the Transform or Opacity repaints.

**Interviewer mindset:** CurvedAnimation adds easing without extra controllers.
### Q3. CustomPainter basics (Tier-1 frequency)

**Question:** How does **CustomPainter basics** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I implement shouldRepaint to return false when data unchanged — interviewers ask about unnecessary repaints.

**Interviewer mindset:** RepaintBoundary isolates expensive painters.
### Q4. Implicit vs explicit animations (Tier-1 frequency)

**Question:** How does **Implicit vs explicit animations** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For color/size toggles I use AnimatedContainer; for shared element route transitions I use Hero with matching tags.

**Interviewer mindset:** Hero requires matching tag in both routes.
### Q5. AnimationController needs?

**Senior answer:** vsync TickerProvider and dispose.
### Q6. AnimatedBuilder benefit?

**Senior answer:** Localizes rebuilds to animated subtree.
### Q7. shouldRepaint?

**Senior answer:** Skip repaint when visual data unchanged.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** AnimationController needs?

<details>
<summary>Click to reveal answer & explanation</summary>

vsync TickerProvider and dispose.

</details>

**2.** AnimatedBuilder benefit?

<details>
<summary>Click to reveal answer & explanation</summary>

Localizes rebuilds to animated subtree.

</details>

**3.** shouldRepaint?

<details>
<summary>Click to reveal answer & explanation</summary>

Skip repaint when visual data unchanged.

</details>

**4.** Implicit animation examples?

<details>
<summary>Click to reveal answer & explanation</summary>

AnimatedContainer, AnimatedOpacity, Hero.

</details>

**5.** CurvedAnimation?

<details>
<summary>Click to reveal answer & explanation</summary>

Applies Curve to controller without rebuilding curve logic.

</details>

**6.** Tween?

<details>
<summary>Click to reveal answer & explanation</summary>

Maps controller 0-1 to typed range.

</details>

**7.** TickerMode?

<details>
<summary>Click to reveal answer & explanation</summary>

Disables tickers when screen off-screen.

</details>

**8.** Staggered animations?

<details>
<summary>Click to reveal answer & explanation</summary>

Interval on controller splits child timings.

</details>

**9.** Performance profile?

<details>
<summary>Click to reveal answer & explanation</summary>

DevTools shows expensive paint during animation.

</details>

**10.** Hero flight?

<details>
<summary>Click to reveal answer & explanation</summary>

Overlay animates between matching Hero tags.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 18: Material 3 Theming & Design System](day_18_material3_theming.md)** (Continue the path.)
