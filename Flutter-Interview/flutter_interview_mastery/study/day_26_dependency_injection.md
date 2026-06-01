# Day 26 — Dependency Injection with get_it

**40-Day Flutter Mastery Course** · **Day 26 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 25](day_25_repository_pattern.md)  
**Canonical Q-IDs:** DI patterns

---

## Learning objectives

- Design CI pipeline for Flutter
- Automate tests in CI
- Code signing overview iOS/Android
- Compare GitHub Actions vs Codemagic

---

## Topic Overview & Deep Engineering Theory

### 1. Dependency injection with get_it

`get_it` is a service locator. Register lazy singletons for repositories and clients at app start; resolve in constructors or Riverpod providers. Prefer interfaces for test doubles.

**Engineering why:** Manual singletons do not scale; DI is standard in enterprise Flutter codebases.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Resolving BuildContext-dependent services from get_it.


---

## Production-Grade Runnable Code Example

Copy into `day_26_lab.dart` (Days 1–10) or `lib/day_26_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

class ApiClient {
  Future<String> get(String path) async => 'GET $path';
}

class CatalogRepository {
  CatalogRepository(this.api);
  final ApiClient api;
  Future<List<String>> products() async {
    final body = await api.get('/products');
    return body.split(',').map((e) => e.trim()).toList();
  }
}

final sl = <Type, Object>{};

T inject<T>() => sl[T] as T;

void configure() {
  final api = ApiClient();
  sl[ApiClient] = api;
  sl[CatalogRepository] = CatalogRepository(api);
}

void main() async {
  configure();
  final repo = inject<CatalogRepository>();
  print(await repo.products());
}
```

**Run:**

```bash
flutter create day_26_lab && cd day_26_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Dependency injection with get_it (Tier-1 frequency)

**Question:** How does **Dependency injection with get_it** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I register interfaces in `main()` before `runApp`: network client, repositories, analytics. Tests override registrations with fakes. I avoid hidden globals in widgets — inject via constructor or provider.

**Interviewer mindset:** Contrast service locator vs constructor injection vs Riverpod — know when each fits.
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

→ **[Day 27: Forms, Validation & User Input](day_27_forms_validation.md)** (Continue the path.)
