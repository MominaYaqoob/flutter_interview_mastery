# Day 06 — Streams & Event-Driven Data

**40-Day Flutter Mastery Course** · **Day 6 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 5](day_05_futures_errors.md)  
**Canonical Q-IDs:** `DF-B-Q03`

---

## Learning objectives

- Explain the Dart event loop and why async matters for Flutter
- Use Future, async/await, and Future.wait correctly
- Contrast Stream vs Future and implement a simple stream
- Write generic APIs that stay type-safe at compile time

---

## Topic Overview & Deep Engineering Theory

### 1. Streams and real-time data

Streams emit zero or more events. Use `async*` and `yield` for simple generators, or StreamController for manual control. Always cancel subscriptions and close controllers to prevent leaks.

**Engineering why:** Firestore snapshots, WebSockets, and user input are modeled as streams in production apps.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Not closing StreamController; forgetting cancel on StreamSubscription in widgets.


---

## Production-Grade Runnable Code Example

Copy into `day_06_lab.dart` (Days 1–10) or `lib/day_06_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'dart:async';

Stream<int> countdown(int from) async* {
  for (var i = from; i >= 1; i--) {
    await Future.delayed(const Duration(milliseconds: 400));
    yield i;
  }
}

void main() async {
  print('Countdown:');
  await for (final n in countdown(5)) {
    print('  $n');
  }
  print('Go!');

  final controller = StreamController<String>.broadcast();
  controller.stream.listen((m) => print('A: $m'));
  controller.stream.listen((m) => print('B: $m'));
  controller.add('ping');
  await controller.close();
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_06_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Streams and real-time data (Tier-1 frequency)

**Question:** How does **Streams and real-time data** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use Streams when data arrives over time — chat, location, download progress. In Flutter, StreamBuilder rebuilds on events. I prefer broadcast streams when multiple listeners need the same source, and I always dispose subscriptions in dispose().

**Interviewer mindset:** Mention backpressure only if asked — Dart streams are single-subscriber by default unless broadcast.
### Q2. Sync vs async — one sentence each?

**Senior answer:** Sync blocks until done; async schedules work and resumes later without blocking the isolate.
### Q3. What does await do?

**Senior answer:** Pauses the current async function until the Future completes.
### Q4. Future vs Stream?

**Senior answer:** Future = one value; Stream = many events over time.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Sync vs async — one sentence each?

<details>
<summary>Click to reveal answer & explanation</summary>

Sync blocks until done; async schedules work and resumes later without blocking the isolate.

</details>

**2.** What does await do?

<details>
<summary>Click to reveal answer & explanation</summary>

Pauses the current async function until the Future completes.

</details>

**3.** Future vs Stream?

<details>
<summary>Click to reveal answer & explanation</summary>

Future = one value; Stream = many events over time.

</details>

**4.** What if you forget await?

<details>
<summary>Click to reveal answer & explanation</summary>

Code continues without the result; errors and timing break.

</details>

**5.** Why Future.wait?

<details>
<summary>Click to reveal answer & explanation</summary>

Run independent Futures in parallel for lower latency.

</details>

**6.** What is async*?

<details>
<summary>Click to reveal answer & explanation</summary>

Defines a function that returns a Stream and yields events.

</details>

**7.** Why close StreamController?

<details>
<summary>Click to reveal answer & explanation</summary>

Prevents memory leaks and signals completion to listeners.

</details>

**8.** What are reified generics?

<details>
<summary>Click to reveal answer & explanation</summary>

Type parameters exist at runtime (e.g. List<int> ≠ List<String>).

</details>

**9.** When use Result type vs throw?

<details>
<summary>Click to reveal answer & explanation</summary>

Result for expected failures; throw for exceptional/unrecoverable cases.

</details>

**10.** What is the Dart event loop?

<details>
<summary>Click to reveal answer & explanation</summary>

Single-threaded loop processing microtasks and events — async cooperates with it.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 7: Generics & Type-Safe APIs](day_07_generics.md)** (Continue the path.)
