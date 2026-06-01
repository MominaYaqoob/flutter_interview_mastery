# Day 32 — Local Storage & Persistence

**40-Day Flutter Mastery Course** · **Day 32 of 40**  
**Phase:** Phase 4 — Production Engineering (Days 27–34)  
**Time:** 4–5 hours · **Prerequisites:** [Day 31](day_31_isolates_concurrency.md)  
**Canonical Q-IDs:** `LST-*`

---

## Learning objectives

- Pick SharedPreferences vs sqflite/hive
- Persist simple settings
- Encrypt sensitive local data conceptually
- Migrate schema safely

---

## Topic Overview & Deep Engineering Theory

### 1. SharedPreferences use cases

SharedPreferences persists bool/int/double/String/List<String> on device.

**Engineering why:** Key-value store for flags and small strings.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Storing large JSON blobs in prefs.
### 2. sqflite vs hive

sqflite is relational SQL on mobile; hive is key-value/object NoSQL boxes.

**Engineering why:** Structured local data needs DB or box storage.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Hive without code generation for complex models.
### 3. Sensitive data handling

Never store refresh tokens plain in prefs; use flutter_secure_storage.

**Engineering why:** Local secrets need platform keystore + encryption.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Logging persisted tokens in debug prints.
### 4. Schema migration

sqflite onUpgrade runs DDL when version bumps.

**Engineering why:** App updates must migrate DB without data loss.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Deleting user data on every app update.


---

## Production-Grade Runnable Code Example

Copy into `day_32_lab.dart` (Days 1–10) or `lib/day_32_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: PrefsDemo()));
class PrefsDemo extends StatefulWidget { const PrefsDemo({super.key}); @override State<PrefsDemo> createState() => _PrefsDemoState(); }
class _PrefsDemoState extends State<PrefsDemo> { final Map<String, Object> _mem = {}; bool _dark = false;
  Future<void> _toggle() async { setState(() => _dark = !_dark); _mem['dark'] = _dark; }
  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: Text(_dark ? 'Dark' : 'Light')), body: Center(
    child: Switch(value: _dark, onChanged: (_) => _toggle())); }}

import 'package:flutter/material.dart';

void main() => runApp(const MaterialApp(home: StoragePick()));
class StoragePick extends StatelessWidget { const StoragePick({super.key}); @override Widget build(BuildContext context) {
  return Scaffold(appBar: AppBar(title: const Text('Pick storage')), body: ListView(children: const [
    ListTile(title: Text('SharedPreferences'), subtitle: Text('Settings flags')),
    ListTile(title: Text('sqflite'), subtitle: Text('Relational offline data')),
    ListTile(title: Text('hive'), subtitle: Text('Fast object boxes')),
  ])); }}
```

**Run:**

```bash
flutter create day_32_lab && cd day_32_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. SharedPreferences use cases (Tier-1 frequency)

**Question:** How does **SharedPreferences use cases** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Theme toggle, onboarding done flag, last username — not large datasets.

**Interviewer mindset:** Real prefs via shared_preferences plugin.
### Q2. sqflite vs hive (Tier-1 frequency)

**Question:** How does **sqflite vs hive** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** Relational queries and migrations — sqflite. Fast object cache — hive.

**Interviewer mindset:** Encrypt hive boxes for sensitive tokens.
### Q3. Sensitive data handling (Tier-1 frequency)

**Question:** How does **Sensitive data handling** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I store OAuth refresh tokens in secure storage and keep only non-sensitive prefs in SharedPreferences.

**Interviewer mindset:** Biometric lock for opening secure storage.
### Q4. Schema migration (Tier-1 frequency)

**Question:** How does **Schema migration** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I increment databaseVersion and ALTER TABLE or recreate with copy in onUpgrade.

**Interviewer mindset:** Backup before destructive migration.
### Q5. SharedPreferences best for?

**Senior answer:** Small primitives and strings — settings.
### Q6. sqflite best for?

**Senior answer:** Relational queries and larger structured data.
### Q7. hive best for?

**Senior answer:** Fast local object persistence.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** SharedPreferences best for?

<details>
<summary>Click to reveal answer & explanation</summary>

Small primitives and strings — settings.

</details>

**2.** sqflite best for?

<details>
<summary>Click to reveal answer & explanation</summary>

Relational queries and larger structured data.

</details>

**3.** hive best for?

<details>
<summary>Click to reveal answer & explanation</summary>

Fast local object persistence.

</details>

**4.** flutter_secure_storage?

<details>
<summary>Click to reveal answer & explanation</summary>

Keychain/Keystore backed secrets.

</details>

**5.** onUpgrade callback?

<details>
<summary>Click to reveal answer & explanation</summary>

Runs when DB version increases.

</details>

**6.** Migration strategy?

<details>
<summary>Click to reveal answer & explanation</summary>

Additive columns safe; renames need copy.

</details>

**7.** Offline-first?

<details>
<summary>Click to reveal answer & explanation</summary>

Local cache + sync when online.

</details>

**8.** prefs async?

<details>
<summary>Click to reveal answer & explanation</summary>

getInstance returns Future — load before UI.

</details>

**9.** Where cache API JSON?

<details>
<summary>Click to reveal answer & explanation</summary>

Repository layer with TTL policy.

</details>

**10.** Clear cache when?

<details>
<summary>Click to reveal answer & explanation</summary>

Logout or schema breaking change.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 33: Unit & Widget Testing](day_33_unit_widget_testing.md)** (Continue the path.)
