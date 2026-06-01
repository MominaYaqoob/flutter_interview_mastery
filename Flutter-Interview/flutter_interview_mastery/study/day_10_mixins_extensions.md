# Day 10 — Mixins, Extensions & Modern Dart 3

**40-Day Flutter Mastery Course** · **Day 10 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 9](day_09_inheritance_polymorphism.md)  
**Canonical Q-IDs:** `DF-A` mixins

---

## Learning objectives

- Use mixins to share behavior without inheritance chains
- Apply extension methods for ergonomic APIs
- Implement value equality with `==` and `hashCode`
- Choose mixin vs inheritance in design discussions

---

## Topic Overview & Deep Engineering Theory

### 1. Mixins

Mixins inject reusable methods into classes with `with`. They are not a separate type hierarchy — they compose behavior horizontally.

**Engineering why:** Flutter source uses mixins (`TickerProviderStateMixin`, `AutomaticKeepAliveClientMixin`).

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Mixin order conflicts; using mixins where a small helper class is clearer.
### 2. Mixin `on` constraint

`on SomeClass` limits which classes can use the mixin and lets the mixin call super methods on that type.

**Engineering why:** Framework mixins often require `State<T>` or `ChangeNotifier`.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Forgetting `on` when calling super in mixin.
### 3. Records

Records are anonymous immutable aggregates: `(int, String)` or named `({int id, String name})`.

**Engineering why:** Interviewers ask for tuple-like returns without defining a class.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using records for domain entities that need methods and invariants.


---

## Production-Grade Runnable Code Example

Copy into `day_10_lab.dart` (Days 1–10) or `lib/day_10_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
({int x, int y}) parsePoint(String raw) {
  final parts = raw.split(',');
  return (x: int.parse(parts[0]), y: int.parse(parts[1]));
}

double distance(({int x, int y}) a, ({int x, int y}) b) {
  final dx = (a.x - b.x).toDouble();
  final dy = (a.y - b.y).toDouble();
  return (dx * dx + dy * dy).sqrt();
}

extension on double {
  double sqrt() => this <= 0 ? 0 : _sqrtNewton(this);
}

double _sqrtNewton(double n) {
  var guess = n / 2;
  for (var i = 0; i < 8; i++) {
    guess = (guess + n / guess) / 2;
  }
  return guess;
}

void main() {
  final p = parsePoint('3,4');
  print('point=$p distance=${distance(p, (x: 0, y: 0))}');
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_10_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Mixins (Tier-1 frequency)

**Question:** How does **Mixins** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Mixins solve multiple-inheritance-of-behavior without parent chains. I use `on` to constrain which classes may apply a mixin when it needs a specific supertype.

**Interviewer mindset:** Say: mixins must not have fields that collide — use `on` mixin if needed.
### Q2. Mixin `on` constraint (Tier-1 frequency)

**Question:** How does **Mixin `on` constraint** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** When a mixin calls `super.dispose()` it must know the supertype — `on` documents and enforces that requirement at compile time.

**Interviewer mindset:** Relate to Flutter's `TickerProviderStateMixin on State`.
### Q3. Records (Tier-1 frequency)

**Question:** How does **Records** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Records replace one-off data classes for local returns. Named fields give readability without boilerplate.

**Interviewer mindset:** Mention records are equal by value — great for map keys when fields match.
### Q4. Mixin vs inheritance?

**Senior answer:** Mixin composes behavior; inheritance is IS-A vertical hierarchy.
### Q5. What is `with`?

**Senior answer:** Applies one or more mixins to a class.
### Q6. Purpose of `on` in mixin?

**Senior answer:** Restricts mixin to subtypes of a class so super calls are valid.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Mixin vs inheritance?

<details>
<summary>Click to reveal answer & explanation</summary>

Mixin composes behavior; inheritance is IS-A vertical hierarchy.

</details>

**2.** What is `with`?

<details>
<summary>Click to reveal answer & explanation</summary>

Applies one or more mixins to a class.

</details>

**3.** Purpose of `on` in mixin?

<details>
<summary>Click to reveal answer & explanation</summary>

Restricts mixin to subtypes of a class so super calls are valid.

</details>

**4.** Extension limitations?

<details>
<summary>Click to reveal answer & explanation</summary>

No new fields; cannot override existing methods.

</details>

**5.** Why override hashCode with ==?

<details>
<summary>Click to reveal answer & explanation</summary>

Equal objects must have same hash for collections.

</details>

**6.** Can you use multiple mixins?

<details>
<summary>Click to reveal answer & explanation</summary>

Yes — order matters for conflict resolution.

</details>

**7.** When not to use mixin?

<details>
<summary>Click to reveal answer & explanation</summary>

When a small composed class or function is simpler.

</details>

**8.** Equatable package benefit?

<details>
<summary>Click to reveal answer & explanation</summary>

Reduces boilerplate for value equality.

</details>

**9.** Are extensions resolved at runtime?

<details>
<summary>Click to reveal answer & explanation</summary>

No — compile-time static dispatch.

</details>

**10.** TickerProviderStateMixin purpose?

<details>
<summary>Click to reveal answer & explanation</summary>

Provides vsync for AnimationController in State.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 11: Flutter Widget Model & App Bootstrap](day_11_widget_model.md)** (Continue the path.)
