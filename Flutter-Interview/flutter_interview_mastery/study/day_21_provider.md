# Day 21 — Provider & ChangeNotifier

**40-Day Flutter Mastery Course** · **Day 21 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 20](day_20_inherited_widget.md)  
**Canonical Q-IDs:** `FF-I2`

---

## Learning objectives

- Explain InheritedWidget motivation
- Expose model with ChangeNotifierProvider
- Use context.watch vs read
- Test Provider-backed widgets

---

## Topic Overview & Deep Engineering Theory

### 1. ChangeNotifier and Provider

ChangeNotifier calls notifyListeners when model changes. Provider exposes it via InheritedWidget so dependents rebuild.

**Engineering why:** Provider is still common in legacy Flutter codebases.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Calling notifyListeners during build.
### 2. context.watch vs read

watch subscribes to changes and rebuilds widget. read fetches once without listening — use in onPressed.

**Engineering why:** Misusing read/watch causes missed updates or unnecessary rebuilds.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** watch inside initState or callbacks.
### 3. MultiProvider composition

MultiProvider nests providers so subtree accesses multiple models.

**Engineering why:** Apps combine theme, auth, and feature providers.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Creating new model in create on every rebuild.
### 4. Testing Provider widgets

ProviderScope in tests can inject mock ChangeNotifier before pumpWidget.

**Engineering why:** Widget tests override providers with fakes.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Testing without pumping after notifyListeners.


---

## Production-Grade Runnable Code Example

Copy into `day_21_lab.dart` (Days 1–10) or `lib/day_21_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CartApp()));
class CartModel extends ChangeNotifier { int count = 0; void add() { count++; notifyListeners(); } }
class CartApp extends StatelessWidget { const CartApp({super.key}); @override Widget build(BuildContext context) {
  return ChangeNotifierProvider(create: (_) => CartModel(), child: const CartScreen()); }}
class CartScreen extends StatelessWidget { const CartScreen({super.key}); @override Widget build(BuildContext context) {
  final cart = context.watch<CartModel>();
  return Scaffold(appBar: AppBar(title: Text('Cart ${cart.count}')), body: Center(child: Text('Items: ${cart.count}')),
    floatingActionButton: FloatingActionButton(onPressed: () => context.read<CartModel>().add(), child: const Icon(Icons.add))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CounterApp()));
class Counter extends ChangeNotifier { int value = 0; void inc() { value++; notifyListeners(); } }
class CounterApp extends StatelessWidget { const CounterApp({super.key}); @override Widget build(BuildContext context) {
  return ChangeNotifierProvider(create: (_) => Counter(), child: const CounterScreen()); }}
class CounterScreen extends StatelessWidget { const CounterScreen({super.key}); @override Widget build(BuildContext context) {
  final n = context.watch<Counter>().value;
  return Scaffold(body: Center(child: Text('$n')), floatingActionButton: FloatingActionButton(
    onPressed: () => context.read<Counter>().inc(), child: const Icon(Icons.add))); }}
```

**Run:**

```bash
flutter create day_21_lab && cd day_21_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. ChangeNotifier and Provider (Tier-1 frequency)

**Question:** How does **ChangeNotifier and Provider** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap ChangeNotifier with ChangeNotifierProvider at app root and use context.watch in UI or context.read in callbacks.

**Interviewer mindset:** Use Consumer for localized rebuilds.
### Q2. context.watch vs read (Tier-1 frequency)

**Question:** How does **context.watch vs read** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** In build I watch; in event handlers I read. Never watch outside build.

**Interviewer mindset:** Selector rebuilds only when selected field changes.
### Q3. MultiProvider composition (Tier-1 frequency)

**Question:** How does **MultiProvider composition** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I order providers from slow-changing globals to feature-specific notifiers.

**Interviewer mindset:** Provider.value for existing instances.
### Q4. Testing Provider widgets (Tier-1 frequency)

**Question:** How does **Testing Provider widgets** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap widget under test with ChangeNotifierProvider.value and verify UI after notifyListeners.

**Interviewer mindset:** Use Provider.of with listen:false in tests for actions.
### Q5. ChangeNotifier role?

**Senior answer:** Mutable model calling notifyListeners on change.
### Q6. Provider exposes?

**Senior answer:** InheritedWidget access to models.
### Q7. watch vs read?

**Senior answer:** watch listens in build; read one-shot in events.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** ChangeNotifier role?

<details>
<summary>Click to reveal answer & explanation</summary>

Mutable model calling notifyListeners on change.

</details>

**2.** Provider exposes?

<details>
<summary>Click to reveal answer & explanation</summary>

InheritedWidget access to models.

</details>

**3.** watch vs read?

<details>
<summary>Click to reveal answer & explanation</summary>

watch listens in build; read one-shot in events.

</details>

**4.** MultiProvider?

<details>
<summary>Click to reveal answer & explanation</summary>

Nests multiple providers for subtree.

</details>

**5.** Consumer widget?

<details>
<summary>Click to reveal answer & explanation</summary>

Builder rebuilding on model changes.

</details>

**6.** Why notifyListeners?

<details>
<summary>Click to reveal answer & explanation</summary>

Signals dependents to rebuild.

</details>

**7.** Provider create?

<details>
<summary>Click to reveal answer & explanation</summary>

Lazy instantiates model once per scope.

</details>

**8.** context.read throws?

<details>
<summary>Click to reveal answer & explanation</summary>

If provider missing above widget.

</details>

**9.** Selector advantage?

<details>
<summary>Click to reveal answer & explanation</summary>

Fine-grained rebuild predicate.

</details>

**10.** Testing pattern?

<details>
<summary>Click to reveal answer & explanation</summary>

Provider.value with fake model.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 22: Riverpod & Async Providers](day_22_riverpod.md)** (Continue the path.)
