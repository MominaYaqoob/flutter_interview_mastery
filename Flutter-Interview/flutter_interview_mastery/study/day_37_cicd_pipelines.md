# Day 37 — CI/CD Pipelines for Flutter

**40-Day Flutter Mastery Course** · **Day 37 of 40**  
**Phase:** Phase 5 — Enterprise & Interview (Days 35–40)  
**Time:** 4–5 hours · **Prerequisites:** [Day 36](day_36_performance_optimization.md)  
**Canonical Q-IDs:** `CI-*`

---

## Learning objectives

- Design CI pipeline for Flutter
- Automate tests in CI
- Code signing overview iOS/Android
- Compare GitHub Actions vs Codemagic

---

## Topic Overview & Deep Engineering Theory

### 1. Flutter CI pipeline stages

Typical: checkout → flutter pub get → analyze → test → build apk/ipa.

**Engineering why:** CI automates analyze, test, build on every push.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Skipping tests on main branch.
### 2. Automated testing in CI

CI uses `flutter test --coverage` feeding quality gates.

**Engineering why:** Headless flutter test runs unit and widget tests.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Flaky tests ignored with retries only.
### 3. Code signing overview

Android keystore + signingConfigs; iOS certificates + provisioning profiles.

**Engineering why:** Release builds require signed artifacts.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Committing keystore passwords.
### 4. GitHub Actions vs Codemagic

GHA flexible with self-hosted runners; Codemagic Flutter-focused caches and iOS builders.

**Engineering why:** Both build Flutter; differ in macOS minutes and YAML vs UI.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Building release debuggable by mistake.


---

## Production-Grade Runnable Code Example

Copy into `day_37_lab.dart` (Days 1–10) or `lib/day_37_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CiPipeline()));
class CiPipeline extends StatelessWidget { const CiPipeline({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('CI stages')), body: ListView(children: const [
    ListTile(title: Text('1. flutter analyze')), ListTile(title: Text('2. flutter test')), ListTile(title: Text('3. flutter build apk')),
  ])); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CiTest()));
class CiTest extends StatelessWidget { const CiTest({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('CI tests')), body: const Center(child: Text('Run flutter test in CI on every PR'))); }}
```

**Run:**

```bash
flutter create day_37_lab && cd day_37_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Flutter CI pipeline stages (Tier-1 frequency)

**Question:** How does **Flutter CI pipeline stages** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** GitHub Actions matrix android+ios; cache pub and gradle for speed.

**Interviewer mindset:** Fail fast on analyze before slow builds.
### Q2. Automated testing in CI (Tier-1 frequency)

**Question:** How does **Automated testing in CI** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Block merge if coverage drops or golden diffs fail.

**Interviewer mindset:** Shard integration tests nightly not every PR.
### Q3. Code signing overview (Tier-1 frequency)

**Question:** How does **Code signing overview** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Store secrets in CI vault — Codemagic/GitHub encrypted secrets — not repo.

**Interviewer mindset:** Play App Signing recommended.
### Q4. GitHub Actions vs Codemagic (Tier-1 frequency)

**Question:** How does **GitHub Actions vs Codemagic** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Small team GHA; mobile-heavy release train may use Codemagic for simpler iOS.

**Interviewer mindset:** Cache ~/.pub-cache in CI.
### Q5. flutter analyze?

**Senior answer:** Static analysis lints before merge.
### Q6. flutter test CI?

**Senior answer:** Headless widget/unit tests.
### Q7. Coverage artifact?

**Senior answer:** lcov uploaded to codecov.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** flutter analyze?

<details>
<summary>Click to reveal answer & explanation</summary>

Static analysis lints before merge.

</details>

**2.** flutter test CI?

<details>
<summary>Click to reveal answer & explanation</summary>

Headless widget/unit tests.

</details>

**3.** Coverage artifact?

<details>
<summary>Click to reveal answer & explanation</summary>

lcov uploaded to codecov.

</details>

**4.** build apk vs appbundle?

<details>
<summary>Click to reveal answer & explanation</summary>

Play Store prefers AAB.

</details>

**5.** Fastlane?

<details>
<summary>Click to reveal answer & explanation</summary>

Automates store upload and screenshots.

</details>

**6.** Version code/name?

<details>
<summary>Click to reveal answer & explanation</summary>

pubspec version+build number.

</details>

**7.** Flavor dimensions?

<details>
<summary>Click to reveal answer & explanation</summary>

dev/staging/prod package ids.

</details>

**8.** Environment secrets?

<details>
<summary>Click to reveal answer & explanation</summary>

API URLs via dart-define from CI.

</details>

**9.** macOS runner?

<details>
<summary>Click to reveal answer & explanation</summary>

Required for iOS builds on GHA.

</details>

**10.** Artifact retention?

<details>
<summary>Click to reveal answer & explanation</summary>

Store apks/ipas from CI builds.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 38: App Store & Play Store Deployment](day_38_store_deployment.md)** (Continue the path.)
