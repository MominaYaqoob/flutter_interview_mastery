# Day 04 — Async Programming & the Event Loop

**40-Day Flutter Mastery Course** · **Day 4 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 3](day_03_collections_exceptions.md)  
**Canonical Q-IDs:** `DF-B-Q02`

---

## Learning objectives

- Explain the Dart event loop and why async matters for Flutter
- Use Future, async/await, and Future.wait correctly
- Contrast Stream vs Future and implement a simple stream
- Write generic APIs that stay type-safe at compile time

---

## Topic Overview & Deep Engineering Theory

### 1. Future and async/await

A `Future<T>` completes once with a value or error. Mark functions `async` to use `await`, which pauses only that function until the Future completes. The event loop continues processing other work.

**Engineering why:** Network, disk, and database work in Flutter is async; blocking the UI isolate freezes frames.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Forgetting await; calling setState after await without checking mounted in Flutter.


---

## Production-Grade Runnable Code Example

Copy into `day_04_lab.dart` (Days 1–10) or `lib/day_04_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
Future<String> fetchUsername() async {
  await Future.delayed(const Duration(milliseconds: 800));
  return 'dev_flutter';
}

Future<String> fetchRole() async {
  await Future.delayed(const Duration(milliseconds: 600));
  return 'senior';
}

void main() async {
  print('Sequential...');
  final u1 = await fetchUsername();
  final r1 = await fetchRole();
  print('$u1 / $r1');

  print('Parallel...');
  final results = await Future.wait([fetchUsername(), fetchRole()]);
  print(results.join(' / '));
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_04_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Future and async/await (Tier-1 frequency)

**Question:** How does **Future and async/await** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** A Future represents a single async result. I use async/await for readable sequential code and try/catch for errors. For independent requests I use Future.wait to run in parallel. In Flutter State, after await I check mounted before setState.

**Interviewer mindset:** They often ask Future vs Stream — Future is one value; Stream is many over time.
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

→ **[Day 5: Futures, Errors & Parallelism](day_05_futures_errors.md)** (Continue the path.)
