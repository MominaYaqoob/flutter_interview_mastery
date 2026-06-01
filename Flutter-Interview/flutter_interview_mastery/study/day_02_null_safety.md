# Day 02 — Null Safety & Sound Types

**40-Day Flutter Mastery Course** · **Day 2 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 1](day_01_dart_foundations.md)  
**Canonical Q-IDs:** `DF-B-Q01` null safety

---

## Learning objectives

- Use Dart types, `var`, `final`, and `const` correctly in interviews
- Apply null safety (`?`, `??`, `?.`, promotion) without runtime crashes
- Choose List vs Set vs Map for real data modeling
- Handle errors with try/catch and domain-specific exceptions

---

## Topic Overview & Deep Engineering Theory

### 1. Null safety and nullable types

Non-nullable types (`String`) cannot hold null. Nullable types (`String?`) can. Use `??` for defaults, `?.` for conditional access, and promotion after `if (x != null)`. Avoid `!` unless you have a stronger invariant than the analyzer.

**Engineering why:** Null crashes dominated mobile interviews before Dart 2.12; sound null safety is a baseline expectation.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using `!` on JSON fields; forgetting promotion after null checks.


---

## Production-Grade Runnable Code Example

Copy into `day_02_lab.dart` (Days 1–10) or `lib/day_02_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
class UserGreeting {
  UserGreeting({required this.accountName, this.nickname});
  final String accountName;
  final String? nickname;

  String buildMessage() {
    final who = nickname ?? accountName;
    return 'Welcome back, $who!';
  }
}

String describeEmail(String? email) {
  if (email == null) return 'No email on file';
  return email;
}

void main() {
  print(UserGreeting(accountName: 'Amina').buildMessage());
  print(UserGreeting(accountName: 'Amina', nickname: 'Amy').buildMessage());
  print(describeEmail(null));
  print(describeEmail('dev@co.com'));
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_02_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Null safety and nullable types (Tier-1 frequency)

**Question:** How does **Null safety and nullable types** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Null safety splits types into nullable and non-nullable. The analyzer blocks unsafe access until I handle null with checks, `??`, or `?.`. In Flutter I model API fields as nullable at the JSON boundary, then convert to non-null domain types.

**Interviewer mindset:** Follow-up: difference between `?` and `late` — `?` allows null; `late` promises non-null later without `?` on the type.
### Q2. What does `void main()` do?

**Senior answer:** `main` is the program entry point; `void` means it returns nothing.
### Q3. Difference between `final` and `const`?

**Senior answer:** `final` is set once at runtime; `const` is compile-time constant.
### Q4. What does `String?` mean vs `String`?

**Senior answer:** `String?` allows null; `String` must always have a value.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** What does `void main()` do?

<details>
<summary>Click to reveal answer & explanation</summary>

`main` is the program entry point; `void` means it returns nothing.

</details>

**2.** Difference between `final` and `const`?

<details>
<summary>Click to reveal answer & explanation</summary>

`final` is set once at runtime; `const` is compile-time constant.

</details>

**3.** What does `String?` mean vs `String`?

<details>
<summary>Click to reveal answer & explanation</summary>

`String?` allows null; `String` must always have a value.

</details>

**4.** When use Map instead of List?

<details>
<summary>Click to reveal answer & explanation</summary>

When you need key → value lookup, not ordered index access.

</details>

**5.** Purpose of `finally`?

<details>
<summary>Click to reveal answer & explanation</summary>

`finally` always runs for cleanup after try/catch.

</details>

**6.** What is null promotion?

<details>
<summary>Click to reveal answer & explanation</summary>

After a null check, Dart treats a nullable variable as non-null in that branch.

</details>

**7.** When is `Set` better than `List`?

<details>
<summary>Click to reveal answer & explanation</summary>

When you need unique membership and fast contains checks.

</details>

**8.** Why avoid `!` on nullable values?

<details>
<summary>Click to reveal answer & explanation</summary>

It crashes at runtime if the value is null — prefer `??` and `?.`.

</details>

**9.** What does `??` do?

<details>
<summary>Click to reveal answer & explanation</summary>

Returns the left value, or the right if left is null.

</details>

**10.** Why use custom exception classes?

<details>
<summary>Click to reveal answer & explanation</summary>

Clearer API, catchable type, better error messages than raw strings.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 3: Collections & Exception Engineering](day_03_collections_exceptions.md)** (Continue the path.)
