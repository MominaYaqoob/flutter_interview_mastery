#!/usr/bin/env python3
"""Generate day_03 through day_40 markdown for the 40-day Flutter interview course."""
from __future__ import annotations

from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT
MASTERY = "../flutter_interview_mastery"


def day_header(n: int, title: str, phase: str, prereq: str, qids: str) -> str:
    return f"""# Day {n} — {title}

**Course:** 40-Day Flutter Interview Mastery · **Day {n} of 40**  
**Phase:** {phase}  
**Time:** 4–5 hours  
**Prerequisites:** {prereq}  
**Canonical Q-IDs:** {qids}

---

## Learning objectives

"""


def block(title: str, why: str, theory: str, interview: str, code: str, protip: str, traps: str, lang: str = "dart") -> str:
    fence = "dart" if lang == "dart" else "dart"
    return f"""### {title}

#### Why it matters (interview context)

{why}

#### Theory

{theory}

#### Interview answer (30–90 seconds)

{interview}

#### Production code

```{fence}
{code.strip()}
```

#### Pro-tip / Interviewer mindset

{protip}

#### Common traps

{traps}

---

"""


def how_to_run(n: int) -> str:
    if n <= 7:
        return """## How to run today's code

1. Install Dart: https://dart.dev/get-dart  
2. Create `dart_practice/day{0:02d}/` and save examples as `.dart` files.  
3. Run:

```bash
dart run your_file.dart
```

Day {0} uses pure Dart — no Flutter SDK required yet.

---

""".format(n)
    return """## How to run today's code

1. Install Flutter: https://docs.flutter.dev/get-started/install  
2. From the mastery repo:

```bash
cd ../flutter_interview_mastery
flutter pub get
flutter run
```

3. Or create a new app: `flutter create day{0:02d}_lab` and paste examples into `lib/main.dart`.

---

""".format(n)


def footer(
    n: int,
    title: str,
    quiz_lines: list[str],
    answer_lines: list[str],
    checkpoint_rows: list[tuple[str, str]],
    project_md: str,
    next_title: str,
    next_file: str,
) -> str:
    quiz = "\n".join(f"{i}. {q}" for i, q in enumerate(quiz_lines, 1))
    answers = "\n".join(f"{i}. {a}" for i, a in enumerate(answer_lines, 1))
    rows = "\n".join(f"| {a} | `{b}` |" for a, b in checkpoint_rows)
    return f"""## Try it yourself

{project_md}

---

## Day quiz

Try without looking back first.

{quiz}

### Quiz answers

{answers}

---

## Completion checklist

- [ ] Read all concept blocks and explained each out loud (30–90 second answers)
- [ ] Typed and ran every code example
- [ ] Completed the try-it-yourself exercise without peeking
- [ ] Scored 8/10 or better on the day quiz
- [ ] Opened at least one checkpoint demo in `flutter_interview_mastery`

---

## Checkpoint — repo cross-links

| Resource | Path |
|----------|------|
| MASTER_INDEX | [`{MASTERY}/MASTER_INDEX.md`]({MASTERY}/MASTER_INDEX.md) |
{rows}

---

## Tomorrow

**Day {n + 1}** — [{next_title}]({next_file})

"""


def build_day(meta: dict) -> str:
    n = meta["n"]
    content = day_header(n, meta["title"], meta["phase"], meta["prereq"], meta["qids"])
    for obj in meta["objectives"]:
        content += f"- {obj}\n"
    content += "\n---\n\n"
    content += how_to_run(n)
    lang = "dart" if n <= 7 else "dart"
    for b in meta["blocks"]:
        content += block(
            b["title"],
            b["why"],
            b["theory"],
            b["interview"],
            b["code"],
            b["protip"],
            b["traps"],
            lang=b.get("lang", lang),
        )
    content += footer(
        n,
        meta["title"],
        meta["quiz"],
        meta["answers"],
        meta["checkpoint"],
        meta["project"],
        meta["next_title"],
        meta["next_file"],
    )
    return content


# ---------------------------------------------------------------------------
# Day definitions (3–40)
# ---------------------------------------------------------------------------

def _d3() -> dict:
    return {
        "n": 3,
        "file": "day_03_oop_classes.md",
        "title": "OOP — Classes & Encapsulation",
        "phase": "1 — Dart Foundation",
        "prereq": "[Day 2 — Async, Streams & Generics](day_02_async_streams_generics.md)",
        "qids": "`DF-B-Q04`–`DF-B-Q07`, OOP modeling",
        "next_title": "Inheritance & Polymorphism",
        "next_file": "day_04_inheritance.md",
        "objectives": [
            "Model domain entities with immutable classes and named constructors",
            "Apply encapsulation with private fields, getters, and validation",
            "Explain factory constructors and `copyWith` in interviews",
            "Build a small banking domain model in pure Dart",
        ],
        "checkpoint": [
            ("Collections demo", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/04_collections_in_dart_list_set_map.dart"),
            ("Exception handling", f"{MASTERY}/lib/02_dart_fundamentals/beginner/01_core_language/05_exception_handling_in_dart_try_catch.dart"),
            ("Q-IDs", "`DF-B-Q04`–`DF-B-Q07`"),
        ],
        "blocks": [
            {
                "title": "Classes, fields, and encapsulation",
                "why": "You will be asked to model `User`, `Order`, or `Product` on a whiteboard. Clean classes show you think in domain terms, not random maps.",
                "theory": "A **class** is a blueprint; an **object** is an instance. Prefer `final` fields for immutability. Use `_private` fields with public getters when you need invariants (non-negative balance, trimmed email).",
                "interview": "I group state and behavior in a class, keep fields `final` when possible, and hide mutable state behind methods like `deposit` that validate input. That prevents callers from breaking invariants.",
                "code": dedent("""
                    class BankAccount {
                      BankAccount._(this._balanceCents);
                      factory BankAccount.open({int initialCents = 0}) {
                        if (initialCents < 0) {
                          throw ArgumentError.value(initialCents, 'initialCents', 'Cannot be negative');
                        }
                        return BankAccount._(initialCents);
                      }

                      int _balanceCents;
                      int get balanceCents => _balanceCents;

                      void deposit(int cents) {
                        if (cents <= 0) throw ArgumentError('Deposit must be positive');
                        _balanceCents += cents;
                      }

                      void withdraw(int cents) {
                        if (cents <= 0) throw ArgumentError('Withdraw must be positive');
                        if (cents > _balanceCents) throw StateError('Insufficient funds');
                        _balanceCents -= cents;
                      }

                      @override
                      String toString() => 'BankAccount(balance: \\$$balanceCents cents)';
                    }

                    void main() {
                      final acct = BankAccount.open(initialCents: 5000);
                      acct.deposit(2000);
                      try {
                        acct.withdraw(10000);
                      } on StateError catch (e) {
                        print('Blocked: $e');
                      }
                      print(acct);
                    }
                """),
                "protip": "Mention **invariants** explicitly — interviewers listen for 'balance never negative' not just syntax.",
                "traps": "Public mutable fields; forgetting validation in setters/constructors; using `double` for money instead of cents.",
            },
            {
                "title": "Named constructors and `required`",
                "why": "Flutter models use named constructors (`User.guest()`, `fromJson`) constantly in code reviews.",
                "theory": "Generative constructors create instances. **Named constructors** clarify intent. **`required`** on named parameters forces callers to pass non-nullable values at compile time.",
                "interview": "Named constructors document alternate creation paths. I use `required` for non-nullable named params so the analyzer enforces completeness at every call site.",
                "code": dedent("""
                    class Session {
                      Session.user({required this.userId, required this.token})
                          : isGuest = false;
                      Session.guest()
                          : userId = 'guest',
                            token = '',
                            isGuest = true;

                      final String userId;
                      final String token;
                      final bool isGuest;

                      bool get isAuthenticated => !isGuest && token.isNotEmpty;
                    }

                    void main() {
                      final guest = Session.guest();
                      final user = Session.user(userId: 'u42', token: 'abc123');
                      print('Guest auth? ${guest.isAuthenticated}');
                      print('User auth? ${user.isAuthenticated}');
                    }
                """),
                "protip": "Contrast `Session.guest()` vs a boolean flag — named constructors reduce invalid states.",
                "traps": "Overusing named constructors when a single constructor with optional params is clearer.",
            },
            {
                "title": "Factory constructors and JSON boundaries",
                "why": "API integration questions always touch `fromJson` and validation at the boundary.",
                "theory": "A **factory** constructor can return cached instances, subtypes, or parse maps. Validate external data once, then construct immutable domain objects.",
                "interview": "Factories are ideal for `fromJson` because parsing can fail or return a subtype. I throw `FormatException` on bad input and keep the domain class immutable.",
                "code": dedent("""
                    class Product {
                      Product._({required this.sku, required this.title, required this.priceCents});
                      factory Product.fromJson(Map<String, dynamic> json) {
                        final sku = json['sku'];
                        final title = json['title'];
                        final price = json['price_cents'];
                        if (sku is! String || title is! String || price is! int) {
                          throw const FormatException('Invalid product JSON');
                        }
                        if (price < 0) throw FormatException('Negative price for $sku');
                        return Product._(sku: sku, title: title, priceCents: price);
                      }

                      final String sku;
                      final String title;
                      final int priceCents;

                      Map<String, dynamic> toJson() => {
                            'sku': sku,
                            'title': title,
                            'price_cents': priceCents,
                          };
                    }

                    void main() {
                      final p = Product.fromJson({
                        'sku': 'A1',
                        'title': 'Keyboard',
                        'price_cents': 7999,
                      });
                      print(p.toJson());
                    }
                """),
                "protip": "Say you would use `json_serializable` in production but hand-write `fromJson` in interviews to show understanding.",
                "traps": "Casting without checks (`as String` on null); mutable models after parsing.",
            },
            {
                "title": "`copyWith` for immutable updates",
                "why": "Flutter UI rebuilds favor immutable models; `copyWith` is the standard update pattern.",
                "theory": "`copyWith` returns a new instance with selective overrides. It avoids mutating shared references that widgets might hold.",
                "interview": "For immutable data classes I expose `copyWith` so state layers can apply partial updates without mutation. It pairs well with `==` and `hashCode` if you implement value equality.",
                "code": dedent("""
                    class CartLine {
                      const CartLine({required this.sku, required this.qty, required this.unitCents});
                      final String sku;
                      final int qty;
                      final int unitCents;
                      int get lineTotal => qty * unitCents;

                      CartLine copyWith({int? qty, int? unitCents}) {
                        return CartLine(
                          sku: sku,
                          qty: qty ?? this.qty,
                          unitCents: unitCents ?? this.unitCents,
                        );
                      }
                    }

                    void main() {
                      var line = const CartLine(sku: 'mouse', qty: 1, unitCents: 2999);
                      line = line.copyWith(qty: 3);
                      print('Line total: ${line.lineTotal} cents');
                    }
                """),
                "protip": "Mention `freezed` / `built_value` for production — then show you know what they generate.",
                "traps": "Forgetting `?? this.field` and accidentally nulling fields; mutating instead of reassigning.",
            },
        ],
        "quiz": [
            "What is encapsulation and why use private `_fields`?",
            "When should you use a factory constructor?",
            "Difference between `final` instance fields and `const` constructors?",
            "Why store money as integer cents?",
            "What does `required` enforce?",
            "How does `copyWith` support immutability?",
            "Why validate in `fromJson`?",
            "Class vs object — one sentence each?",
            "When is a named constructor better than optional parameters?",
            "What exception type fits bad user input vs programmer error?",
        ],
        "answers": [
            "Encapsulation hides internal state and exposes a safe API; private fields prevent invalid direct mutation.",
            "Alternate construction: parsing JSON, caches, returning subtypes.",
            "`final` fields are set per instance at runtime; `const` constructors create compile-time canonical instances when all fields are compile-time constants.",
            "Avoid floating-point rounding errors in financial calculations.",
            "Callers must supply non-nullable named arguments at compile time.",
            "It creates a new object with updated fields without mutating the old one.",
            "External JSON is untrusted; validate once at the boundary.",
            "Class = blueprint; object = instance of that blueprint.",
            "When creation paths have different invariants (guest vs authenticated user).",
            "`ArgumentError` / `FormatException` for bad input; `StateError` for illegal state transitions.",
        ],
        "project": dedent("""
            **Task:** Implement `LibraryBook` with `isbn`, `title`, `availableCopies`. Use a private field, `borrow()` and `returnCopy()` with validation, `copyWith`, and `fromJson`.

            **Full solution:**

            ```dart
            class LibraryBook {
              LibraryBook._({required this.isbn, required this.title, required this.availableCopies});
              factory LibraryBook.fromJson(Map<String, dynamic> j) => LibraryBook._(
                    isbn: j['isbn'] as String,
                    title: j['title'] as String,
                    availableCopies: j['copies'] as int,
                  );

              final String isbn;
              final String title;
              final int availableCopies;

              void borrow() {
                if (availableCopies <= 0) throw StateError('No copies');
              }

              LibraryBook copyWith({int? availableCopies}) => LibraryBook._(
                    isbn: isbn,
                    title: title,
                    availableCopies: availableCopies ?? this.availableCopies,
                  );
            }
            ```
        """),
    }


# Additional days loaded from content module below
from generate_days_3_40_content import DAYS_4_TO_40  # noqa: E402

ALL_DAYS = [_d3(), *DAYS_4_TO_40]


def main() -> None:
    created: list[tuple[str, int]] = []
    for meta in ALL_DAYS:
        path = OUT / meta["file"]
        text = build_day(meta)
        path.write_text(text, encoding="utf-8")
        lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
        created.append((meta["file"], lines))
        print(f"Wrote {path.name}: {lines} lines")
    print("\n--- Summary ---")
    for name, count in created:
        print(f"  {name}: {count}")
    print(f"Total files: {len(created)}")


if __name__ == "__main__":
    main()
