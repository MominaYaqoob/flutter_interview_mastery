# Day 05 — Futures, Errors & Parallelism

**40-Day Flutter Mastery Course** · **Day 5 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 4](day_04_async_event_loop.md)  
**Canonical Q-IDs:** `DF-B-Q02`

---

## Learning objectives

- Explain the Dart event loop and why async matters for Flutter
- Use Future, async/await, and Future.wait correctly
- Contrast Stream vs Future and implement a simple stream
- Write generic APIs that stay type-safe at compile time

---

## Topic Overview & Deep Engineering Theory

### 1. Future composition, errors, and parallel awaits

A `Future<T>` completes exactly once. Chain with async/await; parallelize independent IO with `Future.wait`. Use `timeout` to bound waits. Uncaught async errors bubble to the zone — in Flutter, report to Crashlytics.

**Engineering why:** Senior interviews test Future.wait, timeout, and error propagation — not just async/await syntax.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Sequential await for independent calls; forgetting error handling on unawaited futures.


---

## Production-Grade Runnable Code Example

Copy into `day_05_lab.dart` (Days 1–10) or `lib/day_05_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
Future<String> fetchLabel(String id) async {
  await Future.delayed(Duration(milliseconds: 200 + id.hashCode % 300));
  if (id.isEmpty) throw ArgumentError('id required');
  return 'item-$id';
}

void main() async {
  try {
    final a = await fetchLabel('a');
    print('Sequential: $a');
    final batch = await Future.wait([fetchLabel('1'), fetchLabel('2')]);
    print('Parallel: $batch');
  } catch (e) {
    print('Failed: $e');
  }
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_05_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Future composition, errors, and parallel awaits (Tier-1 frequency)

**Question:** How does **Future composition, errors, and parallel awaits** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For independent API calls I use Future.wait to minimize latency. I always handle errors with try/catch around await or `.catchError` on fire-and-forget tasks. In State classes I check `mounted` after every await before calling setState.

**Interviewer mindset:** Ask whether they'd use Isolate for CPU work vs Future for IO — separates mid from senior.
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

→ **[Day 6: Streams & Event-Driven Data](day_06_streams.md)** (Continue the path.)
