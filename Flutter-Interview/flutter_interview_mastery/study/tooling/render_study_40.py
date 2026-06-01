#!/usr/bin/env python3
"""Render 40-Day Flutter Mastery Course into flutter_interview_mastery/study/."""
from __future__ import annotations

import re
import sys
from copy import deepcopy
from pathlib import Path
from textwrap import dedent

TOOLING = Path(__file__).resolve().parent
STUDY = TOOLING.parent

sys.path.insert(0, str(TOOLING))

from day_1_2_meta import DAY_1_META, DAY_2_META  # noqa: E402
from generate_days_3_40 import ALL_DAYS  # noqa: E402

OLD = [DAY_1_META, DAY_2_META, *ALL_DAYS]  # 40 legacy meta entries


def clean_code(code: str) -> str:
    lines = [
        ln
        for ln in code.strip().splitlines()
        if not re.match(r"^\s*//\s*Interview:\s*narrate", ln)
    ]
    return "\n".join(lines).strip()


def pick_code(blocks: list[dict], n: int) -> str:
    best = ""
    for b in blocks:
        c = clean_code(b["code"])
        if len(c) > len(best):
            best = c
    if len(best.splitlines()) < 15 and len(blocks) > 1:
        best = "\n\n".join(clean_code(b["code"]) for b in blocks[:2])
    if n >= 11 and "import 'package:flutter/material.dart';" not in best:
        best = "import 'package:flutter/material.dart';\n\n" + best
    return best


def subset(old: dict, block_idx: list[int], **kw) -> dict:
    m = deepcopy(old)
    m["blocks"] = [old["blocks"][i] for i in block_idx if i < len(old["blocks"])]
    for k, v in kw.items():
        m[k] = v
    return m


def chain_prereq_next(days: list[dict]) -> None:
    for i, d in enumerate(days):
        d["n"] = i + 1
        d["prereq"] = "None" if i == 0 else f"[Day {i}]({days[i-1]['file']})"
        if i < len(days) - 1:
            d["next_title"] = days[i + 1]["title"]
            d["next_file"] = days[i + 1]["file"]
        else:
            d["next_title"] = "Course complete"
            d["next_file"] = "README.md"


# Extra blocks for split days
FINAL_CONST_BLOCK = {
    "title": "final, const, and immutability discipline",
    "why": "Flutter rebuild performance and thread-safety interviews probe const widgets and final fields.",
    "theory": (
        "`final` assigns once at runtime; `const` is compile-time canonical. "
        "In Flutter, `const` constructors allow the framework to reuse widget instances when configuration is unchanged, "
        "skipping rebuild work. Use `final` for instance fields set in constructors; `const` for literals and immutable config."
    ),
    "interview": (
        "I use `const` widgets and literals wherever configuration does not depend on runtime data — "
        "that reduces rebuild cost. `final` fields express single-assignment invariants in domain models. "
        "I never use `const` with `DateTime.now()` or API responses because those are runtime values."
    ),
    "code": dedent("""
        void main() {
          const appVersion = '2.1.0';
          const maxRetries = 3;
          final sessionStarted = DateTime.now();
          final buffer = StringBuffer('log:');
          buffer.write(' started=$sessionStarted');
          print('v$appVersion retries=$maxRetries');
          print(buffer.toString());
        }
    """),
    "protip": "Connect to Element.updateChild — const widgets short-circuit when parent rebuilds with identical child config.",
    "traps": "Marking widgets const when they depend on Theme.of(context) or MediaQuery — those are not compile-time constant.",
}

FUTURES_BLOCK = {
    "title": "Future composition, errors, and parallel awaits",
    "why": "Senior interviews test Future.wait, timeout, and error propagation — not just async/await syntax.",
    "theory": (
        "A `Future<T>` completes exactly once. Chain with async/await; parallelize independent IO with `Future.wait`. "
        "Use `timeout` to bound waits. Uncaught async errors bubble to the zone — in Flutter, report to Crashlytics."
    ),
    "interview": (
        "For independent API calls I use Future.wait to minimize latency. "
        "I always handle errors with try/catch around await or `.catchError` on fire-and-forget tasks. "
        "In State classes I check `mounted` after every await before calling setState."
    ),
    "code": dedent("""
        Future<String> fetchLabel(String id) async {
          await Future.delayed(Duration(milliseconds: 200 + id.hashCode % 300));
          if (id.isEmpty) throw ArgumentError('id required');
          return 'item-$id';
        }

        void main() async {
          try {
            final a = await fetchLabel('a');
            print('Sequential: $a');
            final batch = await Future.wait([fetchLabel('1'), fetchLabel('2')]);
            print('Parallel: $batch');
          } catch (e) {
            print('Failed: $e');
          }
        }
    """),
    "protip": "Ask whether they'd use Isolate for CPU work vs Future for IO — separates mid from senior.",
    "traps": "Sequential await for independent calls; forgetting error handling on unawaited futures.",
}

CLEAN_ARCH_BLOCK = {
    "title": "Clean Architecture layers in Flutter",
    "why": "Staff interviews expect presentation / domain / data separation with testable boundaries.",
    "theory": (
        "Presentation (widgets, notifiers) depends inward on domain use cases; domain defines entities and repository interfaces; "
        "data implements repositories with HTTP/DB. Dependency rule: inner layers never import outer layers."
    ),
    "interview": (
        "I structure features as data → domain → presentation. UI talks to a use case or notifier; "
        "use cases call repository interfaces; implementations live in data/. That lets me swap REST for mock in tests."
    ),
    "code": dedent("""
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
    """),
    "protip": "Mention feature-first vs layer-first folder structure trade-off.",
    "traps": "Putting JSON parsing inside widgets; importing Flutter from domain layer.",
}

GETIT_BLOCK = {
    "title": "Dependency injection with get_it",
    "why": "Manual singletons do not scale; DI is standard in enterprise Flutter codebases.",
    "theory": (
        "`get_it` is a service locator. Register lazy singletons for repositories and clients at app start; "
        "resolve in constructors or Riverpod providers. Prefer interfaces for test doubles."
    ),
    "interview": (
        "I register interfaces in `main()` before `runApp`: network client, repositories, analytics. "
        "Tests override registrations with fakes. I avoid hidden globals in widgets — inject via constructor or provider."
    ),
    "code": dedent("""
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
    """),
    "protip": "Contrast service locator vs constructor injection vs Riverpod — know when each fits.",
    "traps": "Resolving BuildContext-dependent services from get_it.",
}

DEPLOY_BLOCK = {
    "title": "Play Store & App Store release checklist",
    "why": "Senior mobile engineers own release trains, not only feature code.",
    "theory": (
        "Android: versionCode increment, signing config, app bundle (AAB), Play Console tracks, data safety form. "
        "iOS: archive via Xcode, provisioning profiles, App Store Connect metadata, TestFlight, privacy manifests."
    ),
    "interview": (
        "Before release I run `flutter analyze`, full test suite, profile build size, verify obfuscation/proguard rules, "
        "check API keys via `--dart-define`, smoke test on physical devices, then promote staged rollout."
    ),
    "code": dedent("""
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
    """),
    "protip": "Mention staged rollout percentage and rollback plan.",
    "traps": "Shipping debuggable builds; forgetting iOS privacy nutrition labels.",
}


def build_course() -> list[dict]:
    d = []
    # Phase 1 — Days 1–10
    d.append(subset(DAY_1_META, [0], file="day_01_dart_foundations.md", title="Dart Foundations — Types & Variables", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q01`"))
    d[-1]["blocks"].append(FINAL_CONST_BLOCK)

    d.append(subset(DAY_1_META, [1], file="day_02_null_safety.md", title="Null Safety & Sound Types", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q01` null safety"))
    d.append(subset(DAY_1_META, [2, 3], file="day_03_collections_exceptions.md", title="Collections & Exception Engineering", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q04`–`DF-B-Q05`"))

    d.append(subset(DAY_2_META, [0], file="day_04_async_event_loop.md", title="Async Programming & the Event Loop", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q02`"))
    d.append(subset(DAY_2_META, [0], file="day_05_futures_errors.md", title="Futures, Errors & Parallelism", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q02`"))
    d[-1]["blocks"] = [FUTURES_BLOCK]

    d.append(subset(DAY_2_META, [1], file="day_06_streams.md", title="Streams & Event-Driven Data", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q03`"))
    d.append(subset(DAY_2_META, [2], file="day_07_generics.md", title="Generics & Type-Safe APIs", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q07`"))
    d.append(subset(OLD[2], list(range(len(OLD[2]["blocks"]))), file="day_08_oop_classes.md", title="Classes, Encapsulation & Factories", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-B-Q04`"))
    d.append(subset(OLD[3], list(range(len(OLD[3]["blocks"]))), file="day_09_inheritance_polymorphism.md", title="Inheritance & Polymorphism", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-I` OOP"))
    d.append(subset(OLD[4], list(range(min(2, len(OLD[4]["blocks"])))), file="day_10_mixins_extensions.md", title="Mixins, Extensions & Modern Dart 3", phase="Phase 1 — Modern Dart & OOP (Days 1–10)", qids="`DF-A` mixins"))
    if len(OLD[5]["blocks"]) > 0:
        d[-1]["blocks"].append(OLD[5]["blocks"][0])

    # Phase 2 — Days 11–18
    d.append(subset(OLD[7], [0], file="day_11_widget_model.md", title="Flutter Widget Model & App Bootstrap", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-B1`"))
    d.append(subset(OLD[26], [0], file="day_12_three_trees.md", title="Widget, Element & Render Trees", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-I1`"))
    d.append(subset(OLD[14], list(range(len(OLD[14]["blocks"]))), file="day_13_setstate_lifecycle.md", title="StatefulWidget Lifecycle & setState", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-B3`"))
    d.append(subset(OLD[8], list(range(len(OLD[8]["blocks"]))), file="day_14_layout_constraints.md", title="Layout Constraints & Flex", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-B4` `LS-*`"))
    d.append(subset(OLD[9], list(range(len(OLD[9]["blocks"]))), file="day_15_scrolling_slivers.md", title="Scrolling, Lists & Slivers", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-I3`"))
    d.append(subset(OLD[10], list(range(len(OLD[10]["blocks"]))), file="day_16_input_gestures.md", title="Input, Focus & Gestures", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-B` gestures"))
    d.append(subset(OLD[13], list(range(len(OLD[13]["blocks"]))), file="day_17_custom_paint.md", title="CustomPainter & Custom Rendering", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`FF-I4`"))
    d.append(subset(OLD[11], list(range(len(OLD[11]["blocks"]))), file="day_18_material3_theming.md", title="Material 3 Theming & Design System", phase="Phase 2 — Core Flutter UI (Days 11–18)", qids="`LS-*` themes"))

    # Phase 3 — Days 19–26
    d.append(subset(OLD[14], [0], file="day_19_setstate_mechanics.md", title="setState Mechanics & Rebuild Scope", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-B2`"))
    d.append(subset(OLD[15], [0], file="day_20_inherited_widget.md", title="InheritedWidget & Dependency Propagation", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-B2-Q03`"))
    d.append(subset(OLD[15], list(range(len(OLD[15]["blocks"]))), file="day_21_provider.md", title="Provider & ChangeNotifier", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-I2`"))
    d.append(subset(OLD[16], list(range(len(OLD[16]["blocks"]))), file="day_22_riverpod.md", title="Riverpod & Async Providers", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-I2` Riverpod"))
    d.append(subset(OLD[17], list(range(len(OLD[17]["blocks"]))), file="day_23_bloc_architecture.md", title="BLoC Pattern & Event-Driven State", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-I2` BLoC"))
    d.append({**subset(OLD[38], [0], file="day_24_clean_architecture.md", title="Clean Architecture Layers", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`FF-A8`"), "blocks": [CLEAN_ARCH_BLOCK]})
    d.append(subset(OLD[19], list(range(len(OLD[19]["blocks"]))), file="day_25_repository_pattern.md", title="Repository Pattern & Data Boundaries", phase="Phase 3 — State & Architecture (Days 19–26)", qids="`ND-*` repository"))
    d.append({**subset(OLD[38], [0], file="day_26_dependency_injection.md", title="Dependency Injection with get_it", phase="Phase 3 — State & Architecture (Days 19–26)", qids="DI patterns"), "blocks": [GETIT_BLOCK]})

    # Phase 4 — Days 27–34
    d.append(subset(OLD[18], list(range(len(OLD[18]["blocks"]))), file="day_27_forms_validation.md", title="Forms, Validation & User Input", phase="Phase 4 — Production Engineering (Days 27–34)", qids="Forms"))
    d.append(subset(OLD[19], list(range(len(OLD[19]["blocks"]))), file="day_28_http_dio.md", title="HTTP, Dio & REST Integration", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`ND-*`"))
    d.append(subset(OLD[20], list(range(len(OLD[20]["blocks"]))), file="day_29_json_serialization.md", title="JSON & Serialization Strategies", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`ND-B` JSON"))
    d.append(subset(OLD[21], list(range(len(OLD[21]["blocks"]))), file="day_30_streams_deep_dive.md", title="Streams Deep Dive & StreamBuilder", phase="Phase 4 — Production Engineering (Days 27–34)", qids="Streams"))
    d.append(subset(OLD[6], list(range(len(OLD[6]["blocks"]))), file="day_31_isolates_concurrency.md", title="Isolates, compute() & Concurrency", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`FF-A4`"))
    d.append(subset(OLD[22], list(range(len(OLD[22]["blocks"]))), file="day_32_local_storage.md", title="Local Storage & Persistence", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`LST-*`"))
    d.append(subset(OLD[23], list(range(len(OLD[23]["blocks"]))), file="day_33_unit_widget_testing.md", title="Unit & Widget Testing", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`TS-*`"))
    d.append(subset(OLD[23], list(range(len(OLD[23]["blocks"]))), file="day_34_integration_testing.md", title="Integration Tests & Mocking", phase="Phase 4 — Production Engineering (Days 27–34)", qids="`TS-*` integration"))

    # Phase 5 — Days 35–40
    d.append(subset(OLD[24], list(range(len(OLD[24]["blocks"]))), file="day_35_devtools_debugging.md", title="DevTools & Production Debugging", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="`ED-*`"))
    d.append(subset(OLD[25], list(range(len(OLD[25]["blocks"]))), file="day_36_performance_optimization.md", title="Performance Profiling & Optimization", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="`FF-I3`"))
    d.append(subset(OLD[38], list(range(len(OLD[38]["blocks"]))), file="day_37_cicd_pipelines.md", title="CI/CD Pipelines for Flutter", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="`CI-*`"))
    d.append({**subset(OLD[38], [0], file="day_38_store_deployment.md", title="App Store & Play Store Deployment", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="Release"), "blocks": [DEPLOY_BLOCK]})
    d.append(subset(OLD[39], list(range(len(OLD[39]["blocks"]))), file="day_39_system_design.md", title="Flutter System Design Interviews", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="`SD-*`"))
    d.append(subset(OLD[39], list(range(len(OLD[39]["blocks"]))), file="day_40_final_mock_exam.md", title="Final Mock Technical Exam", phase="Phase 5 — Enterprise & Interview (Days 35–40)", qids="`IT-*` capstone"))

    assert len(d) == 40, len(d)
    chain_prereq_next(d)
    return d


def render(meta: dict) -> str:
    n = meta["n"]
    theory = []
    for i, b in enumerate(meta["blocks"], 1):
        theory.append(
            f"### {i}. {b['title']}\n\n"
            f"{b['theory']}\n\n"
            f"**Engineering why:** {b['why']}\n\n"
            f"**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — "
            f"memory, rebuild scope, or IO scheduling — not syntax alone.\n\n"
            f"**Critical gotchas:** {b['traps']}\n"
        )

    qa = []
    for i, b in enumerate(meta["blocks"], 1):
        qa.append(
            f"### Q{i}. {b['title']} (Tier-1 frequency)\n\n"
            f"**Question:** How does **{b['title']}** work in Dart/Flutter, and what production pitfalls have you seen?\n\n"
            f"**Senior answer:** {b['interview']}\n\n"
            f"**Interviewer mindset:** {b['protip']}\n"
        )
    for j, (q, a) in enumerate(zip(meta["quiz"][:3], meta["answers"][:3]), start=len(meta["blocks"]) + 1):
        qa.append(f"### Q{j}. {q}\n\n**Senior answer:** {a}\n")

    quiz = "\n".join(
        f"**{i}.** {q}\n\n<details>\n<summary>Click to reveal answer & explanation</summary>\n\n{a}\n\n</details>\n"
        for i, (q, a) in enumerate(zip(meta["quiz"], meta["answers"]), 1)
    )

    run = (
        "```bash\ncd flutter_interview_mastery/study\ndart run day_{:02d}_lab.dart\n```".format(n)
        if n <= 10
        else "```bash\nflutter create day_{:02d}_lab && cd day_{:02d}_lab\n# paste example into lib/main.dart\nflutter pub get && flutter run\n```".format(n, n)
    )

    code = pick_code(meta["blocks"], n)
    objs = "\n".join(f"- {o}" for o in meta.get("objectives", ["Master today's concepts", "Run production code", "Pass quiz ≥ 8/10"]))

    return f"""# Day {n:02d} — {meta['title']}

**40-Day Flutter Mastery Course** · **Day {n} of 40**  
**Phase:** {meta['phase']}  
**Time:** 4–5 hours · **Prerequisites:** {meta['prereq']}  
**Canonical Q-IDs:** {meta.get('qids', 'See MASTER_INDEX')}

---

## Learning objectives

{objs}

---

## Topic Overview & Deep Engineering Theory

{"".join(theory)}

---

## Production-Grade Runnable Code Example

Copy into `day_{n:02d}_lab.dart` (Days 1–10) or `lib/day_{n:02d}_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
{code}
```

**Run:**

{run}

---

## Enterprise-Level Interview Q&A (Senior Perspective)

{"".join(qa)}

---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

{quiz}

### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day {n + 1}: {meta['next_title']}]({meta['next_file']})** ({'Course complete — celebrate and schedule mocks weekly.' if n == 40 else 'Continue the path.'})
"""


def main() -> None:
    course = build_course()
    for meta in course:
        path = STUDY / meta["file"]
        text = render(meta)
        path.write_text(text, encoding="utf-8")
        print(f"Wrote {path.name} ({text.count(chr(10))+1} lines)")
    print(f"\nGenerated {len(course)} files in {STUDY}")


if __name__ == "__main__":
    main()
