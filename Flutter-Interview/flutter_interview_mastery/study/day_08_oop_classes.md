# Day 08 — Classes, Encapsulation & Factories

**40-Day Flutter Mastery Course** · **Day 8 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 7](day_07_generics.md)  
**Canonical Q-IDs:** `DF-B-Q04`

---

## Learning objectives

- Model domain entities with immutable classes and named constructors
- Apply encapsulation with private fields, getters, and validation
- Explain factory constructors and `copyWith` in interviews
- Build a small banking domain model in pure Dart

---

## Topic Overview & Deep Engineering Theory

### 1. Classes, fields, and encapsulation

A **class** is a blueprint; an **object** is an instance. Prefer `final` fields for immutability. Use `_private` fields with public getters when you need invariants (non-negative balance, trimmed email).

**Engineering why:** You will be asked to model `User`, `Order`, or `Product` on a whiteboard. Clean classes show you think in domain terms, not random maps.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Public mutable fields; forgetting validation in setters/constructors; using `double` for money instead of cents.
### 2. Named constructors and `required`

Generative constructors create instances. **Named constructors** clarify intent. **`required`** on named parameters forces callers to pass non-nullable values at compile time.

**Engineering why:** Flutter models use named constructors (`User.guest()`, `fromJson`) constantly in code reviews.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Overusing named constructors when a single constructor with optional params is clearer.
### 3. Factory constructors and JSON boundaries

A **factory** constructor can return cached instances, subtypes, or parse maps. Validate external data once, then construct immutable domain objects.

**Engineering why:** API integration questions always touch `fromJson` and validation at the boundary.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Casting without checks (`as String` on null); mutable models after parsing.
### 4. `copyWith` for immutable updates

`copyWith` returns a new instance with selective overrides. It avoids mutating shared references that widgets might hold.

**Engineering why:** Flutter UI rebuilds favor immutable models; `copyWith` is the standard update pattern.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Forgetting `?? this.field` and accidentally nulling fields; mutating instead of reassigning.


---

## Production-Grade Runnable Code Example

Copy into `day_08_lab.dart` (Days 1–10) or `lib/day_08_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
class BankAccount {
  BankAccount._(this._balanceCents);
  factory BankAccount.open({int initialCents = 0}) {
    if (initialCents < 0) {
      throw ArgumentError.value(initialCents, 'initialCents', 'Cannot be negative');
    }
    return BankAccount._(initialCents);
  }

  int _balanceCents;
  int get balanceCents => _balanceCents;

  void deposit(int cents) {
    if (cents <= 0) throw ArgumentError('Deposit must be positive');
    _balanceCents += cents;
  }

  void withdraw(int cents) {
    if (cents <= 0) throw ArgumentError('Withdraw must be positive');
    if (cents > _balanceCents) throw StateError('Insufficient funds');
    _balanceCents -= cents;
  }

  @override
  String toString() => 'BankAccount(balance: \$$balanceCents cents)';
}

void main() {
  final acct = BankAccount.open(initialCents: 5000);
  acct.deposit(2000);
  try {
    acct.withdraw(10000);
  } on StateError catch (e) {
    print('Blocked: $e');
  }
  print(acct);
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_08_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Classes, fields, and encapsulation (Tier-1 frequency)

**Question:** How does **Classes, fields, and encapsulation** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I group state and behavior in a class, keep fields `final` when possible, and hide mutable state behind methods like `deposit` that validate input. That prevents callers from breaking invariants.

**Interviewer mindset:** Mention **invariants** explicitly — interviewers listen for 'balance never negative' not just syntax.
### Q2. Named constructors and `required` (Tier-1 frequency)

**Question:** How does **Named constructors and `required`** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Named constructors document alternate creation paths. I use `required` for non-nullable named params so the analyzer enforces completeness at every call site.

**Interviewer mindset:** Contrast `Session.guest()` vs a boolean flag — named constructors reduce invalid states.
### Q3. Factory constructors and JSON boundaries (Tier-1 frequency)

**Question:** How does **Factory constructors and JSON boundaries** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Factories are ideal for `fromJson` because parsing can fail or return a subtype. I throw `FormatException` on bad input and keep the domain class immutable.

**Interviewer mindset:** Say you would use `json_serializable` in production but hand-write `fromJson` in interviews to show understanding.
### Q4. `copyWith` for immutable updates (Tier-1 frequency)

**Question:** How does **`copyWith` for immutable updates** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For immutable data classes I expose `copyWith` so state layers can apply partial updates without mutation. It pairs well with `==` and `hashCode` if you implement value equality.

**Interviewer mindset:** Mention `freezed` / `built_value` for production — then show you know what they generate.
### Q5. What is encapsulation and why use private `_fields`?

**Senior answer:** Encapsulation hides internal state and exposes a safe API; private fields prevent invalid direct mutation.
### Q6. When should you use a factory constructor?

**Senior answer:** Alternate construction: parsing JSON, caches, returning subtypes.
### Q7. Difference between `final` instance fields and `const` constructors?

**Senior answer:** `final` fields are set per instance at runtime; `const` constructors create compile-time canonical instances when all fields are compile-time constants.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** What is encapsulation and why use private `_fields`?

<details>
<summary>Click to reveal answer & explanation</summary>

Encapsulation hides internal state and exposes a safe API; private fields prevent invalid direct mutation.

</details>

**2.** When should you use a factory constructor?

<details>
<summary>Click to reveal answer & explanation</summary>

Alternate construction: parsing JSON, caches, returning subtypes.

</details>

**3.** Difference between `final` instance fields and `const` constructors?

<details>
<summary>Click to reveal answer & explanation</summary>

`final` fields are set per instance at runtime; `const` constructors create compile-time canonical instances when all fields are compile-time constants.

</details>

**4.** Why store money as integer cents?

<details>
<summary>Click to reveal answer & explanation</summary>

Avoid floating-point rounding errors in financial calculations.

</details>

**5.** What does `required` enforce?

<details>
<summary>Click to reveal answer & explanation</summary>

Callers must supply non-nullable named arguments at compile time.

</details>

**6.** How does `copyWith` support immutability?

<details>
<summary>Click to reveal answer & explanation</summary>

It creates a new object with updated fields without mutating the old one.

</details>

**7.** Why validate in `fromJson`?

<details>
<summary>Click to reveal answer & explanation</summary>

External JSON is untrusted; validate once at the boundary.

</details>

**8.** Class vs object — one sentence each?

<details>
<summary>Click to reveal answer & explanation</summary>

Class = blueprint; object = instance of that blueprint.

</details>

**9.** When is a named constructor better than optional parameters?

<details>
<summary>Click to reveal answer & explanation</summary>

When creation paths have different invariants (guest vs authenticated user).

</details>

**10.** What exception type fits bad user input vs programmer error?

<details>
<summary>Click to reveal answer & explanation</summary>

`ArgumentError` / `FormatException` for bad input; `StateError` for illegal state transitions.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 9: Inheritance & Polymorphism](day_09_inheritance_polymorphism.md)** (Continue the path.)
