# Flutter Interview Mastery

Personal Flutter interview preparation workspace — **40-Day Flutter Mastery Course** only.

## Start here

1. [Master Dashboard](flutter_interview_mastery/study/README.md)
2. [Day 01 — Dart foundations](flutter_interview_mastery/study/day_01_dart_foundations.md)

---

## Repository layout

| Path | Purpose |
|------|---------|
| [`flutter_interview_mastery/study/`](flutter_interview_mastery/study/) | 40 daily lessons (`day_01` … `day_40`) + Master Dashboard |
| [`flutter_interview_mastery/study/tooling/`](flutter_interview_mastery/study/tooling/) | Python scripts to regenerate course markdown |

---

## Quick start

```bash
# Days 1–10 — pure Dart
cd flutter_interview_mastery/study
# copy production code from day_01_dart_foundations.md → day_01_lab.dart
dart run day_01_lab.dart

# Days 11–40 — Flutter (create a lab app per day or reuse one project)
flutter create my_lab
cd my_lab
# paste day file code into lib/main.dart
flutter pub get && flutter run
```

Regenerate all lessons after editing tooling:

```bash
cd flutter_interview_mastery/study/tooling
python render_study_40.py
```

---

## SSH (personal GitHub)

```bash
git remote -v
# origin  git@github-personal:Hamza3914Munir/Flutter-Interview.git
```
