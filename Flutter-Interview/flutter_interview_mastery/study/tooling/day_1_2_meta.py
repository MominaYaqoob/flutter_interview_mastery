"""Metadata for Day 1 and Day 2 — four-section course renderer."""
from textwrap import dedent

MASTERY = "../flutter_interview_mastery"


def _b(title, why, theory, interview, code, protip, traps):
    return {
        "title": title,
        "why": why,
        "theory": theory,
        "interview": interview,
        "code": dedent(code),
        "protip": protip,
        "traps": traps,
    }


DAY_1_META = {
    "n": 1,
    "file": "day_01_dart_basics.md",
    "title": "Dart Basics",
    "phase": "1 — Dart Foundation",
    "prereq": "None",
    "qids": "`DF-B-Q01`–`DF-B-Q07`, collections, exceptions",
    "next_title": "Async, Streams & Generics",
    "next_file": "day_02_async_streams_generics.md",
    "objectives": [
        "Use Dart types, `var`, `final`, and `const` correctly in interviews",
        "Apply null safety (`?`, `??`, `?.`, promotion) without runtime crashes",
        "Choose List vs Set vs Map for real data modeling",
        "Handle errors with try/catch and domain-specific exceptions",
    ],
    "checkpoint": [
        ("Null safety demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/01_null_safety_nullable_string_vs_non_nullable_stri.dart"),
        ("Collections demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/04_collections_in_dart_list_set_map.dart"),
        ("Exceptions demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/05_exception_handling_in_dart_try_catch.dart"),
    ],
    "blocks": [
        _b(
            "Variables, types, and string interpolation",
            "Every Flutter screen ultimately manipulates typed data; weak typing discipline shows up in bugs and code review.",
            "Dart is statically typed. Use `String`, `int`, `double`, and `bool` for primitives. `var` infers type at compile time; explicit types improve public APIs. String interpolation uses `$name` or `${expression}`.",
            "Dart is statically typed with inference. I use explicit types on public APIs and `var` for obvious locals. For UI strings I prefer interpolation over concatenation for readability.",
            """
            void main() {
              const String appName = 'Shop';
              final int itemCount = 3;
              final double subtotal = 49.97;
              final bool isLoggedIn = true;

              print('$appName: $itemCount items, subtotal \\$$subtotal');
              print('Auth status: ${isLoggedIn ? "signed in" : "guest"}');
            }
            """,
            "They may ask `var` vs `String` — answer: same runtime, explicit types document intent and catch mistakes earlier.",
            "Using `dynamic` everywhere; confusing `print('$count')` when you need `${count + 1}`.",
        ),
        _b(
            "Null safety and nullable types",
            "Null crashes dominated mobile interviews before Dart 2.12; sound null safety is a baseline expectation.",
            "Non-nullable types (`String`) cannot hold null. Nullable types (`String?`) can. Use `??` for defaults, `?.` for conditional access, and promotion after `if (x != null)`. Avoid `!` unless you have a stronger invariant than the analyzer.",
            "Null safety splits types into nullable and non-nullable. The analyzer blocks unsafe access until I handle null with checks, `??`, or `?.`. In Flutter I model API fields as nullable at the JSON boundary, then convert to non-null domain types.",
            """
            class UserGreeting {
              UserGreeting({required this.accountName, this.nickname});
              final String accountName;
              final String? nickname;

              String buildMessage() {
                final who = nickname ?? accountName;
                return 'Welcome back, $who!';
              }
            }

            String describeEmail(String? email) {
              if (email == null) return 'No email on file';
              return email;
            }

            void main() {
              print(UserGreeting(accountName: 'Amina').buildMessage());
              print(UserGreeting(accountName: 'Amina', nickname: 'Amy').buildMessage());
              print(describeEmail(null));
              print(describeEmail('dev@co.com'));
            }
            """,
            "Follow-up: difference between `?` and `late` — `?` allows null; `late` promises non-null later without `?` on the type.",
            "Using `!` on JSON fields; forgetting promotion after null checks.",
        ),
        _b(
            "Collections: List, Set, and Map",
            "Data structure choice appears in caching, tags, indexes, and lookup tables in Flutter apps.",
            "Lists are ordered and allow duplicates. Sets enforce uniqueness. Maps associate keys with values for O(1) lookup. Prefer the structure that matches access patterns, not convenience.",
            "I use List for ordered sequences, Set for unique tags or IDs, and Map when I need key-based lookup — like sku → price or userId → profile. In interviews I mention immutability: expose `List.unmodifiable` from getters when encapsulating.",
            """
            class InventoryIndex {
              InventoryIndex() : _skuToQty = {};

              final Map<String, int> _skuToQty;
              final Set<String> _lowStockAlerts = {};

              void restock(String sku, int qty) {
                _skuToQty[sku] = (_skuToQty[sku] ?? 0) + qty;
                if (_skuToQty[sku]! < 5) _lowStockAlerts.add(sku);
              }

              int? quantity(String sku) => _skuToQty[sku];

              Set<String> get lowStockSkus => Set.unmodifiable(_lowStockAlerts);
            }

            void main() {
              final inv = InventoryIndex();
              inv.restock('mouse', 2);
              inv.restock('keyboard', 10);
              print('mouse qty: ${inv.quantity('mouse')}');
              print('low stock: ${inv.lowStockSkus}');
            }
            """,
            "Ask about `{}` literal — can be Set or Map; use `<Type>{}` to disambiguate.",
            "Using List.contains for frequent membership checks instead of Set.",
        ),
        _b(
            "Exception handling and validation",
            "Production Flutter apps must fail gracefully on bad input and network errors.",
            "Use try/catch for recoverable failures. Catch specific types with `on FormatException catch (e)`. Use `finally` for cleanup. Throw domain exceptions (`ValidationException`) instead of generic strings for API clarity.",
            "Dart has unchecked exceptions. I catch expected failures at boundaries — parsing, user input — and surface friendly messages. I use `on Type catch` for specific handling and avoid empty catch blocks. In Flutter, global handlers complement local try/catch.",
            """
            class ValidationException implements Exception {
              ValidationException(this.message);
              final String message;
              @override
              String toString() => 'ValidationException: $message';
            }

            int parseAge(String input) {
              final age = int.tryParse(input);
              if (age == null) {
                throw ValidationException('Age must be a number');
              }
              if (age < 0 || age > 150) {
                throw ValidationException('Age out of range');
              }
              return age;
            }

            void main() {
              for (final raw in ['25', 'abc', '200']) {
                try {
                  print('Age=$raw → ${parseAge(raw)}');
                } on ValidationException catch (e) {
                  print('Invalid: $e');
                } finally {
                  print('  (attempt finished)\\n');
                }
              }
            }
            """,
            "Mention you log unexpected errors to Crashlytics/Sentry in production.",
            "Catching all errors silently; using exceptions for normal control flow.",
        ),
    ],
    "quiz": [
        "What does `void main()` do?",
        "Difference between `final` and `const`?",
        "What does `String?` mean vs `String`?",
        "When use Map instead of List?",
        "Purpose of `finally`?",
        "What is null promotion?",
        "When is `Set` better than `List`?",
        "Why avoid `!` on nullable values?",
        "What does `??` do?",
        "Why use custom exception classes?",
    ],
    "answers": [
        "`main` is the program entry point; `void` means it returns nothing.",
        "`final` is set once at runtime; `const` is compile-time constant.",
        "`String?` allows null; `String` must always have a value.",
        "When you need key → value lookup, not ordered index access.",
        "`finally` always runs for cleanup after try/catch.",
        "After a null check, Dart treats a nullable variable as non-null in that branch.",
        "When you need unique membership and fast contains checks.",
        "It crashes at runtime if the value is null — prefer `??` and `?.`.",
        "Returns the left value, or the right if left is null.",
        "Clearer API, catchable type, better error messages than raw strings.",
    ],
    "project": dedent("""
        Build a **Contact Book** CLI: `Map<String, String>` for name → phone, validate digits-only phones,
        use try/catch for bad input. See full implementation in the production example patterns above.
    """),
}

DAY_2_META = {
    "n": 2,
    "file": "day_02_async_streams_generics.md",
    "title": "Async, Streams & Generics",
    "phase": "1 — Dart Foundation",
    "prereq": "[Day 1 — Dart Basics](day_01_dart_basics.md)",
    "qids": "`DF-B-Q02`–`DF-B-Q03`, async, streams, generics",
    "next_title": "OOP — Classes & Encapsulation",
    "next_file": "day_03_oop_classes.md",
    "objectives": [
        "Explain the Dart event loop and why async matters for Flutter",
        "Use Future, async/await, and Future.wait correctly",
        "Contrast Stream vs Future and implement a simple stream",
        "Write generic APIs that stay type-safe at compile time",
    ],
    "checkpoint": [
        ("Future demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/02_future_vs_async_await_when_to_use_each.dart"),
        ("Streams demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/03_streams_practical_example_in_a_flutter_app.dart"),
        ("Generics demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/07_generics_in_dart_with_an_example.dart"),
    ],
    "blocks": [
        _b(
            "Future and async/await",
            "Network, disk, and database work in Flutter is async; blocking the UI isolate freezes frames.",
            "A `Future<T>` completes once with a value or error. Mark functions `async` to use `await`, which pauses only that function until the Future completes. The event loop continues processing other work.",
            "A Future represents a single async result. I use async/await for readable sequential code and try/catch for errors. For independent requests I use Future.wait to run in parallel. In Flutter State, after await I check mounted before setState.",
            """
            Future<String> fetchUsername() async {
              await Future.delayed(const Duration(milliseconds: 800));
              return 'dev_flutter';
            }

            Future<String> fetchRole() async {
              await Future.delayed(const Duration(milliseconds: 600));
              return 'senior';
            }

            void main() async {
              print('Sequential...');
              final u1 = await fetchUsername();
              final r1 = await fetchRole();
              print('$u1 / $r1');

              print('Parallel...');
              final results = await Future.wait([fetchUsername(), fetchRole()]);
              print(results.join(' / '));
            }
            """,
            "They often ask Future vs Stream — Future is one value; Stream is many over time.",
            "Forgetting await; calling setState after await without checking mounted in Flutter.",
        ),
        _b(
            "Streams and real-time data",
            "Firestore snapshots, WebSockets, and user input are modeled as streams in production apps.",
            "Streams emit zero or more events. Use `async*` and `yield` for simple generators, or StreamController for manual control. Always cancel subscriptions and close controllers to prevent leaks.",
            "I use Streams when data arrives over time — chat, location, download progress. In Flutter, StreamBuilder rebuilds on events. I prefer broadcast streams when multiple listeners need the same source, and I always dispose subscriptions in dispose().",
            """
            import 'dart:async';

            Stream<int> countdown(int from) async* {
              for (var i = from; i >= 1; i--) {
                await Future.delayed(const Duration(milliseconds: 400));
                yield i;
              }
            }

            void main() async {
              print('Countdown:');
              await for (final n in countdown(5)) {
                print('  $n');
              }
              print('Go!');

              final controller = StreamController<String>.broadcast();
              controller.stream.listen((m) => print('A: $m'));
              controller.stream.listen((m) => print('B: $m'));
              controller.add('ping');
              await controller.close();
            }
            """,
            "Mention backpressure only if asked — Dart streams are single-subscriber by default unless broadcast.",
            "Not closing StreamController; forgetting cancel on StreamSubscription in widgets.",
        ),
        _b(
            "Generics and Result types",
            "Type-safe repositories and API clients are expected in senior Flutter codebases.",
            "Generics parameterize types: `List<String>`, `Box<T>`, `Future<Result<User>>`. Dart generics are reified — types exist at runtime. Result/Either patterns avoid throwing for expected failures.",
            "Generics keep APIs type-safe without duplicating classes. I use them in repositories and caches. For network layers I often return Result or sealed types so callers handle success and failure explicitly — cleaner than try/catch everywhere.",
            """
            sealed class Result<T> {
              const Result();
            }

            class Success<T> extends Result<T> {
              const Success(this.data);
              final T data;
            }

            class Failure<T> extends Result<T> {
              const Failure(this.message);
              final String message;
            }

            class Profile {
              const Profile({required this.id, required this.name});
              final String id;
              final String name;
            }

            Future<Result<Profile>> fetchProfile(String id) async {
              await Future.delayed(const Duration(milliseconds: 500));
              if (id.isEmpty) return const Failure('Id required');
              return Success(Profile(id: id, name: 'User $id'));
            }

            void main() async {
              final result = await fetchProfile('42');
              switch (result) {
                case Success(:final data):
                  print('OK: ${data.name}');
                case Failure(:final message):
                  print('ERR: $message');
              }
            }
            """,
            "Connect sealed classes to Dart 3 — exhaustive switch is a plus in interviews.",
            "Using raw List without type args; returning dynamic from generic APIs.",
        ),
    ],
    "quiz": [
        "Sync vs async — one sentence each?",
        "What does await do?",
        "Future vs Stream?",
        "What if you forget await?",
        "Why Future.wait?",
        "What is async*?",
        "Why close StreamController?",
        "What are reified generics?",
        "When use Result type vs throw?",
        "What is the Dart event loop?",
    ],
    "answers": [
        "Sync blocks until done; async schedules work and resumes later without blocking the isolate.",
        "Pauses the current async function until the Future completes.",
        "Future = one value; Stream = many events over time.",
        "Code continues without the result; errors and timing break.",
        "Run independent Futures in parallel for lower latency.",
        "Defines a function that returns a Stream and yields events.",
        "Prevents memory leaks and signals completion to listeners.",
        "Type parameters exist at runtime (e.g. List<int> ≠ List<String>).",
        "Result for expected failures; throw for exceptional/unrecoverable cases.",
        "Single-threaded loop processing microtasks and events — async cooperates with it.",
    ],
    "project": dedent("""
        Combine Future + Stream: fetch fake weather with async/await while a countdown stream ticks.
        Return `Result<Weather>` for empty city validation.
    """),
}
