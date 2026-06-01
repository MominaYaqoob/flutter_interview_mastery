# Day 27 — Forms, Validation & User Input

**40-Day Flutter Mastery Course** · **Day 27 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 26](day_26_dependency_injection.md)  
**Canonical Q-IDs:** Forms

---

## Learning objectives

- Validate user input
- Manage TextEditingController lifecycle
- Show inline errors
- Submit only when form valid

---

## Topic Overview & Deep Engineering Theory

### 1. Form and GlobalKey

Form widget with GlobalKey<FormState> calls validate() and save() on all FormField descendants.

**Engineering why:** Form coordinates validation across fields.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Forgetting save() after validate().
### 2. TextEditingController lifecycle

Controllers hold text and selection; created in State, disposed in dispose.

**Engineering why:** Controllers must dispose to avoid leaks.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Disposing controller still used by TextField.
### 3. Inline validation UX

Validators return String error or null; errorText displays below field.

**Engineering why:** Show errors near fields with InputDecoration.errorText.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Validating only on submit without inline hints.
### 4. Submit gating

Combine validate() with loading flag during async submit.

**Engineering why:** Disable submit until form valid to prevent bad API calls.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Double submit from rapid taps without disabling button.


---

## Production-Grade Runnable Code Example

Copy into `day_27_lab.dart` (Days 1–10) or `lib/day_27_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: SignupForm()));
class SignupForm extends StatefulWidget { const SignupForm({super.key}); @override State<SignupForm> createState() => _SignupFormState(); }
class _SignupFormState extends State<SignupForm> { final _key = GlobalKey<FormState>(); String _email = '';
  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Signup')), body: Padding(padding: const EdgeInsets.all(16), child: Form(key: _key, child: Column(children: [
    TextFormField(decoration: const InputDecoration(labelText: 'Email'), validator: (v) => v != null && v.contains('@') ? null : 'Invalid', onSaved: (v) => _email = v ?? ''),
    ElevatedButton(onPressed: () { if (_key.currentState!.validate()) { _key.currentState!.save(); debugPrint(_email); } }, child: const Text('Submit')),
  ])))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: ControllerForm()));
class ControllerForm extends StatefulWidget { const ControllerForm({super.key}); @override State<ControllerForm> createState() => _ControllerFormState(); }
class _ControllerFormState extends State<ControllerForm> { final _name = TextEditingController();
  @override void dispose() { _name.dispose(); super.dispose(); }
  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Controller')), body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
    TextField(controller: _name, decoration: const InputDecoration(labelText: 'Name')),
    Text('Preview: ${_name.text.isEmpty ? '...' : _name.text}'),
  ]))); }}
```

**Run:**

```bash
flutter create day_27_lab && cd day_27_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Form and GlobalKey (Tier-1 frequency)

**Question:** How does **Form and GlobalKey** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap inputs in Form, validate on submit, and read saved values from field onSaved callbacks.

**Interviewer mindset:** AutovalidateMode.onUserInteraction for live feedback.
### Q2. TextEditingController lifecycle (Tier-1 frequency)

**Question:** How does **TextEditingController lifecycle** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I create controllers in initState or field init, dispose in dispose — never share one controller across unrelated fields.

**Interviewer mindset:** Listen to controller for live preview with addListener.
### Q3. Inline validation UX (Tier-1 frequency)

**Question:** How does **Inline validation UX** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I return concise messages — 'Enter a valid email' — and clear on correction.

**Interviewer mindset:** Use TextFormField validator for Form integration.
### Q4. Submit gating (Tier-1 frequency)

**Question:** How does **Submit gating** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Button enabled when form valid and not loading; show progress on submit Future.

**Interviewer mindset:** Reset form with _key.currentState!.reset().
### Q5. FormState validate?

**Senior answer:** Runs all field validators; returns bool.
### Q6. GlobalKey FormState?

**Senior answer:** Access validate/save from outside FormField.
### Q7. TextEditingController?

**Senior answer:** Mutable text + selection for TextField.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** FormState validate?

<details>
<summary>Click to reveal answer & explanation</summary>

Runs all field validators; returns bool.

</details>

**2.** GlobalKey FormState?

<details>
<summary>Click to reveal answer & explanation</summary>

Access validate/save from outside FormField.

</details>

**3.** TextEditingController?

<details>
<summary>Click to reveal answer & explanation</summary>

Mutable text + selection for TextField.

</details>

**4.** validator return?

<details>
<summary>Click to reveal answer & explanation</summary>

null valid; String error message if invalid.

</details>

**5.** onSaved callback?

<details>
<summary>Click to reveal answer & explanation</summary>

Called when save() runs after valid validate.

</details>

**6.** AutovalidateMode?

<details>
<summary>Click to reveal answer & explanation</summary>

When to run validators automatically.

</details>

**7.** InputDecoration.errorText?

<details>
<summary>Click to reveal answer & explanation</summary>

Inline error under field.

</details>

**8.** Why dispose controllers?

<details>
<summary>Click to reveal answer & explanation</summary>

Release listeners and memory.

</details>

**9.** Submit loading pattern?

<details>
<summary>Click to reveal answer & explanation</summary>

Disable button + show progress during Future.

</details>

**10.** Form vs individual validation?

<details>
<summary>Click to reveal answer & explanation</summary>

Form coordinates multi-field rules.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 28: HTTP, Dio & REST Integration](day_28_http_dio.md)** (Continue the path.)
