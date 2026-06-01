# Day 07 — Generics & Type-Safe APIs

**40-Day Flutter Mastery Course** · **Day 7 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 6](day_06_streams.md)  
**Canonical Q-IDs:** `DF-B-Q07`

---

## Learning objectives

- Explain the Dart event loop and why async matters for Flutter
- Use Future, async/await, and Future.wait correctly
- Contrast Stream vs Future and implement a simple stream
- Write generic APIs that stay type-safe at compile time

---

## Topic Overview & Deep Engineering Theory

### 1. Generics and Result types

Generics parameterize types: `List<String>`, `Box<T>`, `Future<Result<User>>`. Dart generics are reified — types exist at runtime. Result/Either patterns avoid throwing for expected failures.

**Engineering why:** Type-safe repositories and API clients are expected in senior Flutter codebases.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using raw List without type args; returning dynamic from generic APIs.


---

## Production-Grade Runnable Code Example

Copy into `day_07_lab.dart` (Days 1–10) or `lib/day_07_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
sealed class Result<T> {
  const Result();
}

class Success<T> extends Result<T> {
  const Success(this.data);
  final T data;
}

class Failure<T> extends Result<T> {
  const Failure(this.message);
  final String message;
}

class Profile {
  const Profile({required this.id, required this.name});
  final String id;
  final String name;
}

Future<Result<Profile>> fetchProfile(String id) async {
  await Future.delayed(const Duration(milliseconds: 500));
  if (id.isEmpty) return const Failure('Id required');
  return Success(Profile(id: id, name: 'User $id'));
}

void main() async {
  final result = await fetchProfile('42');
  switch (result) {
    case Success(:final data):
      print('OK: ${data.name}');
    case Failure(:final message):
      print('ERR: $message');
  }
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_07_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Generics and Result types (Tier-1 frequency)

**Question:** How does **Generics and Result types** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Generics keep APIs type-safe without duplicating classes. I use them in repositories and caches. For network layers I often return Result or sealed types so callers handle success and failure explicitly — cleaner than try/catch everywhere.

**Interviewer mindset:** Connect sealed classes to Dart 3 — exhaustive switch is a plus in interviews.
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

→ **[Day 8: Classes, Encapsulation & Factories](day_08_oop_classes.md)** (Continue the path.)
