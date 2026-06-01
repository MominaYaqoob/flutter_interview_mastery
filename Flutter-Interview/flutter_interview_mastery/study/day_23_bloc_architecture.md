# Day 23 — BLoC Pattern & Event-Driven State

**40-Day Flutter Mastery Course** · **Day 23 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 22](day_22_riverpod.md)  
**Canonical Q-IDs:** `FF-I2` BLoC

---

## Learning objectives

- Separate UI from business logic with BLoC
- Compare Bloc vs Cubit
- Map events to states
- Test blocs with bloc_test

---

## Topic Overview & Deep Engineering Theory

### 1. Bloc vs Cubit

Cubit emits states directly; Bloc maps events to states via handlers.

**Engineering why:** BLoC pattern separates events from UI.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** emitting states from UI layer.
### 2. Event-driven Bloc

Bloc receives events, applies on<Event> handlers, emits immutable states.

**Engineering why:** User actions become events processed sequentially.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Business logic in widgets.
### 3. BlocBuilder vs BlocListener

BlocListener runs callbacks on state changes without rebuilding — navigation, snackbars.

**Engineering why:** Builder rebuilds UI; Listener handles side effects.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Navigation inside build method.
### 4. bloc_test package

blocTest pumps events and verifies state sequence.

**Engineering why:** Blocs are tested by expecting emitted states.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Testing without closing blocs.


---

## Production-Grade Runnable Code Example

Copy into `day_23_lab.dart` (Days 1–10) or `lib/day_23_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CubitCounter()));
class CounterCubit extends Cubit<int> { CounterCubit(): super(0); void increment() => emit(state + 1); }
class CubitCounter extends StatelessWidget { const CubitCounter({super.key}); @override Widget build(BuildContext context) {
  return BlocProvider(create: (_) => CounterCubit(), child: BlocBuilder<CounterCubit, int>(builder: (context, count) {
    return Scaffold(appBar: AppBar(title: Text('$count')), body: Center(child: Text('$count')),
      floatingActionButton: FloatingActionButton(onPressed: () => context.read<CounterCubit>().increment(), child: const Icon(Icons.add))); })); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: LoginBlocDemo()));
sealed class LoginEvent {} class LoginSubmitted extends LoginEvent { LoginSubmitted(this.email); final String email; }
sealed class LoginState {} class LoginInitial extends LoginState {} class LoginLoading extends LoginState {} class LoginSuccess extends LoginState { LoginSuccess(this.user); final String user; }
class LoginBloc extends Bloc<LoginEvent, LoginState> { LoginBloc(): super(LoginInitial()) { on<LoginSubmitted>(_onSubmit); }
  Future<void> _onSubmit(LoginSubmitted e, Emitter<LoginState> emit) async { emit(LoginLoading()); await Future<void>.delayed(const Duration(milliseconds: 300)); emit(LoginSuccess(e.email)); }}
class LoginBlocDemo extends StatelessWidget { const LoginBlocDemo({super.key}); @override Widget build(BuildContext context) {
  return BlocProvider(create: (_) => LoginBloc(), child: BlocBuilder<LoginBloc, LoginState>(builder: (context, state) {
    final text = switch (state) { LoginInitial() => 'idle', LoginLoading() => 'loading', LoginSuccess(:final user) => 'Hi $user' };
    return Scaffold(body: Center(child: Text(text)), floatingActionButton: FloatingActionButton(
      onPressed: () => context.read<LoginBloc>().add(LoginSubmitted('dev@co.com')), child: const Icon(Icons.login))); })); }}
```

**Run:**

```bash
flutter create day_23_lab && cd day_23_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Bloc vs Cubit (Tier-1 frequency)

**Question:** How does **Bloc vs Cubit** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Simple flows use Cubit; complex event sourcing or analytics on events uses Bloc.

**Interviewer mindset:** flutter_bloc package standard.
### Q2. Event-driven Bloc (Tier-1 frequency)

**Question:** How does **Event-driven Bloc** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Login taps add LoginSubmitted event; bloc validates and emits loading/success/failure.

**Interviewer mindset:** Keep states immutable and equatable.
### Q3. BlocBuilder vs BlocListener (Tier-1 frequency)

**Question:** How does **BlocBuilder vs BlocListener** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I show spinner in BlocBuilder and navigate in BlocListener when state becomes Success.

**Interviewer mindset:** BlocConsumer combines both.
### Q4. bloc_test package (Tier-1 frequency)

**Question:** How does **bloc_test package** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I test LoginBloc by expect: [Loading, Success] after LoginSubmitted.

**Interviewer mindset:** Use equatable for state comparison.
### Q5. Cubit vs Bloc?

**Senior answer:** Cubit emits directly; Bloc maps events to states.
### Q6. BlocProvider?

**Senior answer:** DI for blocs into subtree.
### Q7. BlocBuilder?

**Senior answer:** Rebuilds on state changes.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Cubit vs Bloc?

<details>
<summary>Click to reveal answer & explanation</summary>

Cubit emits directly; Bloc maps events to states.

</details>

**2.** BlocProvider?

<details>
<summary>Click to reveal answer & explanation</summary>

DI for blocs into subtree.

</details>

**3.** BlocBuilder?

<details>
<summary>Click to reveal answer & explanation</summary>

Rebuilds on state changes.

</details>

**4.** BlocListener?

<details>
<summary>Click to reveal answer & explanation</summary>

Side effects without rebuild.

</details>

**5.** Immutable states?

<details>
<summary>Click to reveal answer & explanation</summary>

Predictable UI from state snapshots.

</details>

**6.** on<Event> handler?

<details>
<summary>Click to reveal answer & explanation</summary>

Registers event processor in bloc.

</details>

**7.** emit restrictions?

<details>
<summary>Click to reveal answer & explanation</summary>

Only inside bloc handlers.

</details>

**8.** bloc_test?

<details>
<summary>Click to reveal answer & explanation</summary>

Asserts emitted state sequences.

</details>

**9.** Equatable states?

<details>
<summary>Click to reveal answer & explanation</summary>

Value equality for state comparison.

</details>

**10.** When pick BLoC?

<details>
<summary>Click to reveal answer & explanation</summary>

Complex flows, analytics on events, strict separation.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 24: Clean Architecture Layers](day_24_clean_architecture.md)** (Continue the path.)
