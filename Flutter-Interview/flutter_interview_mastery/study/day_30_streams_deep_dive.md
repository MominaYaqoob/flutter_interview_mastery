# Day 30 — Streams Deep Dive & StreamBuilder

**40-Day Flutter Mastery Course** · **Day 30 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 29](day_29_json_serialization.md)  
**Canonical Q-IDs:** Streams

---

## Learning objectives

- Build streams with StreamController
- Compare broadcast vs single-subscription
- Use StreamBuilder in UI
- Cancel subscriptions properly

---

## Topic Overview & Deep Engineering Theory

### 1. StreamController

StreamController.broadcast allows multiple listeners; single-subscription for one consumer.

**Engineering why:** Controllers bridge imperative events to Stream API.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Adding events after close.
### 2. Broadcast vs single-subscription

Single-subscription streams allow one listener; broadcast supports many.

**Engineering why:** Wrong choice causes runtime 'already listened' errors.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Two StreamBuilders on single-subscription stream.
### 3. StreamBuilder in UI

AsyncSnapshot has waiting, active, done states with data/error.

**Engineering why:** StreamBuilder handles connectionState and data snapshots.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Creating new Stream inside build every frame.
### 4. Subscription cancel

StreamSubscription.cancel in dispose stops events.

**Engineering why:** Leaked subscriptions drain battery and cause setState after dispose.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** listen in build without cancel.


---

## Production-Grade Runnable Code Example

Copy into `day_30_lab.dart` (Days 1–10) or `lib/day_30_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: StreamCtrlDemo()));
class StreamCtrlDemo extends StatefulWidget { const StreamCtrlDemo({super.key}); @override State<StreamCtrlDemo> createState() => _StreamCtrlDemoState(); }
class _StreamCtrlDemoState extends State<StreamCtrlDemo> { final _ctrl = StreamController<int>(); @override void dispose() { _ctrl.close(); super.dispose(); }
  @override Widget build(BuildContext context) { return Scaffold(body: StreamBuilder<int>(stream: _ctrl.stream, builder: (_, s) => Center(child: Text('${s.data ?? 0}')),
    floatingActionButton: FloatingActionButton(onPressed: () => _ctrl.add(DateTime.now().second), child: const Icon(Icons.bolt))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: BroadcastDemo()));
class BroadcastDemo extends StatelessWidget { const BroadcastDemo({super.key}); @override Widget build(BuildContext context) {
  final stream = Stream<int>.periodic(const Duration(seconds: 1), (i) => i).asBroadcastStream().take(3);
  return Scaffold(body: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
    StreamBuilder<int>(stream: stream, builder: (_, s) => Text('A: ${s.data}')),
    StreamBuilder<int>(stream: stream, builder: (_, s) => Text('B: ${s.data}')),
  ])); }}
```

**Run:**

```bash
flutter create day_30_lab && cd day_30_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. StreamController (Tier-1 frequency)

**Question:** How does **StreamController** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Search debounce uses controller.add from TextField onChanged.

**Interviewer mindset:** Always close controllers.
### Q2. Broadcast vs single-subscription (Tier-1 frequency)

**Question:** How does **Broadcast vs single-subscription** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Firebase auth user changes often broadcast; file IO single listener.

**Interviewer mindset:** asBroadcastStream() converts single to multi.
### Q3. StreamBuilder in UI (Tier-1 frequency)

**Question:** How does **StreamBuilder in UI** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I show progress on waiting, error UI on error, list on data.

**Interviewer mindset:** initialData avoids null flash.
### Q4. Subscription cancel (Tier-1 frequency)

**Question:** How does **Subscription cancel** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I store subscription from listen() and cancel in dispose; StreamBuilder auto-cancels.

**Interviewer mindset:** Use ref.listen in Riverpod for similar cleanup.
### Q5. StreamController?

**Senior answer:** Creates controllable Stream sink/source.
### Q6. broadcast stream?

**Senior answer:** Multiple listeners allowed.
### Q7. single-subscription?

**Senior answer:** One listener — second listen throws.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** StreamController?

<details>
<summary>Click to reveal answer & explanation</summary>

Creates controllable Stream sink/source.

</details>

**2.** broadcast stream?

<details>
<summary>Click to reveal answer & explanation</summary>

Multiple listeners allowed.

</details>

**3.** single-subscription?

<details>
<summary>Click to reveal answer & explanation</summary>

One listener — second listen throws.

</details>

**4.** StreamBuilder?

<details>
<summary>Click to reveal answer & explanation</summary>

Widget rebuilding from AsyncSnapshot.

</details>

**5.** AsyncSnapshot.connectionState?

<details>
<summary>Click to reveal answer & explanation</summary>

waiting, active, done lifecycle.

</details>

**6.** When close controller?

<details>
<summary>Click to reveal answer & explanation</summary>

dispose — prevents leaks.

</details>

**7.** Stream.periodic?

<details>
<summary>Click to reveal answer & explanation</summary>

Timed event source for demos/tickers.

</details>

**8.** debounce pattern?

<details>
<summary>Click to reveal answer & explanation</summary>

Transform events delaying emit until pause.

</details>

**9.** RxDart?

<details>
<summary>Click to reveal answer & explanation</summary>

Rich stream operators for Flutter.

</details>

**10.** Stream vs Future?

<details>
<summary>Click to reveal answer & explanation</summary>

Multiple async events vs single result.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 31: Isolates, compute() & Concurrency](day_31_isolates_concurrency.md)** (Continue the path.)
