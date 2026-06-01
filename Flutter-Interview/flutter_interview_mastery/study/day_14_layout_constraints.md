# Day 14 — Layout Constraints & Flex

**40-Day Flutter Mastery Course** · **Day 14 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 13](day_13_setstate_lifecycle.md)  
**Canonical Q-IDs:** `FF-B4` `LS-*`

---

## Learning objectives

- Explain constraints go down, sizes up
- Use Row/Column/Expanded/Flexible
- Pick LayoutBuilder vs MediaQuery
- Fix overflow errors

---

## Topic Overview & Deep Engineering Theory

### 1. Constraints go down, sizes up

Parents pass BoxConstraints to children; children pick a size within min/max and report size up. Unbounded axes (e.g., Column in vertical scroll) need Flexible or shrink-wrapping.

**Engineering why:** Layout overflow questions test whether you understand the constraint algorithm.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Putting ListView inside Column without Expanded or shrinkWrap.
### 2. Row, Column, Expanded, Flexible

Row/Column are Flex widgets. Expanded forces a child to fill remaining space (tight flex). Flexible allows a child to shrink but not necessarily grow to max.

**Engineering why:** Flex layouts appear in every product screen — interviewers watch for Expanded vs Flexible nuance.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Using multiple Expanded without flex ratios when proportions matter.
### 3. LayoutBuilder vs MediaQuery

MediaQuery.sizeOf(context) reflects screen dimensions. LayoutBuilder gives the parent’s max constraints — better for split panes and nested responsive regions.

**Engineering why:** Responsive UI questions compare screen-level vs parent-level sizing.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Reading MediaQuery in deeply nested widgets when parent constraints differ from screen.
### 4. Fixing RenderFlex overflow

Overflow happens when non-flex children exceed main-axis space. Fixes: wrap in Expanded/Flexible, scroll with SingleChildScrollView, or reduce intrinsic sizes.

**Engineering why:** Overflow stripes are a classic live-debugging moment in interviews.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Adding random SizedBox spacing without checking total height.


---

## Production-Grade Runnable Code Example

Copy into `day_14_lab.dart` (Days 1–10) or `lib/day_14_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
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
```

**Run:**

```bash
flutter create day_14_lab && cd day_14_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. Constraints go down, sizes up (Tier-1 frequency)

**Question:** How does **Constraints go down, sizes up** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I explain constraints flow down and sizes up. A yellow-black stripe overflow means a child asked for more space than the parent allowed — fix by Expanded, Flexible, FittedBox, or scroll.

**Interviewer mindset:** Sketch tight vs loose constraints on a whiteboard.
### Q2. Row, Column, Expanded, Flexible (Tier-1 frequency)

**Question:** How does **Row, Column, Expanded, Flexible** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For a sidebar plus content row I use Expanded on the main pane. Flexible with FlexFit.loose when a child should size to content but cap at remaining space.

**Interviewer mindset:** Expanded is Flexible with flex 1 and tight fit.
### Q3. LayoutBuilder vs MediaQuery (Tier-1 frequency)

**Question:** How does **LayoutBuilder vs MediaQuery** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I use MediaQuery for global breakpoints and LayoutBuilder when a widget must react to its slot width inside a master-detail layout.

**Interviewer mindset:** Prefer LayoutBuilder over hard-coded pixel breakpoints inside reusable widgets.
### Q4. Fixing RenderFlex overflow (Tier-1 frequency)

**Question:** How does **Fixing RenderFlex overflow** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I read the error axis (horizontal/vertical), identify the Flex parent, then either flex the child or make the parent scrollable.

**Interviewer mindset:** Run with debugPaintSizeEnabled to visualize constraints.
### Q5. Constraints direction?

**Senior answer:** Down from parent to child; sizes reported up.
### Q6. Expanded vs Flexible?

**Senior answer:** Expanded forces fill (tight flex); Flexible can be loose or tight.
### Q7. When ListView in Column overflows?

**Senior answer:** Column gives unbounded height; wrap ListView in Expanded or use shrinkWrap carefully.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** Constraints direction?

<details>
<summary>Click to reveal answer & explanation</summary>

Down from parent to child; sizes reported up.

</details>

**2.** Expanded vs Flexible?

<details>
<summary>Click to reveal answer & explanation</summary>

Expanded forces fill (tight flex); Flexible can be loose or tight.

</details>

**3.** When ListView in Column overflows?

<details>
<summary>Click to reveal answer & explanation</summary>

Column gives unbounded height; wrap ListView in Expanded or use shrinkWrap carefully.

</details>

**4.** LayoutBuilder provides?

<details>
<summary>Click to reveal answer & explanation</summary>

Parent max width/height at that point in the tree.

</details>

**5.** MediaQuery vs LayoutBuilder?

<details>
<summary>Click to reveal answer & explanation</summary>

MediaQuery is screen; LayoutBuilder is local parent slot.

</details>

**6.** What causes yellow-black stripes?

<details>
<summary>Click to reveal answer & explanation</summary>

RenderFlex overflow — child bigger than parent on main axis.

</details>

**7.** FlexFit.tight?

<details>
<summary>Click to reveal answer & explanation</summary>

Child must occupy all allocated flex space.

</details>

**8.** CrossAxisAlignment.stretch?

<details>
<summary>Click to reveal answer & explanation</summary>

Children expand to cross-axis max constraint.

</details>

**9.** Intrinsic dimensions?

<details>
<summary>Click to reveal answer & explanation</summary>

Widgets like Text measure content size before layout.

</details>

**10.** SafeArea purpose?

<details>
<summary>Click to reveal answer & explanation</summary>

Pads for notches/system UI using MediaQuery padding.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 15: Scrolling, Lists & Slivers](day_15_scrolling_slivers.md)** (Continue the path.)
