# Day 25 — Repository Pattern & Data Boundaries

**40-Day Flutter Mastery Course** · **Day 25 of 40**  
**Phase:** Phase 3 — State & Architecture (Days 19–26)  
**Time:** 4–5 hours · **Prerequisites:** [Day 24](day_24_clean_architecture.md)  
**Canonical Q-IDs:** `ND-*` repository

---

## Learning objectives

- Perform GET/POST with http/dio
- Handle status codes and timeouts
- Introduce repository abstraction
- Map DTOs to domain models

---

## Topic Overview & Deep Engineering Theory

### 1. http package basics

http.get returns Response with statusCode and body bytes. Check codes before parsing JSON.

**Engineering why:** Networking interviews start with GET/POST and status codes.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Parsing JSON before checking statusCode.
### 2. Repository abstraction

Repository interface returns domain models; impl may use http, cache, or mock.

**Engineering why:** Repositories hide data source from UI and enable testing.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** UI importing http directly.
### 3. DTO to domain mapping

DTOs match JSON shape; domain models enforce invariants and UI-friendly types.

**Engineering why:** API models differ from UI models — map explicitly.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Leaking JSON field names into UI widgets.
### 4. Timeouts and errors

ClientException and SocketException surface network failures; TimeoutException from duration limits.

**Engineering why:** Production HTTP needs timeout and retry policy.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Showing raw exception string to users.


---

## Production-Grade Runnable Code Example

Copy into `day_25_lab.dart` (Days 1–10) or `lib/day_25_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: HttpStatusDemo()));
class HttpStatusDemo extends StatefulWidget { const HttpStatusDemo({super.key}); @override State<HttpStatusDemo> createState() => _HttpStatusDemoState(); }
class _HttpStatusDemoState extends State<HttpStatusDemo> { String _line = 'Tap fetch';
  Future<void> _fetch() async { setState(() => _line = 'loading'); await Future<void>.delayed(const Duration(milliseconds: 300)); setState(() => _line = 'HTTP 200 OK'); }
  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('HTTP')), body: Center(child: Text(_line)),
    floatingActionButton: FloatingActionButton(onPressed: _fetch, child: const Icon(Icons.cloud))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: RepoDemo()));
abstract class PostRepo { Future<List<String>> titles(); }
class FakePostRepo implements PostRepo { @override Future<List<String>> titles() async => ['First', 'Second']; }
class RepoDemo extends StatefulWidget { const RepoDemo({super.key}); @override State<RepoDemo> createState() => _RepoDemoState(); }
class _RepoDemoState extends State<RepoDemo> { final _repo = FakePostRepo(); late Future<List<String>> _future = _repo.titles();
  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Repository')), body: FutureBuilder<List<String>>(
    future: _future, builder: (_, snap) => ListView(children: (snap.data ?? []).map((t) => ListTile(title: Text(t))).toList())); }}
```

**Run:**

```bash
flutter create day_25_lab && cd day_25_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. http package basics (Tier-1 frequency)

**Question:** How does **http package basics** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap http calls in a client class, set timeouts, and map 4xx/5xx to domain errors.

**Interviewer mindset:** Use dio for interceptors and cancel tokens.
### Q2. Repository abstraction (Tier-1 frequency)

**Question:** How does **Repository abstraction** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** UI calls PostRepository.fetchPosts() — swap impl for tests without changing widgets.

**Interviewer mindset:** Return Either/Result types for errors.
### Q3. DTO to domain mapping (Tier-1 frequency)

**Question:** How does **DTO to domain mapping** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I parse JSON to PostDto then map to Post with formatted date and validated title.

**Interviewer mindset:** Keep DTOs in data layer only.
### Q4. Timeouts and errors (Tier-1 frequency)

**Question:** How does **Timeouts and errors** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I catch exceptions in repository, map to user-friendly Failure, and log technical detail.

**Interviewer mindset:** Exponential backoff for idempotent GETs.
### Q5. http.get returns?

**Senior answer:** Future<Response> with statusCode and body.
### Q6. Repository purpose?

**Senior answer:** Abstract data access from UI/tests.
### Q7. DTO vs domain?

**Senior answer:** DTO matches wire format; domain matches app rules.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** http.get returns?

<details>
<summary>Click to reveal answer & explanation</summary>

Future<Response> with statusCode and body.

</details>

**2.** Repository purpose?

<details>
<summary>Click to reveal answer & explanation</summary>

Abstract data access from UI/tests.

</details>

**3.** DTO vs domain?

<details>
<summary>Click to reveal answer & explanation</summary>

DTO matches wire format; domain matches app rules.

</details>

**4.** Status 404 meaning?

<details>
<summary>Click to reveal answer & explanation</summary>

Resource not found — handle empty state.

</details>

**5.** Timeout why?

<details>
<summary>Click to reveal answer & explanation</summary>

Prevent hung UI waiting forever.

</details>

**6.** FutureBuilder with repo?

<details>
<summary>Click to reveal answer & explanation</summary>

Displays loading/data/error from Future.

</details>

**7.** dio advantage?

<details>
<summary>Click to reveal answer & explanation</summary>

Interceptors, cancel, multipart.

</details>

**8.** JSON decode?

<details>
<summary>Click to reveal answer & explanation</summary>

jsonDecode(response.body) after 200.

</details>

**9.** Where parse JSON?

<details>
<summary>Click to reveal answer & explanation</summary>

Data layer — not in build().

</details>

**10.** Mock repo in tests?

<details>
<summary>Click to reveal answer & explanation</summary>

Inject fake returning fixed data.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 26: Dependency Injection with get_it](day_26_dependency_injection.md)** (Continue the path.)
