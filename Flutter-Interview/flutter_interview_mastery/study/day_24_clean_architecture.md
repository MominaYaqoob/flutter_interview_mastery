# Day 24 — Clean Architecture Layers

**40-Day Flutter Mastery Course** · **Day 24 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 23](day_23_bloc_architecture.md)  
**Canonical Q-IDs:** `FF-A8`

---

## Learning objectives

- Design CI pipeline for Flutter
- Automate tests in CI
- Code signing overview iOS/Android
- Compare GitHub Actions vs Codemagic

---

## Topic Overview & Deep Engineering Theory

### 1. Clean Architecture layers in Flutter

Presentation (widgets, notifiers) depends inward on domain use cases; domain defines entities and repository interfaces; data implements repositories with HTTP/DB. Dependency rule: inner layers never import outer layers.

**Engineering why:** Staff interviews expect presentation / domain / data separation with testable boundaries.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Putting JSON parsing inside widgets; importing Flutter from domain layer.


---

## Production-Grade Runnable Code Example

Copy into `day_24_lab.dart` (Days 1–10) or `lib/day_24_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

// Domain
abstract class TodoRepository {
  Future<List<String>> fetchTitles();
}

class ListTodos {
  ListTodos(this.repo);
  final TodoRepository repo;
  Future<List<String>> call() => repo.fetchTitles();
}

// Data
class FakeTodoRepository implements TodoRepository {
  @override
  Future<List<String>> fetchTitles() async => ['Ship feature', 'Write tests'];
}

void main() async {
  final useCase = ListTodos(FakeTodoRepository());
  print(await useCase());
}
```

**Run:**

```bash
flutter create day_24_lab && cd day_24_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Clean Architecture layers in Flutter (Tier-1 frequency)

**Question:** How does **Clean Architecture layers in Flutter** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I structure features as data → domain → presentation. UI talks to a use case or notifier; use cases call repository interfaces; implementations live in data/. That lets me swap REST for mock in tests.

**Interviewer mindset:** Mention feature-first vs layer-first folder structure trade-off.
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

→ **[Day 25: Repository Pattern & Data Boundaries](day_25_repository_pattern.md)** (Continue the path.)
