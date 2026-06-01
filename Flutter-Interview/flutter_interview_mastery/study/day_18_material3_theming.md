# Day 18 — Material 3 Theming & Design System

**40-Day Flutter Mastery Course** · **Day 18 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 17](day_17_custom_paint.md)  
**Canonical Q-IDs:** `LS-*` themes

---

## Learning objectives

- Configure ThemeData and ColorScheme
- Use Theme.of(context) for text styles
- Support light/dark ThemeMode
- Extend theme with custom tokens

---

## Topic Overview & Deep Engineering Theory

### 1. ThemeData and ColorScheme

ThemeData bundles colors, typography, and component themes. Material 3 uses ColorScheme.fromSeed for harmonious palettes.

**Engineering why:** Design-system interviews ask how you avoid hard-coded colors.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Hard-coded Color(0xFF...) scattered in widgets.
### 2. Theme.of(context) text styles

TextTheme defines display/headline/body roles. Theme.of(context).textTheme.bodyLarge applies consistent sizing.

**Engineering why:** Typography hierarchy belongs in theme, not duplicated TextStyle literals.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Copy-pasting TextStyle without respecting platform scaling.
### 3. Light, dark, ThemeMode

MaterialApp theme, darkTheme, and themeMode control which ThemeData applies. ThemeMode.system follows OS setting.

**Engineering why:** Dark mode support is a common product and interview requirement.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Only changing brightness without tuning onSurface colors.
### 4. Custom theme extensions

ThemeExtension adds custom fields retrievable via Theme.of(context).extension<MyTokens>().

**Engineering why:** App-specific tokens (spacing, radii) extend ThemeData cleanly in large codebases.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Magic number padding duplicated across files.


---

## Production-Grade Runnable Code Example

Copy into `day_18_lab.dart` (Days 1–10) or `lib/day_18_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
import 'package:flutter/material.dart';

void main() => runApp(const ModeToggleApp());

class ModeToggleApp extends StatefulWidget {
  const ModeToggleApp({super.key});
  @override
  State<ModeToggleApp> createState() => _ModeToggleAppState();
}

class _ModeToggleAppState extends State<ModeToggleApp> {
  ThemeMode _mode = ThemeMode.system;
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      theme: ThemeData(useMaterial3: true, brightness: Brightness.light, colorSchemeSeed: Colors.deepPurple),
      darkTheme: ThemeData(useMaterial3: true, brightness: Brightness.dark, colorSchemeSeed: Colors.deepPurple),
      themeMode: _mode,
      home: Scaffold(
        appBar: AppBar(title: const Text('ThemeMode')),
        body: Center(
          child: SegmentedButton<ThemeMode>(
            segments: const [
              ButtonSegment(value: ThemeMode.system, label: Text('System')),
              ButtonSegment(value: ThemeMode.light, label: Text('Light')),
              ButtonSegment(value: ThemeMode.dark, label: Text('Dark')),
            ],
            selected: {_mode},
            onSelectionChanged: (s) => setState(() => _mode = s.first),
          ),
        ),
      ),
    );
  }
}
```

**Run:**

```bash
flutter create day_18_lab && cd day_18_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. ThemeData and ColorScheme (Tier-1 frequency)

**Question:** How does **ThemeData and ColorScheme** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I configure ThemeData once on MaterialApp and read colors via Theme.of(context).colorScheme so dark mode and rebrand are centralized.

**Interviewer mindset:** Use colorScheme roles — primary, onSurface, surfaceContainer — not raw Colors.blue.
### Q2. Theme.of(context) text styles (Tier-1 frequency)

**Question:** How does **Theme.of(context) text styles** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I map design tokens to textTheme in ThemeData and use copyWith for one-off weight changes.

**Interviewer mindset:** Prefer theme text styles over fontSize in every Text widget.
### Q3. Light, dark, ThemeMode (Tier-1 frequency)

**Question:** How does **Light, dark, ThemeMode** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I define both theme and darkTheme with matching structure and toggle themeMode from user settings.

**Interviewer mindset:** Test contrast ratios in both themes.
### Q4. Custom theme extensions (Tier-1 frequency)

**Question:** How does **Custom theme extensions** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For spacing and corner radii I use ThemeExtension so components share tokens without magic numbers.

**Interviewer mindset:** Register extensions in both light and dark ThemeData.
### Q5. ThemeData holds?

**Senior answer:** Colors, typography, component themes, extensions.
### Q6. ColorScheme.fromSeed?

**Senior answer:** Generates M3 palette from one seed color.
### Q7. Theme.of(context)?

**Senior answer:** Inherited theme from nearest MaterialApp/Theme ancestor.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** ThemeData holds?

<details>
<summary>Click to reveal answer & explanation</summary>

Colors, typography, component themes, extensions.

</details>

**2.** ColorScheme.fromSeed?

<details>
<summary>Click to reveal answer & explanation</summary>

Generates M3 palette from one seed color.

</details>

**3.** Theme.of(context)?

<details>
<summary>Click to reveal answer & explanation</summary>

Inherited theme from nearest MaterialApp/Theme ancestor.

</details>

**4.** theme vs darkTheme?

<details>
<summary>Click to reveal answer & explanation</summary>

Light and dark ThemeData pairs on MaterialApp.

</details>

**5.** ThemeMode.system?

<details>
<summary>Click to reveal answer & explanation</summary>

Follows OS light/dark preference.

</details>

**6.** TextTheme roles?

<details>
<summary>Click to reveal answer & explanation</summary>

display, headline, title, body, label sizes.

</details>

**7.** Why avoid hard-coded colors?

<details>
<summary>Click to reveal answer & explanation</summary>

Centralized rebrand and dark mode support.

</details>

**8.** ThemeExtension?

<details>
<summary>Click to reveal answer & explanation</summary>

Custom app tokens on ThemeData.

</details>

**9.** useMaterial3?

<details>
<summary>Click to reveal answer & explanation</summary>

Enables Material 3 component styling.

</details>

**10.** copyWith on TextStyle?

<details>
<summary>Click to reveal answer & explanation</summary>

Override one field keeping theme base.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 19: setState Mechanics & Rebuild Scope](day_19_setstate_mechanics.md)** (Continue the path.)
