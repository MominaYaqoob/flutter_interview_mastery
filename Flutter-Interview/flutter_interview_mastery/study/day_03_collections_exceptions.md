# Day 03 — Collections & Exception Engineering

**40-Day Flutter Mastery Course** · **Day 3 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 2](day_02_null_safety.md)  
**Canonical Q-IDs:** `DF-B-Q04`–`DF-B-Q05`

---

## Learning objectives

- Use Dart types, `var`, `final`, and `const` correctly in interviews
- Apply null safety (`?`, `??`, `?.`, promotion) without runtime crashes
- Choose List vs Set vs Map for real data modeling
- Handle errors with try/catch and domain-specific exceptions

---

## Topic Overview & Deep Engineering Theory

### 1. Collections: List, Set, and Map

Lists are ordered and allow duplicates. Sets enforce uniqueness. Maps associate keys with values for O(1) lookup. Prefer the structure that matches access patterns, not convenience.

**Engineering why:** Data structure choice appears in caching, tags, indexes, and lookup tables in Flutter apps.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using List.contains for frequent membership checks instead of Set.
### 2. Exception handling and validation

Use try/catch for recoverable failures. Catch specific types with `on FormatException catch (e)`. Use `finally` for cleanup. Throw domain exceptions (`ValidationException`) instead of generic strings for API clarity.

**Engineering why:** Production Flutter apps must fail gracefully on bad input and network errors.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Catching all errors silently; using exceptions for normal control flow.


---

## Production-Grade Runnable Code Example

Copy into `day_03_lab.dart` (Days 1–10) or `lib/day_03_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
class ValidationException implements Exception {
  ValidationException(this.message);
  final String message;
  @override
  String toString() => 'ValidationException: $message';
}

int parseAge(String input) {
  final age = int.tryParse(input);
  if (age == null) {
    throw ValidationException('Age must be a number');
  }
  if (age < 0 || age > 150) {
    throw ValidationException('Age out of range');
  }
  return age;
}

void main() {
  for (final raw in ['25', 'abc', '200']) {
    try {
      print('Age=$raw → ${parseAge(raw)}');
    } on ValidationException catch (e) {
      print('Invalid: $e');
    } finally {
      print('  (attempt finished)\n');
    }
  }
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_03_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Collections: List, Set, and Map (Tier-1 frequency)

**Question:** How does **Collections: List, Set, and Map** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use List for ordered sequences, Set for unique tags or IDs, and Map when I need key-based lookup — like sku → price or userId → profile. In interviews I mention immutability: expose `List.unmodifiable` from getters when encapsulating.

**Interviewer mindset:** Ask about `{}` literal — can be Set or Map; use `<Type>{}` to disambiguate.
### Q2. Exception handling and validation (Tier-1 frequency)

**Question:** How does **Exception handling and validation** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Dart has unchecked exceptions. I catch expected failures at boundaries — parsing, user input — and surface friendly messages. I use `on Type catch` for specific handling and avoid empty catch blocks. In Flutter, global handlers complement local try/catch.

**Interviewer mindset:** Mention you log unexpected errors to Crashlytics/Sentry in production.
### Q3. What does `void main()` do?

**Senior answer:** `main` is the program entry point; `void` means it returns nothing.
### Q4. Difference between `final` and `const`?

**Senior answer:** `final` is set once at runtime; `const` is compile-time constant.
### Q5. What does `String?` mean vs `String`?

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

→ **[Day 4: Async Programming & the Event Loop](day_04_async_event_loop.md)** (Continue the path.)
