# Day 01 — Dart Foundations — Types & Variables

**40-Day Flutter Mastery Course** · **Day 1 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** None  
**Canonical Q-IDs:** `DF-B-Q01`

---

## Learning objectives

- Use Dart types, `var`, `final`, and `const` correctly in interviews
- Apply null safety (`?`, `??`, `?.`, promotion) without runtime crashes
- Choose List vs Set vs Map for real data modeling
- Handle errors with try/catch and domain-specific exceptions

---

## Topic Overview & Deep Engineering Theory

### 1. Variables, types, and string interpolation

Dart is statically typed. Use `String`, `int`, `double`, and `bool` for primitives. `var` infers type at compile time; explicit types improve public APIs. String interpolation uses `$name` or `${expression}`.

**Engineering why:** Every Flutter screen ultimately manipulates typed data; weak typing discipline shows up in bugs and code review.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using `dynamic` everywhere; confusing `print('$count')` when you need `${count + 1}`.
### 2. final, const, and immutability discipline

`final` assigns once at runtime; `const` is compile-time canonical. In Flutter, `const` constructors allow the framework to reuse widget instances when configuration is unchanged, skipping rebuild work. Use `final` for instance fields set in constructors; `const` for literals and immutable config.

**Engineering why:** Flutter rebuild performance and thread-safety interviews probe const widgets and final fields.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Marking widgets const when they depend on Theme.of(context) or MediaQuery — those are not compile-time constant.


---

## Production-Grade Runnable Code Example

Copy into `day_01_lab.dart` (Days 1–10) or `lib/day_01_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
void main() {
  const String appName = 'Shop';
  final int itemCount = 3;
  final double subtotal = 49.97;
  final bool isLoggedIn = true;

  print('$appName: $itemCount items, subtotal \$$subtotal');
  print('Auth status: ${isLoggedIn ? "signed in" : "guest"}');
}

void main() {
  const appVersion = '2.1.0';
  const maxRetries = 3;
  final sessionStarted = DateTime.now();
  final buffer = StringBuffer('log:');
  buffer.write(' started=$sessionStarted');
  print('v$appVersion retries=$maxRetries');
  print(buffer.toString());
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_01_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Variables, types, and string interpolation (Tier-1 frequency)

**Question:** How does **Variables, types, and string interpolation** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Dart is statically typed with inference. I use explicit types on public APIs and `var` for obvious locals. For UI strings I prefer interpolation over concatenation for readability.

**Interviewer mindset:** They may ask `var` vs `String` — answer: same runtime, explicit types document intent and catch mistakes earlier.
### Q2. final, const, and immutability discipline (Tier-1 frequency)

**Question:** How does **final, const, and immutability discipline** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use `const` widgets and literals wherever configuration does not depend on runtime data — that reduces rebuild cost. `final` fields express single-assignment invariants in domain models. I never use `const` with `DateTime.now()` or API responses because those are runtime values.

**Interviewer mindset:** Connect to Element.updateChild — const widgets short-circuit when parent rebuilds with identical child config.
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

→ **[Day 2: Null Safety & Sound Types](day_02_null_safety.md)** (Continue the path.)
