# Content for days 4–40 (imported by generate_days_3_40.py)
from textwrap import dedent

MASTERY = "../flutter_interview_mastery"


def mk(
    n,
    file,
    title,
    phase,
    prereq_file,
    qids,
    next_title,
    next_file,
    objectives,
    blocks,
    quiz,
    answers,
    checkpoint,
    project,
):
    prereq = f"[Day {n - 1}]({prereq_file})" if n > 1 else "None"
    return {
        "n": n,
        "file": file,
        "title": title,
        "phase": phase,
        "prereq": prereq,
        "qids": qids,
        "next_title": next_title,
        "next_file": next_file,
        "objectives": objectives,
        "blocks": blocks,
        "quiz": quiz,
        "answers": answers,
        "checkpoint": checkpoint,
        "project": project,
    }


def b(title, why, theory, interview, code, protip, traps):
    return {
        "title": title,
        "why": why,
        "theory": theory,
        "interview": interview,
        "code": dedent(code),
        "protip": protip,
        "traps": traps,
    }


def q10(pairs):
    return [p[0] for p in pairs], [p[1] for p in pairs]


# --- Flutter shell helper for day 8+ examples ---
FLUTTER_SHELL = """
import 'package:flutter/material.dart';

void main() => runApp(const DemoApp());

class DemoApp extends StatelessWidget {
  const DemoApp({super.key});
  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: DemoScreen(),
    );
  }
}
"""


DAYS_4_TO_40 = [
    mk(
        4,
        "day_04_inheritance.md",
        "Inheritance & Polymorphism",
        "1 — Dart Foundation",
        "day_03_oop_classes.md",
        "`DF-I-Q02` (OOP), inheritance, `override`",
        "OOP Advanced — Mixins & Extensions",
        "day_05_oop_advanced_mixins.md",
        [
            "Explain inheritance vs composition trade-offs",
            "Use `extends`, `implements`, and `override` correctly",
            "Apply polymorphism with abstract classes",
            "Refactor duplicated logic with super calls",
        ],
        [
            b(
                "Inheritance basics",
                "Teams model UI and domain hierarchies; misuse causes fragile trees.",
                "`extends` creates an IS-A relationship. Subclasses inherit members and may override behavior. Favor shallow hierarchies.",
                "I use inheritance when a subtype truly substitutes for the parent — shared protocol plus specialized behavior. I keep hierarchies shallow and prefer composition when behavior varies independently.",
                """
                abstract class Shape {
                  const Shape(this.color);
                  final Color color;
                  double area();
                }

                class Circle extends Shape {
                  const Circle({required Color color, required this.radius}) : super(color);
                  final double radius;
                  @override
                  double area() => 3.14159 * radius * radius;
                }

                class Rectangle extends Shape {
                  const Rectangle({required Color color, required this.w, required this.h}) : super(color);
                  final double w;
                  final double h;
                  @override
                  double area() => w * h;
                }

                void reportArea(Shape s) => print('Area=${s.area().toStringAsFixed(2)} color=$s.color');

                void main() {
                  final shapes = <Shape>[
                    const Circle(color: Color(0xFF0000FF), radius: 2),
                    const Rectangle(color: Color(0xFFFF0000), w: 3, h: 4),
                  ];
                  for (final s in shapes) reportArea(s);
                }

                class Color {
                  const Color(this.value);
                  final int value;
                }
                """,
                "Follow with: 'Would you extract a shared mixin if only one method differs?'",
                "Deep inheritance trees; overriding without `@override`; Liskov violations.",
            ),
            b(
                "`implements` vs `extends`",
                "Flutter uses interfaces everywhere (`List`, `ChangeNotifier`, platform channels).",
                "`extends` inherits implementation; `implements` promises you fulfill the entire public API — no inherited method bodies.",
                "`extends` when I want default behavior from a base class. `implements` when multiple unrelated APIs must be satisfied or I mock in tests.",
                """
                abstract class Persistable {
                  String get id;
                  Map<String, dynamic> toJson();
                }

                class Note implements Persistable {
                  Note(this.id, this.body);
                  @override
                  final String id;
                  final String body;
                  @override
                  Map<String, dynamic> toJson() => {'id': id, 'body': body};
                }

                void save(Persistable item) {
                  print('Saving ${item.id}: ${item.toJson()}');
                }

                void main() {
                  save(Note('n1', 'Buy milk'));
                }
                """,
                "In Dart every class defines an implicit interface — mention that in senior interviews.",
                "Implementing a concrete class without re-declaring all members.",
            ),
            b(
                "Abstract classes",
                "State management and repositories often start as abstract contracts.",
                "Abstract classes can hold fields and partial implementation; they cannot be instantiated directly.",
                "I use abstract classes to share code and enforce a contract. Subclasses must implement abstract methods while inheriting concrete helpers.",
                """
                abstract class PaymentGateway {
                  PaymentGateway(this.merchantId);
                  final String merchantId;
                  Future<bool> charge(int cents);
                  void log(String msg) => print('[$merchantId] $msg');
                }

                class FakeStripe extends PaymentGateway {
                  FakeStripe(super.merchantId);
                  @override
                  Future<bool> charge(int cents) async {
                    log('charge $cents');
                    await Future<void>.delayed(const Duration(milliseconds: 50));
                    return cents > 0;
                  }
                }

                Future<void> main() async {
                  final gw = FakeStripe('acct_123');
                  final ok = await gw.charge(1999);
                  print('Success: $ok');
                }
                """,
                "Pair with repository pattern preview for day 20.",
                "Putting async side effects in abstract constructors.",
            ),
            b(
                "Polymorphism in collections",
                "Interview coding tasks pass `List<Animal>` or `List<Widget>` — same idea.",
                "Static type is the parent; runtime type is the concrete instance. Virtual dispatch calls the correct `override`.",
                "I store subtypes in a parent-typed collection and invoke shared methods — each object runs its own implementation.",
                """
                abstract class Notifier {
                  void notify(String message);
                }

                class EmailNotifier extends Notifier {
                  @override
                  void notify(String message) => print('EMAIL: $message');
                }

                class SmsNotifier extends Notifier {
                  @override
                  void notify(String message) => print('SMS: $message');
                }

                void broadcast(Iterable<Notifier> channels, String msg) {
                  for (final n in channels) n.notify(msg);
                }

                void main() {
                  broadcast([EmailNotifier(), SmsNotifier()], 'Deploy finished');
                }
                """,
                "Connect to Open/Closed principle — extend via new subclasses.",
                "Using `switch` on type names instead of polymorphism.",
            ),
        ],
        *q10(
            [
                ("When prefer composition over inheritance?", "When behavior mixes independently or hierarchy would be deep."),
                ("`extends` vs `implements`?", "extends inherits implementation; implements fulfills API contract only."),
                ("Purpose of `abstract`?", "Cannot instantiate; forces subclasses to fill gaps."),
                ("What does `@override` do?", "Documents intent; analyzer verifies a super member exists."),
                ("Polymorphism example?", "Shape s = Circle(); s.area() runs Circle's method."),
                ("Liskov principle one line?", "Subtypes must be substitutable for their base without surprises."),
                ("Can Dart class implement multiple interfaces?", "Yes — `class A implements B, C`."),
                ("Why shallow hierarchies?", "Easier testing and fewer fragile base-class changes."),
                ("Abstract class vs interface in Dart?", "Dart has no separate interface keyword; abstract class can include code."),
                ("When is inheritance justified?", "True IS-A with shared invariant and stable base."),
            ]
        ),
        [
            ("Mixins demo", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/02_mixins_how_they_differ_from_inheritance.dart"),
            ("Q-IDs", "`DF-I-Q02`"),
        ],
        "**Task:** Create `Employee` base with `name`, abstract `pay()`, `Manager` and `Contractor` implementations, print payroll list.\n\nFull solution: implement three classes and `void printPayroll(List<Employee> staff)` calling `pay()`.",
    ),
    # Day 5 — mixins (abbreviated structure, full blocks)
    mk(
        5,
        "day_05_oop_advanced_mixins.md",
        "OOP Advanced — Mixins, Extensions & Equality",
        "1 — Dart Foundation",
        "day_04_inheritance.md",
        "`DF-I-Q02`, `DF-I-Q03`, mixins, extensions",
        "Modern Dart 3",
        "day_06_modern_dart_3.md",
        [
            "Use mixins to share behavior without inheritance chains",
            "Apply extension methods for ergonomic APIs",
            "Implement value equality with `==` and `hashCode`",
            "Choose mixin vs inheritance in design discussions",
        ],
        [
            b(
                "Mixins",
                "Flutter source uses mixins (`TickerProviderStateMixin`, `AutomaticKeepAliveClientMixin`).",
                "Mixins inject reusable methods into classes with `with`. They are not a separate type hierarchy — they compose behavior horizontally.",
                "Mixins solve multiple-inheritance-of-behavior without parent chains. I use `on` to constrain which classes may apply a mixin when it needs a specific supertype.",
                """
                mixin Timestamped {
                  DateTime? _createdAt;
                  DateTime get createdAt => _createdAt ??= DateTime.now();
                  String ageLabel() => 'Created ${createdAt.toIso8601String()}';
                }

                mixin Identifiable {
                  String get id;
                }

                class AuditLogEntry with Timestamped, Identifiable {
                  AuditLogEntry(this.id, this.action);
                  @override
                  final String id;
                  final String action;
                }

                void main() {
                  final e = AuditLogEntry('evt-1', 'LOGIN');
                  print('${e.id} ${e.action} ${e.ageLabel()}');
                }
                """,
                "Say: mixins must not have fields that collide — use `on` mixin if needed.",
                "Mixin order conflicts; using mixins where a small helper class is clearer.",
            ),
            b(
                "Mixin `on` constraint",
                "Framework mixins often require `State<T>` or `ChangeNotifier`.",
                "`on SomeClass` limits which classes can use the mixin and lets the mixin call super methods on that type.",
                "When a mixin calls `super.dispose()` it must know the supertype — `on` documents and enforces that requirement at compile time.",
                """
                class Disposable {
                  void dispose() => print('Disposable.dispose');
                }

                mixin LoggingDisposable on Disposable {
                  @override
                  void dispose() {
                    print('Logging before dispose');
                    super.dispose();
                  }
                }

                class Connection extends Disposable with LoggingDisposable {}

                void main() => Connection().dispose();
                """,
                "Relate to Flutter's `TickerProviderStateMixin on State`.",
                "Forgetting `on` when calling super in mixin.",
            ),
            b(
                "Extension methods",
                "Readable domain helpers (`'42'.toIntOrNull()`) impress in live coding.",
                "Extensions add methods to existing types without subclassing. They are syntactic sugar resolved at compile time.",
                "Extensions keep call sites clean. I avoid abusing them for business logic that belongs in a service class.",
                """
                extension StringParsing on String {
                  int? toIntOrNull() => int.tryParse(trim());
                  bool get isBlank => trim().isEmpty;
                }

                extension DateHelpers on DateTime {
                  bool isSameDay(DateTime other) =>
                      year == other.year && month == other.month && day == other.day;
                }

                void main() {
                  print('value=${'  99 '.toIntOrNull()}');
                  final a = DateTime(2026, 6, 1);
                  final b = DateTime(2026, 6, 1, 15);
                  print('same day? ${a.isSameDay(b)}');
                }
                """,
                "Mention extensions cannot override existing methods or add fields.",
                "Putting stateful logic in extensions.",
            ),
            b(
                "Equality and `hashCode`",
                "Bloc/Provider diffing and Set keys depend on correct equality.",
                "Default identity equality uses references. Value objects should override `==` and `hashCode` consistently (use `package:equatable` in apps).",
                "If two instances represent the same value, `==` should be true and `hashCode` must match. I use `Object.hash` for fields.",
                """
                class Money {
                  const Money(this.cents, this.currency);
                  final int cents;
                  final String currency;

                  @override
                  bool operator ==(Object other) =>
                      other is Money && cents == other.cents && currency == other.currency;

                  @override
                  int get hashCode => Object.hash(cents, currency);
                }

                void main() {
                  const a = Money(100, 'USD');
                  const b = Money(100, 'USD');
                  print(identical(a, b));
                  print(a == b);
                  print({a, b}.length);
                }
                """,
                "Note: `const` constructors help but don't replace equality for mutable classes.",
                "Implementing `==` without `hashCode` — breaks `Set`/`Map` keys.",
            ),
        ],
        *q10(
            [
                ("Mixin vs inheritance?", "Mixin composes behavior; inheritance is IS-A vertical hierarchy."),
                ("What is `with`?", "Applies one or more mixins to a class."),
                ("Purpose of `on` in mixin?", "Restricts mixin to subtypes of a class so super calls are valid."),
                ("Extension limitations?", "No new fields; cannot override existing methods."),
                ("Why override hashCode with ==?", "Equal objects must have same hash for collections."),
                ("Can you use multiple mixins?", "Yes — order matters for conflict resolution."),
                ("When not to use mixin?", "When a small composed class or function is simpler."),
                ("Equatable package benefit?", "Reduces boilerplate for value equality."),
                ("Are extensions resolved at runtime?", "No — compile-time static dispatch."),
                ("TickerProviderStateMixin purpose?", "Provides vsync for AnimationController in State."),
            ]
        ),
        [
            ("Mixins", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/02_mixins_how_they_differ_from_inheritance.dart"),
            ("Extensions", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/03_extension_methods.dart"),
        ],
        "**Task:** Add extension `capitalizeWords` on `String` and mixin `Validatable` with `bool validate()` for a `SignupForm` class.\n\nImplement and test with invalid/valid emails.",
    ),
    mk(
        6,
        "day_06_modern_dart_3.md",
        "Modern Dart 3 — Records, Patterns & Sealed",
        "1 — Dart Foundation",
        "day_05_oop_advanced_mixins.md",
        "`DF-I-Q04`, records, patterns, sealed classes",
        "Isolates & Concurrency",
        "day_07_isolates.md",
        [
            "Use records for lightweight multi-value returns",
            "Apply pattern matching with switch expressions",
            "Model closed hierarchies with sealed classes",
            "Explain when Dart 3 features replace verbose OOP",
        ],
        [
            b(
                "Records",
                "Interviewers ask for tuple-like returns without defining a class.",
                "Records are anonymous immutable aggregates: `(int, String)` or named `({int id, String name})`.",
                "Records replace one-off data classes for local returns. Named fields give readability without boilerplate.",
                """
                ({int x, int y}) parsePoint(String raw) {
                  final parts = raw.split(',');
                  return (x: int.parse(parts[0]), y: int.parse(parts[1]));
                }
                
                double distance(({int x, int y}) a, ({int x, int y}) b) {
                  final dx = (a.x - b.x).toDouble();
                  final dy = (a.y - b.y).toDouble();
                  return (dx * dx + dy * dy).sqrt();
                }
                
                extension on double {
                  double sqrt() => this <= 0 ? 0 : _sqrtNewton(this);
                }
                
                double _sqrtNewton(double n) {
                  var guess = n / 2;
                  for (var i = 0; i < 8; i++) {
                    guess = (guess + n / guess) / 2;
                  }
                  return guess;
                }
                
                void main() {
                  final p = parsePoint('3,4');
                  print('point=$p distance=${distance(p, (x: 0, y: 0))}');
                }
                """,
                "Mention records are equal by value — great for map keys when fields match.",
                "Using records for domain entities that need methods and invariants.",
            ),
            b(
                "Pattern matching",
                "Switch on types/values is now exhaustive — common in API result handling.",
                "Dart 3 `switch` supports patterns, destructuring, guards, and must be exhaustive on sealed types.",
                "I model API outcomes as sealed types and switch with destructuring — compiler catches missing cases.",
                """
                sealed class LoadState {}
                
                class Loading extends LoadState {}
                
                class Ready extends LoadState {
                  Ready(this.items);
                  final List<String> items;
                }
                
                class Failed extends LoadState {
                  Failed(this.message);
                  final String message;
                }
                
                String describe(LoadState state) => switch (state) {
                      Loading() => 'loading',
                      Ready(items: final list) when list.isEmpty => 'empty',
                      Ready(items: final list) => 'count=${list.length}',
                      Failed(message: final m) => 'error: $m',
                    };
                
                void main() {
                  print(describe(Loading()));
                  print(describe(Ready(['a', 'b'])));
                  print(describe(Failed('timeout')));
                }
                """,
                "Say 'exhaustive switch' — interviewers love compile-time safety.",
                "Forgetting a sealed subtype case; using dynamic maps instead of sealed models.",
            ),
            b(
                "Sealed classes",
                "Replace enum-plus-data hacks for network/error modeling.",
                "`sealed` restricts subclasses to the same library — enables exhaustive switches without public constructors on subtypes.",
                "Sealed hierarchies express closed unions. I use them for Result/Error trees instead of stringly-typed JSON branches.",
                """
                sealed class PaymentResult {
                  const PaymentResult();
                }
                
                final class PaymentSuccess extends PaymentResult {
                  const PaymentSuccess(this.receiptId);
                  final String receiptId;
                }
                
                final class PaymentDeclined extends PaymentResult {
                  const PaymentDeclined(this.reasonCode);
                  final int reasonCode;
                }
                
                void handle(PaymentResult result) {
                  switch (result) {
                    case PaymentSuccess(receiptId: final id):
                      print('Receipt $id');
                    case PaymentDeclined(reasonCode: final code):
                      print('Declined code=$code');
                  }
                }
                
                void main() {
                  handle(const PaymentSuccess('rcpt_9'));
                  handle(const PaymentDeclined(402));
                }
                """,
                "Pair with `final class` subtypes to prevent further extension.",
                "Putting sealed classes across files — subtypes must stay in same library.",
            ),
            b(
                "Destructuring in collections",
                "Parsing JSON-like maps cleanly shows modern Dart fluency.",
                "List/map patterns destructure in for-loops, assignments, and switch cases.",
                "Destructuring keeps parsing readable — I bind fields directly instead of chained `['key']` access.",
                """
                void printUsers(List<Map<String, Object?>> rows) {
                  for (final {'id': int id, 'name': String name, 'active': bool active} in rows) {
                    print('$id $name active=$active');
                  }
                }
                
                (String, int)? parseTag(String token) {
                  final match = RegExp(r'^(.+):(\\d+)$').firstMatch(token);
                  if (match == null) return null;
                  return (match.group(1)!, int.parse(match.group(2)!));
                }
                
                void main() {
                  printUsers([
                    {'id': 1, 'name': 'Ada', 'active': true},
                    {'id': 2, 'name': 'Lin', 'active': false},
                  ]);
                  final tag = parseTag('priority:3');
                  if (tag case (final label, final level)) {
                    print('label=$label level=$level');
                  }
                }
                """,
                "Use `case` patterns in if-switch for nullable parsing.",
                "Pattern types must match runtime types or you get runtime errors.",
            ),
        ],
        *q10(
            [
                ("What is a Dart record?", "Anonymous immutable aggregate of fields, positional or named."),
                ("Why sealed classes?", "Closed hierarchy enabling exhaustive pattern matching."),
                ("Switch expression vs statement?", "Expression returns a value; statement uses case blocks."),
                ("Named record syntax?", "`({int id, String name})` with field names in parentheses."),
                ("Can records implement interfaces?", "No — use a class when you need inheritance."),
                ("What does `case Ready(items: final x)` do?", "Matches Ready and binds items to x."),
                ("final class in Dart 3?", "Subtype cannot be extended or implemented outside library."),
                ("When prefer class over record?", "When you need methods, invariants, or reuse across files."),
                ("Exhaustive switch benefit?", "Compiler error if a sealed subtype is unhandled."),
                ("Guard clause in switch?", "`when` adds boolean condition to a case."),
            ]
        ),
        [
            ("DF-I-Q04 event loop", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/04_futures_internals_the_event_loop.dart"),
            ("Generics & sealed preview", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/07_generics_in_dart_with_an_example.dart"),
        ],
        "**Task:** Model `AuthState` as sealed (`Unknown`, `Authenticated(userId)`, `Guest`) and function `String banner(AuthState)` using switch.\\n\\nFull solution: three subtypes, exhaustive switch returning UI strings.",
    ),
    mk(
        7,
        "day_07_isolates.md",
        "Isolates & Concurrency",
        "1 — Dart Foundation",
        "day_06_modern_dart_3.md",
        "`DF-I-Q01`, isolate paths, ports, compute",
        "Flutter Intro & Widgets",
        "day_08_flutter_intro_widgets.md",
        [
            "Explain why Flutter UI runs on a single isolate",
            "Spawn workers with `Isolate.spawn` and ports",
            "Use `compute()` for one-off heavy tasks",
            "Avoid shared mutable state across isolates",
        ],
        [
            b(
                "Why isolates",
                "CPU-heavy work on the UI isolate causes jank — common performance question.",
                "Dart isolates have separate memory heaps; communication is async via message passing.",
                "I move parsing, crypto, or large JSON work off the UI isolate so frames stay under 16ms.",
                """
                import 'dart:isolate';
                
                class FrameBudget {
                  static const targetMs = 16;
                  bool isOverBudget(int elapsedMs) => elapsedMs > targetMs;
                }
                
                void reportJank(int ms) {
                  final budget = FrameBudget();
                  print('frame ${ms}ms over=${budget.isOverBudget(ms)}');
                }
                
                void main() {
                  print('UI isolate ${Isolate.current.debugName ?? 'main'}');
                  print('Single-threaded event loop — offload CPU work');
                  for (final ms in [8, 18, 12, 22]) {
                    reportJank(ms);
                  }
                }
                """,
                "Contrast with threads — no shared memory prevents data races.",
                "Starting isolates has overhead — not for tiny tasks.",
            ),
            b(
                "Isolate.spawn",
                "Background downloads and image decoding often need explicit isolates.",
                "`Isolate.spawn` boots a new isolate with an entry point; `SendPort`/`ReceivePort` exchange messages.",
                "I pass immutable messages or transfer ownership of typed data — never share mutable objects.",
                """
                import 'dart:isolate';
                
                void isolateEntry(SendPort reply) {
                  reply.send('worker ready');
                  reply.send('worker done');
                }
                
                Future<void> main() async {
                  final port = ReceivePort();
                  await Isolate.spawn(isolateEntry, port.sendPort);
                  final first = await port.first;
                  final second = await port.first;
                  print('Main got: $first then $second');
                  port.close();
                }
                """,
                "Always `kill()` or let isolates complete to avoid leaks in tests.",
                "Sending closures that capture mutable state.",
            ),
            b(
                "compute helper",
                "Flutter's `compute` wraps spawn for simple functions.",
                "`compute(fn, message)` runs `fn` in a worker isolate and returns a Future of the result.",
                "For one-shot expensive work — image resize, big sort — `compute` is the ergonomic API.",
                """
                import 'dart:isolate';
                
                int sumList(List<int> values) {
                  var total = 0;
                  for (final v in values) {
                    total += v;
                  }
                  return total;
                }
                
                Future<int> computeSum(List<int> values) async {
                  return Isolate.run(() => sumList(values));
                }
                
                Future<void> main() async {
                  final data = List<int>.generate(100000, (i) => i);
                  final result = await computeSum(data);
                  print('Sum=$result');
                }
                """,
                "Message must be sendable — primitives, typed data, or simple records.",
                "Using compute inside build method every frame.",
            ),
            b(
                "TransferableTypedData",
                "Large binary buffers should transfer, not copy.",
                "Typed data can transfer between isolates without copying when using transfer semantics.",
                "When processing megabytes of image bytes I transfer buffers to keep memory predictable.",
                """
                import 'dart:isolate';
                import 'dart:typed_data';
                
                void worker(SendPort reply) {
                  final bytes = Uint8List.fromList(List.generate(256, (i) => i));
                  reply.send(bytes.lengthInBytes);
                }
                
                Future<void> main() async {
                  final port = ReceivePort();
                  await Isolate.spawn(worker, port.sendPort);
                  final size = await port.first as int;
                  print('Transferred buffer size=$size');
                  print('Worker finished without sharing heap with UI isolate');
                  port.close();
                }
                """,
                "Measure before optimizing — copying may be fine for small payloads.",
                "Assuming all objects can cross isolate boundaries.",
            ),
        ],
        *q10(
            [
                ("Why not threads in Dart?", "Isolates prevent shared-memory races; message passing is the concurrency model."),
                ("UI isolate rule?", "Keep build/layout/paint on main isolate; offload CPU work."),
                ("SendPort vs ReceivePort?", "ReceivePort listens; SendPort sends messages one-way."),
                ("What is `compute`?", "Flutter helper spawning isolate for a single function call."),
                ("Can two isolates share a List?", "No — send a copy or transfer typed data."),
                ("When spawn vs compute?", "compute for one task; spawn for long-lived workers."),
                ("Message types allowed?", "Null, num, String, bool, List, Map, SendPort, TransferableTypedData, etc."),
                ("How detect jank from CPU work?", "Timeline shows long Dart events on UI isolate."),
                ("Isolate overhead?", "Startup cost — pool workers for repeated jobs."),
                ("Error in worker isolate?", "Use `Isolate.spawn` error ports or try/catch in entry with reply."),
            ]
        ),
        [
            ("Isolates intro", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/01_isolates_what_and_why_use_one.dart"),
            ("Event loop tie-in", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/04_futures_internals_the_event_loop.dart"),
        ],
        "**Task:** Write `Future<int> sumInIsolate(List<int> values)` using `compute` to sum a large list.\\n\\nFull solution: top-level `_sum(List<int> xs)` passed to `compute`.",
    ),
    mk(
        8,
        "day_08_flutter_intro_widgets.md",
        "Flutter Intro & Widgets",
        "2 — Flutter UI",
        "day_07_isolates.md",
        "`FF-B1-Q01`–`FF-B1-Q04`, widget tree",
        "Layout",
        "day_09_layout.md",
        [
            "Describe the widget/element/render relationship",
            "Choose StatelessWidget vs StatefulWidget",
            "Compose basic Material widgets",
            "Explain `build()` constraints",
        ],
        [
            b(
                "Widget vs Element vs RenderObject",
                "Three-tree questions separate tutorial graduates from engineers who can debug jank.",
                "Widgets are immutable configuration. Elements are long-lived mounts that associate widgets with render objects. RenderObjects perform layout and painting.",
                "Flutter keeps declarative UI cheap to rebuild by separating config from lifecycle and from layout. When I call setState, the Element decides whether the RenderObject can update in place or must be replaced.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TreeExplainer()));
                
                class TreeExplainer extends StatelessWidget {
                  const TreeExplainer({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Three trees')),
                      body: ListView(
                        padding: const EdgeInsets.all(16),
                        children: const [
                          ListTile(title: Text('Widget'), subtitle: Text('Immutable config — rebuilt often')),
                          ListTile(title: Text('Element'), subtitle: Text('Mounts widget, holds State')),
                          ListTile(title: Text('RenderObject'), subtitle: Text('Layout constraints, paint')),
                        ],
                      ),
                    );
                  }
                }
                """,
                "Whiteboard: draw config flowing down, sizes flowing up.",
                "Saying 'everything rebuilds' — Elements reuse RenderObjects when types match.",
            ),
            b(
                "StatelessWidget vs StatefulWidget",
                "Choosing the wrong widget type causes unnecessary rebuild scope or missing updates.",
                "StatelessWidget.build depends only on inputs and inherited widgets. StatefulWidget owns mutable State that survives rebuilds of the widget configuration.",
                "I pick Stateless when data is passed in or comes from an inherited model. Stateful when local ephemeral UI state — animation tickers, form focus, pagination — must persist across rebuilds.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: WidgetCompare()));
                
                class WidgetCompare extends StatefulWidget {
                  const WidgetCompare({super.key});
                  @override
                  State<WidgetCompare> createState() => _WidgetCompareState();
                }
                
                class _WidgetCompareState extends State<WidgetCompare> {
                  int _count = 0;
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('State ownership')),
                      body: Center(
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            const Text('Stateless shows static label'),
                            Text('Stateful count: $_count'),
                            ElevatedButton(
                              onPressed: () => setState(() => _count++),
                              child: const Text('Increment'),
                            ),
                          ],
                        ),
                      ),
                    );
                  }
                }
                """,
                "Mention lifting state when siblings need the same value.",
                "Putting business logic only in StatefulWidget instead of a model layer.",
            ),
            b(
                "Material composition basics",
                "Product screens combine Scaffold, AppBar, and body widgets — interviewers expect fluency.",
                "MaterialApp supplies theme and navigation. Scaffold provides structure slots: appBar, body, FAB, drawer. Compose with Column/Row/Padding rather than deep nesting.",
                "I start with Scaffold for page chrome, use Column for vertical stacks, and extract repeated rows into small StatelessWidgets for readability and const optimization.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ProfileCard()));
                
                class ProfileCard extends StatelessWidget {
                  const ProfileCard({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Profile')),
                      body: Padding(
                        padding: const EdgeInsets.all(24),
                        child: Row(
                          children: [
                            const CircleAvatar(radius: 36, child: Icon(Icons.person)),
                            const SizedBox(width: 16),
                            Expanded(
                              child: Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: const [
                                  Text('Alex Chen', style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
                                  SizedBox(height: 4),
                                  Text('Flutter engineer · 5 yrs mobile'),
                                ],
                              ),
                            ),
                          ],
                        ),
                      ),
                    );
                  }
                }
                """,
                "Extract `_ProfileHeader` when the card appears in two routes.",
                "Hard-coding colors instead of Theme.of(context).textTheme.",
            ),
            b(
                "build() and inherited constraints",
                "Layout overflow questions start with misunderstanding parent constraints.",
                "Parents pass BoxConstraints down; children choose sizes and report up. build() must be pure and fast — no side effects or async work.",
                "I treat build as a function from context+state to widgets. Heavy work belongs in initState, providers, or repositories — never inside build.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ConstraintDemo()));
                
                class ConstraintDemo extends StatelessWidget {
                  const ConstraintDemo({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Constraints')),
                      body: Center(
                        child: Container(
                          width: 280,
                          padding: const EdgeInsets.all(16),
                          decoration: BoxDecoration(
                            border: Border.all(color: Colors.blue),
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: const Text(
                            'Parent gave max width; child picks height from text',
                            textAlign: TextAlign.center,
                          ),
                        ),
                      ),
                    );
                  }
                }
                """,
                "Log constraints with LayoutBuilder when debugging overflow.",
                "Calling setState from build; fetching network data inside build.",
            ),
        ],
        *q10(
            [
                ("Name Flutter's three trees?", "Widget (config), Element (lifecycle), RenderObject (layout/paint)."),
                ("Stateless vs Stateful?", "Stateless: no owned mutable state. Stateful: State object persists across config changes."),
                ("What does MaterialApp provide?", "Theme, locale, routes, and wraps Navigator for app-wide concerns."),
                ("Purpose of Scaffold?", "Material page skeleton with appBar, body, drawer, FAB slots."),
                ("When does Element replace RenderObject?", "When widget runtimeType or key changes so reuse is unsafe."),
                ("Why keep build() pure?", "It runs often; side effects cause bugs and jank."),
                ("What is `super.key`?", "Passes widget key to Element for identity when lists reorder."),
                ("const constructor benefit?", "Canonical instances skip rebuild work when parent rebuilds."),
                ("Where does theme come from?", "Theme.of(context) walks Element tree to nearest Theme widget."),
                ("First widget in runApp?", "Usually MaterialApp or CupertinoApp wrapping home route."),
            ]
        ),
        [
            ("Hello Flutter", f"{MASTERY}/lib/01_flutter_framework/beginner/01_ui_widgets/01_hello_flutter.dart"),
            ("Stateless vs Stateful", f"{MASTERY}/lib/01_flutter_framework/beginner/01_ui_widgets/02_stateless_vs_stateful.dart"),
        ],
        "**Task:** Build a profile card with `Column`, `CircleAvatar`, name, and bio.\\n\\nFull solution: StatelessWidget returning padded Column.",
    ),
    mk(
        9,
        "day_09_layout.md",
        "Layout",
        "2 — Flutter UI",
        "day_08_flutter_intro_widgets.md",
        "`FF-B4`, constraints, flex",
        "Scrolling",
        "day_10_scrolling.md",
        [
            "Explain constraints go down, sizes up",
            "Use Row/Column/Expanded/Flexible",
            "Pick LayoutBuilder vs MediaQuery",
            "Fix overflow errors",
        ],
        [
            b(
                "Constraints go down, sizes up",
                "Layout overflow questions test whether you understand the constraint algorithm.",
                "Parents pass BoxConstraints to children; children pick a size within min/max and report size up. Unbounded axes (e.g., Column in vertical scroll) need Flexible or shrink-wrapping.",
                "I explain constraints flow down and sizes up. A yellow-black stripe overflow means a child asked for more space than the parent allowed — fix by Expanded, Flexible, FittedBox, or scroll.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ConstraintLab()));
                
                class ConstraintLab extends StatelessWidget {
                  const ConstraintLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Constraints')),
                      body: LayoutBuilder(
                        builder: (context, c) {
                          return Center(
                            child: Text(
                              'maxW=${c.maxWidth.toStringAsFixed(0)} maxH=${c.maxHeight.toStringAsFixed(0)}',
                              style: const TextStyle(fontSize: 16),
                            ),
                          );
                        },
                      ),
                    );
                  }
                }
                """,
                "Sketch tight vs loose constraints on a whiteboard.",
                "Putting ListView inside Column without Expanded or shrinkWrap.",
            ),
            b(
                "Row, Column, Expanded, Flexible",
                "Flex layouts appear in every product screen — interviewers watch for Expanded vs Flexible nuance.",
                "Row/Column are Flex widgets. Expanded forces a child to fill remaining space (tight flex). Flexible allows a child to shrink but not necessarily grow to max.",
                "For a sidebar plus content row I use Expanded on the main pane. Flexible with FlexFit.loose when a child should size to content but cap at remaining space.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FlexLab()));
                
                class FlexLab extends StatelessWidget {
                  const FlexLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Flex')),
                      body: Row(
                        children: [
                          Container(width: 72, color: Colors.grey.shade300, child: const Center(child: Text('Nav'))),
                          Expanded(
                            child: Container(
                              color: Colors.blue.shade50,
                              child: const Center(child: Text('Content expands')),
                            ),
                          ),
                        ],
                      ),
                    );
                  }
                }
                """,
                "Expanded is Flexible with flex 1 and tight fit.",
                "Using multiple Expanded without flex ratios when proportions matter.",
            ),
            b(
                "LayoutBuilder vs MediaQuery",
                "Responsive UI questions compare screen-level vs parent-level sizing.",
                "MediaQuery.sizeOf(context) reflects screen dimensions. LayoutBuilder gives the parent’s max constraints — better for split panes and nested responsive regions.",
                "I use MediaQuery for global breakpoints and LayoutBuilder when a widget must react to its slot width inside a master-detail layout.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ResponsiveLab()));
                
                class ResponsiveLab extends StatelessWidget {
                  const ResponsiveLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Responsive')),
                      body: LayoutBuilder(
                        builder: (context, c) {
                          final wide = c.maxWidth >= 600;
                          return wide
                              ? Row(children: const [Expanded(child: Text('List')), Expanded(child: Text('Detail'))])
                              : const Center(child: Text('Stacked on narrow'));
                        },
                      ),
                    );
                  }
                }
                """,
                "Prefer LayoutBuilder over hard-coded pixel breakpoints inside reusable widgets.",
                "Reading MediaQuery in deeply nested widgets when parent constraints differ from screen.",
            ),
            b(
                "Fixing RenderFlex overflow",
                "Overflow stripes are a classic live-debugging moment in interviews.",
                "Overflow happens when non-flex children exceed main-axis space. Fixes: wrap in Expanded/Flexible, scroll with SingleChildScrollView, or reduce intrinsic sizes.",
                "I read the error axis (horizontal/vertical), identify the Flex parent, then either flex the child or make the parent scrollable.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: OverflowFix()));
                
                class OverflowFix extends StatelessWidget {
                  const OverflowFix({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Overflow fix')),
                      body: SingleChildScrollView(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: List.generate(
                            8,
                            (i) => Padding(
                              padding: const EdgeInsets.all(8),
                              child: Text('Line $i — scroll instead of overflow'),
                            ),
                          ),
                        ),
                      ),
                    );
                  }
                }
                """,
                "Run with debugPaintSizeEnabled to visualize constraints.",
                "Adding random SizedBox spacing without checking total height.",
            ),
        ],
        *q10(
            [
                ("Constraints direction?", "Down from parent to child; sizes reported up."),
                ("Expanded vs Flexible?", "Expanded forces fill (tight flex); Flexible can be loose or tight."),
                ("When ListView in Column overflows?", "Column gives unbounded height; wrap ListView in Expanded or use shrinkWrap carefully."),
                ("LayoutBuilder provides?", "Parent max width/height at that point in the tree."),
                ("MediaQuery vs LayoutBuilder?", "MediaQuery is screen; LayoutBuilder is local parent slot."),
                ("What causes yellow-black stripes?", "RenderFlex overflow — child bigger than parent on main axis."),
                ("FlexFit.tight?", "Child must occupy all allocated flex space."),
                ("CrossAxisAlignment.stretch?", "Children expand to cross-axis max constraint."),
                ("Intrinsic dimensions?", "Widgets like Text measure content size before layout."),
                ("SafeArea purpose?", "Pads for notches/system UI using MediaQuery padding."),
            ]
        ),
        [
            ("LayoutBuilder", f"{MASTERY}/lib/13_part2_overflow/layout_styling/intermediate/02_layoutbuilder_vs_mediaquery.dart"),
            ("Expanded vs Flexible", f"{MASTERY}/lib/13_part2_overflow/layout_styling/beginner/02_expanded_vs_flexible.dart"),
        ],
        "**Task:** Responsive two-pane layout: sidebar 280px on wide screens, stacked on narrow.\\n\\nFull solution: LayoutBuilder switching Row vs Column.",
    ),
    mk(
        10,
        "day_10_scrolling.md",
        "Scrolling",
        "2 — Flutter UI",
        "day_09_layout.md",
        "`FF-I3`, ListView.builder",
        "Gestures",
        "day_11_gestures.md",
        [
            "Compare ListView vs ListView.builder",
            "Use CustomScrollView slivers basics",
            "Avoid nested scroll conflicts",
            "Implement pull-to-refresh pattern",
        ],
        [
            b(
                "ListView vs ListView.builder",
                "Memory questions on long lists are common — builders lazy-instantiate children.",
                "ListView with children builds all items eagerly. ListView.builder creates items on demand as they scroll into view.",
                "For hundreds of rows I always use ListView.builder (or SliverList) so build cost scales with visible items, not total count.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ListCompare()));
                
                class ListCompare extends StatelessWidget {
                  const ListCompare({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Builder list')),
                      body: ListView.builder(
                        itemCount: 500,
                        itemBuilder: (context, index) => ListTile(
                          leading: CircleAvatar(child: Text('$index')),
                          title: Text('Row $index'),
                          subtitle: const Text('Built lazily'),
                        ),
                      ),
                    );
                  }
                }
                """,
                "Mention itemExtent for fixed-height performance wins.",
                "ListView(children: hugeList) for feed with 10k items.",
            ),
            b(
                "CustomScrollView and slivers",
                "Collapsing app bars and heterogeneous scroll content use slivers.",
                "CustomScrollView hosts slivers — SliverAppBar, SliverList, SliverGrid — sharing one scroll physics.",
                "When I need pinned headers plus lists and grids in one scrollable I switch from ListView to CustomScrollView with slivers.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SliverLab()));
                
                class SliverLab extends StatelessWidget {
                  const SliverLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      body: CustomScrollView(
                        slivers: [
                          const SliverAppBar(title: Text('Sliver demo'), pinned: true),
                          SliverList(
                            delegate: SliverChildBuilderDelegate(
                              (context, i) => ListTile(title: Text('Sliver item $i')),
                              childCount: 20,
                            ),
                          ),
                        ],
                      ),
                    );
                  }
                }
                """,
                "Use SliverPadding and SliverToBoxAdapter for one-off widgets.",
                "Mixing shrinkWrap ListView inside Column instead of slivers.",
            ),
            b(
                "Nested scroll and primary scroll",
                "Nested scrolling bugs show up in product apps with tabs and lists.",
                "Each scrollable needs a clear scroll direction and often a PrimaryScrollController. Nested scroll views fight over drag gestures.",
                "I avoid nested vertical scrollables; use CustomScrollView slivers or enable primary: false on inner lists with coordinated controllers.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: NestedScrollLab()));
                
                class NestedScrollLab extends StatelessWidget {
                  const NestedScrollLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Nested scroll')),
                      body: NestedScrollView(
                        headerSliverBuilder: (_, __) => [const SliverToBoxAdapter(child: SizedBox(height: 120, child: Center(child: Text('Header'))))],
                        body: ListView.builder(
                          itemCount: 30,
                          itemBuilder: (c, i) => ListTile(title: Text('Body $i')),
                        ),
                      ),
                    );
                  }
                }
                """,
                "NestedScrollView pairs header slivers with body list cleanly.",
                "Two vertical ListViews without NestedScrollView — scroll conflict.",
            ),
            b(
                "Pull-to-refresh pattern",
                "RefreshIndicator integrates with scrollable physics for data reload UX.",
                "RefreshIndicator wraps a scrollable and triggers onPull when overscroll at top.",
                "I wrap ListView.builder with RefreshIndicator, call repository reload in onRefresh, return the Future so the indicator dismisses correctly.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RefreshLab()));
                
                class RefreshLab extends StatefulWidget {
                  const RefreshLab({super.key});
                  @override
                  State<RefreshLab> createState() => _RefreshLabState();
                }
                
                class _RefreshLabState extends State<RefreshLab> {
                  int _version = 0;
                  Future<void> _refresh() async {
                    await Future<void>.delayed(const Duration(milliseconds: 600));
                    setState(() => _version++);
                  }
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Refresh')),
                      body: RefreshIndicator(
                        onRefresh: _refresh,
                        child: ListView.builder(
                          itemCount: 12,
                          itemBuilder: (_, i) => ListTile(title: Text('v$_version item $i')),
                        ),
                      ),
                    );
                  }
                }
                """,
                "List must be scrollable even with few items — use AlwaysScrollableScrollPhysics.",
                "Forgetting to return Future from onRefresh.",
            ),
        ],
        *q10(
            [
                ("ListView.builder advantage?", "Lazy build — only visible items constructed."),
                ("CustomScrollView?", "Single scroll view composing multiple slivers."),
                ("SliverAppBar pinned?", "Header stays visible while body scrolls."),
                ("RefreshIndicator requirement?", "Child must be scrollable overscrollable at top."),
                ("primary scroll controller?", "Coordinates scroll with AppBar and NestedScrollView."),
                ("itemExtent benefit?", "Skips layout measurement for fixed-height rows."),
                ("shrinkWrap true cost?", "Lays out all children — avoid in long lists."),
                ("ScrollPhysics?", "Controls bounce, clamping, and parent delegation."),
                ("Cache extent?", "Builds off-screen items for smoother scroll."),
                ("Nested scroll fix?", "NestedScrollView or CustomScrollView slivers."),
            ]
        ),
        [
            ("ListView.builder", f"{MASTERY}/lib/01_flutter_framework/intermediate/03_performance/02_listview_builder_vs_listview.dart"),
            ("Scroll physics", f"{MASTERY}/lib/13_part2_overflow/layout_styling/advanced/04_custom_scroll_physics.dart"),
        ],
        "**Task:** Infinite list with `ListView.builder` and load-more at end.\\n\\nFull solution: itemCount grows when user scrolls near end.",
    ),
    mk(
        11,
        "day_11_gestures.md",
        "Gestures",
        "2 — Flutter UI",
        "day_10_scrolling.md",
        "`FF` gestures, hit testing",
        "Theming",
        "day_12_theming.md",
        [
            "Use GestureDetector vs InkWell",
            "Understand hit test behavior",
            "Combine pan/tap/long-press",
            "Relate gestures to accessibility",
        ],
        [
            b(
                "GestureDetector vs InkWell",
                "Material touch feedback vs raw gesture handling is a frequent UI question.",
                "InkWell shows splash within Material; GestureDetector is lower-level with no visual feedback unless you add it.",
                "I use InkWell for tappable Material list tiles and GestureDetector when I need custom hit targets or combine gestures without Material ancestor.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TapCompare()));
                
                class TapCompare extends StatelessWidget {
                  const TapCompare({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Tap widgets')),
                      body: Center(
                        child: Row(
                          mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                          children: [
                            InkWell(onTap: () {}, child: const Padding(padding: EdgeInsets.all(16), child: Text('InkWell splash'))),
                            GestureDetector(onTap: () {}, child: Container(padding: const EdgeInsets.all(16), color: Colors.grey.shade200, child: const Text('GestureDetector'))),
                          ],
                        ),
                      ),
                    );
                  }
                }
                """,
                "Material widget ancestor required for InkWell splash.",
                "InkWell without Material — splash clipped or missing.",
            ),
            b(
                "Hit testing behavior",
                "Gesture arena and hit test order explain mysterious touch bugs.",
                "Hit tests traverse render tree front-to-back; GestureArena resolves competing gestures on the same pointer.",
                "When taps fail I check Stack order, IgnorePointer/AbsorbPointer, and whether a transparent widget sits on top absorbing hits.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: HitTestLab()));
                
                class HitTestLab extends StatelessWidget {
                  const HitTestLab({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Hit test')),
                      body: Stack(
                        children: [
                          Center(child: GestureDetector(onTap: () => debugPrint('bottom'), child: Container(width: 200, height: 200, color: Colors.blue.shade100))),
                          Positioned(top: 80, left: 80, child: GestureDetector(onTap: () => debugPrint('top'), child: Container(width: 80, height: 80, color: Colors.red.withOpacity(0.5)))),
                        ],
                      ),
                    );
                  }
                }
                """,
                "Use Listener for raw pointer down/move/up without gesture disambiguation.",
                "Stack child order — last child wins hit test on overlap.",
            ),
            b(
                "Combining pan, tap, long-press",
                "Custom interactions require knowing gesture disambiguation delays.",
                "HorizontalDragGestureRecognizer competes with TapGestureRecognizer; long press has a time threshold.",
                "For draggable cards I use onHorizontalDragUpdate; for double-tap zoom I ensure drag recognizers don’t win the arena incorrectly.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: DragCounter()));
                
                class DragCounter extends StatefulWidget {
                  const DragCounter({super.key});
                  @override
                  State<DragCounter> createState() => _DragCounterState();
                }
                
                class _DragCounterState extends State<DragCounter> {
                  double _dx = 0;
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Drag')),
                      body: Center(
                        child: GestureDetector(
                          onHorizontalDragUpdate: (d) => setState(() => _dx += d.delta.dx),
                          child: Transform.translate(
                            offset: Offset(_dx, 0),
                            child: Container(width: 120, height: 120, color: Colors.teal, child: const Center(child: Text('Drag me'))),
                          ),
                        ),
                      ),
                    );
                  }
                }
                """,
                "RawGestureDetector for custom gesture factory composition.",
                "Competing parent and child both handling pan — use behavior: HitTestBehavior.",
            ),
            b(
                "Gestures and accessibility",
                "Touch targets and semantics must align for a11y compliance.",
                "Semantics widgets expose actions to screen readers; minimum 48dp touch targets are Material guidance.",
                "I wrap interactive widgets with Semantics(button: true, label: ...) and ensure InkWell padding meets touch target size.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: A11yTap()));
                
                class A11yTap extends StatefulWidget {
                  const A11yTap({super.key});
                  @override
                  State<A11yTap> createState() => _A11yTapState();
                }
                
                class _A11yTapState extends State<A11yTap> {
                  int _count = 0;
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Semantics')),
                      body: Center(
                        child: Semantics(
                          button: true,
                          label: 'Increment counter',
                          child: ElevatedButton(onPressed: () => setState(() => _count++), child: Text('Count $_count')),
                        ),
                      ),
                    );
                  }
                }
                """,
                "Test with TalkBack/VoiceOver not just visual tap.",
                "Icon-only buttons without semantic labels.",
            ),
        ],
        *q10(
            [
                ("InkWell vs GestureDetector?", "InkWell Material splash; GestureDetector raw callbacks."),
                ("Hit test order in Stack?", "Last painted child typically wins on overlap."),
                ("Gesture arena?", "Competing recognizers resolve which gesture wins."),
                ("onPan vs onHorizontalDrag?", "Pan any direction; horizontal drag axis-locked."),
                ("IgnorePointer?", "Subtree skips hit testing entirely."),
                ("AbsorbPointer?", "Stops hits from reaching widgets below."),
                ("Minimum touch target?", "Material recommends 48x48 logical pixels."),
                ("Semantics label purpose?", "Screen reader announcement text."),
                ("Long press delay?", "Platform-defined; competes with tap in arena."),
                ("HitTestBehavior.translucent?", "Widget receives hits but allows targets below too."),
            ]
        ),
        [
            ("GestureDetector deep dive", f"{MASTERY}/lib/01_flutter_framework/advanced/07_animations_gestures/04_rawgesturedetector.dart"),
            ("Complex gestures", f"{MASTERY}/lib/01_flutter_framework/advanced/07_animations_gestures/03_complex_gestures.dart"),
        ],
        "**Task:** Draggable counter: horizontal drag updates value.\\n\\nFull solution: GestureDetector onHorizontalDragUpdate.",
    ),
    mk(
        12,
        "day_12_theming.md",
        "Theming",
        "2 — Flutter UI",
        "day_11_gestures.md",
        "theming, ThemeData, Material 3",
        "Navigation",
        "day_13_navigation.md",
        [
            "Configure ThemeData and ColorScheme",
            "Use Theme.of(context) for text styles",
            "Support light/dark ThemeMode",
            "Extend theme with custom tokens",
        ],
        [
            b(
                "ThemeData and ColorScheme",
                "Design-system interviews ask how you avoid hard-coded colors.",
                "ThemeData bundles colors, typography, and component themes. Material 3 uses ColorScheme.fromSeed for harmonious palettes.",
                "I configure ThemeData once on MaterialApp and read colors via Theme.of(context).colorScheme so dark mode and rebrand are centralized.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ThemeSeedApp());
                
                class ThemeSeedApp extends StatelessWidget {
                  const ThemeSeedApp({super.key});
                  @override
                  Widget build(BuildContext context) {
                    final scheme = ColorScheme.fromSeed(seedColor: Colors.indigo);
                    return MaterialApp(
                      theme: ThemeData(useMaterial3: true, colorScheme: scheme),
                      home: Scaffold(
                        appBar: AppBar(title: const Text('Theme seed')),
                        body: Builder(
                          builder: (context) => Center(
                            child: Text('Primary', style: TextStyle(color: Theme.of(context).colorScheme.primary, fontSize: 22)),
                          ),
                        ),
                      ),
                    );
                  }
                }
                """,
                "Use colorScheme roles — primary, onSurface, surfaceContainer — not raw Colors.blue.",
                "Hard-coded Color(0xFF...) scattered in widgets.",
            ),
            b(
                "Theme.of(context) text styles",
                "Typography hierarchy belongs in theme, not duplicated TextStyle literals.",
                "TextTheme defines display/headline/body roles. Theme.of(context).textTheme.bodyLarge applies consistent sizing.",
                "I map design tokens to textTheme in ThemeData and use copyWith for one-off weight changes.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const TypographyApp());
                
                class TypographyApp extends StatelessWidget {
                  const TypographyApp({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return MaterialApp(
                      theme: ThemeData(useMaterial3: true, colorSchemeSeed: Colors.teal),
                      home: Builder(
                        builder: (context) {
                          final t = Theme.of(context).textTheme;
                          return Scaffold(
                            appBar: AppBar(title: Text('Type', style: t.titleLarge)),
                            body: Padding(
                              padding: const EdgeInsets.all(16),
                              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                                Text('Headline', style: t.headlineSmall),
                                Text('Body copy uses bodyMedium', style: t.bodyMedium),
                              ]),
                            ),
                          );
                        },
                      ),
                    );
                  }
                }
                """,
                "Prefer theme text styles over fontSize in every Text widget.",
                "Copy-pasting TextStyle without respecting platform scaling.",
            ),
            b(
                "Light, dark, ThemeMode",
                "Dark mode support is a common product and interview requirement.",
                "MaterialApp theme, darkTheme, and themeMode control which ThemeData applies. ThemeMode.system follows OS setting.",
                "I define both theme and darkTheme with matching structure and toggle themeMode from user settings.",
                """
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
                """,
                "Test contrast ratios in both themes.",
                "Only changing brightness without tuning onSurface colors.",
            ),
            b(
                "Custom theme extensions",
                "App-specific tokens (spacing, radii) extend ThemeData cleanly in large codebases.",
                "ThemeExtension adds custom fields retrievable via Theme.of(context).extension<MyTokens>().",
                "For spacing and corner radii I use ThemeExtension so components share tokens without magic numbers.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ExtensionThemeApp());
                
                class AppSpacing extends ThemeExtension<AppSpacing> {
                  const AppSpacing({this.pad = 16});
                  final double pad;
                  @override
                  AppSpacing copyWith({double? pad}) => AppSpacing(pad: pad ?? this.pad);
                  @override
                  AppSpacing lerp(ThemeExtension<AppSpacing>? other, double t) => this;
                }
                
                class ExtensionThemeApp extends StatelessWidget {
                  const ExtensionThemeApp({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return MaterialApp(
                      theme: ThemeData(useMaterial3: true, extensions: const [AppSpacing(pad: 20)]),
                      home: Builder(
                        builder: (context) {
                          final pad = Theme.of(context).extension<AppSpacing>()!.pad;
                          return Scaffold(
                            appBar: AppBar(title: const Text('Extensions')),
                            body: Padding(padding: EdgeInsets.all(pad), child: const Text('Padding from theme extension')),
                          );
                        },
                      ),
                    );
                  }
                }
                """,
                "Register extensions in both light and dark ThemeData.",
                "Magic number padding duplicated across files.",
            ),
        ],
        *q10(
            [
                ("ThemeData holds?", "Colors, typography, component themes, extensions."),
                ("ColorScheme.fromSeed?", "Generates M3 palette from one seed color."),
                ("Theme.of(context)?", "Inherited theme from nearest MaterialApp/Theme ancestor."),
                ("theme vs darkTheme?", "Light and dark ThemeData pairs on MaterialApp."),
                ("ThemeMode.system?", "Follows OS light/dark preference."),
                ("TextTheme roles?", "display, headline, title, body, label sizes."),
                ("Why avoid hard-coded colors?", "Centralized rebrand and dark mode support."),
                ("ThemeExtension?", "Custom app tokens on ThemeData."),
                ("useMaterial3?", "Enables Material 3 component styling."),
                ("copyWith on TextStyle?", "Override one field keeping theme base."),
            ]
        ),
        [
            ("App theme setup", f"{MASTERY}/lib/main.dart"),
            ("Color scheme usage", f"{MASTERY}/lib/app_shell/home_screen.dart"),
        ],
        "**Task:** Toggle dark mode storing preference in memory.\\n\\nFull solution: StatefulWidget wrapping MaterialApp themeMode.",
    ),
    mk(
        13,
        "day_13_navigation.md",
        "Navigation",
        "2 — Flutter UI",
        "day_12_theming.md",
        "`NV-`, Navigator 1.0/2.0",
        "Animations & Custom Paint",
        "day_14_animations_custom_paint.md",
        [
            "Push/pop routes and pass arguments",
            "Compare Navigator 1.0 vs 2.0",
            "Handle nested navigation tabs",
            "Return results from routes",
        ],
        [
            b(
                "Navigator push and pop",
                "Route stack questions appear in almost every Flutter interview.",
                "Navigator maintains a stack of Route objects. push adds; pop removes and can return a result.",
                "I push with Navigator.of(context).push(MaterialPageRoute(...)) and await the Future for result data from pop.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: HomePage()));
                
                class HomePage extends StatelessWidget {
                  const HomePage({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Home')),
                      body: Center(
                        child: ElevatedButton(
                          onPressed: () async {
                            final msg = await Navigator.of(context).push<String>(
                              MaterialPageRoute(builder: (_) => const DetailPage()),
                            );
                            debugPrint('Result: $msg');
                          },
                          child: const Text('Open detail'),
                        ),
                      ),
                    );
                  }
                }
                
                class DetailPage extends StatelessWidget {
                  const DetailPage({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      appBar: AppBar(title: const Text('Detail')),
                      body: Center(
                        child: ElevatedButton(onPressed: () => Navigator.pop(context, 'saved'), child: const Text('Pop result')),
                      ),
                    );
                  }
                }
                """,
                "Use named routes when many destinations share one Navigator.",
                "Pushing without pop — stack depth grows unbounded.",
            ),
            b(
                "Navigator 1.0 vs 2.0",
                "Senior roles may ask declarative routing and deep links.",
                "Navigator 1.0 is imperative push/pop. Navigator 2.0 uses pages list and onPopPage for URL-driven apps.",
                "For simple apps I use 1.0. For web/deep links I adopt go_router or RouterDelegate with a pages stack.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PagesDemo()));
                
                class PagesDemo extends StatefulWidget {
                  const PagesDemo({super.key});
                  @override
                  State<PagesDemo> createState() => _PagesDemoState();
                }
                
                class _PagesDemoState extends State<PagesDemo> {
                  final _pages = [const MaterialPage<void>(child: HomeStub())];
                  @override
                  Widget build(BuildContext context) {
                    return Navigator(
                      pages: List.of(_pages),
                      onPopPage: (route, result) {
                        if (!route.didPop(result)) return false;
                        setState(() => _pages.removeLast());
                        return true;
                      },
                    );
                  }
                }
                
                class HomeStub extends StatelessWidget {
                  const HomeStub({super.key});
                  @override
                  Widget build(BuildContext context) => Scaffold(body: Center(child: Text('Pages: ${ModalRoute.of(context)?.settings.name ?? 'home'}')));
                }
                """,
                "go_router is the pragmatic choice for most new apps.",
                "Navigator 2.0 boilerplate without routing package.",
            ),
            b(
                "Nested navigation with tabs",
                "Bottom nav with independent stacks is a classic architecture question.",
                "Each tab often owns a nested Navigator so back pops within tab before switching tabs.",
                "I give each tab its own Navigator key so list→detail stacks don’t collide across tabs.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TabShell()));
                
                class TabShell extends StatefulWidget {
                  const TabShell({super.key});
                  @override
                  State<TabShell> createState() => _TabShellState();
                }
                
                class _TabShellState extends State<TabShell> {
                  int _index = 0;
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      body: IndexedStack(
                        index: _index,
                        children: const [FeedTab(), SettingsTab()],
                      ),
                      bottomNavigationBar: NavigationBar(
                        selectedIndex: _index,
                        onDestinationSelected: (i) => setState(() => _index = i),
                        destinations: const [
                          NavigationDestination(icon: Icon(Icons.home), label: 'Feed'),
                          NavigationDestination(icon: Icon(Icons.settings), label: 'Settings'),
                        ],
                      ),
                    );
                  }
                }
                
                class FeedTab extends StatelessWidget {
                  const FeedTab({super.key});
                  @override
                  Widget build(BuildContext context) => const Scaffold(body: Center(child: Text('Feed stack')));
                }
                
                class SettingsTab extends StatelessWidget {
                  const SettingsTab({super.key});
                  @override
                  Widget build(BuildContext context) => const Scaffold(body: Center(child: Text('Settings stack')));
                }
                """,
                "IndexedStack preserves tab state off-screen.",
                "Single Navigator for tabs — back button exits app unexpectedly.",
            ),
            b(
                "Passing route arguments",
                "Type-safe arguments prevent runtime cast errors in large apps.",
                "RouteSettings.arguments carries opaque Object. Prefer typed wrapper classes or constructor params via onGenerateRoute.",
                "I define a sealed route args type or use go_router path/query parameters for compile-time clarity.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(MaterialApp(onGenerateRoute: (settings) {
                  if (settings.name == '/user') {
                    final id = settings.arguments as int;
                    return MaterialPageRoute(builder: (_) => UserPage(userId: id));
                  }
                  return MaterialPageRoute(builder: (_) => const UnknownPage());
                }, home: const Launcher()));
                
                class Launcher extends StatelessWidget {
                  const Launcher({super.key});
                  @override
                  Widget build(BuildContext context) {
                    return Scaffold(
                      body: Center(
                        child: ElevatedButton(
                          onPressed: () => Navigator.pushNamed(context, '/user', arguments: 42),
                          child: const Text('Open user 42'),
                        ),
                      ),
                    );
                  }
                }
                
                class UserPage extends StatelessWidget {
                  const UserPage({super.key, required this.userId});
                  final int userId;
                  @override
                  Widget build(BuildContext context) => Scaffold(appBar: AppBar(title: Text('User $userId')));
                }
                
                class UnknownPage extends StatelessWidget {
                  const UnknownPage({super.key});
                  @override
                  Widget build(BuildContext context) => const Scaffold(body: Center(child: Text('404')));
                }
                """,
                "Validate arguments before cast — show error route on mismatch.",
                "Stringly typed Map arguments without schema.",
            ),
        ],
        *q10(
            [
                ("Navigator stack?", "LIFO route stack; push adds, pop removes."),
                ("MaterialPageRoute?", "Platform-adaptive page route with transitions."),
                ("pop result?", "Navigator.pop(context, value) completes push Future."),
                ("Navigator 2.0 pages?", "Declarative list drives visible routes."),
                ("go_router benefit?", "Deep links, redirect, typed routes with less boilerplate."),
                ("IndexedStack tabs?", "Keeps off-tab state alive."),
                ("Nested Navigator?", "Independent back stack per section."),
                ("WillPopScope/PopScope?", "Intercept system back to confirm discard."),
                ("RouteSettings.name?", "Route identifier for named navigation."),
                ("Hero animations?", "Shared element transitions between routes."),
            ]
        ),
        [
            ("Nested tabs", f"{MASTERY}/lib/13_part2_overflow/navigation/intermediate/04_nested_navigation_tabs_with_stacks.dart"),
            ("Navigator 2.0", f"{MASTERY}/lib/13_part2_overflow/navigation/intermediate/01_navigator_2_0_vs_navigator_1_0.dart"),
        ],
        "**Task:** List screen pushes detail with item id; detail pops result.\\n\\nFull solution: Navigator.push then await pop result.",
    ),
    mk(
        14,
        "day_14_animations_custom_paint.md",
        "Animations & Custom Paint",
        "2 — Flutter UI",
        "day_13_navigation.md",
        "`FF-I5`, `FF-I4`",
        "setState & Lifecycle",
        "day_15_setstate_lifecycle.md",
        [
            "Drive animations with AnimationController",
            "Choose AnimatedBuilder vs listener",
            "Paint with CustomPainter basics",
            "Dispose controllers properly",
        ],
        [
            b(
                "AnimationController lifecycle",
                "Forgotten dispose on controllers is a top memory-leak interview trap.",
                "AnimationController drives tickers via vsync from TickerProviderStateMixin. It must be disposed to release resources.",
                "I mix in SingleTickerProviderStateMixin, create the controller in initState, dispose in dispose, and drive animations with AnimatedBuilder.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FadeDemo()));
                class FadeDemo extends StatefulWidget { const FadeDemo({super.key}); @override State<FadeDemo> createState() => _FadeDemoState(); }
                class _FadeDemoState extends State<FadeDemo> with SingleTickerProviderStateMixin {
                  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 500));
                  @override void dispose() { _c.dispose(); super.dispose(); }
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: const Text('Controller')), body: Center(
                      child: FadeTransition(opacity: _c, child: const Icon(Icons.star, size: 64)),
                    ), floatingActionButton: FloatingActionButton(onPressed: () => _c.forward(from: 0), child: const Icon(Icons.play_arrow)));
                  }
                }
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "One mixin ticker per controller.",
                "Multiple controllers on SingleTickerProviderStateMixin.",
            ),
            b(
                "AnimatedBuilder vs listener",
                "Rebuild scope matters for animation performance.",
                "AnimatedBuilder rebuilds only its builder subtree when animation ticks. addListener(() => setState) rebuilds entire State widget.",
                "I wrap the animated subtree in AnimatedBuilder so only the Transform or Opacity repaints.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BuilderDemo()));
                class BuilderDemo extends StatefulWidget { const BuilderDemo({super.key}); @override State<BuilderDemo> createState() => _BuilderDemoState(); }
                class _BuilderDemoState extends State<BuilderDemo> with SingleTickerProviderStateMixin {
                  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(seconds: 1))..repeat(reverse: true);
                  late final Animation<double> _t = CurvedAnimation(parent: _c, curve: Curves.easeInOut);
                  @override void dispose() { _c.dispose(); super.dispose(); }
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: const Text('AnimatedBuilder')), body: Center(
                      child: AnimatedBuilder(animation: _t, builder: (_, __) => Transform.scale(scale: 0.8 + _t.value * 0.4, child: const FlutterLogo(size: 80))),
                    ));
                  }
                }
                // Interview: narrate widget/element/render impact of this change
                """,
                "CurvedAnimation adds easing without extra controllers.",
                "setState on every tick for whole page.",
            ),
            b(
                "CustomPainter basics",
                "Charts and custom shapes use Canvas draw calls.",
                "CustomPainter.paint receives Canvas and Size; shouldRepaint controls repaint optimization.",
                "I implement shouldRepaint to return false when data unchanged — interviewers ask about unnecessary repaints.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PaintDemo()));
                class PaintDemo extends StatelessWidget { const PaintDemo({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('CustomPaint')), body: CustomPaint(painter: _RingPainter(progress: 0.65), child: const SizedBox.expand()));
                }}
                class _RingPainter extends CustomPainter {
                  _RingPainter({required this.progress}); final double progress;
                  @override void paint(Canvas canvas, Size size) {
                    final center = Offset(size.width / 2, size.height / 2);
                    final r = size.shortestSide * 0.35;
                    final paint = Paint()..style = PaintingStyle.stroke..strokeWidth = 12..color = const Color(0xFF6750A4);
                    canvas.drawArc(Rect.fromCircle(center: center, radius: r), -1.57, 6.28 * progress, false, paint);
                  }
                  @override bool shouldRepaint(covariant _RingPainter old) => old.progress != progress;
                }
                """,
                "RepaintBoundary isolates expensive painters.",
                "shouldRepaint always true — jank on static data.",
            ),
            b(
                "Implicit vs explicit animations",
                "Simple UI motion may not need controllers.",
                "AnimatedContainer, AnimatedOpacity, Hero are implicit — Flutter manages animation when properties change.",
                "For color/size toggles I use AnimatedContainer; for shared element route transitions I use Hero with matching tags.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ImplicitDemo()));
                class ImplicitDemo extends StatefulWidget { const ImplicitDemo({super.key}); @override State<ImplicitDemo> createState() => _ImplicitDemoState(); }
                class _ImplicitDemoState extends State<ImplicitDemo> {
                  bool _big = false;
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: const Text('Implicit')), body: Center(
                      child: AnimatedContainer(duration: const Duration(milliseconds: 300), width: _big ? 160 : 80, height: _big ? 160 : 80,
                        color: _big ? Colors.orange : Colors.blue, curve: Curves.easeOut),
                    ), floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _big = !_big), child: const Icon(Icons.swap_horiz)));
                  }
                }
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Hero requires matching tag in both routes.",
                "AnimationController for simple color tween.",
            ),
        ],
        *q10(
            [
                ("AnimationController needs?", "vsync TickerProvider and dispose."),
                ("AnimatedBuilder benefit?", "Localizes rebuilds to animated subtree."),
                ("shouldRepaint?", "Skip repaint when visual data unchanged."),
                ("Implicit animation examples?", "AnimatedContainer, AnimatedOpacity, Hero."),
                ("CurvedAnimation?", "Applies Curve to controller without rebuilding curve logic."),
                ("Tween?", "Maps controller 0-1 to typed range."),
                ("TickerMode?", "Disables tickers when screen off-screen."),
                ("Staggered animations?", "Interval on controller splits child timings."),
                ("Performance profile?", "DevTools shows expensive paint during animation."),
                ("Hero flight?", "Overlay animates between matching Hero tags."),
            ]
        ),
        [
            ("AnimatedBuilder", f"{MASTERY}/lib/13_part2_overflow/animations/intermediate/04_animatedbuilder_vs_listener.dart"),
            ("CustomPaint", f"{MASTERY}/lib/01_flutter_framework/intermediate/04_custom_widgets_painters/02_custompaint_basics.dart"),
        ],
        "**Task:** Fade-in hero icon on button press.\\n\\nFull solution: AnimationController + FadeTransition.",
    ),
    mk(
        15,
        "day_15_setstate_lifecycle.md",
        "setState & Lifecycle",
        "3 — State Management",
        "day_14_animations_custom_paint.md",
        "`FF-B2`, `FF-B3`",
        "Provider",
        "day_16_provider.md",
        [
            "Order initState/dispose correctly",
            "Explain when setState rebuilds",
            "Lift state when siblings need data",
            "Avoid async setState after dispose",
        ],
        [
            b(
                "initState and dispose order",
                "Lifecycle bugs from async callbacks are interview favorites.",
                "initState runs once when State inserted; dispose runs when removed permanently. Never call setState after dispose.",
                "I start listeners and Timers in initState, cancel in dispose, and guard async completions with if (!mounted) return.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LifecycleLab()));
                class LifecycleLab extends StatefulWidget { const LifecycleLab({super.key}); @override State<LifecycleLab> createState() => _LifecycleLabState(); }
                class _LifecycleLabState extends State<LifecycleLab> {
                  int _ticks = 0;
                  @override void initState() { super.initState(); debugPrint('initState'); }
                  @override void dispose() { debugPrint('dispose'); super.dispose(); }
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: const Text('Lifecycle')), body: Center(child: Text('Ticks $_ticks')),
                      floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _ticks++), child: const Icon(Icons.add)));
                  }
                }
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "didChangeDependencies runs when InheritedWidget deps change.",
                "Subscribing in build instead of initState.",
            ),
            b(
                "When setState rebuilds",
                "Understanding rebuild scope prevents performance issues.",
                "setState marks element dirty and schedules rebuild of this State's build method subtree.",
                "Only the subtree below this State rebuilds — parent and sibling States stay intact unless their build reads changed InheritedWidget.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RebuildScope()));
                class RebuildScope extends StatefulWidget { const RebuildScope({super.key}); @override State<RebuildScope> createState() => _RebuildScopeState(); }
                class _RebuildScopeState extends State<RebuildScope> {
                  int _a = 0;
                  @override Widget build(BuildContext context) {
                    debugPrint('parent build');
                    return Scaffold(appBar: AppBar(title: const Text('Rebuild scope')), body: Column(children: [
                      Text('Counter $_a'),
                      const _StaticChild(),
                      ElevatedButton(onPressed: () => setState(() => _a++), child: const Text('Increment')),
                    ]));
                  }
                }
                class _StaticChild extends StatelessWidget { const _StaticChild(); @override Widget build(BuildContext context) { debugPrint('static child build'); return const Text('Static sibling'); }}
                """,
                "const widgets skip rebuild work when parent rebuilds.",
                "setState in parent when only child data changed — lift carefully.",
            ),
            b(
                "Lifting state up",
                "Sibling widgets sharing data require common ancestor State or model.",
                "When two widgets display/edit same value, move state to nearest common ancestor and pass callbacks down.",
                "I lift to parent StatefulWidget or provider rather than duplicating controllers in siblings.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LiftState()));
                class LiftState extends StatefulWidget { const LiftState({super.key}); @override State<LiftState> createState() => _LiftStateState(); }
                class _LiftStateState extends State<LiftState> {
                  String _name = 'Guest';
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: Text('Hello $_name')), body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                      TextField(decoration: const InputDecoration(labelText: 'Name'), onChanged: (v) => setState(() => _name = v)),
                      Text('Preview: $_name'),
                    ])));
                  }
                }
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Provider/Riverpod avoid deep callback drilling.",
                "Global mutable singleton for UI state.",
            ),
            b(
                "mounted guard after async",
                "setState after dispose causes exceptions and flaky tests.",
                "Async gaps between await and setState may outlive widget. mounted is false after dispose.",
                "After every await I check if (!mounted) return before setState or context use.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: AsyncGuard()));
                class AsyncGuard extends StatefulWidget { const AsyncGuard({super.key}); @override State<AsyncGuard> createState() => _AsyncGuardState(); }
                class _AsyncGuardState extends State<AsyncGuard> {
                  String _status = 'idle';
                  Future<void> _load() async {
                    setState(() => _status = 'loading');
                    await Future<void>.delayed(const Duration(seconds: 1));
                    if (!mounted) return;
                    setState(() => _status = 'done');
                  }
                  @override Widget build(BuildContext context) {
                    return Scaffold(appBar: AppBar(title: const Text('Mounted')), body: Center(child: Text(_status)),
                      floatingActionButton: FloatingActionButton(onPressed: _load, child: const Icon(Icons.cloud)));
                  }
                }
                """,
                "Use cancel tokens for long operations.",
                "Using context after await without mounted check.",
            ),
        ],
        *q10(
            [
                ("initState rules?", "super first; no setState; subscribe once."),
                ("dispose rules?", "Cancel timers/streams; super last."),
                ("setState effect?", "Marks State dirty; schedules build."),
                ("mounted property?", "False after dispose — guard async setState."),
                ("didUpdateWidget?", "Compare oldWidget when config changes."),
                ("deactivate vs dispose?", "deactivate temporary; dispose permanent removal."),
                ("Why lift state?", "Share mutable data between sibling widgets."),
                ("Ephemeral vs app state?", "Ephemeral local UI; app state in model layer."),
                ("BuildContext after async?", "Unsafe if widget unmounted — check mounted."),
                ("TickerProvider in initState?", "Create controllers after super.initState."),
            ]
        ),
        [
            ("Future vs async", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/02_future_vs_async_await_when_to_use_each.dart"),
            ("Lifecycle methods", f"{MASTERY}/lib/01_flutter_framework/beginner/03_widget_lifecycle/01_lifecycle_methods.dart"),
        ],
        "**Task:** Timer counter updating every second with proper dispose.\\n\\nFull solution: Timer in initState, cancel in dispose.",
    ),
    mk(
        16,
        "day_16_provider.md",
        "Provider",
        "3 — State Management",
        "day_15_setstate_lifecycle.md",
        "`FF-I2`, ChangeNotifier",
        "Riverpod",
        "day_17_riverpod.md",
        [
            "Explain InheritedWidget motivation",
            "Expose model with ChangeNotifierProvider",
            "Use context.watch vs read",
            "Test Provider-backed widgets",
        ],
        [
            b(
                "ChangeNotifier and Provider",
                "Provider is still common in legacy Flutter codebases.",
                "ChangeNotifier calls notifyListeners when model changes. Provider exposes it via InheritedWidget so dependents rebuild.",
                "I wrap ChangeNotifier with ChangeNotifierProvider at app root and use context.watch in UI or context.read in callbacks.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CartApp()));
                class CartModel extends ChangeNotifier { int count = 0; void add() { count++; notifyListeners(); } }
                class CartApp extends StatelessWidget { const CartApp({super.key}); @override Widget build(BuildContext context) {
                  return ChangeNotifierProvider(create: (_) => CartModel(), child: const CartScreen()); }}
                class CartScreen extends StatelessWidget { const CartScreen({super.key}); @override Widget build(BuildContext context) {
                  final cart = context.watch<CartModel>();
                  return Scaffold(appBar: AppBar(title: Text('Cart ${cart.count}')), body: Center(child: Text('Items: ${cart.count}')),
                    floatingActionButton: FloatingActionButton(onPressed: () => context.read<CartModel>().add(), child: const Icon(Icons.add))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use Consumer for localized rebuilds.",
                "Calling notifyListeners during build.",
            ),
            b(
                "context.watch vs read",
                "Misusing read/watch causes missed updates or unnecessary rebuilds.",
                "watch subscribes to changes and rebuilds widget. read fetches once without listening — use in onPressed.",
                "In build I watch; in event handlers I read. Never watch outside build.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CounterApp()));
                class Counter extends ChangeNotifier { int value = 0; void inc() { value++; notifyListeners(); } }
                class CounterApp extends StatelessWidget { const CounterApp({super.key}); @override Widget build(BuildContext context) {
                  return ChangeNotifierProvider(create: (_) => Counter(), child: const CounterScreen()); }}
                class CounterScreen extends StatelessWidget { const CounterScreen({super.key}); @override Widget build(BuildContext context) {
                  final n = context.watch<Counter>().value;
                  return Scaffold(body: Center(child: Text('$n')), floatingActionButton: FloatingActionButton(
                    onPressed: () => context.read<Counter>().inc(), child: const Icon(Icons.add))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Selector rebuilds only when selected field changes.",
                "watch inside initState or callbacks.",
            ),
            b(
                "MultiProvider composition",
                "Apps combine theme, auth, and feature providers.",
                "MultiProvider nests providers so subtree accesses multiple models.",
                "I order providers from slow-changing globals to feature-specific notifiers.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MultiApp()));
                class ThemeToggle extends ChangeNotifier { bool dark = false; void toggle() { dark = !dark; notifyListeners(); } }
                class MultiApp extends StatelessWidget { const MultiApp({super.key}); @override Widget build(BuildContext context) {
                  return MultiProvider(providers: [ChangeNotifierProvider(create: (_) => ThemeToggle())], child: const ToggleScreen()); }}
                class ToggleScreen extends StatelessWidget { const ToggleScreen({super.key}); @override Widget build(BuildContext context) {
                  final dark = context.watch<ThemeToggle>().dark;
                  return Scaffold(appBar: AppBar(title: Text(dark ? 'Dark' : 'Light')), body: Center(
                    child: Switch(value: dark, onChanged: (_) => context.read<ThemeToggle>().toggle()))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Provider.value for existing instances.",
                "Creating new model in create on every rebuild.",
            ),
            b(
                "Testing Provider widgets",
                "Widget tests override providers with fakes.",
                "ProviderScope in tests can inject mock ChangeNotifier before pumpWidget.",
                "I wrap widget under test with ChangeNotifierProvider.value and verify UI after notifyListeners.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: Testable()));
                class ScoreModel extends ChangeNotifier { int score = 0; void add(int v) { score += v; notifyListeners(); } }
                class Testable extends StatelessWidget { const Testable({super.key}); @override Widget build(BuildContext context) {
                  return ChangeNotifierProvider(create: (_) => ScoreModel(), child: Builder(builder: (context) {
                    final s = context.watch<ScoreModel>().score;
                    return Scaffold(body: Text('Score $s'), floatingActionButton: FloatingActionButton(
                      onPressed: () => context.read<ScoreModel>().add(10), child: const Icon(Icons.star))); })); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use Provider.of with listen:false in tests for actions.",
                "Testing without pumping after notifyListeners.",
            ),
        ],
        *q10(
            [
                ("ChangeNotifier role?", "Mutable model calling notifyListeners on change."),
                ("Provider exposes?", "InheritedWidget access to models."),
                ("watch vs read?", "watch listens in build; read one-shot in events."),
                ("MultiProvider?", "Nests multiple providers for subtree."),
                ("Consumer widget?", "Builder rebuilding on model changes."),
                ("Why notifyListeners?", "Signals dependents to rebuild."),
                ("Provider create?", "Lazy instantiates model once per scope."),
                ("context.read throws?", "If provider missing above widget."),
                ("Selector advantage?", "Fine-grained rebuild predicate."),
                ("Testing pattern?", "Provider.value with fake model."),
            ]
        ),
        [
            ("Counter with Provider", f"{MASTERY}/lib/01_flutter_framework/intermediate/02_state_management_patterns/04_counter_with_provider.dart"),
            ("Provider vs others", f"{MASTERY}/lib/01_flutter_framework/intermediate/02_state_management_patterns/01_setstate_vs_provider_vs_bloc_vs_riverpod.dart"),
        ],
        "**Task:** Cart model with add/remove and badge count in AppBar.\\n\\nFull solution: ChangeNotifier + Provider + Consumer.",
    ),
    mk(
        17,
        "day_17_riverpod.md",
        "Riverpod",
        "3 — State Management",
        "day_16_provider.md",
        "Riverpod, providers, ref",
        "BLoC",
        "day_18_bloc.md",
        [
            "Compare Provider vs Riverpod",
            "Define providers and ref.watch",
            "Handle async providers",
            "Structure features with Riverpod",
        ],
        [
            b(
                "Provider vs Riverpod",
                "Riverpod fixes Provider context and testing pain points.",
                "Riverpod moves providers outside widget tree; compile-safe refs; no BuildContext for reads.",
                "Riverpod gives compile-time provider references and easier testing — I migrate when context-free access matters.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ProviderScope(child: MaterialApp(home: RiverpodStyle())));
                final counterProvider = StateProvider<int>((ref) => 0);
                class RiverpodStyle extends ConsumerWidget { const RiverpodStyle({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
                  final count = ref.watch(counterProvider);
                  return Scaffold(appBar: AppBar(title: Text('Count $count')), body: Center(child: Text('$count')),
                    floatingActionButton: FloatingActionButton(onPressed: () => ref.read(counterProvider.notifier).state++, child: const Icon(Icons.add))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Wrap app in ProviderScope.",
                "Using ConsumerWidget without ProviderScope.",
            ),
            b(
                "StateProvider and notifiers",
                "Simple state uses StateProvider; complex logic uses Notifier.",
                "StateProvider holds immutable-friendly state with notifier for updates.",
                "Counters and toggles fit StateProvider; async repos use AsyncNotifier.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ProviderScope(child: MaterialApp(home: ToggleRiverpod())));
                final themeDarkProvider = StateProvider<bool>((ref) => false);
                class ToggleRiverpod extends ConsumerWidget { const ToggleRiverpod({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
                  final dark = ref.watch(themeDarkProvider);
                  return Scaffold(appBar: AppBar(title: Text(dark ? 'Dark' : 'Light')), body: Center(
                    child: Switch(value: dark, onChanged: (v) => ref.read(themeDarkProvider.notifier).state = v))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Keep providers top-level final.",
                "Mutating state without notifier.",
            ),
            b(
                "Async providers",
                "FutureProvider/StreamProvider integrate loading/error/data.",
                "AsyncValue wraps loading, error, and data for unified UI handling.",
                "I pattern-match AsyncValue in UI — loading spinner, error retry, data list.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ProviderScope(child: MaterialApp(home: AsyncDemo())));
                final userProvider = FutureProvider<String>((ref) async { await Future<void>.delayed(const Duration(milliseconds: 400)); return 'Ada'; });
                class AsyncDemo extends ConsumerWidget { const AsyncDemo({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
                  final user = ref.watch(userProvider);
                  return Scaffold(appBar: AppBar(title: const Text('Async')), body: user.when(
                    loading: () => const Center(child: CircularProgressIndicator()),
                    error: (e, _) => Center(child: Text('Error $e')),
                    data: (name) => Center(child: Text('Hello $name')))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "ref.invalidate to refresh FutureProvider.",
                "Not handling AsyncError in UI.",
            ),
            b(
                "Feature folder structure",
                "Riverpod scales with feature-scoped provider files.",
                "Colocate providers with feature modules; export public providers only.",
                "Each feature gets providers.dart — keeps ref imports localized and tests focused.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const ProviderScope(child: MaterialApp(home: FeatureHome())));
                final helloProvider = Provider<String>((ref) => 'Riverpod feature module');
                class FeatureHome extends ConsumerWidget { const FeatureHome({super.key}); @override Widget build(BuildContext context, WidgetRef ref) {
                  final msg = ref.watch(helloProvider);
                  return Scaffold(appBar: AppBar(title: const Text('Feature')), body: Center(child: Text(msg))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use @riverpod codegen for large apps.",
                "God-file with all providers.",
            ),
        ],
        *q10(
            [
                ("Riverpod vs Provider key win?", "Compile-safe providers without BuildContext."),
                ("ProviderScope?", "Riverpod root like Provider root widget."),
                ("ref.watch?", "Subscribe in Consumer build methods."),
                ("StateProvider?", "Simple mutable scalar state with notifier."),
                ("FutureProvider?", "Async data with AsyncValue states."),
                ("AsyncValue.when?", "Exhaustive loading/error/data UI."),
                ("ref.read?", "One-shot access without rebuild subscription."),
                ("AutoDispose?", "Disposes provider when unused."),
                ("Family providers?", "Parameterized provider by id argument."),
                ("Testing Riverpod?", "ProviderContainer with overrides."),
            ]
        ),
        [
            ("Riverpod vs Provider", f"{MASTERY}/lib/01_flutter_framework/advanced/03_advanced_state_management/01_riverpod_vs_provider.dart"),
            ("State mgmt overview", f"{MASTERY}/lib/01_flutter_framework/intermediate/02_state_management_patterns/01_setstate_vs_provider_vs_bloc_vs_riverpod.dart"),
        ],
        "**Task:** Refactor counter to Riverpod StateProvider.\\n\\nFull solution: ProviderScope, StateProvider, ConsumerWidget.",
    ),
    mk(
        18,
        "day_18_bloc.md",
        "BLoC",
        "3 — State Management",
        "day_17_riverpod.md",
        "BLoC, Cubit, events",
        "Forms",
        "day_19_forms.md",
        [
            "Separate UI from business logic with BLoC",
            "Compare Bloc vs Cubit",
            "Map events to states",
            "Test blocs with bloc_test",
        ],
        [
            b(
                "Bloc vs Cubit",
                "BLoC pattern separates events from UI.",
                "Cubit emits states directly; Bloc maps events to states via handlers.",
                "Simple flows use Cubit; complex event sourcing or analytics on events uses Bloc.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CubitCounter()));
                class CounterCubit extends Cubit<int> { CounterCubit(): super(0); void increment() => emit(state + 1); }
                class CubitCounter extends StatelessWidget { const CubitCounter({super.key}); @override Widget build(BuildContext context) {
                  return BlocProvider(create: (_) => CounterCubit(), child: BlocBuilder<CounterCubit, int>(builder: (context, count) {
                    return Scaffold(appBar: AppBar(title: Text('$count')), body: Center(child: Text('$count')),
                      floatingActionButton: FloatingActionButton(onPressed: () => context.read<CounterCubit>().increment(), child: const Icon(Icons.add))); })); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "flutter_bloc package standard.",
                "emitting states from UI layer.",
            ),
            b(
                "Event-driven Bloc",
                "User actions become events processed sequentially.",
                "Bloc receives events, applies on<Event> handlers, emits immutable states.",
                "Login taps add LoginSubmitted event; bloc validates and emits loading/success/failure.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LoginBlocDemo()));
                sealed class LoginEvent {} class LoginSubmitted extends LoginEvent { LoginSubmitted(this.email); final String email; }
                sealed class LoginState {} class LoginInitial extends LoginState {} class LoginLoading extends LoginState {} class LoginSuccess extends LoginState { LoginSuccess(this.user); final String user; }
                class LoginBloc extends Bloc<LoginEvent, LoginState> { LoginBloc(): super(LoginInitial()) { on<LoginSubmitted>(_onSubmit); }
                  Future<void> _onSubmit(LoginSubmitted e, Emitter<LoginState> emit) async { emit(LoginLoading()); await Future<void>.delayed(const Duration(milliseconds: 300)); emit(LoginSuccess(e.email)); }}
                class LoginBlocDemo extends StatelessWidget { const LoginBlocDemo({super.key}); @override Widget build(BuildContext context) {
                  return BlocProvider(create: (_) => LoginBloc(), child: BlocBuilder<LoginBloc, LoginState>(builder: (context, state) {
                    final text = switch (state) { LoginInitial() => 'idle', LoginLoading() => 'loading', LoginSuccess(:final user) => 'Hi $user' };
                    return Scaffold(body: Center(child: Text(text)), floatingActionButton: FloatingActionButton(
                      onPressed: () => context.read<LoginBloc>().add(LoginSubmitted('dev@co.com')), child: const Icon(Icons.login))); })); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Keep states immutable and equatable.",
                "Business logic in widgets.",
            ),
            b(
                "BlocBuilder vs BlocListener",
                "Builder rebuilds UI; Listener handles side effects.",
                "BlocListener runs callbacks on state changes without rebuilding — navigation, snackbars.",
                "I show spinner in BlocBuilder and navigate in BlocListener when state becomes Success.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ListenerDemo()));
                class UiCubit extends Cubit<String> { UiCubit(): super('ready'); void done() => emit('done'); }
                class ListenerDemo extends StatelessWidget { const ListenerDemo({super.key}); @override Widget build(BuildContext context) {
                  return BlocProvider(create: (_) => UiCubit(), child: BlocListener<UiCubit, String>(listener: (c, s) { if (s == 'done') debugPrint('side effect'); },
                    child: BlocBuilder<UiCubit, String>(builder: (c, s) => Scaffold(body: Center(child: Text(s)),
                      floatingActionButton: FloatingActionButton(onPressed: () => c.read<UiCubit>().done(), child: const Icon(Icons.check)))))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "BlocConsumer combines both.",
                "Navigation inside build method.",
            ),
            b(
                "bloc_test package",
                "Blocs are tested by expecting emitted states.",
                "blocTest pumps events and verifies state sequence.",
                "I test LoginBloc by expect: [Loading, Success] after LoginSubmitted.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BlocTestUi()));
                class TickCubit extends Cubit<int> { TickCubit(): super(0); void tick() => emit(state + 1); }
                class BlocTestUi extends StatelessWidget { const BlocTestUi({super.key}); @override Widget build(BuildContext context) {
                  return BlocProvider(create: (_) => TickCubit(), child: BlocBuilder<TickCubit, int>(builder: (context, v) {
                    return Scaffold(body: Center(child: Text('Value $v')), floatingActionButton: FloatingActionButton(
                      onPressed: () => context.read<TickCubit>().tick(), child: const Icon(Icons.timer))); })); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use equatable for state comparison.",
                "Testing without closing blocs.",
            ),
        ],
        *q10(
            [
                ("Cubit vs Bloc?", "Cubit emits directly; Bloc maps events to states."),
                ("BlocProvider?", "DI for blocs into subtree."),
                ("BlocBuilder?", "Rebuilds on state changes."),
                ("BlocListener?", "Side effects without rebuild."),
                ("Immutable states?", "Predictable UI from state snapshots."),
                ("on<Event> handler?", "Registers event processor in bloc."),
                ("emit restrictions?", "Only inside bloc handlers."),
                ("bloc_test?", "Asserts emitted state sequences."),
                ("Equatable states?", "Value equality for state comparison."),
                ("When pick BLoC?", "Complex flows, analytics on events, strict separation."),
            ]
        ),
        [
            ("Bloc vs Cubit", f"{MASTERY}/lib/01_flutter_framework/intermediate/02_state_management_patterns/05_bloc_vs_cubit.dart"),
            ("Provider vs Bloc", f"{MASTERY}/lib/01_flutter_framework/intermediate/02_state_management_patterns/02_provider_vs_bloc.dart"),
        ],
        "**Task:** Login Cubit with loading/success/error states.\\n\\nFull solution: emit states on fake async login.",
    ),
    mk(
        19,
        "day_19_forms.md",
        "Forms",
        "3 — State Management",
        "day_18_bloc.md",
        "Forms, validation",
        "HTTP & Repository",
        "day_20_http_repository.md",
        [
            "Validate user input",
            "Manage TextEditingController lifecycle",
            "Show inline errors",
            "Submit only when form valid",
        ],
        [
            b(
                "Form and GlobalKey",
                "Form coordinates validation across fields.",
                "Form widget with GlobalKey<FormState> calls validate() and save() on all FormField descendants.",
                "I wrap inputs in Form, validate on submit, and read saved values from field onSaved callbacks.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SignupForm()));
                class SignupForm extends StatefulWidget { const SignupForm({super.key}); @override State<SignupForm> createState() => _SignupFormState(); }
                class _SignupFormState extends State<SignupForm> { final _key = GlobalKey<FormState>(); String _email = '';
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Signup')), body: Padding(padding: const EdgeInsets.all(16), child: Form(key: _key, child: Column(children: [
                    TextFormField(decoration: const InputDecoration(labelText: 'Email'), validator: (v) => v != null && v.contains('@') ? null : 'Invalid', onSaved: (v) => _email = v ?? ''),
                    ElevatedButton(onPressed: () { if (_key.currentState!.validate()) { _key.currentState!.save(); debugPrint(_email); } }, child: const Text('Submit')),
                  ])))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "AutovalidateMode.onUserInteraction for live feedback.",
                "Forgetting save() after validate().",
            ),
            b(
                "TextEditingController lifecycle",
                "Controllers must dispose to avoid leaks.",
                "Controllers hold text and selection; created in State, disposed in dispose.",
                "I create controllers in initState or field init, dispose in dispose — never share one controller across unrelated fields.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ControllerForm()));
                class ControllerForm extends StatefulWidget { const ControllerForm({super.key}); @override State<ControllerForm> createState() => _ControllerFormState(); }
                class _ControllerFormState extends State<ControllerForm> { final _name = TextEditingController();
                  @override void dispose() { _name.dispose(); super.dispose(); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Controller')), body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                    TextField(controller: _name, decoration: const InputDecoration(labelText: 'Name')),
                    Text('Preview: ${_name.text.isEmpty ? '...' : _name.text}'),
                  ]))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Listen to controller for live preview with addListener.",
                "Disposing controller still used by TextField.",
            ),
            b(
                "Inline validation UX",
                "Show errors near fields with InputDecoration.errorText.",
                "Validators return String error or null; errorText displays below field.",
                "I return concise messages — 'Enter a valid email' — and clear on correction.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: InlineErrors()));
                class InlineErrors extends StatefulWidget { const InlineErrors({super.key}); @override State<InlineErrors> createState() => _InlineErrorsState(); }
                class _InlineErrorsState extends State<InlineErrors> { String? _error; final _ctrl = TextEditingController();
                  @override void dispose() { _ctrl.dispose(); super.dispose(); }
                  void _validate() => setState(() => _error = _ctrl.text.length >= 8 ? null : 'Min 8 chars');
                  @override Widget build(BuildContext context) { return Scaffold(body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                    TextField(controller: _ctrl, decoration: InputDecoration(labelText: 'Password', errorText: _error), onChanged: (_) => _validate()),
                    ElevatedButton(onPressed: _validate, child: const Text('Check')),
                  ]))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use TextFormField validator for Form integration.",
                "Validating only on submit without inline hints.",
            ),
            b(
                "Submit gating",
                "Disable submit until form valid to prevent bad API calls.",
                "Combine validate() with loading flag during async submit.",
                "Button enabled when form valid and not loading; show progress on submit Future.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: GatedSubmit()));
                class GatedSubmit extends StatefulWidget { const GatedSubmit({super.key}); @override State<GatedSubmit> createState() => _GatedSubmitState(); }
                class _GatedSubmitState extends State<GatedSubmit> { final _key = GlobalKey<FormState>(); bool _loading = false;
                  Future<void> _submit() async { if (!_key.currentState!.validate()) return; setState(() => _loading = true); await Future<void>.delayed(const Duration(seconds: 1)); if (!mounted) return; setState(() => _loading = false); }
                  @override Widget build(BuildContext context) { return Scaffold(body: Form(key: _key, child: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                    TextFormField(decoration: const InputDecoration(labelText: 'Code'), validator: (v) => v == 'OK' ? null : 'Enter OK'),
                    const SizedBox(height: 12),
                    ElevatedButton(onPressed: _loading ? null : _submit, child: _loading ? const CircularProgressIndicator() : const Text('Send')),
                  ])))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Reset form with _key.currentState!.reset().",
                "Double submit from rapid taps without disabling button.",
            ),
        ],
        *q10(
            [
                ("FormState validate?", "Runs all field validators; returns bool."),
                ("GlobalKey FormState?", "Access validate/save from outside FormField."),
                ("TextEditingController?", "Mutable text + selection for TextField."),
                ("validator return?", "null valid; String error message if invalid."),
                ("onSaved callback?", "Called when save() runs after valid validate."),
                ("AutovalidateMode?", "When to run validators automatically."),
                ("InputDecoration.errorText?", "Inline error under field."),
                ("Why dispose controllers?", "Release listeners and memory."),
                ("Submit loading pattern?", "Disable button + show progress during Future."),
                ("Form vs individual validation?", "Form coordinates multi-field rules."),
            ]
        ),
        [
            ("Keyboard-aware layout", f"{MASTERY}/lib/13_part2_overflow/layout_styling/expert/01_layout_that_adapts_to_keyboard_appearance.dart"),
            ("TextField patterns", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/06_late_keyword_when_to_use_it.dart"),
        ],
        "**Task:** Email/password form with validation messages.\\n\\nFull solution: controllers, validate on submit, show errors.",
    ),
    mk(
        20,
        "day_20_http_repository.md",
        "HTTP & Repository",
        "4 — Data, Quality, Platform",
        "day_19_forms.md",
        "`ND-B`, `ND-A`, repository",
        "JSON Serialization",
        "day_21_json.md",
        [
            "Perform GET/POST with http/dio",
            "Handle status codes and timeouts",
            "Introduce repository abstraction",
            "Map DTOs to domain models",
        ],
        [
            b(
                "http package basics",
                "Networking interviews start with GET/POST and status codes.",
                "http.get returns Response with statusCode and body bytes. Check codes before parsing JSON.",
                "I wrap http calls in a client class, set timeouts, and map 4xx/5xx to domain errors.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: HttpStatusDemo()));
                class HttpStatusDemo extends StatefulWidget { const HttpStatusDemo({super.key}); @override State<HttpStatusDemo> createState() => _HttpStatusDemoState(); }
                class _HttpStatusDemoState extends State<HttpStatusDemo> { String _line = 'Tap fetch';
                  Future<void> _fetch() async { setState(() => _line = 'loading'); await Future<void>.delayed(const Duration(milliseconds: 300)); setState(() => _line = 'HTTP 200 OK'); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('HTTP')), body: Center(child: Text(_line)),
                    floatingActionButton: FloatingActionButton(onPressed: _fetch, child: const Icon(Icons.cloud))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use dio for interceptors and cancel tokens.",
                "Parsing JSON before checking statusCode.",
            ),
            b(
                "Repository abstraction",
                "Repositories hide data source from UI and enable testing.",
                "Repository interface returns domain models; impl may use http, cache, or mock.",
                "UI calls PostRepository.fetchPosts() — swap impl for tests without changing widgets.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RepoDemo()));
                abstract class PostRepo { Future<List<String>> titles(); }
                class FakePostRepo implements PostRepo { @override Future<List<String>> titles() async => ['First', 'Second']; }
                class RepoDemo extends StatefulWidget { const RepoDemo({super.key}); @override State<RepoDemo> createState() => _RepoDemoState(); }
                class _RepoDemoState extends State<RepoDemo> { final _repo = FakePostRepo(); late Future<List<String>> _future = _repo.titles();
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Repository')), body: FutureBuilder<List<String>>(
                    future: _future, builder: (_, snap) => ListView(children: (snap.data ?? []).map((t) => ListTile(title: Text(t))).toList())); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Return Either/Result types for errors.",
                "UI importing http directly.",
            ),
            b(
                "DTO to domain mapping",
                "API models differ from UI models — map explicitly.",
                "DTOs match JSON shape; domain models enforce invariants and UI-friendly types.",
                "I parse JSON to PostDto then map to Post with formatted date and validated title.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MapDemo()));
                class PostDto { PostDto(this.title); final String title; factory PostDto.fromJson(Map<String, dynamic> j) => PostDto(j['title'] as String); }
                class Post { Post(this.title); final String title; factory Post.fromDto(PostDto d) => Post(d.title.trim()); }
                class MapDemo extends StatelessWidget { const MapDemo({super.key}); @override Widget build(BuildContext context) {
                  final dto = PostDto.fromJson({'title': '  Hello  '}); final post = Post.fromDto(dto);
                  return Scaffold(appBar: AppBar(title: const Text('Mapping')), body: Center(child: Text(post.title))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Keep DTOs in data layer only.",
                "Leaking JSON field names into UI widgets.",
            ),
            b(
                "Timeouts and errors",
                "Production HTTP needs timeout and retry policy.",
                "ClientException and SocketException surface network failures; TimeoutException from duration limits.",
                "I catch exceptions in repository, map to user-friendly Failure, and log technical detail.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ErrorHttpDemo()));
                class ErrorHttpDemo extends StatefulWidget { const ErrorHttpDemo({super.key}); @override State<ErrorHttpDemo> createState() => _ErrorHttpDemoState(); }
                class _ErrorHttpDemoState extends State<ErrorHttpDemo> { String _msg = 'idle';
                  Future<void> _run() async { setState(() => _msg = 'loading'); try { await Future<void>.delayed(const Duration(milliseconds: 200)); throw Exception('timeout'); } catch (e) { setState(() => _msg = 'Network error'); } }
                  @override Widget build(BuildContext context) { return Scaffold(body: Center(child: Text(_msg)), floatingActionButton: FloatingActionButton(onPressed: _run, child: const Icon(Icons.refresh))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Exponential backoff for idempotent GETs.",
                "Showing raw exception string to users.",
            ),
        ],
        *q10(
            [
                ("http.get returns?", "Future<Response> with statusCode and body."),
                ("Repository purpose?", "Abstract data access from UI/tests."),
                ("DTO vs domain?", "DTO matches wire format; domain matches app rules."),
                ("Status 404 meaning?", "Resource not found — handle empty state."),
                ("Timeout why?", "Prevent hung UI waiting forever."),
                ("FutureBuilder with repo?", "Displays loading/data/error from Future."),
                ("dio advantage?", "Interceptors, cancel, multipart."),
                ("JSON decode?", "jsonDecode(response.body) after 200."),
                ("Where parse JSON?", "Data layer — not in build()."),
                ("Mock repo in tests?", "Inject fake returning fixed data."),
            ]
        ),
        [
            ("HTTP in Flutter", f"{MASTERY}/lib/13_part2_overflow/networking_data/beginner/01_http_requests_in_flutter.dart"),
            ("Repository pattern", f"{MASTERY}/lib/13_part2_overflow/networking_data/advanced/02_repository_pattern_for_data_fetching.dart"),
        ],
        "**Task:** Repository fetching posts from JSONPlaceholder.\\n\\nFull solution: ApiClient + PostRepository + FutureBuilder UI.",
    ),
    mk(
        21,
        "day_21_json.md",
        "JSON Serialization",
        "4 — Data, Quality, Platform",
        "day_20_http_repository.md",
        "`ND-B-Q02`, manual vs codegen",
        "Streams Deep Dive",
        "day_22_streams_deep.md",
        [
            "Parse JSON manually with fromJson",
            "Compare json_serializable/freezed",
            "Handle nullable fields safely",
            "Version API models",
        ],
        [
            b(
                "Manual fromJson/toJson",
                "Manual parsing shows interview fluency before codegen.",
                "factory Class.fromJson(Map<String,dynamic>) maps fields; toJson reverses for POST bodies.",
                "I parse defensively — cast types, handle null, default missing keys — before trusting data.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: JsonManual()));
                class User { User({required this.id, required this.name}); final int id; final String name;
                  factory User.fromJson(Map<String, dynamic> j) => User(id: j['id'] as int, name: j['name'] as String);
                  Map<String, dynamic> toJson() => {'id': id, 'name': name}; }
                class JsonManual extends StatelessWidget { const JsonManual({super.key}); @override Widget build(BuildContext context) {
                  final u = User.fromJson({'id': 1, 'name': 'Ada'}); return Scaffold(appBar: AppBar(title: Text(u.name)), body: Center(child: Text('id=${u.id}'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use json_serializable for large models.",
                "Assuming fields exist without null checks.",
            ),
            b(
                "json_serializable vs freezed",
                "Codegen reduces boilerplate and bugs at scale.",
                "json_serializable generates serialization; freezed adds immutability, copyWith, unions.",
                "Greenfield immutable models — freezed. Simple DTOs — json_serializable.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CodegenNote()));
                class CodegenNote extends StatelessWidget { const CodegenNote({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Codegen')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Run build_runner to generate *.g.dart and *.freezed.dart files for API models.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Run build_runner watch in CI for drift.",
                "Editing generated files by hand.",
            ),
            b(
                "Nullable JSON fields",
                "APIs evolve — nullable fields prevent crashes.",
                "Use ? types and JsonKey defaults; distinguish missing vs explicit null.",
                "If 'avatar' absent I leave null; if present but wrong type I catch in try/catch and log.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: NullableJson()));
                class Profile { Profile({this.avatarUrl}); final String? avatarUrl;
                  factory Profile.fromJson(Map<String, dynamic> j) => Profile(avatarUrl: j['avatar'] as String?); }
                class NullableJson extends StatelessWidget { const NullableJson({super.key}); @override Widget build(BuildContext context) {
                  final p = Profile.fromJson({}); return Scaffold(body: Center(child: Text(p.avatarUrl ?? 'No avatar'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "JsonKey(name:) maps snake_case API fields.",
                "Casting null to non-nullable type.",
            ),
            b(
                "API model versioning",
                "Version migrations prevent breaking old app installs.",
                "Additive changes safe; renames need @JsonKey or custom converters.",
                "I version DTOs and feature-flag parsing of new fields until backend rollout completes.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: VersionJson()));
                class ApiV2 { ApiV2({required this.title, this.subtitle}); final String title; final String? subtitle;
                  factory ApiV2.fromJson(Map<String, dynamic> j) => ApiV2(title: j['title'] as String, subtitle: j['subtitle'] as String?); }
                class VersionJson extends StatelessWidget { const VersionJson({super.key}); @override Widget build(BuildContext context) {
                  final m = ApiV2.fromJson({'title': 'News', 'subtitle': 'v2 field'}); return Scaffold(body: Text('${m.title} — ${m.subtitle}')); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Custom JsonConverter for DateTime ISO strings.",
                "Breaking rename without migration plan.",
            ),
        ],
        *q10(
            [
                ("fromJson factory?", "Parses Map to typed instance."),
                ("toJson purpose?", "Serialize for requests/cache."),
                ("jsonDecode input?", "UTF-8 JSON string to Map/List."),
                ("freezed benefit?", "Immutable data + union types + copyWith."),
                ("build_runner?", "Codegen tool generating *.g.dart files."),
                ("JsonKey annotation?", "Rename or default JSON fields."),
                ("Nullable cast?", "as String? allows null values."),
                ("Runtime type error?", "Bad JSON shape throws on cast."),
                ("Union types?", "freezed sealed classes for API variants."),
                ("Manual vs codegen?", "Manual for tiny models; codegen for scale."),
            ]
        ),
        [
            ("Manual vs codegen", f"{MASTERY}/lib/13_part2_overflow/networking_data/beginner/02_json_serialization_manual_vs_code_generated.dart"),
            ("Debug JSON errors", f"{MASTERY}/lib/13_part2_overflow/networking_data/beginner/03_debugging_json_deserialization_errors.dart"),
        ],
        "**Task:** Parse a JSON object with id and title fields into Post class.\\n\\nFull solution: factory Post.fromJson with null checks.",
    ),
    mk(
        22,
        "day_22_streams_deep.md",
        "Streams Deep Dive",
        "4 — Data, Quality, Platform",
        "day_21_json.md",
        "`DF-I-Q07`, `DF-I-Q08`",
        "Local Storage",
        "day_23_local_storage.md",
        [
            "Build streams with StreamController",
            "Compare broadcast vs single-subscription",
            "Use StreamBuilder in UI",
            "Cancel subscriptions properly",
        ],
        [
            b(
                "StreamController",
                "Controllers bridge imperative events to Stream API.",
                "StreamController.broadcast allows multiple listeners; single-subscription for one consumer.",
                "Search debounce uses controller.add from TextField onChanged.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: StreamCtrlDemo()));
                class StreamCtrlDemo extends StatefulWidget { const StreamCtrlDemo({super.key}); @override State<StreamCtrlDemo> createState() => _StreamCtrlDemoState(); }
                class _StreamCtrlDemoState extends State<StreamCtrlDemo> { final _ctrl = StreamController<int>(); @override void dispose() { _ctrl.close(); super.dispose(); }
                  @override Widget build(BuildContext context) { return Scaffold(body: StreamBuilder<int>(stream: _ctrl.stream, builder: (_, s) => Center(child: Text('${s.data ?? 0}')),
                    floatingActionButton: FloatingActionButton(onPressed: () => _ctrl.add(DateTime.now().second), child: const Icon(Icons.bolt))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Always close controllers.",
                "Adding events after close.",
            ),
            b(
                "Broadcast vs single-subscription",
                "Wrong choice causes runtime 'already listened' errors.",
                "Single-subscription streams allow one listener; broadcast supports many.",
                "Firebase auth user changes often broadcast; file IO single listener.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BroadcastDemo()));
                class BroadcastDemo extends StatelessWidget { const BroadcastDemo({super.key}); @override Widget build(BuildContext context) {
                  final stream = Stream<int>.periodic(const Duration(seconds: 1), (i) => i).asBroadcastStream().take(3);
                  return Scaffold(body: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                    StreamBuilder<int>(stream: stream, builder: (_, s) => Text('A: ${s.data}')),
                    StreamBuilder<int>(stream: stream, builder: (_, s) => Text('B: ${s.data}')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "asBroadcastStream() converts single to multi.",
                "Two StreamBuilders on single-subscription stream.",
            ),
            b(
                "StreamBuilder in UI",
                "StreamBuilder handles connectionState and data snapshots.",
                "AsyncSnapshot has waiting, active, done states with data/error.",
                "I show progress on waiting, error UI on error, list on data.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: StreamBuilderDemo()));
                class StreamBuilderDemo extends StatelessWidget { const StreamBuilderDemo({super.key}); @override Widget build(BuildContext context) {
                  final ticks = Stream<int>.periodic(const Duration(milliseconds: 500), (i) => i).take(10);
                  return Scaffold(appBar: AppBar(title: const Text('StreamBuilder')), body: StreamBuilder<int>(
                    stream: ticks, builder: (_, snap) { if (snap.connectionState == ConnectionState.waiting) return const CircularProgressIndicator(); return Center(child: Text('Tick ${snap.data}')); })); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "initialData avoids null flash.",
                "Creating new Stream inside build every frame.",
            ),
            b(
                "Subscription cancel",
                "Leaked subscriptions drain battery and cause setState after dispose.",
                "StreamSubscription.cancel in dispose stops events.",
                "I store subscription from listen() and cancel in dispose; StreamBuilder auto-cancels.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SubCancelDemo()));
                class SubCancelDemo extends StatefulWidget { const SubCancelDemo({super.key}); @override State<SubCancelDemo> createState() => _SubCancelDemoState(); }
                class _SubCancelDemoState extends State<SubCancelDemo> { StreamSubscription<int>? _sub; String _v = '0'; @override void initState() {
                  super.initState(); _sub = Stream<int>.periodic(const Duration(seconds: 1), (i) => i).listen((v) { if (mounted) setState(() => _v = '$v'); }); }
                  @override void dispose() { _sub?.cancel(); super.dispose(); }
                  @override Widget build(BuildContext context) { return Scaffold(body: Center(child: Text('Count $_v'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use ref.listen in Riverpod for similar cleanup.",
                "listen in build without cancel.",
            ),
        ],
        *q10(
            [
                ("StreamController?", "Creates controllable Stream sink/source."),
                ("broadcast stream?", "Multiple listeners allowed."),
                ("single-subscription?", "One listener — second listen throws."),
                ("StreamBuilder?", "Widget rebuilding from AsyncSnapshot."),
                ("AsyncSnapshot.connectionState?", "waiting, active, done lifecycle."),
                ("When close controller?", "dispose — prevents leaks."),
                ("Stream.periodic?", "Timed event source for demos/tickers."),
                ("debounce pattern?", "Transform events delaying emit until pause."),
                ("RxDart?", "Rich stream operators for Flutter."),
                ("Stream vs Future?", "Multiple async events vs single result."),
            ]
        ),
        [
            ("StreamController", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/07_streamcontroller_how_to_use_it.dart"),
            ("Broadcast vs single", f"{MASTERY}/lib/02_dart_fundamentals/intermediate/02_oop_and_apis/08_broadcast_vs_single_subscription_streams.dart"),
        ],
        "**Task:** Search field debounced into stream of queries.\\n\\nFull solution: StreamController + debounce transformer pattern.",
    ),
    mk(
        23,
        "day_23_local_storage.md",
        "Local Storage",
        "4 — Data, Quality, Platform",
        "day_22_streams_deep.md",
        "`LST-`, prefs vs SQL",
        "Testing",
        "day_24_testing.md",
        [
            "Pick SharedPreferences vs sqflite/hive",
            "Persist simple settings",
            "Encrypt sensitive local data conceptually",
            "Migrate schema safely",
        ],
        [
            b(
                "SharedPreferences use cases",
                "Key-value store for flags and small strings.",
                "SharedPreferences persists bool/int/double/String/List<String> on device.",
                "Theme toggle, onboarding done flag, last username — not large datasets.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PrefsDemo()));
                class PrefsDemo extends StatefulWidget { const PrefsDemo({super.key}); @override State<PrefsDemo> createState() => _PrefsDemoState(); }
                class _PrefsDemoState extends State<PrefsDemo> { final Map<String, Object> _mem = {}; bool _dark = false;
                  Future<void> _toggle() async { setState(() => _dark = !_dark); _mem['dark'] = _dark; }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: Text(_dark ? 'Dark' : 'Light')), body: Center(
                    child: Switch(value: _dark, onChanged: (_) => _toggle())); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Real prefs via shared_preferences plugin.",
                "Storing large JSON blobs in prefs.",
            ),
            b(
                "sqflite vs hive",
                "Structured local data needs DB or box storage.",
                "sqflite is relational SQL on mobile; hive is key-value/object NoSQL boxes.",
                "Relational queries and migrations — sqflite. Fast object cache — hive.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: StoragePick()));
                class StoragePick extends StatelessWidget { const StoragePick({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Pick storage')), body: ListView(children: const [
                    ListTile(title: Text('SharedPreferences'), subtitle: Text('Settings flags')),
                    ListTile(title: Text('sqflite'), subtitle: Text('Relational offline data')),
                    ListTile(title: Text('hive'), subtitle: Text('Fast object boxes')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Encrypt hive boxes for sensitive tokens.",
                "Hive without code generation for complex models.",
            ),
            b(
                "Sensitive data handling",
                "Local secrets need platform keystore + encryption.",
                "Never store refresh tokens plain in prefs; use flutter_secure_storage.",
                "I store OAuth refresh tokens in secure storage and keep only non-sensitive prefs in SharedPreferences.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SecureNote()));
                class SecureNote extends StatelessWidget { const SecureNote({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Security')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Use flutter_secure_storage for tokens; encrypt DB at rest for PII.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Biometric lock for opening secure storage.",
                "Logging persisted tokens in debug prints.",
            ),
            b(
                "Schema migration",
                "App updates must migrate DB without data loss.",
                "sqflite onUpgrade runs DDL when version bumps.",
                "I increment databaseVersion and ALTER TABLE or recreate with copy in onUpgrade.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MigrateNote()));
                class MigrateNote extends StatelessWidget { const MigrateNote({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Migration')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'openDatabase version: 2 → onUpgrade adds column with DEFAULT values.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Backup before destructive migration.",
                "Deleting user data on every app update.",
            ),
        ],
        *q10(
            [
                ("SharedPreferences best for?", "Small primitives and strings — settings."),
                ("sqflite best for?", "Relational queries and larger structured data."),
                ("hive best for?", "Fast local object persistence."),
                ("flutter_secure_storage?", "Keychain/Keystore backed secrets."),
                ("onUpgrade callback?", "Runs when DB version increases."),
                ("Migration strategy?", "Additive columns safe; renames need copy."),
                ("Offline-first?", "Local cache + sync when online."),
                ("prefs async?", "getInstance returns Future — load before UI."),
                ("Where cache API JSON?", "Repository layer with TTL policy."),
                ("Clear cache when?", "Logout or schema breaking change."),
            ]
        ),
        [
            ("SharedPreferences", f"{MASTERY}/lib/13_part2_overflow/local_storage/beginner/01_shared_preferences_best_uses.dart"),
            ("sqflite vs hive", f"{MASTERY}/lib/13_part2_overflow/local_storage/beginner/02_sqflite_vs_hive.dart"),
        ],
        "**Task:** Save theme toggle to SharedPreferences.\\n\\nFull solution: load on startup, persist on change.",
    ),
    mk(
        24,
        "day_24_testing.md",
        "Testing",
        "4 — Data, Quality, Platform",
        "day_23_local_storage.md",
        "`TS-`, unit/widget/integration",
        "Debugging",
        "day_25_debugging.md",
        [
            "Write unit tests for pure Dart",
            "Widget test with pump/pumpAndSettle",
            "Mock dependencies",
            "Choose integration test scope",
        ],
        [
            b(
                "Unit vs widget vs integration",
                "Test pyramid reduces flake and speeds CI.",
                "Unit tests pure Dart logic; widget tests pump widgets; integration tests drive full app on device.",
                "Most tests unit+widget; few integration for critical flows.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TestPyramid()));
                int formatPrice(int cents) => String.fromCharCode(36) + (cents / 100).toStringAsFixed(2);
                class TestPyramid extends StatelessWidget { const TestPyramid({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: Text(formatPrice(1999))), body: const Center(child: Text('Test pyramid'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Name tests by behavior not implementation.",
                "100% integration coverage — slow CI.",
            ),
            b(
                "WidgetTester pump",
                "pumpWidget builds tree; pumpAndSettle waits for animations.",
                "Widget tests use testWidgets and finders like find.text and find.byType.",
                "I pumpWidget under test, tap buttons with tester.tap, then expect(find.text('Done'), findsOneWidget).",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TapCounter()));
                class TapCounter extends StatefulWidget { const TapCounter({super.key}); @override State<TapCounter> createState() => _TapCounterState(); }
                class _TapCounterState extends State<TapCounter> { int c = 0; @override Widget build(BuildContext context) {
                  return Scaffold(body: Text('Count $c'), floatingActionButton: FloatingActionButton(onPressed: () => setState(() => c++), child: const Icon(Icons.add))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use Key for stable finders.",
                "Missing pump after setState in tests.",
            ),
            b(
                "Mock dependencies",
                "Tests inject fakes instead of real HTTP/DB.",
                "mockito or manual fakes implement repository interfaces.",
                "I pass FakePostRepo returning fixed list — verify UI without network.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MockUi()));
                class MockUi extends StatelessWidget { const MockUi({super.key}); @override Widget build(BuildContext context) {
                  const fakePosts = ['A', 'B']; return Scaffold(body: ListView(children: fakePosts.map((p) => ListTile(title: Text(p))).toList())); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Override providers/blocs in tests.",
                "Hitting production API in unit tests.",
            ),
            b(
                "Integration scope",
                "Integration tests validate end-to-end on device/emulator.",
                "integration_test drives real plugins and navigation stacks.",
                "Login→home smoke test on CI emulator catches plugin wiring bugs.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: IntegrationScope()));
                class IntegrationScope extends StatelessWidget { const IntegrationScope({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('E2E scope')), body: const Center(child: Text('Critical paths only in integration tests'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Patrol/ integration_test for multi-step flows.",
                "Duplicating every widget test as integration.",
            ),
        ],
        *q10(
            [
                ("Unit test target?", "Pure functions and classes without Flutter binding."),
                ("testWidgets?", "Widget test entry with WidgetTester."),
                ("find.text?", "Finder matching Text widget data."),
                ("pump vs pumpAndSettle?", "Single frame vs idle animations."),
                ("Mock repository why?", "Isolate UI from IO in tests."),
                ("golden tests?", "Compare rendered pixels to baseline."),
                ("Coverage goal?", "High on domain logic; pragmatic on UI."),
                ("CI flutter test?", "Runs unit+widget headless."),
                ("Integration driver?", "integration_test + device/emulator."),
                ("Flaky test fix?", "pumpAndSettle, fake async, remove timers."),
            ]
        ),
        [
            ("Test types", f"{MASTERY}/lib/13_part2_overflow/testing/beginner/01_unit_vs_widget_vs_integration_tests.dart"),
            ("WidgetTester pump", f"{MASTERY}/lib/13_part2_overflow/testing/beginner/02_using_widgettester_in_a_widget_test.dart"),
        ],
        "**Task:** Unit test `formatPrice(cents)` and widget test button tap.\\n\\nFull solution: expect formatting; find.byType + tap.",
    ),
    mk(
        25,
        "day_25_debugging.md",
        "Debugging",
        "4 — Data, Quality, Platform",
        "day_24_testing.md",
        "`ED-`, DevTools, breakpoints",
        "Performance",
        "day_26_performance.md",
        [
            "Use debugPrint and logging levels",
            "Profile with Flutter DevTools",
            "Read stack traces",
            "Reproduce release-only bugs",
        ],
        [
            b(
                "debugPrint and logging",
                "Structured logs speed production triage.",
                "debugPrint throttles long output; log levels separate noise from errors.",
                "I use logger package with tags per feature and disable verbose logs in release.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LogDemo()));
                class LogDemo extends StatelessWidget { const LogDemo({super.key}); @override Widget build(BuildContext context) {
                  assert(() { debugPrint('[LogDemo] built'); return true; }());
                  return Scaffold(appBar: AppBar(title: const Text('Logging')), body: const Center(child: Text('Check console for debugPrint'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Never log PII or tokens.",
                "print() flooding release builds.",
            ),
            b(
                "Flutter DevTools",
                "Timeline and memory views find jank and leaks.",
                "DevTools connects to running app — CPU profiler, memory, network.",
                "I reproduce jank, open Performance tab, look for long Build/Layout events.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: DevToolsHint()));
                class DevToolsHint extends StatelessWidget { const DevToolsHint({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('DevTools')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Run app in profile mode; open DevTools timeline during scroll.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Profile mode reflects release performance.",
                "Debugging only in debug mode habits.",
            ),
            b(
                "Reading stack traces",
                "First app frame in trace points to bug origin.",
                "Async gaps make traces harder — look for Caused by and first project frame.",
                "I scroll to first line in lib/ excluding framework noise.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: StackDemo()));
                void crashHelper() => throw StateError('demo failure');
                class StackDemo extends StatelessWidget { const StackDemo({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(body: Center(child: ElevatedButton(onPressed: crashHelper, child: const Text('Trigger error')))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use FlutterError.onError for global capture.",
                "Ignoring async error handlers.",
            ),
            b(
                "Release-only bugs",
                "assert and kDebugMode hide issues until production.",
                "Profile/release strip asserts; timing differs from debug.",
                "I test release builds on device before ship; use Sentry/Firebase Crashlytics.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ReleaseNote()));
                class ReleaseNote extends StatelessWidget { const ReleaseNote({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Release bugs')), body: const Text('Test flutter run --release for timing and tree shaking.')); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Enable obfuscation mapping upload for crashes.",
                "Assuming debug behavior equals release.",
            ),
        ],
        *q10(
            [
                ("debugPrint vs print?", "debugPrint throttles; safer for large logs."),
                ("DevTools timeline?", "Shows frame build/layout/paint costs."),
                ("Profile mode?", "Performance closer to release with some debug."),
                ("Breakpoint debugging?", "Pause inspect variables in IDE."),
                ("FlutterError.onError?", "Global hook reporting to Crashlytics."),
                ("Red screen of death?", "Debug overlay showing exception."),
                ("Common setState error?", "setState after dispose — guard mounted."),
                ("Inspect widget tree?", "Flutter Inspector selects widgets visually."),
                ("Memory leaks tool?", "DevTools memory tab retain paths."),
                ("Symbolication?", "Map obfuscated stack to source in Crashlytics."),
            ]
        ),
        [
            ("Exception handling", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/05_exception_handling_in_dart_try_catch.dart"),
            ("Overflow examples", f"{MASTERY}/lib/13_part2_overflow/part2_examples.dart"),
        ],
        "**Task:** Diagnose setState-after-dispose; fix with mounted check.\\n\\nFull solution: if (!mounted) return before setState.",
    ),
    mk(
        26,
        "day_26_performance.md",
        "Performance",
        "4 — Data, Quality, Platform",
        "day_25_debugging.md",
        "`FF-I3`, jank, rebuilds",
        "Rendering Pipeline",
        "day_27_rendering.md",
        [
            "Profile frame times in DevTools",
            "Use const constructors",
            "Prefer ListView.builder for long lists",
            "Cache images and heavy layouts",
        ],
        [
            b(
                "Frame budget and jank",
                "60fps means ~16ms per frame on UI isolate.",
                "Jank is missed frames from expensive build/layout/paint on UI thread.",
                "I profile before optimizing — DevTools shows whether Build or Raster dominates.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FrameBudgetUi()));
                class FrameBudgetUi extends StatelessWidget { const FrameBudgetUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('16ms budget')), body: ListView.builder(itemCount: 100,
                    itemBuilder: (_, i) => ListTile(title: Text('Optimized row $i'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Profile in profile mode not debug.",
                "Optimizing without measuring.",
            ),
            b(
                "const constructors",
                "const widgets skip rebuild work when parent rebuilds.",
                "Canonical const instances are compile-time constants reused across rebuilds.",
                "I const Text, SizedBox, Padding when values fixed — reduces element update cost.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ConstDemo()));
                class ConstDemo extends StatelessWidget { const ConstDemo({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('const')), body: Column(children: const [
                    Text('Static label'), SizedBox(height: 8), Icon(Icons.check),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "const constructor requires all fields const.",
                "Removing const for no reason.",
            ),
            b(
                "ListView.builder for long lists",
                "Eager children allocate memory and layout cost.",
                "Builder creates visible children only — O(visible) not O(n).",
                "Feeds with hundreds of items use builder with itemExtent when row height fixed.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BuilderPerf()));
                class BuilderPerf extends StatelessWidget { const BuilderPerf({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(body: ListView.builder(itemExtent: 56, itemCount: 1000, itemBuilder: (_, i) => ListTile(title: Text('Item $i')))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "itemExtent skips layout measurement.",
                "Column with 1000 children.",
            ),
            b(
                "Image cache and RepaintBoundary",
                "Images and repaints dominate GPU work.",
                "cacheWidth/cacheHeight decode smaller bitmaps; RepaintBoundary isolates repaint.",
                "I set memCacheWidth on NetworkImage and wrap animated subtrees in RepaintBoundary.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RepaintDemo()));
                class RepaintDemo extends StatefulWidget { const RepaintDemo({super.key}); @override State<RepaintDemo> createState() => _RepaintDemoState(); }
                class _RepaintDemoState extends State<RepaintDemo> { int _t = 0; @override Widget build(BuildContext context) {
                  return Scaffold(body: RepaintBoundary(child: Center(child: Text('Tick $_t'))),
                    floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _t++), child: const Icon(Icons.refresh))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use cached_network_image for disk+mem cache.",
                "Huge full-res images in list tiles.",
            ),
        ],
        *q10(
            [
                ("Frame budget ms?", "~16ms for 60fps on UI thread."),
                ("ListView.builder why?", "Lazy build — constant visible work."),
                ("const widget benefit?", "Skipped rebuild when configuration unchanged."),
                ("RepaintBoundary?", "Isolates repaint to subtree."),
                ("cacheWidth on Image?", "Decodes smaller resolution saving memory."),
                ("DevTools Performance?", "Shows frame chart and timeline tracks."),
                ("What causes jank?", "Long sync work on UI isolate during frame."),
                ("ShrinkWrap cost?", "Layouts all children — expensive."),
                ("Opacity vs AnimatedOpacity perf?", "AnimatedOpacity cheaper than Opacity animating."),
                ("Profile before optimize?", "Measure — avoid premature micro-opts."),
            ]
        ),
        [
            ("ListView.builder perf", f"{MASTERY}/lib/01_flutter_framework/intermediate/03_performance/02_listview_builder_vs_listview.dart"),
            ("const performance", f"{MASTERY}/lib/01_flutter_framework/intermediate/03_performance/03_const_and_performance.dart"),
        ],
        "**Task:** Replace Column of 500 children with builder list.\\n\\nFull solution: measure before/after frame chart verbally.",
    ),
    mk(
        27,
        "day_27_rendering.md",
        "Rendering Pipeline",
        "4 — Data, Quality, Platform",
        "day_26_performance.md",
        "`FF-I1`, three trees",
        "Platform Channels",
        "day_28_platform_channels.md",
        [
            "Explain widget/element/render trees",
            "Describe layout vs paint vs compositing",
            "Know when rebuild skips render",
            "Relate to RepaintBoundary",
        ],
        [
            b(
                "Three trees recap",
                "Rendering questions tie widgets to GPU frames.",
                "Widget tree configures; Element tree mounts; RenderObject tree layouts and paints.",
                "setState marks element dirty → build → update render object if needed → layout → paint → composite.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RenderTrees()));
                class RenderTrees extends StatelessWidget { const RenderTrees({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Render pipeline')), body: const ListTile(title: Text('Widget→Element→RenderObject'), subtitle: Text('Layout then paint'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Refer to official rendering pipeline docs.",
                "Confusing rebuild with repaint always.",
            ),
            b(
                "Layout vs paint vs compositing",
                "Each phase has distinct cost profile.",
                "Layout measures positions; paint records display lists; compositing layers GPU-upload.",
                "Expensive paint (shadows, clips) costs more than simple layout changes.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PhaseDemo()));
                class PhaseDemo extends StatelessWidget { const PhaseDemo({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(body: CustomPaint(painter: _DemoPainter(), child: const SizedBox(height: 120, width: double.infinity))); }}
                class _DemoPainter extends CustomPainter { @override void paint(Canvas c, Size s) { c.drawRect(Rect.fromLTWH(0, 0, s.width, s.height), Paint()..color = const Color(0x334FC3F7)); }
                  @override bool shouldRepaint(covariant CustomPainter old) => false; }
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "ClipRRect triggers saveLayer — costly.",
                "Unnecessary saveLayer on static UI.",
            ),
            b(
                "When rebuild skips layout",
                "Same RenderObject can update without relayout.",
                "If size/constraints unchanged, render object may repaint only or skip entirely.",
                "Changing Text data may relayout; changing Color may repaint only.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SkipLayout()));
                class SkipLayout extends StatefulWidget { const SkipLayout({super.key}); @override State<SkipLayout> createState() => _SkipLayoutState(); }
                class _SkipLayoutState extends State<SkipLayout> { Color _c = Colors.blue; @override Widget build(BuildContext context) {
                  return Scaffold(body: Center(child: Container(width: 100, height: 100, color: _c)),
                    floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _c = _c == Colors.blue ? Colors.orange : Colors.blue), child: const Icon(Icons.palette))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use Performance overlay to see raster time.",
                "Assuming every setState relayouts entire tree.",
            ),
            b(
                "RepaintBoundary and layers",
                "Layers trade memory for isolated repaints.",
                "RepaintBoundary promotes subtree to separate layer — useful for animations.",
                "I wrap ticking clock in RepaintBoundary so full screen doesn’t repaint each second.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LayerDemo()));
                class LayerDemo extends StatefulWidget { const LayerDemo({super.key}); @override State<LayerDemo> createState() => _LayerDemoState(); }
                class _LayerDemoState extends State<LayerDemo> { int _s = 0; @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Layers')), body: Stack(children: [
                    const Center(child: Text('Static background')),
                    RepaintBoundary(child: Positioned(top: 100, child: Text('Updates $_s'))),
                  ]), floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _s++), child: const Icon(Icons.timer))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Too many layers increase memory.",
                "RepaintBoundary everywhere without profiling.",
            ),
        ],
        *q10(
            [
                ("Layout phase?", "Compute sizes/positions top-down/bottom-up."),
                ("Paint phase?", "Record drawing commands to display list."),
                ("Compositing?", "GPU combines layers into frame."),
                ("Element dirty?", "Marks need rebuild after setState."),
                ("RenderObject.markNeedsPaint?", "Schedules repaint without relayout."),
                ("Pipeline order?", "Build → Layout → Paint → Composite."),
                ("Opacity saveLayer?", "Can trigger expensive offscreen buffer."),
                ("Debug paint flags?", "debugPaintLayerBordersEnabled visualizes layers."),
                ("ShaderMask cost?", "Custom shaders add GPU work."),
                ("RepaintBoundary when?", "Frequently repainting subtree isolated from static UI."),
            ]
        ),
        [
            ("Three trees", f"{MASTERY}/lib/01_flutter_framework/intermediate/01_widget_element_render_tree/01_three_trees_widget_element_render.dart"),
            ("CustomPaint render", f"{MASTERY}/lib/01_flutter_framework/intermediate/04_custom_widgets_painters/02_custompaint_basics.dart"),
        ],
        "**Task:** Explain what happens when setState runs on a leaf Text.\\n\\nFull solution: element marks dirty, build may reuse render object.",
    ),
    mk(
        28,
        "day_28_platform_channels.md",
        "Platform Channels",
        "4 — Data, Quality, Platform",
        "day_27_rendering.md",
        "`NF-FNI`, MethodChannel",
        "Firebase Core",
        "day_29_firebase_core.md",
        [
            "Call native code via MethodChannel",
            "Compare platform channels vs FFI",
            "Handle async platform replies",
            "Structure plugin federated modules",
        ],
        [
            b(
                "MethodChannel basics",
                "Platform channels call native code from Dart.",
                "MethodChannel sends async method name + args; host platform handles on native side.",
                "I define channel name constant shared with Kotlin/Swift handler.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ChannelDemo()));
                class ChannelDemo extends StatefulWidget { const ChannelDemo({super.key}); @override State<ChannelDemo> createState() => _ChannelDemoState(); }
                class _ChannelDemoState extends State<ChannelDemo> { static const _ch = MethodChannel('demo/battery'); String _level = '?';
                  Future<void> _read() async { try { final r = await _ch.invokeMethod<int>('getLevel'); setState(() => _level = '$r%'); } catch (_) { setState(() => _level = 'n/a'); } }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('MethodChannel')), body: Center(child: Text('Battery $_level')),
                    floatingActionButton: FloatingActionButton(onPressed: _read, child: const Icon(Icons.battery_std))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Handle MissingPluginException in tests.",
                "Blocking UI thread on native side.",
            ),
            b(
                "Platform channels vs FFI",
                "FFI calls C directly; channels message-pass to host.",
                "Channels good for OS APIs; FFI for C/C++ libs and performance-critical compute.",
                "Battery level — channel; image processing C lib — FFI.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FfiCompare()));
                class FfiCompare extends StatelessWidget { const FfiCompare({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Channel vs FFI')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'MethodChannel: Kotlin/Swift handlers. FFI: dart:ffi to native .so/.dylib.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "dart:ffi requires native build per ABI.",
                "FFI for simple SharedPreferences read.",
            ),
            b(
                "Async platform replies",
                "invokeMethod returns Future — never block UI.",
                "Native handler completes result on platform thread; Dart resumes on isolate.",
                "I show loading while awaiting channel; catch PlatformException for denied permissions.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: AsyncChannel()));
                class AsyncChannel extends StatefulWidget { const AsyncChannel({super.key}); @override State<AsyncChannel> createState() => _AsyncChannelState(); }
                class _AsyncChannelState extends State<AsyncChannel> { String _status = 'idle';
                  Future<void> _call() async { setState(() => _status = 'calling'); await Future<void>.delayed(const Duration(milliseconds: 400)); setState(() => _status = 'ok'); }
                  @override Widget build(BuildContext context) { return Scaffold(body: Center(child: Text(_status)), floatingActionButton: FloatingActionButton(onPressed: _call, child: const Icon(Icons.call))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use BasicMessageChannel for binary data.",
                "Ignoring PlatformException codes.",
            ),
            b(
                "Federated plugins",
                "Plugins split API and platform implementations.",
                "Plugin interface in app-facing package; android/ios implementations federated.",
                "Adding custom MethodChannel in app vs publishing federated plugin — trade maintenance vs reuse.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PluginArch()));
                class PluginArch extends StatelessWidget { const PluginArch({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Plugin structure')), body: const ListTile(title: Text('app → plugin_platform_interface → android/ios impl'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Pigeon generates typed channel code.",
                "Copy-pasting channel names mismatching native.",
            ),
        ],
        *q10(
            [
                ("MethodChannel?", "Named channel invoking methods on native code."),
                ("invokeMethod returns?", "Future with result or PlatformException."),
                ("BasicMessageChannel?", "Codec-based binary/message passing."),
                ("EventChannel?", "Native stream to Flutter Stream."),
                ("FFI use when?", "Direct C interop performance/library reuse."),
                ("PlatformException?", "Structured error from native handler."),
                ("Main thread rule?", "Heavy native work off UI thread on both sides."),
                ("Pigeon?", "Codegen for type-safe platform channels."),
                ("Federated plugin?", "Split cross-platform plugin implementation."),
                ("Test channel?", "MockMethodCallHandler in widget tests."),
            ]
        ),
        [
            ("Platform channels in plugins", f"{MASTERY}/lib/09_native_features/advanced/flutter_native_integration/02_platform_channels_inside_the_plugin.dart"),
            ("MethodChannel vs FFI", f"{MASTERY}/lib/01_flutter_framework/expert/07_platform_channels_ffi/01_methodchannel_vs_ffi_performance_flexibility_saf.dart"),
        ],
        "**Task:** Stub MethodChannel returning fake battery level.\\n\\nFull solution: const channel name, invokeMethod in FutureBuilder.",
    ),
    mk(
        29,
        "day_29_firebase_core.md",
        "Firebase Core",
        "5 — Backends & Integrations",
        "day_28_platform_channels.md",
        "`FB-B1`, Auth Firestore",
        "Firebase Advanced",
        "day_30_firebase_advanced.md",
        [
            "Initialize Firebase in Flutter",
            "Outline Auth/Firestore/FCM roles",
            "Explain security rules basics",
            "Compare offline persistence",
        ],
        [
            b(
                "Firebase.initializeApp",
                "Firebase requires initialization before use.",
                "DefaultFirebaseOptions from flutterfire configure supplies platform keys.",
                "I call WidgetsFlutterBinding.ensureInitialized then Firebase.initializeApp in main before runApp.",
                """
                import 'package:flutter/material.dart';
                
                void main() async { WidgetsFlutterBinding.ensureInitialized(); runApp(const MaterialApp(home: FirebaseInitUi())); }
                class FirebaseInitUi extends StatelessWidget { const FirebaseInitUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Firebase init')), body: const Center(child: Text('await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform)'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use FlutterFire CLI for config files.",
                "Using Firebase before initializeApp completes.",
            ),
            b(
                "Auth, Firestore, FCM roles",
                "Firebase is a suite — interviews ask which product when.",
                "Auth — identity; Firestore — document DB; FCM — push; Storage — blobs; Analytics — events.",
                "Login uses Auth UID as Firestore doc key; FCM token stored on user profile for pushes.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FirebaseSuite()));
                class FirebaseSuite extends StatelessWidget { const FirebaseSuite({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Firebase suite')), body: ListView(children: const [
                    ListTile(title: Text('Auth'), subtitle: Text('User identity')), ListTile(title: Text('Firestore'), subtitle: Text('NoSQL sync')),
                    ListTile(title: Text('FCM'), subtitle: Text('Push notifications')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Match product to data model — not everything in Firestore.",
                "Storing secrets in Firestore client-side.",
            ),
            b(
                "Security rules basics",
                "Client SDK is untrusted — rules enforce access.",
                "Firestore rules match path and auth.uid; deny by default.",
                "Users read/write only /users/{uid} where request.auth.uid == uid.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RulesUi()));
                class RulesUi extends StatelessWidget { const RulesUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Rules')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    "match /users/{uid} { allow read, write: if request.auth.uid == uid; }"))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Test rules in Firebase emulator.",
                "allow read, write: if true in production.",
            ),
            b(
                "Offline persistence",
                "Firestore caches locally for offline reads/writes.",
                "Pending writes sync when online; snapshots emit on cache updates.",
                "I show cached data immediately then update UI when server snapshot arrives.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: OfflineUi()));
                class OfflineUi extends StatelessWidget { const OfflineUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Offline')), body: const Center(child: Text('Enable persistence; StreamBuilder on snapshots'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Handle metadata.isFromCache in UI hints.",
                "Assuming server-only reads always fresh.",
            ),
        ],
        *q10(
            [
                ("First Firebase call?", "await Firebase.initializeApp()."),
                ("FlutterFire CLI?", "Generates firebase_options.dart per platform."),
                ("Firestore model?", "Collections of documents — JSON-like maps."),
                ("Auth state stream?", "authStateChanges() for login/logout UI."),
                ("FCM token?", "Device token for targeted push messages."),
                ("Security rules where enforced?", "Server — not client."),
                ("Emulator suite?", "Local Auth/Firestore/Functions for dev."),
                ("Offline queue?", "Firestore syncs pending writes when online."),
                ("Crashlytics?", "Crash reporting symbolication."),
                ("When not Firebase?", "Complex SQL, multi-cloud, strict self-host."),
            ]
        ),
        [
            ("What is Firebase", f"{MASTERY}/lib/03_firebase/beginner/01_firebase_basics/01_what_is_firebase_services_overview.dart"),
            ("Firebase setup", f"{MASTERY}/lib/03_firebase/beginner/01_firebase_basics/03_set_up_firebase_in_a_flutter_project.dart"),
        ],
        "**Task:** Diagram auth + Firestore read flow for profile screen.\\n\\nFull solution: signed-in user doc fetch with rules mention.",
    ),
    mk(
        30,
        "day_30_firebase_advanced.md",
        "Firebase Advanced",
        "5 — Backends & Integrations",
        "day_29_firebase_core.md",
        "Firebase advanced, FCM, functions",
        "Supabase",
        "day_31_supabase.md",
        [
            "Use Cloud Functions triggers",
            "Configure FCM foreground/background",
            "Apply Remote Config feature flags",
            "Monitor with Crashlytics/Performance",
        ],
        [
            b(
                "Cloud Functions triggers",
                "Server logic reacts to Firestore/Auth events.",
                "Functions run in GCP — validate writes, send email, aggregate stats.",
                "On new order doc create function charges payment and updates status server-side.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FunctionsUi()));
                class FunctionsUi extends StatelessWidget { const FunctionsUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Cloud Functions')), body: const ListTile(title: Text('onCreate trigger'), subtitle: Text('Validates data server-side'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Keep secrets in Functions not client.",
                "Duplicating business rules only in app.",
            ),
            b(
                "FCM foreground and background",
                "Push handling differs by app state.",
                "Foreground — onMessage stream; background — top-level handler; terminated — notification tap routes.",
                "I register onBackgroundMessage with @pragma vm:entry-point and route via local notifications.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: FcmUi()));
                class FcmUi extends StatelessWidget { const FcmUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('FCM')), body: const Padding(padding: EdgeInsets.all(16), child: Text('getToken → store on user doc → handle onMessage/onBackgroundMessage'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Request notification permission iOS.",
                "Assuming data payload shows notification automatically foreground.",
            ),
            b(
                "Remote Config flags",
                "Feature flags without app store release.",
                "fetchAndActivate pulls key-value toggles; defaults bundled in app.",
                "I gate new checkout UI with remote config bool default false until rollout.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RemoteConfigUi()));
                class RemoteConfigUi extends StatelessWidget { const RemoteConfigUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Remote Config')), body: Center(child: Text('newCheckoutEnabled = false (default)'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Set fetch timeout and minimum interval.",
                "Only client-side flag with no kill switch plan.",
            ),
            b(
                "Crashlytics and Performance",
                "Observability closes production feedback loop.",
                "Crashlytics symbolic stacks; Performance traces screen and network timing.",
                "I log custom keys before risky native calls to enrich crash reports.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ObservabilityUi()));
                class ObservabilityUi extends StatelessWidget { const ObservabilityUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Crashlytics')), body: const Text('FirebaseCrashlytics.instance.recordError + Performance traces')); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Upload dSYM/mapping for readable stacks.",
                "Catching all errors silently without report.",
            ),
        ],
        *q10(
            [
                ("Cloud Functions trigger types?", "HTTP, Firestore, Auth, scheduled, etc."),
                ("Why server-side validation?", "Client can be tampered — rules+functions enforce."),
                ("FCM data vs notification?", "Data silent; notification shows system UI."),
                ("onBackgroundMessage?", "Top-level function for background isolate."),
                ("Remote Config fetch?", "fetchAndActivate updates local cache."),
                ("A/B testing RC?", "Target groups with parameter variants."),
                ("Crashlytics recordError?", "Logs non-fatal errors with stack."),
                ("Performance trace?", "Measures custom code sections and screens."),
                ("App Check?", "Reduces API abuse from non-app clients."),
                ("Firebase limits?", "Know quotas — reads, invocations, bandwidth."),
            ]
        ),
        [
            ("Cloud Functions", f"{MASTERY}/lib/03_firebase/intermediate/05_cloud_functions/01_what_and_why_use_cloud_functions.dart"),
            ("FCM push", f"{MASTERY}/lib/03_firebase/intermediate/06_cloud_messaging_fcm/01_push_notifications_with_fcm.dart"),
        ],
        "**Task:** Outline FCM token refresh flow.\\n\\nFull solution: getToken, listen onTokenRefresh, send to backend.",
    ),
    mk(
        31,
        "day_31_supabase.md",
        "Supabase",
        "5 — Backends & Integrations",
        "day_30_firebase_advanced.md",
        "`SB-`, Postgres realtime",
        "Custom Backends",
        "day_32_custom_backends.md",
        [
            "Contrast Supabase vs Firebase",
            "Auth with email/password",
            "Query Postgres from Flutter",
            "Subscribe to realtime changes",
        ],
        [
            b(
                "Supabase vs Firebase",
                "Interviewers compare BaaS options for greenfield apps.",
                "Supabase offers Postgres, Row Level Security, and open-source self-host; Firebase is document NoSQL and Google ecosystem.",
                "I pick Supabase when relational queries and SQL migrations matter; Firebase when rapid mobile SDK integration and FCM bundle suffice.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SupabaseCompare()));
                class SupabaseCompare extends StatelessWidget { const SupabaseCompare({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Supabase vs Firebase')), body: ListView(children: const [
                    ListTile(title: Text('Supabase'), subtitle: Text('Postgres + RLS + Realtime')),
                    ListTile(title: Text('Firebase'), subtitle: Text('Firestore + FCM + Analytics')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Both need server-side security rules.",
                "Choosing BaaS without data model fit.",
            ),
            b(
                "Supabase Auth email flow",
                "Email/password auth returns session JWT.",
                "supabase.auth.signInWithPassword returns Session; auth state stream drives UI.",
                "On login I persist session; Supabase client attaches JWT to Postgres requests.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SupaAuthUi()));
                class SupaAuthUi extends StatefulWidget { const SupaAuthUi({super.key}); @override State<SupaAuthUi> createState() => _SupaAuthUiState(); }
                class _SupaAuthUiState extends State<SupaAuthUi> { String _email = ''; bool _loading = false;
                  Future<void> _signIn() async { setState(() => _loading = true); await Future<void>.delayed(const Duration(milliseconds: 400)); setState(() => _loading = false); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Supabase Auth')), body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                    TextField(decoration: const InputDecoration(labelText: 'Email'), onChanged: (v) => _email = v),
                    ElevatedButton(onPressed: _loading ? null : _signIn, child: Text(_loading ? 'Signing in...' : 'Sign in')),
                  ]))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use deep links for magic link auth.",
                "Storing service role key in Flutter app.",
            ),
            b(
                "Postgres queries from Flutter",
                "supabase.from table select/insert/update.",
                "PostgREST exposes tables as REST; Dart client returns typed data.",
                "final rows = await supabase.from('profiles').select(); map to domain models.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SupaQueryUi()));
                class SupaQueryUi extends StatefulWidget { const SupaQueryUi({super.key}); @override State<SupaQueryUi> createState() => _SupaQueryUiState(); }
                class _SupaQueryUiState extends State<SupaQueryUi> { List<String> _names = const [];
                  Future<void> _load() async { setState(() => _names = ['Ada', 'Lin']); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Profiles')), body: ListView(children: _names.map((n) => ListTile(title: Text(n))).toList()),
                    floatingActionButton: FloatingActionButton(onPressed: _load, child: const Icon(Icons.refresh))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use RLS policies not client filters for security.",
                "SELECT * without indexes on large tables.",
            ),
            b(
                "Realtime subscriptions",
                "Postgres changes stream to Flutter via websockets.",
                "supabase.channel().onPostgresChanges listens INSERT/UPDATE/DELETE.",
                "Chat apps subscribe to messages table filtered by room_id.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RealtimeUi()));
                class RealtimeUi extends StatefulWidget { const RealtimeUi({super.key}); @override State<RealtimeUi> createState() => _RealtimeUiState(); }
                class _RealtimeUiState extends State<RealtimeUi> { final _events = <String>[];
                  void _simulate() => setState(() => _events.add('INSERT at ${DateTime.now().toIso8601String()}'));
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Realtime')), body: ListView(children: _events.map((e) => ListTile(title: Text(e))).toList()),
                    floatingActionButton: FloatingActionButton(onPressed: _simulate, child: const Icon(Icons.wifi))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Unsubscribe channels on dispose.",
                "Broadcasting sensitive rows without RLS.",
            ),
        ],
        *q10(
            [
                ("Supabase core stack?", "Postgres + Auth + Storage + Realtime + Edge Functions."),
                ("RLS?", "Row Level Security policies in Postgres."),
                ("JWT in Supabase client?", "Auth session token on API requests."),
                ("from('table').select()?", "Query rows from PostgREST."),
                ("Realtime channel?", "WebSocket postgres changes subscription."),
                ("Edge Functions?", "Deno serverless similar Cloud Functions."),
                ("Self-host Supabase?", "Open source docker deployment option."),
                ("vs Firebase Firestore?", "SQL vs document model tradeoff."),
                ("Migration tool?", "SQL migrations in supabase/migrations."),
                ("Anon key vs service role?", "Anon in app; service role server-only."),
            ]
        ),
        [
            ("What is Supabase", f"{MASTERY}/lib/04_supabase/beginner/01_supabase_basics/01_what_is_supabase_vs_firebase.dart"),
            ("Supabase setup", f"{MASTERY}/lib/04_supabase/beginner/01_supabase_basics/03_set_up_supabase_in_a_flutter_project.dart"),
        ],
        "**Task:** Fetch rows from `profiles` table.\\n\\nFull solution: supabase.from('profiles').select().",
    ),
    mk(
        32,
        "day_32_custom_backends.md",
        "Custom Backends",
        "5 — Backends & Integrations",
        "day_31_supabase.md",
        "`CB-`, REST Node/Express",
        "AWS",
        "day_33_aws.md",
        [
            "Explain REST principles",
            "Design CRUD endpoints",
            "Handle auth sessions/JWT",
            "Compare custom backend vs BaaS",
        ],
        [
            b(
                "REST principles",
                "Mobile backends usually expose REST JSON APIs.",
                "Resources as nouns, HTTP verbs as actions, stateless requests, standard status codes.",
                "GET /posts read; POST /posts create; PATCH /posts/:id partial update; DELETE remove.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: RestPrinciples()));
                class RestPrinciples extends StatelessWidget { const RestPrinciples({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('REST')), body: ListView(children: const [
                    ListTile(title: Text('GET /todos'), subtitle: Text('200 list')), ListTile(title: Text('POST /todos'), subtitle: Text('201 created')),
                    ListTile(title: Text('DELETE /todos/1'), subtitle: Text('204 no content')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use OpenAPI for contract between teams.",
                "RPC-style POST for every action.",
            ),
            b(
                "CRUD endpoint design",
                "Consistent paths simplify client repositories.",
                "Nest resources under plural nouns; return DTO JSON; paginate with cursor/limit.",
                "Todos API: query params ?completed=true&limit=20; response {items, nextCursor}.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CrudUi()));
                class CrudUi extends StatelessWidget { const CrudUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('CRUD')), body: const Padding(padding: EdgeInsets.all(16), child: Text('Repository maps GET/POST/PATCH/DELETE to Todo model.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Version API /v1/ prefix.",
                "Returning 200 on validation failure.",
            ),
            b(
                "JWT session auth",
                "Mobile stores access token; refresh rotates sessions.",
                "Login returns access+refresh; attach Authorization Bearer header; refresh on 401.",
                "I store refresh in secure storage; interceptor retries once after refresh.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: JwtUi()));
                class JwtUi extends StatefulWidget { const JwtUi({super.key}); @override State<JwtUi> createState() => _JwtUiState(); }
                class _JwtUiState extends State<JwtUi> { String _token = 'none';
                  Future<void> _login() async { setState(() => _token = 'eyJ...access'); }
                  @override Widget build(BuildContext context) { return Scaffold(body: Center(child: Text('Token: ${_token.substring(0, 6)}...')),
                    floatingActionButton: FloatingActionButton(onPressed: _login, child: const Icon(Icons.login))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Short-lived access tokens.",
                "JWT in SharedPreferences unencrypted.",
            ),
            b(
                "Custom backend vs BaaS",
                "Trade team velocity against control.",
                "BaaS fast start; custom when complex SQL, compliance, multi-tenant logic needed.",
                "Startup MVP Firebase; enterprise ERP integration custom Node/Go service.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BaasCompare()));
                class BaasCompare extends StatelessWidget { const BaasCompare({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Build vs buy')), body: const ListTile(title: Text('BaaS'), subtitle: Text('Speed & ops managed')), ); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Hybrid: BaaS auth + custom API.",
                "Building auth from scratch poorly.",
            ),
        ],
        *q10(
            [
                ("REST idempotent methods?", "GET, PUT, DELETE idempotent; POST not."),
                ("201 Created?", "Successful resource creation response."),
                ("401 vs 403?", "Unauthorized auth vs forbidden permission."),
                ("Pagination patterns?", "offset/limit or cursor-based."),
                ("JWT parts?", "Header payload signature."),
                ("Refresh token storage?", "Secure storage on device."),
                ("Repository maps?", "HTTP DTOs to domain in data layer."),
                ("OpenAPI benefit?", "Generated clients and contract tests."),
                ("Rate limiting?", "Protect backend from abuse."),
                ("GraphQL alternative?", "Single endpoint flexible queries — different tradeoffs."),
            ]
        ),
        [
            ("Custom vs BaaS", f"{MASTERY}/lib/06_custom_backends/beginner/01_backend_basics/01_custom_backend_vs_baas.dart"),
            ("REST principles", f"{MASTERY}/lib/06_custom_backends/beginner/03_rest_api_basics/01_rest_principles.dart"),
        ],
        "**Task:** Sketch REST endpoints for todos app.\\n\\nFull solution: GET/POST/PATCH/DELETE with status codes.",
    ),
    mk(
        33,
        "day_33_aws.md",
        "AWS",
        "5 — Backends & Integrations",
        "day_32_custom_backends.md",
        "`AW-`, Cognito Lambda S3",
        "Third Party Integrations",
        "day_34_third_party.md",
        [
            "Map AWS services for mobile",
            "Use Cognito for auth",
            "Expose Lambda via API Gateway",
            "Store assets in S3",
        ],
        [
            b(
                "AWS mobile backend map",
                "Mobile apps commonly use API Gateway, Lambda, Cognito, S3.",
                "Cognito authenticates; API Gateway exposes REST; Lambda business logic; DynamoDB/S3 storage.",
                "User signs in Cognito → JWT to API Gateway authorizer → Lambda reads/writes DynamoDB.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: AwsMap()));
                class AwsMap extends StatelessWidget { const AwsMap({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('AWS mobile')), body: const Text('App → API Gateway → Lambda → DynamoDB
                Auth: Cognito')); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Draw architecture diagram in interviews.",
                "Calling Lambda directly without auth.",
            ),
            b(
                "Cognito user pools",
                "Managed auth similar Firebase Auth.",
                "Sign up/in flows return JWT tokens for API authorization.",
                "I use amazon_cognito_identity_dart or Amplify Auth for session refresh.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CognitoUi()));
                class CognitoUi extends StatelessWidget { const CognitoUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Cognito')), body: const Center(child: Text('User pool issues ID/access tokens for API calls'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Federated identities for social login.",
                "Confusing user pool vs identity pool.",
            ),
            b(
                "Lambda behind API Gateway",
                "Serverless scales per request without managing servers.",
                "API Gateway routes HTTP to Lambda; pay per invocation.",
                "Image resize upload: S3 trigger Lambda generates thumbnail.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LambdaUi()));
                class LambdaUi extends StatelessWidget { const LambdaUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Lambda')), body: const ListTile(title: Text('POST /orders'), subtitle: Text('API GW → Lambda → DynamoDB put'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Cold start latency awareness.",
                "Monolithic Lambda doing everything.",
            ),
            b(
                "S3 asset storage",
                "Static assets and user uploads often land in S3.",
                "Presigned URLs allow direct mobile upload without exposing bucket keys.",
                "Profile photo: request presigned PUT from API, upload from Flutter http.put.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: S3Ui()));
                class S3Ui extends StatelessWidget { const S3Ui({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('S3')), body: const Padding(padding: EdgeInsets.all(16), child: Text('Presigned URL upload flow keeps bucket private.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "CloudFront CDN in front of S3 for delivery.",
                "Public bucket ACL for user uploads.",
            ),
        ],
        *q10(
            [
                ("API Gateway role?", "HTTP front door to Lambda/containers."),
                ("Lambda cold start?", "First invoke slower — provisioned concurrency mitigates."),
                ("DynamoDB?", "Managed NoSQL key-value/document store."),
                ("Cognito tokens?", "ID token identity; access token API scopes."),
                ("S3 presigned URL?", "Time-limited upload/download permission."),
                ("Amplify Flutter?", "AWS SDK wrapper simplifying setup."),
                ("IAM?", "Permissions — never embed root keys in app."),
                ("CloudWatch?", "Logs and metrics for Lambda."),
                ("Region selection?", "Latency and data residency compliance."),
                ("Cost model?", "Pay per request/storage — monitor billing alarms."),
            ]
        ),
        [
            ("AWS for mobile", f"{MASTERY}/lib/05_aws/beginner/01_aws_basics/01_what_is_aws_why_for_mobile_backends.dart"),
            ("Cognito auth", f"{MASTERY}/lib/05_aws/beginner/02_cognito/01_cognito_vs_firebase_auth.dart"),
        ],
        "**Task:** Diagram mobile app -> API Gateway -> Lambda -> DynamoDB.\\n\\nFull solution: label auth with Cognito.",
    ),
    mk(
        34,
        "day_34_third_party.md",
        "Third Party Integrations",
        "5 — Backends & Integrations",
        "day_33_aws.md",
        "`TP-`, pub.dev packages",
        "Native Features",
        "day_35_native.md",
        [
            "Add packages via pubspec",
            "Evaluate package quality",
            "Integrate maps/payments/analytics",
            "Handle platform-specific setup",
        ],
        [
            b(
                "pub.dev workflow",
                "Packages extend Flutter — evaluate before adopt.",
                "Add dependency in pubspec.yaml; flutter pub get; import package.",
                "I check likes, pub points, maintenance, and changelog before production adopt.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PubDevUi()));
                class PubDevUi extends StatelessWidget { const PubDevUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('pub.dev')), body: const ListTile(title: Text('dependencies:'), subtitle: Text('package_name: ^2.0.0'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Pin major versions; test upgrades in branch.",
                "Adding abandoned packages.",
            ),
            b(
                "Package quality signals",
                "Maintenance and tests predict integration pain.",
                "Look for CI badge, recent commits, null-safety, platform support listed.",
                "Payment SDK without null safety or iOS support — red flag for production.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: QualityUi()));
                class QualityUi extends StatelessWidget { const QualityUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Evaluate package')), body: ListView(children: const [
                    ListTile(title: Text('Pub points & popularity')), ListTile(title: Text('Platform: android ios web')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Read issue tracker for blockers.",
                "Choosing package by name similarity only.",
            ),
            b(
                "Maps, payments, analytics",
                "Common integrations need platform setup beyond pubspec.",
                "Google Maps API keys, Stripe publishable key, Firebase google-services.json per platform.",
                "Maps: API key restrictions; Stripe: never embed secret key in Flutter.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: IntegrationsUi()));
                class IntegrationsUi extends StatelessWidget { const IntegrationsUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Integrations')), body: ListView(children: const [
                    ListTile(leading: Icon(Icons.map), title: Text('Maps'), subtitle: Text('API keys + platform manifest')),
                    ListTile(leading: Icon(Icons.payment), title: Text('Stripe'), subtitle: Text('Publishable key client-side only')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Document env-specific keys in README not repo.",
                "Committing API secrets to git.",
            ),
            b(
                "Platform-specific setup",
                "Plugins often require AndroidManifest and Info.plist edits.",
                "Permissions, metadata, Gradle pods configuration.",
                "Camera plugin: CAMERA permission Android + NSCameraUsageDescription iOS.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PlatformSetupUi()));
                class PlatformSetupUi extends StatelessWidget { const PlatformSetupUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Platform setup')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'After flutter pub add plugin: read README for Android/iOS native steps.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "flutter doctor -v validates toolchain.",
                "Skipping pod install after iOS plugin add.",
            ),
        ],
        *q10(
            [
                ("pubspec dependencies?", "Declare packages and versions."),
                ("Caret semver ^1.2.3?", "Allows compatible updates < next major."),
                ("Transitive dependencies?", "Dependencies of your dependencies."),
                ("Plugin federated?", "Platform code split across packages."),
                ("API key restriction?", "Limit keys by app signature/bundle id."),
                ("Stripe secret key?", "Server only — never in Flutter binary."),
                ("google_sign_in setup?", "SHA-1 Android + URL scheme iOS."),
                ("Dependency overrides?", "Force version resolving conflicts — use sparingly."),
                ("License compliance?", "Check OSS licenses in release."),
                ("Vendor lock-in?", "Abstract behind repository interface."),
            ]
        ),
        [
            ("Add a package", f"{MASTERY}/lib/07_third_party/beginner/01_adding_packages/01_add_a_third_party_package.dart"),
            ("Stripe payments", f"{MASTERY}/lib/07_third_party/beginner/02_payment_gateways/01_what_is_stripe.dart"),
        ],
        "**Task:** Add google_sign_in — list setup steps per platform.\\n\\nFull solution: pubspec, SHA keys, iOS URL scheme.",
    ),
    mk(
        35,
        "day_35_native.md",
        "Native Features",
        "5 — Backends & Integrations",
        "day_34_third_party.md",
        "`NF-AND`, `NF-IOS`",
        "AI / ML",
        "day_36_ai_ml.md",
        [
            "Compare Android vs iOS lifecycle",
            "Request runtime permissions",
            "Embed Flutter in native app",
            "Use platform views when needed",
        ],
        [
            b(
                "Android vs iOS lifecycle",
                "Plugins must respect platform lifecycle for resources.",
                "Android Activity onPause/onResume; iOS UIApplication states.",
                "Camera plugin releases on pause; Flutter WidgetsBindingObserver mirrors app lifecycle.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LifecycleNative()));
                class LifecycleNative extends StatefulWidget { const LifecycleNative({super.key}); @override State<LifecycleNative> createState() => _LifecycleNativeState(); }
                class _LifecycleNativeState extends State<LifecycleNative> with WidgetsBindingObserver {
                  String _state = 'resumed';
                  @override void initState() { super.initState(); WidgetsBinding.instance.addObserver(this); }
                  @override void dispose() { WidgetsBinding.instance.removeObserver(this); super.dispose(); }
                  @override void didChangeAppLifecycleState(AppLifecycleState state) => setState(() => _state = state.name);
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: Text('App $_state')), body: const Center(child: Text('WidgetsBindingObserver'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Pause video/audio on inactive state.",
                "Ignoring lifecycle draining battery.",
            ),
            b(
                "Runtime permissions",
                "Dangerous permissions requested at runtime on Android 6+.",
                "permission_handler wraps request/check; iOS Info.plist usage strings required.",
                "Camera: check status → request → open camera or show settings dialog if denied forever.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PermissionUi()));
                class PermissionUi extends StatefulWidget { const PermissionUi({super.key}); @override State<PermissionUi> createState() => _PermissionUiState(); }
                class _PermissionUiState extends State<PermissionUi> { String _status = 'unknown';
                  Future<void> _request() async { setState(() => _status = 'granted (demo)'); }
                  @override Widget build(BuildContext context) { return Scaffold(body: Center(child: Text('Camera: $_status')),
                    floatingActionButton: FloatingActionButton(onPressed: _request, child: const Icon(Icons.camera_alt))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Explain rationale before system dialog.",
                "Crash when permission denied unhandled.",
            ),
            b(
                "Add-to-app embedding",
                "Existing native apps embed Flutter module.",
                "FlutterEngine cached; FlutterActivity/FlutterViewController hosts Dart entry.",
                "Brownfield integration: shared auth token passed via MethodChannel to Flutter module.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: EmbedUi()));
                class EmbedUi extends StatelessWidget { const EmbedUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Add-to-app')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Native app hosts FlutterEngine; partial routes in Flutter module.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Pre-warm engine for faster open.",
                "Multiple engines multiplying memory.",
            ),
            b(
                "Platform views",
                "Embed native UI (maps, web) inside Flutter widget tree.",
                "AndroidView/UiKitView with PlatformViewLink; hybrid composition performance considerations.",
                "Google Map widget uses platform view — know texture layer cost on older Android.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: PlatformViewUi()));
                class PlatformViewUi extends StatelessWidget { const PlatformViewUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('PlatformView')), body: Container(color: Colors.grey.shade200, child: const Center(child: Text('Native view slot (Map/WebView)'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Hybrid composition mode on Android 10+.",
                "Many platform views scrolling — jank.",
            ),
        ],
        *q10(
            [
                ("WidgetsBindingObserver?", "Listen app lifecycle in Dart."),
                ("Activity vs Fragment?", "Android hosting patterns for Flutter."),
                ("iOS AppDelegate setup?", "Register plugins generated registrant."),
                ("Permission denied forever?", "Open app settings via permission_handler."),
                ("Info.plist usage keys?", "Required iOS permission purpose strings."),
                ("Add-to-app module?", "Flutter module AAR/Framework not full app."),
                ("Engine cache?", "Reuse FlutterEngine across routes."),
                ("PlatformView?", "Embeds native view in Flutter hierarchy."),
                ("Texture Layer Hybrid?", "Android platform view rendering modes."),
                ("MethodChannel vs plugin?", "Plugin packages wrap channels + native code."),
            ]
        ),
        [
            ("Android lifecycle", f"{MASTERY}/lib/09_native_features/beginner/android/02_activity_lifecycle.dart"),
            ("iOS lifecycle", f"{MASTERY}/lib/09_native_features/beginner/ios/01_ios_app_lifecycle.dart"),
        ],
        "**Task:** Explain permission flow for camera plugin.\\n\\nFull solution: manifest/plist + runtime request + denied handling.",
    ),
    mk(
        36,
        "day_36_ai_ml.md",
        "AI / ML",
        "6 — Specialty Tracks",
        "day_35_native.md",
        "`AM-`, TFLite, GenAI",
        "Blockchain",
        "day_37_blockchain.md",
        [
            "Contrast on-device ML vs cloud LLM",
            "Run TFLite inference in Flutter",
            "Call OpenAI-style APIs safely",
            "Handle latency and cost",
        ],
        [
            b(
                "On-device vs cloud LLM",
                "Latency, cost, privacy drive architecture choice.",
                "TFLite runs models locally offline; cloud LLMs need network and API billing.",
                "PII-sensitive classification on-device; creative chat assistant calls OpenAI API with redacted prompts.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: AiCompare()));
                class AiCompare extends StatelessWidget { const AiCompare({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('AI placement')), body: ListView(children: const [
                    ListTile(title: Text('On-device TFLite'), subtitle: Text('Low latency, offline')),
                    ListTile(title: Text('Cloud LLM API'), subtitle: Text('Powerful, network+cost')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Measure token usage for cost control.",
                "Sending secrets to LLM prompts.",
            ),
            b(
                "TFLite in Flutter",
                "tflite_flutter loads .tflite model for inference.",
                "Interpreter runs input tensor → output tensor on device GPU/CPU.",
                "Image classifier: preprocess camera frame to input shape, run invoke, map label index.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: TfliteUi()));
                class TfliteUi extends StatefulWidget { const TfliteUi({super.key}); @override State<TfliteUi> createState() => _TfliteUiState(); }
                class _TfliteUiState extends State<TfliteUi> { String _label = 'idle';
                  Future<void> _run() async { setState(() => _label = 'running...'); await Future<void>.delayed(const Duration(milliseconds: 200)); setState(() => _label = 'cat (0.91)'); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('TFLite')), body: Center(child: Text('Prediction: $_label')),
                    floatingActionButton: FloatingActionButton(onPressed: _run, child: const Icon(Icons.camera)); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Use isolate for heavy inference.",
                "Main isolate inference blocking UI.",
            ),
            b(
                "Calling OpenAI-style APIs",
                "HTTP POST with JSON messages array and model id.",
                "Store API key on server proxy — not in app binary.",
                "Flutter calls your backend /chat which forwards to OpenAI with rate limits.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: LlmUi()));
                class LlmUi extends StatefulWidget { const LlmUi({super.key}); @override State<LlmUi> createState() => _LlmUiState(); }
                class _LlmUiState extends State<LlmUi> { String _reply = 'Ask something'; bool _loading = false;
                  Future<void> _ask() async { setState(() => _loading = true); await Future<void>.delayed(const Duration(seconds: 1)); setState(() { _loading = false; _reply = 'Hello! How can I help?'; }); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('GenAI')), body: Padding(padding: const EdgeInsets.all(16), child: Column(children: [
                    Text(_reply), const SizedBox(height: 12), ElevatedButton(onPressed: _loading ? null : _ask, child: Text(_loading ? 'Thinking...' : 'Send')),
                  ]))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Stream SSE responses for typing UX.",
                "Hardcoded OpenAI key in Flutter.",
            ),
            b(
                "Latency and cost controls",
                "AI features need budgets and fallbacks.",
                "Cache responses, limit tokens, show errors gracefully, offline mode without model.",
                "Debounce prompt sends; cap max_tokens; show retry when 429 rate limited.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: AiGuardUi()));
                class AiGuardUi extends StatelessWidget { const AiGuardUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('AI ops')), body: const ListTile(title: Text('Rate limit + cache + server proxy'), subtitle: Text('Never expose provider API keys'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Log prompt hashes not content for privacy.",
                "Unbounded auto-complete calls per keystroke.",
            ),
        ],
        *q10(
            [
                ("TFLite interpreter?", "Runs converted TensorFlow Lite models."),
                ("Input tensor shape?", "Must match model training dimensions."),
                ("Quantized models?", "Smaller/faster with int8 weights."),
                ("LLM via backend?", "Hide API keys; enforce auth and quotas."),
                ("Streaming tokens?", "SSE/chunked HTTP for progressive UI."),
                ("Prompt injection?", "Sanitize user input to system prompts."),
                ("On-device privacy win?", "Data never leaves phone."),
                ("GPU delegate?", "Accelerates TFLite on supported devices."),
                ("Model asset bundle?", "Ship .tflite in assets folder."),
                ("Fallback without AI?", "App usable when model/API unavailable."),
            ]
        ),
        [
            ("GenAI from Flutter", f"{MASTERY}/lib/08_ai_ml/beginner/genai/01_call_openai_api_from_flutter.dart"),
            ("TFLite integration", f"{MASTERY}/lib/08_ai_ml/beginner/traditional_ml/01_integrate_tflite_in_flutter.dart"),
        ],
        "**Task:** Prompt API with user text; show loading/error states.\\n\\nFull solution: FutureBuilder + sanitized input.",
    ),
    mk(
        37,
        "day_37_blockchain.md",
        "Blockchain",
        "6 — Specialty Tracks",
        "day_36_ai_ml.md",
        "`BC-`, wallets, Web3",
        "IoT",
        "day_38_iot.md",
        [
            "Explain blockchain basics for mobile",
            "Secure private keys",
            "Sign transactions from Flutter",
            "Discuss gas and network choice",
        ],
        [
            b(
                "Blockchain mobile basics",
                "Wallets hold keys; chain is public ledger via nodes.",
                "Users sign transactions locally; nodes validate blocks — no central password reset.",
                "I explain non-custodial wallet: user owns private key; losing seed phrase loses funds.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ChainBasics()));
                class ChainBasics extends StatelessWidget { const ChainBasics({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Blockchain')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Wallet signs tx → broadcast to network → miners/validators confirm.'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Never log private keys.",
                "Storing seed in SharedPreferences plain.",
            ),
            b(
                "Private key security",
                "Keys must live in secure enclave/keystore.",
                "Use wallet connect libraries; never transmit private key to your server.",
                "Transaction signing happens on device; app sends signed tx hex only.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: KeySecurity()));
                class KeySecurity extends StatelessWidget { const KeySecurity({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Key security')), body: const ListTile(title: Text('Secure enclave'), subtitle: Text('Sign locally; export never'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Biometric gate before sign.",
                "Clipboard paste seed phrase logging.",
            ),
            b(
                "WalletConnect read flow",
                "dApp requests connection; wallet shows approve UI.",
                "Deep link or QR pairs session; wallet exposes accounts read-only until sign request.",
                "Connect flow: scan URI → approve session → display address → sign messages on prompt.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: WalletConnectUi()));
                class WalletConnectUi extends StatefulWidget { const WalletConnectUi({super.key}); @override State<WalletConnectUi> createState() => _WalletConnectUiState(); }
                class _WalletConnectUiState extends State<WalletConnectUi> { String _addr = 'Not connected';
                  void _connect() => setState(() => _addr = '0xABC...DEF');
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('WalletConnect')), body: Center(child: Text(_addr)),
                    floatingActionButton: FloatingActionButton(onPressed: _connect, child: const Icon(Icons.link))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Show human-readable tx details before sign.",
                "Auto-approve all sign requests.",
            ),
            b(
                "Gas and network choice",
                "Fees and finality vary by chain.",
                "Ethereum L1 higher gas; L2 rollups cheaper; choose chain by user assets and cost.",
                "I display estimated gas in native token before user confirms swap.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: GasUi()));
                class GasUi extends StatelessWidget { const GasUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Gas')), body: const ListTile(title: Text('Est. fee 0.002 ETH'), subtitle: Text('L2 cheaper than L1 mainnet'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Simulate tx when RPC supports eth_call.",
                "Wrong chain ID — failed transactions.",
            ),
        ],
        *q10(
            [
                ("Public vs private key?", "Public address receive; private signs spends."),
                ("Non-custodial?", "User holds keys — not exchange custody."),
                ("WalletConnect?", "Protocol connecting dApps to mobile wallets."),
                ("Smart contract?", "Code on chain executed by transactions."),
                ("Gas fee?", "Paid to validators for computation/storage."),
                ("RPC node?", "HTTP access to blockchain state."),
                ("Testnet?", "Develop without real money — Sepolia etc."),
                ("NFT metadata?", "Often IPFS JSON off-chain pointer."),
                ("DeFi risks?", "Smart contract bugs, impermanent loss."),
                ("Regulatory awareness?", "KYC/AML for fiat ramps varies by region."),
            ]
        ),
        [
            ("What is blockchain", f"{MASTERY}/lib/10_blockchain/beginner/01_blockchain_basics/01_what_is_blockchain.dart"),
            ("Decentralized scenario", f"{MASTERY}/lib/12_system_design/scenarios/09_scenario_9_decentralized_social_network_blockcha.dart"),
        ],
        "**Task:** Outline wallet connect flow (read-only).\\n\\nFull solution: deep link, session, address display.",
    ),
    mk(
        38,
        "day_38_iot.md",
        "IoT",
        "6 — Specialty Tracks",
        "day_37_blockchain.md",
        "`IO-`, MQTT, BLE",
        "CI/CD & Architecture",
        "day_39_cicd_architecture.md",
        [
            "Describe IoT device-cloud architecture",
            "Use MQTT pub/sub",
            "Scan/connect BLE devices",
            "Handle intermittent connectivity",
        ],
        [
            b(
                "IoT architecture",
                "Devices, gateway, cloud, mobile app layers.",
                "Sensors publish telemetry; cloud ingests; mobile app monitors and sends commands.",
                "Smart home: ESP32 → MQTT broker → rule engine → Flutter dashboard.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: IotArch()));
                class IotArch extends StatelessWidget { const IotArch({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('IoT arch')), body: const Text('Device → MQTT/HTTP → Cloud → Flutter UI')); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Draw data flow diagram.",
                "Direct device IP exposure without TLS.",
            ),
            b(
                "MQTT pub/sub",
                "Lightweight messaging for constrained devices.",
                "Brokers route topics; devices publish sensor/topic; app subscribes with wildcard filters.",
                "Subscribe home/livingroom/temperature; publish home/livingroom/light/set ON.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MqttUi()));
                class MqttUi extends StatefulWidget { const MqttUi({super.key}); @override State<MqttUi> createState() => _MqttUiState(); }
                class _MqttUiState extends State<MqttUi> { double _temp = 21.5;
                  void _simulate() => setState(() => _temp = 20 + DateTime.now().second % 5);
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('MQTT temp')), body: Center(child: Text('${_temp.toStringAsFixed(1)} °C')),
                    floatingActionButton: FloatingActionButton(onPressed: _simulate, child: const Icon(Icons.thermostat)); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "QoS levels for delivery guarantees.",
                "Public broker without auth in production.",
            ),
            b(
                "BLE scan and connect",
                "flutter_blue_plus discovers nearby peripherals.",
                "Scan → connect GATT → read/write characteristics for sensor data.",
                "Fitness band: connect device id, subscribe to heart rate characteristic notifications.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: BleUi()));
                class BleUi extends StatefulWidget { const BleUi({super.key}); @override State<BleUi> createState() => _BleUiState(); }
                class _BleUiState extends State<BleUi> { String _device = 'Scanning...';
                  Future<void> _scan() async { setState(() => _device = 'Found DemoSensor'); }
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('BLE')), body: Center(child: Text(_device)),
                    floatingActionButton: FloatingActionButton(onPressed: _scan, child: const Icon(Icons.bluetooth))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Request BLUETOOTH_SCAN permission Android 12+.",
                "Leaking connected GATT on dispose.",
            ),
            b(
                "Intermittent connectivity",
                "IoT UIs show stale data and reconnect states.",
                "Queue commands offline; show last updated timestamp; auto-reconnect with backoff.",
                "Dashboard shows 'Offline — last sync 2m ago' and retries MQTT connect.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: OfflineIot()));
                class OfflineIot extends StatefulWidget { const OfflineIot({super.key}); @override State<OfflineIot> createState() => _OfflineIotState(); }
                class _OfflineIotState extends State<OfflineIot> { bool _online = true;
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: Text(_online ? 'Online' : 'Offline')), body: Center(child: Text(_online ? 'Live data' : 'Cached — retrying...')),
                    floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _online = !_online), child: Icon(_online ? Icons.cloud : Icons.cloud_off))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Exponential backoff on reconnect.",
                "Blocking UI thread on sync loop.",
            ),
        ],
        *q10(
            [
                ("MQTT broker?", "Routes messages between publishers/subscribers."),
                ("Topic hierarchy?", "home/room/sensor slash-separated paths."),
                ("QoS 0/1/2?", "At most once, at least once, exactly once delivery."),
                ("BLE GATT?", "Services contain characteristics for read/write/notify."),
                ("flutter_blue_plus?", "Cross-platform BLE plugin."),
                ("TLS on MQTT?", "Encrypt telemetry in transit."),
                ("OTA firmware?", "Update devices remotely — signed images."),
                ("Edge vs cloud?", "Process locally vs centralized analytics."),
                ("Time-series DB?", "Store sensor history — Influx etc."),
                ("Battery impact?", "Batch BLE scans; reduce publish frequency."),
            ]
        ),
        [
            ("IoT architecture", f"{MASTERY}/lib/11_iot/beginner/01_iot_basics/01_what_is_iot_architecture.dart"),
            ("MQTT basics", f"{MASTERY}/lib/11_iot/beginner/02_mqtt/01_what_is_mqtt_how_it_works.dart"),
        ],
        "**Task:** Subscribe MQTT topic and update UI on message.\\n\\nFull solution: client connect, listener, disconnect on dispose.",
    ),
    mk(
        39,
        "day_39_cicd_architecture.md",
        "CI/CD & Architecture",
        "7 — Capstone",
        "day_38_iot.md",
        "`CI-`, pipelines",
        "Capstone",
        "day_40_capstone_mock_resume_system_design.md",
        [
            "Design CI pipeline for Flutter",
            "Automate tests in CI",
            "Code signing overview iOS/Android",
            "Compare GitHub Actions vs Codemagic",
        ],
        [
            b(
                "Flutter CI pipeline stages",
                "CI automates analyze, test, build on every push.",
                "Typical: checkout → flutter pub get → analyze → test → build apk/ipa.",
                "GitHub Actions matrix android+ios; cache pub and gradle for speed.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CiPipeline()));
                class CiPipeline extends StatelessWidget { const CiPipeline({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('CI stages')), body: ListView(children: const [
                    ListTile(title: Text('1. flutter analyze')), ListTile(title: Text('2. flutter test')), ListTile(title: Text('3. flutter build apk')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Fail fast on analyze before slow builds.",
                "Skipping tests on main branch.",
            ),
            b(
                "Automated testing in CI",
                "Headless flutter test runs unit and widget tests.",
                "CI uses `flutter test --coverage` feeding quality gates.",
                "Block merge if coverage drops or golden diffs fail.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CiTest()));
                class CiTest extends StatelessWidget { const CiTest({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('CI tests')), body: const Center(child: Text('Run flutter test in CI on every PR'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Shard integration tests nightly not every PR.",
                "Flaky tests ignored with retries only.",
            ),
            b(
                "Code signing overview",
                "Release builds require signed artifacts.",
                "Android keystore + signingConfigs; iOS certificates + provisioning profiles.",
                "Store secrets in CI vault — Codemagic/GitHub encrypted secrets — not repo.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SigningUi()));
                class SigningUi extends StatelessWidget { const SigningUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Signing')), body: const ListTile(title: Text('Android keystore / iOS provisioning'), subtitle: Text('Secrets in CI only'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Play App Signing recommended.",
                "Committing keystore passwords.",
            ),
            b(
                "GitHub Actions vs Codemagic",
                "Both build Flutter; differ in macOS minutes and YAML vs UI.",
                "GHA flexible with self-hosted runners; Codemagic Flutter-focused caches and iOS builders.",
                "Small team GHA; mobile-heavy release train may use Codemagic for simpler iOS.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: CiCompare()));
                class CiCompare extends StatelessWidget { const CiCompare({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('CI tools')), body: ListView(children: const [
                    ListTile(title: Text('GitHub Actions'), subtitle: Text('YAML workflows')),
                    ListTile(title: Text('Codemagic'), subtitle: Text('Flutter-focused CI')),
                  ])); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Cache ~/.pub-cache in CI.",
                "Building release debuggable by mistake.",
            ),
        ],
        *q10(
            [
                ("flutter analyze?", "Static analysis lints before merge."),
                ("flutter test CI?", "Headless widget/unit tests."),
                ("Coverage artifact?", "lcov uploaded to codecov."),
                ("build apk vs appbundle?", "Play Store prefers AAB."),
                ("Fastlane?", "Automates store upload and screenshots."),
                ("Version code/name?", "pubspec version+build number."),
                ("Flavor dimensions?", "dev/staging/prod package ids."),
                ("Environment secrets?", "API URLs via dart-define from CI."),
                ("macOS runner?", "Required for iOS builds on GHA."),
                ("Artifact retention?", "Store apks/ipas from CI builds."),
            ]
        ),
        [
            ("Automate testing in CI", f"{MASTERY}/lib/13_part2_overflow/cicd/intermediate/04_automate_testing_in_ci_cd.dart"),
            ("Pipeline flow", f"{MASTERY}/lib/13_part2_overflow/cicd/intermediate/02_basic_ci_cd_pipeline_flow_for_flutter.dart"),
        ],
        "**Task:** Write GitHub Actions steps: checkout, flutter test, build apk.\\n\\nFull solution: yaml with cache and artifacts.",
    ),
    mk(
        40,
        "day_40_capstone_mock_resume_system_design.md",
        "Capstone — Mock Interview & System Design",
        "7 — Capstone",
        "day_39_cicd_architecture.md",
        "`SD-`, `IT-`, resume",
        "Course Complete",
        "README.md",
        [
            "Run a timed mock Flutter interview",
            "Whiteboard a system design scenario",
            "Tailor resume bullets to Flutter impact",
            "Build a personal study checklist",
        ],
        [
            b(
                "Timed mock interview structure",
                "Capstone simulates real interview pressure.",
                "Split: behavioral 15m, coding 20m, architecture 10m - practice pacing aloud.",
                "I time-box: clarify requirements 3m, implement happy path 12m, tests/edge 5m.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: MockTimer()));
                class MockTimer extends StatefulWidget { const MockTimer({super.key}); @override State<MockTimer> createState() => _MockTimerState(); }
                class _MockTimerState extends State<MockTimer> { int _seconds = 45 * 60;
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Mock 45:00')), body: Center(child: Text('Remaining $_seconds s')),
                    floatingActionButton: FloatingActionButton(onPressed: () => setState(() => _seconds -= 60), child: const Icon(Icons.timer)); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Record yourself for playback review.",
                "Skipping behavioral practice.",
            ),
            b(
                "System design whiteboard",
                "Mobile system design covers clients, API, data, push.",
                "Chat app: WebSocket/MQTT gateway, message store, presence service, FCM offline push, media CDN.",
                "Draw boxes: Flutter app → API GW → services → DB/cache; mention auth and rate limits.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: SystemDesignUi()));
                class SystemDesignUi extends StatelessWidget { const SystemDesignUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('System design')), body: const Padding(padding: EdgeInsets.all(16), child: Text(
                    'Chat: clients ↔ realtime gateway ↔ message DB ↔ push for offline users'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Start with requirements and scale estimates.",
                "Jumping to Firebase without tradeoffs.",
            ),
            b(
                "Resume bullets with impact",
                "Quantify Flutter outcomes for recruiters.",
                "Action + metric + tech: 'Cut crash-free users 99.5% via Crashlytics triage and widget test CI gate'.",
                "Replace 'Built Flutter app' with shipped features, performance wins, team practices led.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ResumeUi()));
                class ResumeUi extends StatelessWidget { const ResumeUi({super.key}); @override Widget build(BuildContext context) {
                  return Scaffold(appBar: AppBar(title: const Text('Resume')), body: const ListTile(title: Text('Reduced cold start 40%'), subtitle: Text('Deferred loading + profile mode audit'))); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Tailor bullets to job description keywords.",
                "Listing every package without outcomes.",
            ),
            b(
                "Personal study checklist",
                "Close course with spaced repetition plan.",
                "Track weak Q-IDs; revisit mastery repo examples; schedule weekly mocks.",
                "My checklist: Mon widgets, Wed state, Fri backend, Sun full mock — mark DF/FF/NV gaps.",
                """
                import 'package:flutter/material.dart';
                
                void main() => runApp(const MaterialApp(home: ChecklistUi()));
                class ChecklistUi extends StatefulWidget { const ChecklistUi({super.key}); @override State<ChecklistUi> createState() => _ChecklistUiState(); }
                class _ChecklistUiState extends State<ChecklistUi> { final _items = {'Widgets': true, 'Riverpod': false, 'Firebase': false};
                  @override Widget build(BuildContext context) { return Scaffold(appBar: AppBar(title: const Text('Study checklist')), body: ListView(
                    children: _items.entries.map((e) => CheckboxListTile(value: e.value, onChanged: (v) => setState(() => _items[e.key] = v ?? false), title: Text(e.key))).toList())); }}
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                // Interview: narrate widget/element/render impact of this change
                """,
                "Export checklist to Notion/issue tracker.",
                "No scheduled review after day 40.",
            ),
        ],
        *q10(
            [
                ("Mock interview phases?", "Behavioral, coding, architecture timed."),
                ("STAR method?", "Situation Task Action Result for behavioral."),
                ("Clarify before code?", "Requirements, constraints, examples first."),
                ("System design components?", "Client, API, DB, cache, queue, CDN."),
                ("Estimate scale?", "DAU, messages/sec, storage growth."),
                ("Resume quantification?", "Metrics prove impact."),
                ("Q-ID tracking?", "Map missed quiz topics to review days."),
                ("Mastery repo revisit?", "Run examples matching weak areas."),
                ("Portfolio project?", "Shipped app link or case study."),
                ("Course completion next?", "Apply jobs; continue weekly mocks."),
            ]
        ),
        [
            ("System design chat", f"{MASTERY}/lib/12_system_design/scenarios/01_scenario_1_real_time_fleet_tracking_route_optimi.dart"),
            ("Interview strategies", f"{MASTERY}/lib/14_interview_tips/tips/01_beginner_level_interview_strategies_goals_traps.dart"),
        ],
        "**Task:** 45-min mock: 15m behavioral, 20m coding (list+details), 10m architecture for chat app.\\n\\nFull solution: written outline + retrospective notes.",
    ),
]
