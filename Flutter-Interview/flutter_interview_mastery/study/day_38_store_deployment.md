# Day 38 — App Store & Play Store Deployment

**40-Day Flutter Mastery Course** · **Day 38 of 40**  
**Phase:** Phase 5 — Enterprise & Interview (Days 35–40)  
**Time:** 4–5 hours · **Prerequisites:** [Day 37](day_37_cicd_pipelines.md)  
**Canonical Q-IDs:** Release

---

## Learning objectives

- Design CI pipeline for Flutter
- Automate tests in CI
- Code signing overview iOS/Android
- Compare GitHub Actions vs Codemagic

---

## Topic Overview & Deep Engineering Theory

### 1. Play Store & App Store release checklist

Android: versionCode increment, signing config, app bundle (AAB), Play Console tracks, data safety form. iOS: archive via Xcode, provisioning profiles, App Store Connect metadata, TestFlight, privacy manifests.

**Engineering why:** Senior mobile engineers own release trains, not only feature code.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Shipping debuggable builds; forgetting iOS privacy nutrition labels.


---

## Production-Grade Runnable Code Example

Copy into `day_38_lab.dart` (Days 1–10) or `lib/day_38_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const ReleaseChecklistApp());

class ReleaseChecklistApp extends StatelessWidget {
  const ReleaseChecklistApp({super.key});
  @override
  Widget build(BuildContext context) {
    const items = [
      'Bump version in pubspec.yaml',
      'flutter test && flutter analyze',
      'flutter build appbundle --release',
      'Upload to internal track',
      'Monitor Crashlytics for 24h',
    ];
    return MaterialApp(
      home: Scaffold(
        appBar: AppBar(title: const Text('Release checklist')),
        body: ListView(
          children: items
              .map((t) => ListTile(leading: const Icon(Icons.check_box_outlined), title: Text(t)))
              .toList(),
        ),
      ),
    );
  }
}
```

**Run:**

```bash
flutter create day_38_lab && cd day_38_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Play Store & App Store release checklist (Tier-1 frequency)

**Question:** How does **Play Store & App Store release checklist** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Before release I run `flutter analyze`, full test suite, profile build size, verify obfuscation/proguard rules, check API keys via `--dart-define`, smoke test on physical devices, then promote staged rollout.

**Interviewer mindset:** Mention staged rollout percentage and rollback plan.
### Q2. flutter analyze?

**Senior answer:** Static analysis lints before merge.
### Q3. flutter test CI?

**Senior answer:** Headless widget/unit tests.
### Q4. Coverage artifact?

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

→ **[Day 39: Flutter System Design Interviews](day_39_system_design.md)** (Continue the path.)
