# Day 22 — Riverpod & Async Providers

**40-Day Flutter Mastery Course** · **Day 22 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 21](day_21_provider.md)  
**Canonical Q-IDs:** `FF-I2` Riverpod

---

## Learning objectives

- Compare Provider vs Riverpod
- Define providers and ref.watch
- Handle async providers
- Structure features with Riverpod

---

## Topic Overview & Deep Engineering Theory

### 1. Provider vs Riverpod

Riverpod moves providers outside widget tree; compile-safe refs; no BuildContext for reads.

**Engineering why:** Riverpod fixes Provider context and testing pain points.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using ConsumerWidget without ProviderScope.
### 2. StateProvider and notifiers

StateProvider holds immutable-friendly state with notifier for updates.

**Engineering why:** Simple state uses StateProvider; complex logic uses Notifier.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Mutating state without notifier.
### 3. Async providers

AsyncValue wraps loading, error, and data for unified UI handling.

**Engineering why:** FutureProvider/StreamProvider integrate loading/error/data.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Not handling AsyncError in UI.
### 4. Feature folder structure

Colocate providers with feature modules; export public providers only.

**Engineering why:** Riverpod scales with feature-scoped provider files.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** God-file with all providers.


---

## Production-Grade Runnable Code Example

Copy into `day_22_lab.dart` (Days 1–10) or `lib/day_22_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const ProviderScope(child: MaterialApp(home: RiverpodStyle())));
final counterProvider = StateProvider<int>((ref) => 0);
class RiverpodStyle extends ConsumerWidget { const RiverpodStyle({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
  final count = ref.watch(counterProvider);
  return Scaffold(appBar: AppBar(title: Text('Count $count')), body: Center(child: Text('$count')),
    floatingActionButton: FloatingActionButton(onPressed: () => ref.read(counterProvider.notifier).state++, child: const Icon(Icons.add))); }}

import 'package:flutter/material.dart';

void main() => runApp(const ProviderScope(child: MaterialApp(home: ToggleRiverpod())));
final themeDarkProvider = StateProvider<bool>((ref) => false);
class ToggleRiverpod extends ConsumerWidget { const ToggleRiverpod({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
  final dark = ref.watch(themeDarkProvider);
  return Scaffold(appBar: AppBar(title: Text(dark ? 'Dark' : 'Light')), body: Center(
    child: Switch(value: dark, onChanged: (v) => ref.read(themeDarkProvider.notifier).state = v))); }}
```

**Run:**

```bash
flutter create day_22_lab && cd day_22_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Provider vs Riverpod (Tier-1 frequency)

**Question:** How does **Provider vs Riverpod** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Riverpod gives compile-time provider references and easier testing — I migrate when context-free access matters.

**Interviewer mindset:** Wrap app in ProviderScope.
### Q2. StateProvider and notifiers (Tier-1 frequency)

**Question:** How does **StateProvider and notifiers** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Counters and toggles fit StateProvider; async repos use AsyncNotifier.

**Interviewer mindset:** Keep providers top-level final.
### Q3. Async providers (Tier-1 frequency)

**Question:** How does **Async providers** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I pattern-match AsyncValue in UI — loading spinner, error retry, data list.

**Interviewer mindset:** ref.invalidate to refresh FutureProvider.
### Q4. Feature folder structure (Tier-1 frequency)

**Question:** How does **Feature folder structure** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Each feature gets providers.dart — keeps ref imports localized and tests focused.

**Interviewer mindset:** Use @riverpod codegen for large apps.
### Q5. Riverpod vs Provider key win?

**Senior answer:** Compile-safe providers without BuildContext.
### Q6. ProviderScope?

**Senior answer:** Riverpod root like Provider root widget.
### Q7. ref.watch?

**Senior answer:** Subscribe in Consumer build methods.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Riverpod vs Provider key win?

<details>
<summary>Click to reveal answer & explanation</summary>

Compile-safe providers without BuildContext.

</details>

**2.** ProviderScope?

<details>
<summary>Click to reveal answer & explanation</summary>

Riverpod root like Provider root widget.

</details>

**3.** ref.watch?

<details>
<summary>Click to reveal answer & explanation</summary>

Subscribe in Consumer build methods.

</details>

**4.** StateProvider?

<details>
<summary>Click to reveal answer & explanation</summary>

Simple mutable scalar state with notifier.

</details>

**5.** FutureProvider?

<details>
<summary>Click to reveal answer & explanation</summary>

Async data with AsyncValue states.

</details>

**6.** AsyncValue.when?

<details>
<summary>Click to reveal answer & explanation</summary>

Exhaustive loading/error/data UI.

</details>

**7.** ref.read?

<details>
<summary>Click to reveal answer & explanation</summary>

One-shot access without rebuild subscription.

</details>

**8.** AutoDispose?

<details>
<summary>Click to reveal answer & explanation</summary>

Disposes provider when unused.

</details>

**9.** Family providers?

<details>
<summary>Click to reveal answer & explanation</summary>

Parameterized provider by id argument.

</details>

**10.** Testing Riverpod?

<details>
<summary>Click to reveal answer & explanation</summary>

ProviderContainer with overrides.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 23: BLoC Pattern & Event-Driven State](day_23_bloc_architecture.md)** (Continue the path.)
