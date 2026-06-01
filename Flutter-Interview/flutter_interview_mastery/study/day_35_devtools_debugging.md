# Day 35 — DevTools & Production Debugging

**40-Day Flutter Mastery Course** · **Day 35 of 40**  
**Phase:** Phase 5 — Enterprise & Interview (Days 35–40)  
**Time:** 4–5 hours · **Prerequisites:** [Day 34](day_34_integration_testing.md)  
**Canonical Q-IDs:** `ED-*`

---

## Learning objectives

- Use debugPrint and logging levels
- Profile with Flutter DevTools
- Read stack traces
- Reproduce release-only bugs

---

## Topic Overview & Deep Engineering Theory

### 1. debugPrint and logging

debugPrint throttles long output; log levels separate noise from errors.

**Engineering why:** Structured logs speed production triage.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** print() flooding release builds.
### 2. Flutter DevTools

DevTools connects to running app — CPU profiler, memory, network.

**Engineering why:** Timeline and memory views find jank and leaks.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Debugging only in debug mode habits.
### 3. Reading stack traces

Async gaps make traces harder — look for Caused by and first project frame.

**Engineering why:** First app frame in trace points to bug origin.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Ignoring async error handlers.
### 4. Release-only bugs

Profile/release strip asserts; timing differs from debug.

**Engineering why:** assert and kDebugMode hide issues until production.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Assuming debug behavior equals release.


---

## Production-Grade Runnable Code Example

Copy into `day_35_lab.dart` (Days 1–10) or `lib/day_35_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: LogDemo()));
class LogDemo extends StatelessWidget { const LogDemo({super.key}); @override Widget build(BuildContext context) {
  assert(() { debugPrint('[LogDemo] built'); return true; }());
  return Scaffold(appBar: AppBar(title: const Text('Logging')), body: const Center(child: Text('Check console for debugPrint'))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: DevToolsHint()));
class DevToolsHint extends StatelessWidget { const DevToolsHint({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('DevTools')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
    'Run app in profile mode; open DevTools timeline during scroll.'))); }}
```

**Run:**

```bash
flutter create day_35_lab && cd day_35_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. debugPrint and logging (Tier-1 frequency)

**Question:** How does **debugPrint and logging** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use logger package with tags per feature and disable verbose logs in release.

**Interviewer mindset:** Never log PII or tokens.
### Q2. Flutter DevTools (Tier-1 frequency)

**Question:** How does **Flutter DevTools** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I reproduce jank, open Performance tab, look for long Build/Layout events.

**Interviewer mindset:** Profile mode reflects release performance.
### Q3. Reading stack traces (Tier-1 frequency)

**Question:** How does **Reading stack traces** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I scroll to first line in lib/ excluding framework noise.

**Interviewer mindset:** Use FlutterError.onError for global capture.
### Q4. Release-only bugs (Tier-1 frequency)

**Question:** How does **Release-only bugs** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I test release builds on device before ship; use Sentry/Firebase Crashlytics.

**Interviewer mindset:** Enable obfuscation mapping upload for crashes.
### Q5. debugPrint vs print?

**Senior answer:** debugPrint throttles; safer for large logs.
### Q6. DevTools timeline?

**Senior answer:** Shows frame build/layout/paint costs.
### Q7. Profile mode?

**Senior answer:** Performance closer to release with some debug.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** debugPrint vs print?

<details>
<summary>Click to reveal answer & explanation</summary>

debugPrint throttles; safer for large logs.

</details>

**2.** DevTools timeline?

<details>
<summary>Click to reveal answer & explanation</summary>

Shows frame build/layout/paint costs.

</details>

**3.** Profile mode?

<details>
<summary>Click to reveal answer & explanation</summary>

Performance closer to release with some debug.

</details>

**4.** Breakpoint debugging?

<details>
<summary>Click to reveal answer & explanation</summary>

Pause inspect variables in IDE.

</details>

**5.** FlutterError.onError?

<details>
<summary>Click to reveal answer & explanation</summary>

Global hook reporting to Crashlytics.

</details>

**6.** Red screen of death?

<details>
<summary>Click to reveal answer & explanation</summary>

Debug overlay showing exception.

</details>

**7.** Common setState error?

<details>
<summary>Click to reveal answer & explanation</summary>

setState after dispose — guard mounted.

</details>

**8.** Inspect widget tree?

<details>
<summary>Click to reveal answer & explanation</summary>

Flutter Inspector selects widgets visually.

</details>

**9.** Memory leaks tool?

<details>
<summary>Click to reveal answer & explanation</summary>

DevTools memory tab retain paths.

</details>

**10.** Symbolication?

<details>
<summary>Click to reveal answer & explanation</summary>

Map obfuscated stack to source in Crashlytics.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 36: Performance Profiling & Optimization](day_36_performance_optimization.md)** (Continue the path.)
