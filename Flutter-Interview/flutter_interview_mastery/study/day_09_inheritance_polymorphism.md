# Day 09 — Inheritance & Polymorphism

**40-Day Flutter Mastery Course** · **Day 9 of 40**  
**Phase:** Phase 1 — Modern Dart & OOP (Days 1–10)  
**Time:** 4–5 hours · **Prerequisites:** [Day 8](day_08_oop_classes.md)  
**Canonical Q-IDs:** `DF-I` OOP

---

## Learning objectives

- Explain inheritance vs composition trade-offs
- Use `extends`, `implements`, and `override` correctly
- Apply polymorphism with abstract classes
- Refactor duplicated logic with super calls

---

## Topic Overview & Deep Engineering Theory

### 1. Inheritance basics

`extends` creates an IS-A relationship. Subclasses inherit members and may override behavior. Favor shallow hierarchies.

**Engineering why:** Teams model UI and domain hierarchies; misuse causes fragile trees.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Deep inheritance trees; overriding without `@override`; Liskov violations.
### 2. `implements` vs `extends`

`extends` inherits implementation; `implements` promises you fulfill the entire public API — no inherited method bodies.

**Engineering why:** Flutter uses interfaces everywhere (`List`, `ChangeNotifier`, platform channels).

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Implementing a concrete class without re-declaring all members.
### 3. Abstract classes

Abstract classes can hold fields and partial implementation; they cannot be instantiated directly.

**Engineering why:** State management and repositories often start as abstract contracts.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Putting async side effects in abstract constructors.
### 4. Polymorphism in collections

Static type is the parent; runtime type is the concrete instance. Virtual dispatch calls the correct `override`.

**Engineering why:** Interview coding tasks pass `List<Animal>` or `List<Widget>` — same idea.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using `switch` on type names instead of polymorphism.


---

## Production-Grade Runnable Code Example

Copy into `day_09_lab.dart` (Days 1–10) or `lib/day_09_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
abstract class Shape {
  const Shape(this.color);
  final Color color;
  double area();
}

class Circle extends Shape {
  const Circle({required Color color, required this.radius}) : super(color);
  final double radius;
  @override
  double area() => 3.14159 * radius * radius;
}

class Rectangle extends Shape {
  const Rectangle({required Color color, required this.w, required this.h}) : super(color);
  final double w;
  final double h;
  @override
  double area() => w * h;
}

void reportArea(Shape s) => print('Area=${s.area().toStringAsFixed(2)} color=$s.color');

void main() {
  final shapes = <Shape>[
    const Circle(color: Color(0xFF0000FF), radius: 2),
    const Rectangle(color: Color(0xFFFF0000), w: 3, h: 4),
  ];
  for (final s in shapes) reportArea(s);
}

class Color {
  const Color(this.value);
  final int value;
}
```

**Run:**

```bash
cd flutter_interview_mastery/study
dart run day_09_lab.dart
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Inheritance basics (Tier-1 frequency)

**Question:** How does **Inheritance basics** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use inheritance when a subtype truly substitutes for the parent — shared protocol plus specialized behavior. I keep hierarchies shallow and prefer composition when behavior varies independently.

**Interviewer mindset:** Follow with: 'Would you extract a shared mixin if only one method differs?'
### Q2. `implements` vs `extends` (Tier-1 frequency)

**Question:** How does **`implements` vs `extends`** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** `extends` when I want default behavior from a base class. `implements` when multiple unrelated APIs must be satisfied or I mock in tests.

**Interviewer mindset:** In Dart every class defines an implicit interface — mention that in senior interviews.
### Q3. Abstract classes (Tier-1 frequency)

**Question:** How does **Abstract classes** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use abstract classes to share code and enforce a contract. Subclasses must implement abstract methods while inheriting concrete helpers.

**Interviewer mindset:** Pair with repository pattern preview for day 20.
### Q4. Polymorphism in collections (Tier-1 frequency)

**Question:** How does **Polymorphism in collections** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I store subtypes in a parent-typed collection and invoke shared methods — each object runs its own implementation.

**Interviewer mindset:** Connect to Open/Closed principle — extend via new subclasses.
### Q5. When prefer composition over inheritance?

**Senior answer:** When behavior mixes independently or hierarchy would be deep.
### Q6. `extends` vs `implements`?

**Senior answer:** extends inherits implementation; implements fulfills API contract only.
### Q7. Purpose of `abstract`?

**Senior answer:** Cannot instantiate; forces subclasses to fill gaps.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** When prefer composition over inheritance?

<details>
<summary>Click to reveal answer & explanation</summary>

When behavior mixes independently or hierarchy would be deep.

</details>

**2.** `extends` vs `implements`?

<details>
<summary>Click to reveal answer & explanation</summary>

extends inherits implementation; implements fulfills API contract only.

</details>

**3.** Purpose of `abstract`?

<details>
<summary>Click to reveal answer & explanation</summary>

Cannot instantiate; forces subclasses to fill gaps.

</details>

**4.** What does `@override` do?

<details>
<summary>Click to reveal answer & explanation</summary>

Documents intent; analyzer verifies a super member exists.

</details>

**5.** Polymorphism example?

<details>
<summary>Click to reveal answer & explanation</summary>

Shape s = Circle(); s.area() runs Circle's method.

</details>

**6.** Liskov principle one line?

<details>
<summary>Click to reveal answer & explanation</summary>

Subtypes must be substitutable for their base without surprises.

</details>

**7.** Can Dart class implement multiple interfaces?

<details>
<summary>Click to reveal answer & explanation</summary>

Yes — `class A implements B, C`.

</details>

**8.** Why shallow hierarchies?

<details>
<summary>Click to reveal answer & explanation</summary>

Easier testing and fewer fragile base-class changes.

</details>

**9.** Abstract class vs interface in Dart?

<details>
<summary>Click to reveal answer & explanation</summary>

Dart has no separate interface keyword; abstract class can include code.

</details>

**10.** When is inheritance justified?

<details>
<summary>Click to reveal answer & explanation</summary>

True IS-A with shared invariant and stable base.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 10: Mixins, Extensions & Modern Dart 3](day_10_mixins_extensions.md)** (Continue the path.)
