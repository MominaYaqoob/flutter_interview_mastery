# Day 31 — Isolates, compute() & Concurrency

**40-Day Flutter Mastery Course** · **Day 31 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 30](day_30_streams_deep_dive.md)  
**Canonical Q-IDs:** `FF-A4`

---

## Learning objectives

- Explain why Flutter UI runs on a single isolate
- Spawn workers with `Isolate.spawn` and ports
- Use `compute()` for one-off heavy tasks
- Avoid shared mutable state across isolates

---

## Topic Overview & Deep Engineering Theory

### 1. Why isolates

Dart isolates have separate memory heaps; communication is async via message passing.

**Engineering why:** CPU-heavy work on the UI isolate causes jank — common performance question.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Starting isolates has overhead — not for tiny tasks.
### 2. Isolate.spawn

`Isolate.spawn` boots a new isolate with an entry point; `SendPort`/`ReceivePort` exchange messages.

**Engineering why:** Background downloads and image decoding often need explicit isolates.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Sending closures that capture mutable state.
### 3. compute helper

`compute(fn, message)` runs `fn` in a worker isolate and returns a Future of the result.

**Engineering why:** Flutter's `compute` wraps spawn for simple functions.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using compute inside build method every frame.
### 4. TransferableTypedData

Typed data can transfer between isolates without copying when using transfer semantics.

**Engineering why:** Large binary buffers should transfer, not copy.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Assuming all objects can cross isolate boundaries.


---

## Production-Grade Runnable Code Example

Copy into `day_31_lab.dart` (Days 1–10) or `lib/day_31_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

import 'dart:isolate';

class FrameBudget {
  static const targetMs = 16;
  bool isOverBudget(int elapsedMs) => elapsedMs > targetMs;
}

void reportJank(int ms) {
  final budget = FrameBudget();
  print('frame ${ms}ms over=${budget.isOverBudget(ms)}');
}

void main() {
  print('UI isolate ${Isolate.current.debugName ?? 'main'}');
  print('Single-threaded event loop — offload CPU work');
  for (final ms in [8, 18, 12, 22]) {
    reportJank(ms);
  }
}
```

**Run:**

```bash
flutter create day_31_lab && cd day_31_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Why isolates (Tier-1 frequency)

**Question:** How does **Why isolates** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I move parsing, crypto, or large JSON work off the UI isolate so frames stay under 16ms.

**Interviewer mindset:** Contrast with threads — no shared memory prevents data races.
### Q2. Isolate.spawn (Tier-1 frequency)

**Question:** How does **Isolate.spawn** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I pass immutable messages or transfer ownership of typed data — never share mutable objects.

**Interviewer mindset:** Always `kill()` or let isolates complete to avoid leaks in tests.
### Q3. compute helper (Tier-1 frequency)

**Question:** How does **compute helper** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For one-shot expensive work — image resize, big sort — `compute` is the ergonomic API.

**Interviewer mindset:** Message must be sendable — primitives, typed data, or simple records.
### Q4. TransferableTypedData (Tier-1 frequency)

**Question:** How does **TransferableTypedData** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** When processing megabytes of image bytes I transfer buffers to keep memory predictable.

**Interviewer mindset:** Measure before optimizing — copying may be fine for small payloads.
### Q5. Why not threads in Dart?

**Senior answer:** Isolates prevent shared-memory races; message passing is the concurrency model.
### Q6. UI isolate rule?

**Senior answer:** Keep build/layout/paint on main isolate; offload CPU work.
### Q7. SendPort vs ReceivePort?

**Senior answer:** ReceivePort listens; SendPort sends messages one-way.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Why not threads in Dart?

<details>
<summary>Click to reveal answer & explanation</summary>

Isolates prevent shared-memory races; message passing is the concurrency model.

</details>

**2.** UI isolate rule?

<details>
<summary>Click to reveal answer & explanation</summary>

Keep build/layout/paint on main isolate; offload CPU work.

</details>

**3.** SendPort vs ReceivePort?

<details>
<summary>Click to reveal answer & explanation</summary>

ReceivePort listens; SendPort sends messages one-way.

</details>

**4.** What is `compute`?

<details>
<summary>Click to reveal answer & explanation</summary>

Flutter helper spawning isolate for a single function call.

</details>

**5.** Can two isolates share a List?

<details>
<summary>Click to reveal answer & explanation</summary>

No — send a copy or transfer typed data.

</details>

**6.** When spawn vs compute?

<details>
<summary>Click to reveal answer & explanation</summary>

compute for one task; spawn for long-lived workers.

</details>

**7.** Message types allowed?

<details>
<summary>Click to reveal answer & explanation</summary>

Null, num, String, bool, List, Map, SendPort, TransferableTypedData, etc.

</details>

**8.** How detect jank from CPU work?

<details>
<summary>Click to reveal answer & explanation</summary>

Timeline shows long Dart events on UI isolate.

</details>

**9.** Isolate overhead?

<details>
<summary>Click to reveal answer & explanation</summary>

Startup cost — pool workers for repeated jobs.

</details>

**10.** Error in worker isolate?

<details>
<summary>Click to reveal answer & explanation</summary>

Use `Isolate.spawn` error ports or try/catch in entry with reply.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 32: Local Storage & Persistence](day_32_local_storage.md)** (Continue the path.)
