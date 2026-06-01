# Day 15 — Scrolling, Lists & Slivers

**40-Day Flutter Mastery Course** · **Day 15 of 40**  
**Phase:** Phase 2 — Core Flutter UI (Days 11–18)  
**Time:** 4–5 hours · **Prerequisites:** [Day 14](day_14_layout_constraints.md)  
**Canonical Q-IDs:** `FF-I3`

---

## Learning objectives

- Compare ListView vs ListView.builder
- Use CustomScrollView slivers basics
- Avoid nested scroll conflicts
- Implement pull-to-refresh pattern

---

## Topic Overview & Deep Engineering Theory

### 1. ListView vs ListView.builder

ListView with children builds all items eagerly. ListView.builder creates items on demand as they scroll into view.

**Engineering why:** Memory questions on long lists are common — builders lazy-instantiate children.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** ListView(children: hugeList) for feed with 10k items.
### 2. CustomScrollView and slivers

CustomScrollView hosts slivers — SliverAppBar, SliverList, SliverGrid — sharing one scroll physics.

**Engineering why:** Collapsing app bars and heterogeneous scroll content use slivers.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Mixing shrinkWrap ListView inside Column instead of slivers.
### 3. Nested scroll and primary scroll

Each scrollable needs a clear scroll direction and often a PrimaryScrollController. Nested scroll views fight over drag gestures.

**Engineering why:** Nested scrolling bugs show up in product apps with tabs and lists.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Two vertical ListViews without NestedScrollView — scroll conflict.
### 4. Pull-to-refresh pattern

RefreshIndicator wraps a scrollable and triggers onPull when overscroll at top.

**Engineering why:** RefreshIndicator integrates with scrollable physics for data reload UX.

**Under the hood:** Interviewers expect you to connect this concept to runtime behavior — memory, rebuild scope, or IO scheduling — not syntax alone.

**Critical gotchas:** Forgetting to return Future from onRefresh.


---

## Production-Grade Runnable Code Example

Copy into `day_15_lab.dart` (Days 1–10) or `lib/day_15_lab.dart` (Days 11–40). Type it manually once, then run.

```dart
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
```

**Run:**

```bash
flutter create day_15_lab && cd day_15_lab
# paste example into lib/main.dart
flutter pub get && flutter run
```

---

## Enterprise-Level Interview Q&A (Senior Perspective)

### Q1. ListView vs ListView.builder (Tier-1 frequency)

**Question:** How does **ListView vs ListView.builder** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** For hundreds of rows I always use ListView.builder (or SliverList) so build cost scales with visible items, not total count.

**Interviewer mindset:** Mention itemExtent for fixed-height performance wins.
### Q2. CustomScrollView and slivers (Tier-1 frequency)

**Question:** How does **CustomScrollView and slivers** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** When I need pinned headers plus lists and grids in one scrollable I switch from ListView to CustomScrollView with slivers.

**Interviewer mindset:** Use SliverPadding and SliverToBoxAdapter for one-off widgets.
### Q3. Nested scroll and primary scroll (Tier-1 frequency)

**Question:** How does **Nested scroll and primary scroll** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I avoid nested vertical scrollables; use CustomScrollView slivers or enable primary: false on inner lists with coordinated controllers.

**Interviewer mindset:** NestedScrollView pairs header slivers with body list cleanly.
### Q4. Pull-to-refresh pattern (Tier-1 frequency)

**Question:** How does **Pull-to-refresh pattern** work in Dart/Flutter, and what production pitfalls have you seen?

**Senior answer:** I wrap ListView.builder with RefreshIndicator, call repository reload in onRefresh, return the Future so the indicator dismisses correctly.

**Interviewer mindset:** List must be scrollable even with few items — use AlwaysScrollableScrollPhysics.
### Q5. ListView.builder advantage?

**Senior answer:** Lazy build — only visible items constructed.
### Q6. CustomScrollView?

**Senior answer:** Single scroll view composing multiple slivers.
### Q7. SliverAppBar pinned?

**Senior answer:** Header stays visible while body scrolls.


---

## Interactive Daily Quiz & Self-Assessment Checklist

Score **8/10+** before proceeding.

**1.** ListView.builder advantage?

<details>
<summary>Click to reveal answer & explanation</summary>

Lazy build — only visible items constructed.

</details>

**2.** CustomScrollView?

<details>
<summary>Click to reveal answer & explanation</summary>

Single scroll view composing multiple slivers.

</details>

**3.** SliverAppBar pinned?

<details>
<summary>Click to reveal answer & explanation</summary>

Header stays visible while body scrolls.

</details>

**4.** RefreshIndicator requirement?

<details>
<summary>Click to reveal answer & explanation</summary>

Child must be scrollable overscrollable at top.

</details>

**5.** primary scroll controller?

<details>
<summary>Click to reveal answer & explanation</summary>

Coordinates scroll with AppBar and NestedScrollView.

</details>

**6.** itemExtent benefit?

<details>
<summary>Click to reveal answer & explanation</summary>

Skips layout measurement for fixed-height rows.

</details>

**7.** shrinkWrap true cost?

<details>
<summary>Click to reveal answer & explanation</summary>

Lays out all children — avoid in long lists.

</details>

**8.** ScrollPhysics?

<details>
<summary>Click to reveal answer & explanation</summary>

Controls bounce, clamping, and parent delegation.

</details>

**9.** Cache extent?

<details>
<summary>Click to reveal answer & explanation</summary>

Builds off-screen items for smoother scroll.

</details>

**10.** Nested scroll fix?

<details>
<summary>Click to reveal answer & explanation</summary>

NestedScrollView or CustomScrollView slivers.

</details>


### Self-assessment checklist

- [ ] I explained each theory subsection aloud without notes (30–90s each)
- [ ] I ran and modified the production example
- [ ] I answered enterprise Q&A at senior depth
- [ ] Quiz score ≥ 8/10

---

## Next day

→ **[Day 16: Input, Focus & Gestures](day_16_input_gestures.md)** (Continue the path.)
