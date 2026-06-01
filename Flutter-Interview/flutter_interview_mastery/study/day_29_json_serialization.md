# Day 29 — JSON & Serialization Strategies

**40-Day Flutter Mastery Course** · **Day 29 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 28](day_28_http_dio.md)  
**Canonical Q-IDs:** `ND-B` JSON

---

## Learning objectives

- Parse JSON manually with fromJson
- Compare json_serializable/freezed
- Handle nullable fields safely
- Version API models

---

## Topic Overview & Deep Engineering Theory

### 1. Manual fromJson/toJson

factory Class.fromJson(Map<String,dynamic>) maps fields; toJson reverses for POST bodies.

**Engineering why:** Manual parsing shows interview fluency before codegen.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Assuming fields exist without null checks.
### 2. json_serializable vs freezed

json_serializable generates serialization; freezed adds immutability, copyWith, unions.

**Engineering why:** Codegen reduces boilerplate and bugs at scale.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Editing generated files by hand.
### 3. Nullable JSON fields

Use ? types and JsonKey defaults; distinguish missing vs explicit null.

**Engineering why:** APIs evolve — nullable fields prevent crashes.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Casting null to non-nullable type.
### 4. API model versioning

Additive changes safe; renames need @JsonKey or custom converters.

**Engineering why:** Version migrations prevent breaking old app installs.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Breaking rename without migration plan.


---

## Production-Grade Runnable Code Example

Copy into `day_29_lab.dart` (Days 1–10) or `lib/day_29_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: JsonManual()));
class User { User({required this.id, required this.name}); final int id; final String name;
  factory User.fromJson(Map<String, dynamic> j) => User(id: j['id'] as int, name: j['name'] as String);
  Map<String, dynamic> toJson() => {'id': id, 'name': name}; }
class JsonManual extends StatelessWidget { const JsonManual({super.key}); @override Widget build(BuildContext context) {
  final u = User.fromJson({'id': 1, 'name': 'Ada'}); return Scaffold(appBar: AppBar(title: Text(u.name)), body: Center(child: Text('id=${u.id}'))); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: CodegenNote()));
class CodegenNote extends StatelessWidget { const CodegenNote({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('Codegen')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
    'Run build_runner to generate *.g.dart and *.freezed.dart files for API models.'))); }}
```

**Run:**

```bash
flutter create day_29_lab && cd day_29_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Manual fromJson/toJson (Tier-1 frequency)

**Question:** How does **Manual fromJson/toJson** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I parse defensively — cast types, handle null, default missing keys — before trusting data.

**Interviewer mindset:** Use json_serializable for large models.
### Q2. json_serializable vs freezed (Tier-1 frequency)

**Question:** How does **json_serializable vs freezed** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Greenfield immutable models — freezed. Simple DTOs — json_serializable.

**Interviewer mindset:** Run build_runner watch in CI for drift.
### Q3. Nullable JSON fields (Tier-1 frequency)

**Question:** How does **Nullable JSON fields** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** If 'avatar' absent I leave null; if present but wrong type I catch in try/catch and log.

**Interviewer mindset:** JsonKey(name:) maps snake_case API fields.
### Q4. API model versioning (Tier-1 frequency)

**Question:** How does **API model versioning** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I version DTOs and feature-flag parsing of new fields until backend rollout completes.

**Interviewer mindset:** Custom JsonConverter for DateTime ISO strings.
### Q5. fromJson factory?

**Senior answer:** Parses Map to typed instance.
### Q6. toJson purpose?

**Senior answer:** Serialize for requests/cache.
### Q7. jsonDecode input?

**Senior answer:** UTF-8 JSON string to Map/List.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** fromJson factory?

<details>
<summary>Click to reveal answer & explanation</summary>

Parses Map to typed instance.

</details>

**2.** toJson purpose?

<details>
<summary>Click to reveal answer & explanation</summary>

Serialize for requests/cache.

</details>

**3.** jsonDecode input?

<details>
<summary>Click to reveal answer & explanation</summary>

UTF-8 JSON string to Map/List.

</details>

**4.** freezed benefit?

<details>
<summary>Click to reveal answer & explanation</summary>

Immutable data + union types + copyWith.

</details>

**5.** build_runner?

<details>
<summary>Click to reveal answer & explanation</summary>

Codegen tool generating *.g.dart files.

</details>

**6.** JsonKey annotation?

<details>
<summary>Click to reveal answer & explanation</summary>

Rename or default JSON fields.

</details>

**7.** Nullable cast?

<details>
<summary>Click to reveal answer & explanation</summary>

as String? allows null values.

</details>

**8.** Runtime type error?

<details>
<summary>Click to reveal answer & explanation</summary>

Bad JSON shape throws on cast.

</details>

**9.** Union types?

<details>
<summary>Click to reveal answer & explanation</summary>

freezed sealed classes for API variants.

</details>

**10.** Manual vs codegen?

<details>
<summary>Click to reveal answer & explanation</summary>

Manual for tiny models; codegen for scale.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 30: Streams Deep Dive & StreamBuilder](day_30_streams_deep_dive.md)** (Continue the path.)
