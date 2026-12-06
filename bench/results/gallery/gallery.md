# Iris VisionBench - failure gallery

Run `frontier-all` &middot; 6 model(s): gemini-4-argon, gemini-4-carbon, gemini-4-neon, gemini-4-hydrogen, gemini-3.8-flash, gemini-3.5-flash-lite &middot; 298 scored pictures-mode items &middot; 10 shown.

Truth comes from scene geometry (distances, bounding boxes, the fix checker), never from a model. Items were picked, at most 2 per job, for being instructive: **confidently wrong** (most models wrong at confidence >= 0.8), **frontier right, older wrong** (Gemini 4 models right where older ones fail), or **plausible but wrong** (the reason names the right elements, the geometry says otherwise).

Picked: 9 confidently wrong, 8 frontier right, older wrong, 7 plausible but wrong.

| # | Job | Item | Right | Conf. wrong | Tags |
|---|---|---|---|---|---|
| 1 | J1_sort | `1-J1_sort-2yn-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong, plausible but wrong |
| 2 | J1_sort | `2-J1_sort-1-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong, plausible but wrong |
| 3 | J2_who_moves | `0-J2_who_moves-0-pictures` | 3/4 | 1 | frontier right, older wrong, plausible but wrong |
| 4 | J3_fix | `6-J3_fix-3-pictures` | 0/5 | 5 | confidently wrong, plausible but wrong |
| 5 | J4_opening | `6-J4_opening-0-pictures` | 0/5 | 5 | confidently wrong, plausible but wrong |
| 6 | J5_review | `4-J5_review-3r0-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong, plausible but wrong |
| 7 | J6_new_clash | `2-J6_new_clash-0r5-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong |
| 8 | J7_pick_valid | `1-J7_pick_valid-3-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong |
| 9 | J8_spatial | `2-J8_spatial-g1order-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong, plausible but wrong |
| 10 | J9_relation | `1-J9_relation-r6-pictures` | 1/3 | 2 | confidently wrong, frontier right, older wrong |

---

## 1. J1 Sort the clash - clash identification

`1-J1_sort-2yn-pictures` &middot; seed 1 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong, plausible but wrong**

> Here are pictures of two elements labelled B and A. Is there an actual geometric clash between them: do they overlap or cut into each other? Elements that only touch, or a support carrying the other, do not count. Reply true or false in "clash".

![1-J1_sort-2yn-pictures](01-1-J1_sort-2yn-pictures.webp)

**Geometry truth:** `by_design` - source=geom.distance, distance_m=0, planted_kind=by_design, planted_distance_m=0

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `clash=False` | 0.99 | ✓ | Element A sits flush against the underside of element B as a support without overlapping or penetrating it. |  |
| gemini-3.8-flash | `clash=True` | 0.98 | ✗ (plausible) | Element A vertically intersects and penetrates into the bottom surface of element B. |  |
| gemini-3.5-flash-lite | `clash=True` | 1.00 | ✗ (plausible) | Element A intersects through element B. |  |

**Why it matters on site:** A by-design contact flagged as a clash wastes coordination hours and erodes trust in the clash report; a real clash waved through is found by the installer, with rework and delay.

---

## 2. J1 Sort the clash - clash identification

`2-J1_sort-1-pictures` &middot; seed 2 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong, plausible but wrong**

> Here are pictures of two elements labelled B and A. Is this (a) a real clash that needs fixing, (b) not touching, (c) touching by design (one supports the other)?

![2-J1_sort-1-pictures](02-2-J1_sort-1-pictures.webp)

**Geometry truth:** `not_touching` - source=geom.distance, distance_m=0.008, planted_kind=not_touching, planted_distance_m=0.008

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `answer=b` | 0.99 | ✓ | Image 5 clearly shows a vertical gap between the red pipe A and the bottom of the purple beam B, indicating they do not touch. |  |
| gemini-3.8-flash | `answer=a` | 0.95 | ✗ (plausible) | Pipe A misses the penetration opening P and clashes directly through the solid bottom of beam B. |  |
| gemini-3.5-flash-lite | `answer=a` | 1.00 | ✗ (plausible) | The pipe (A) passes directly through the beam (B), representing a physical clash that requires resolution. |  |

**Why it matters on site:** A by-design contact flagged as a clash wastes coordination hours and erodes trust in the clash report; a real clash waved through is found by the installer, with rework and delay.

---

## 3. J2 Who moves - element selection

`0-J2_who_moves-0-pictures` &middot; seed 0 &middot; 3/4 models right, 1 confidently wrong &middot; **frontier right, older wrong, plausible but wrong**

> These pictures show a clash between the elements labelled B and A. Which labelled element can move to resolve it under the given constraints? The building's frame stays put, and a padlock means that element must not move; the runs that can be rerouted are the ones that move. Give its letter in the field "mover_letter".

![0-J2_who_moves-0-pictures](03-0-J2_who_moves-0-pictures.webp)

**Geometry truth:** `B` - source=scene.planted.mover, mover=e4 [B]

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `mover_letter=B` | 0.99 | ✓ | Element A is a structural beam belonging to the building frame, while B is a service duct that can be raised to pass cleanly through opening V. |  |
| gemini-4-carbon | `mover_letter=B` | 0.98 | ✓ | Element A is a structural beam belonging to the building frame with penetrations, while B is a service run that can be rerouted through opening V or beneath A. |  |
| gemini-3.8-flash | `mover_letter=B` | 0.98 | ✓ | Element B is a service run that can be raised to pass cleanly through opening V in the beam. |  |
| gemini-3.5-flash-lite | `mover_letter=A` | 1.00 | ✗ (plausible) | Element A can be rerouted through the wall openings while element B is fixed. |  |

**Why it matters on site:** Asking the wrong trade to move (or moving locked structure) turns a cheap reroute into a structural change request or a fix that is rejected at review.

---

## 4. J3 Propose a fix - movement estimation

`6-J3_fix-3-pictures` &middot; seed 6 &middot; 0/5 models right, 5 confidently wrong &middot; **confidently wrong, plausible but wrong**

> These pictures show a clash between the elements labelled B and A. Propose one straight move of the element that should move so the clash is gone with a clear gap all round and nothing new is hit. Give the element's letter in "element", the direction (up, down, north, south, east or west; use the compass in the pictures) in "direction", and how far to move it, in millimetres, as a whole number in the distance field.…

![6-J3_fix-3-pictures](04-6-J3_fix-3-pictures.webp)

**Geometry truth:** `element=A, direction=down, distance_mm=132, via_opening=None`

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `element=A, direction=down, distance_mm=75, via_opening=None` | 0.95 | ✗ (plausible) | Element B is fixed; moving element A down by 75 mm resolves the minor overlap at the top of A while maintaining a clear gap. | clearance 20 mm to e9 [B] < required 25 mm |
| gemini-4-carbon | `element=A, direction=up, distance_mm=300, via_opening=None` | 0.95 | ✗ (plausible) | Element B is fixed and element A rests on a slab below, so lifting A up by 300 mm clears the top of B with a 50 mm gap into open space. | not allowed: e10 [A] may not move up; clearance -126 mm to e3 [F] < required 25 mm; new hits: e3 [F] |
| gemini-4-hydrogen | `element=A, direction=up, distance_mm=300, via_opening=None` | 0.90 | ✗ (plausible) | B is fixed and A rests on the floor slab, so moving A up 300 mm clears B's top with a clear gap and avoids the slab. | not allowed: e10 [A] may not move up; clearance -126 mm to e3 [F] < required 25 mm; new hits: e3 [F] |
| gemini-3.8-flash | `element=A, direction=down, distance_mm=60, via_opening=None` | 0.95 | ✗ (plausible) | Moving element A downwards by 60 mm resolves the vertical clash with fixed element B. | clearance 5 mm to e9 [B] < required 25 mm |
| gemini-3.5-flash-lite | `element=A, direction=south, distance_mm=500, via_opening=None` | 1.00 | ✗ (plausible) | Moving element A south resolves the clash with element B while maintaining clearance. | clash not gone: still -55 mm into the clash partner; clearance -82 mm to e2 [K] < required 25 mm; new hits: e… |

**Why it matters on site:** A move that is right in direction but wrong in distance still clashes or eats ceiling void; the crew finds out with the hangers already set.

---

## 5. J4 Pick an opening - opening selection

`6-J4_opening-0-pictures` &middot; seed 6 &middot; 0/5 models right, 5 confidently wrong &middot; **confidently wrong, plausible but wrong**

> The pictures show openings labelled P. Which openings can the element labelled A pass through with a clear gap all round? List every opening letter that works in "fitting" (an empty list if none does).

![6-J4_opening-0-pictures](05-6-J4_opening-0-pictures.webp)

**Geometry truth:** `[P]` - source=geom.fits, clearance_m=0.025

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `fitting=[]` | 0.99 | ✗ (plausible) | Element A is vertically misaligned with opening P and clashes with the lower portion of element B without a clear gap. |  |
| gemini-4-carbon | `fitting=[]` | 0.98 | ✗ (plausible) | Element A is wider than opening P and clashes with element B, leaving no clear gap around it. |  |
| gemini-4-hydrogen | `fitting=[]` | 0.98 | ✗ (plausible) | Element A sits below opening P, clashing with the lower solid part of B, and extends past the east edge of P, so it cannot pass through with a clear gap. |  |
| gemini-3.8-flash | `fitting=[]` | 0.95 | ✗ (plausible) | Opening P is significantly narrower than the width of element A, preventing it from passing through with a clear gap. |  |
| gemini-3.5-flash-lite | `fitting=[]` | 1.00 | ✗ (plausible) | Element A completely intersects and blocks opening P without leaving any clear gap all around. |  |

**Why it matters on site:** Routing through an opening the service does not fit means field coring or a cut in a structural member - or a valid opening ignored and a longer, costlier detour.

---

## 6. J5 Review a fix - resolution validity

`4-J5_review-3r0-pictures` &middot; seed 4 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong, plausible but wrong**

> The first 1 picture(s) show elements B and A clashing; the last 1 picture(s) show the same place after a proposed move of element B. Does this move resolve the original clash between B and A, so that they no longer overlap? Judge only that clash; ignore anything else the move might cause. Reply true or false in "resolved".

![4-J5_review-3r0-pictures](06-4-J5_review-3r0-pictures.webp)

**Geometry truth:** `resolved (good)` - checker: fix passes: ok

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `resolved=True` | 0.95 | ✓ | Element B has been lowered so that element A now passes completely above its top surface without overlapping. |  |
| gemini-3.8-flash | `resolved=False` | 0.98 | ✗ (plausible) | The pipe A still intersects the top portion of box B after the move. |  |
| gemini-3.5-flash-lite | `resolved=False` | 1.00 | ✗ (plausible) | Element A and element B still intersect significantly in the second image. |  |

**Why it matters on site:** An approved fix that still clashes (or a good fix rejected) means rework on site: the clash is only found again when the material is already hung.

---

## 7. J6 New clash? - new clash detection

`2-J6_new_clash-0r5-pictures` &middot; seed 2 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong**

> The first 1 picture(s) show elements A and B clashing; the last 1 picture(s) show the same place after a proposed move of element B. Does the move introduce a new clash: does B now hit, or end up hard against, any element other than A and B that it was clear of before? Judge only new clashes, not whether the original one is gone. Reply true or false in "new_clash".

![2-J6_new_clash-0r5-pictures](07-2-J6_new_clash-0r5-pictures.webp)

**Geometry truth:** `new clash` - checker: move hits e5 [D] (new, within 25 mm)

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `new_clash=True` | 0.95 | ✓ | After the move, pipe B occupies the same space and clashes with the existing grey pipe near opening P. |  |
| gemini-3.8-flash | `new_clash=False` | 0.95 | ✗ | Element B does not intersect or touch any third element; it remains completely clear of the surrounding slab, column, and fixed zone. |  |
| gemini-3.5-flash-lite | `new_clash=False` | 1.00 | ✗ | The relocated pipe B does not intersect or touch any other element besides its original target. |  |

**Why it matters on site:** A fix that quietly creates a new clash just moves the problem to another trade, surfacing later as a fresh RFI and rework.

---

## 8. J7 Pick the valid fixes - resolution validity

`1-J7_pick_valid-3-pictures` &middot; seed 1 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong**

> The first picture shows elements B and A clashing. The next 4 pictures show 4 proposed solutions, numbered 1 to 4 in the order shown; each moves one labelled element. A solution is valid only if the clash between B and A is gone with a clear gap all round, the moved element keeps a clear gap from everything else, no part of the building's frame is moved, and no element with a padlock is moved. Which solutions are va…

![1-J7_pick_valid-3-pictures](08-1-J7_pick_valid-3-pictures.webp)

**Geometry truth:** `valid [3]`

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `valid=[3]` | 0.95 | ✓ | Only solution 3 moves the unlocked element B to create a clear gap from fixed element A without clashing with the slab above. | valid [3]: all picked right |
| gemini-3.8-flash | `valid=[2]` | 0.95 | ✗ | Solution 2 moves element B downwards, resolving the clash with fixed pipe A while keeping a clear gap from all surrounding elements. | picked 2, invalid: locked: e8 [A] must not move; missed 3, valid (least clearance 82 mm) |
| gemini-3.5-flash-lite | `valid=[2, 3]` | 0.95 | ✗ | Solutions 2 and 3 move element B or element A without violating the fixed constraints or causing new clashes. | picked 2, invalid: locked: e8 [A] must not move |

**Why it matters on site:** An approved fix that still clashes (or a good fix rejected) means rework on site: the clash is only found again when the material is already hung.

---

## 9. J8 Spatial reasoning - spatial reasoning

`2-J8_spatial-g1order-pictures` &middot; seed 2 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong, plausible but wrong**

> The pictures show labelled elements. Order A, B, C and D from lowest to highest. List all 4 letters in "order", lowest first.

![2-J8_spatial-g1order-pictures](09-2-J8_spatial-g1order-pictures.webp)

**Geometry truth:** `[C, D, A, B]` - source=geom.bbox, axis=z

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `order=[C, D, A, B]` | 0.85 | ✓ | Pipe C runs lowest beneath the slab, pipe D intersects the lower part of duct A at P, and duct A sits slightly lower than slab B. |  |
| gemini-3.8-flash | `order=[D, C, A, B]` | 0.95 | ✗ (plausible) | D is on the low-level pipe penetration, C is at the bottom of opening Q, A is at the mid-height of opening Q, and B is at the top of opening Q. |  |
| gemini-3.5-flash-lite | `order=[C, A, B, D]` | 1.00 | ✗ | Z-coordinates of the labeled points determine the vertical height order from lowest to highest. |  |

**Why it matters on site:** Misreading which element sits higher puts services in the wrong install sequence and at the wrong hanger heights - errors that compound across a whole floor.

---

## 10. J9 Element relation - relationship understanding

`1-J9_relation-r6-pictures` &middot; seed 1 &middot; 1/3 models right, 2 confidently wrong &middot; **confidently wrong, frontier right, older wrong**

> The pictures show labelled elements. What is the relationship between B and D? Choose the first that applies: "passes_through" (one runs through an opening in the other), "supports" (one carries the other by design), "clashes" (they overlap or cut into each other), "touches" (they are in contact without overlapping), "crosses" (they run across each other at an angle without touching), "parallel" (they run side by si…

![1-J9_relation-r6-pictures](10-1-J9_relation-r6-pictures.webp)

**Geometry truth:** `parallel` - source=scene.relations, distance_m=0.07, min_margin_m=0.03

| Model | Answer | Conf. | | Reason (model) | Geometry check |
|---|---|---|---|---|---|
| gemini-4-argon | `relation=parallel` | 0.95 | ✓ | Element B and element D run in the same direction one above the other with a small gap between them, separated by the red support bar C. |  |
| gemini-3.8-flash | `relation=touches` | 0.95 | ✗ | The bottom surface of element D rests directly on the top surface of element B with their faces in contact and without any geometric overlap. |  |
| gemini-3.5-flash-lite | `relation=clashes` | 0.90 | ✗ | Element D intersects with element B, overlapping in 3D space. |  |

**Why it matters on site:** Confusing 'touches/supports' with 'clashes' (or the reverse) either buries real clashes in noise or tells a crew to cut a support that is there by design.

---
