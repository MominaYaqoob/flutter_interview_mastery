# Day 20 — InheritedWidget & Dependency Propagation

**40-Day Flutter Mastery Course** · **Day 20 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 19](day_19_setstate_mechanics.md)  
**Canonical Q-IDs:** `FF-B2-Q03`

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


---

## Production-Grade Runnable Code Example

Copy into `day_20_lab.dart` (Days 1–10) or `lib/day_20_lab.dart` (Days 11–40). Type it manually once, then run.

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
```

**Run:**

```bash
flutter create day_20_lab && cd day_20_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. ChangeNotifier and Provider (Tier-1 frequency)

**Question:** How does **ChangeNotifier and Provider** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap ChangeNotifier with ChangeNotifierProvider at app root and use context.watch in UI or context.read in callbacks.

**Interviewer mindset:** Use Consumer for localized rebuilds.
### Q2. ChangeNotifier role?

**Senior answer:** Mutable model calling notifyListeners on change.
### Q3. Provider exposes?

**Senior answer:** InheritedWidget access to models.
### Q4. watch vs read?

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

→ **[Day 21: Provider & ChangeNotifier](day_21_provider.md)** (Continue the path.)
