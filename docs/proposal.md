# How much of the look survives as parts are removed: part-budget redesign by agents

Research plan · updated 2026-11-30 · Status: the task, the data and the run environment are fixed and working; a pilot
on 6 originals is done; the evaluation is not built yet; the method is preliminary and its evidence is thin.

---

## 1. Story

AI agents are moving from writing code to designing physical things: mechanical parts, assemblies, brick models. A
physical thing differs from code in that every part has a price. Cost, weight and assembly time are all counted per
part. So the skill of designing a physical thing is not only to make it, but to make it with few parts. We call this
skill **design economy**: keeping what matters most about an object while using fewer parts.

Design economy is easiest to see in brick models, because what matters most about a brick model is how it looks. The
same aircraft exists as a 200-piece model and as a 50-piece model. The second is not the first with pieces taken
away. It is a new design: proportions and building technique change, and still everyone sees the same aircraft. Such a
redesign asks for two things. One is to think: decide which features must stay and what the small version should look
like. The other is to build: make it from the parts at hand. The fewer the parts, the harder both become and the more
of the look is lost. A designer's economy shows in this trade-off: halve the parts, and how much of the look is left?

Current evaluations cannot measure this trade-off. Design benchmarks give a text and check whether the output is
valid and matches the description; the number of parts costs nothing. Reconstruction benchmarks give enough parts and
ask for a copy of the original. Both take one point, at the end where parts are plentiful. How much of the look an
agent keeps as parts are removed has not been measured.

We propose [name], the first benchmark of redesign by agents under a part budget. Each item gives an original by a
professional designer and a part limit. Using only the parts of the original, the agent designs a new version that
looks as much like the original as possible. The limit is three quarters, one half, one quarter and one eighth of the
original's part count. A checker first decides whether the output can be built and stands. How much of the look is kept
is measured by how many of the original's features remain: we list the features of each original and check, one by
one, whether the small version still has them.

In the pilot, agents could say which features of an original matter, but did not settle well how coarse the small
version should be overall or what its proportions should be. From this we derive a simple method: merge the parts of
the original, step by step, into as many boxes as the part limit allows, and give the agent a picture of them as a
rough reference of the shape.

[Results to be filled in. For now there is only the pilot, see sections 5 and 6.]

> This update changed only the factual parts of this section: four levels instead of three, "features that remain"
> instead of "can it be recognised" as the measure, and one added paragraph on the method. The story itself has not
> been rewritten; that waits for the experiments.

---

## 2. Task (fixed)

### The item

- **Given**: the original's model file, pictures from four sides, its part list; a part limit.
- **Asked**: design a new version that looks as much like the original as possible.
- **Required**:
  - at most as many parts as the limit;
  - only parts of the original, and of each part in each colour no more than the original has;
  - one connected object;
  - exact joins, no parts running into each other, and it stands.
- **Limits**: three quarters, one half, one quarter, one eighth of the original's part count. Each level is a
  separate run. The agent sees only the original, never what it did at another level. The four levels then differ in
  nothing but the limit.

### How the agent works

- The environment is BrickAgent. The agent writes one file, `build.py`, which places and joins the parts in code.
- Two commands: `validate` checks the design and reports each check; `render` draws it from the same angles as the
  pictures of the original.
- The agent runs in a sandbox without network access and cannot write outside its workspace. The time limit per run
  is set in the harness, not in the task text.
- The task text has three parts: a few sentences of ours that state the task, BrickAgent's own manual word for word,
  and the requirements.

### Judging

The submitted `build.py` is run again in the sandbox and judged with the same function that `validate` uses. What the
agent checked and what is judged cannot disagree.

---

## 3. Evaluation (planned, not built)

At present all judgements are made by a person looking at pictures. The plan is as follows.

1. **Validity.** Automatic, already in use.
2. **Features that remain (main measure).**
   - For each original, list its features as yes/no questions that depend on one another. For the tanker: is there a
     cab; is there a tank; does it have six wheels; is there a red stripe.
   - A judging model looks at pictures of the small version from several sides and answers each question.
   - The score is the share of features kept. Split by kind of feature, it tells what is lost first.
   - The list is first answered on the original's own pictures; questions the original fails are removed.
3. **Recognition (secondary).** The judge sees the small version and 6 candidate originals of the same kind and names
   the one it was made from.
4. **Check by people.** People make the same judgements on a sample, to confirm the model judges as people do.

Points to watch:

- Parts with text or a print give the answer away. Name plates, "POLICE" tiles and the Shell logo are often kept even
  with very few parts.
- Original and small version must be drawn by the same renderer from the same sides.
- Every model is scaled to fill the picture, so the pictures carry no information about size.

Not needed: nobody builds anything by hand, and no human-made small designs are used as a reference.

---

## 4. Data (fixed)

**140 originals** from 117 sets of the LDraw Official Model Repository (OMR).

### Selection

| Step | Left |
|---|---|
| All OMR model files | 1,836 (1,470 sets) |
| 100 to 400 parts | 685 |
| All parts known, no hand-patched parts | 471 |
| Mostly ordinary bricks (at most one fifth mechanical parts) | 403 |
| All parts in BrickAgent's part table; checked by eye to be one complete object; at most two per set; of near-identical pairs only one kept | **140** |

Treatment:

- Stickers are removed.
- Where a file holds several things, only the main one is kept: 84 of the 140 are whole files, 56 are the main object
  cut out of a file.
- Of two pairs that are the same design in other colours, one of each was dropped.

### Composition

| Kind | Count | Kind | Count |
|---|---|---|---|
| building | 29 | landmark | 9 |
| truck | 28 | plane | 8 |
| spaceship | 12 | helicopter | 7 |
| figure | 12 | boat | 6 |
| car | 12 | portrait | 5 |
| space vehicle | 9 | train | 3 |

Part counts run from 100 to 395, median 153: 66 originals have 100 to 149 parts, 54 have 150 to 249, 20 have 250 or
more.

### The originals and the checker

An original does not always pass the checker itself: the checker sees 52 of the 140 as one connected object, and 36
pass every check. The reason is that some joins used by the designers are not recognised by the checker. We require
only the agent's output to pass, not the original. In the pilot, originals of this kind (the helicopter and one
spaceship) still received valid designs.

---

## 5. Pilot results

Codex (gpt-6-astra, reasoning effort high), 6 originals at 4 levels, 24 runs. The originals: Shell Tanker (101 parts),
Hermione Granger figure (127), Brandenburg Gate (362), Super Soarer plane (127), a classic helicopter (115), Galactic
Peace Keeper spaceship (113).

| | Result |
|---|---|
| Valid | 24 of 24 |
| Used exactly the limit | 24 of 24 |
| Time per run | 3.4 to 12.3 minutes, median about 6 |
| Checks / renders per run | median 5 / 4 |

All 70 runs of that day, including the versions of the method in the next section, were valid and used exactly the
limit.

### Findings

**1. At three quarters the agent mostly copies and deletes; from one half down it redesigns.** Share of a design's
parts that sit exactly where the same part sits in the original:

| Original | 3/4 | 1/2 | 1/4 | 1/8 |
|---|---|---|---|---|
| Brandenburg Gate | 81% | 29% | 18% | 13% |
| Hermione | 93% | 39% | 22% | 19% |
| Tanker | 92% | 31% | 23% | 31% |
| Spaceship | 59% | 40% | 28% | 27% |
| Plane | 98% | 81% | 56% | 0% |
| Helicopter | 79% | 22% | 17% | 20% |

**2. The agent names the right features.** Before it builds it writes down what matters, for the tanker "the white
tank, glazed cab, yellow underside, and red wheel hubs", for the Brandenburg Gate "its six main piers, five openings,
green roofline, side colonnades, and rooftop sculpture".

**3. Parts are allotted before building starts.** In 27 of 39 runs the first check already had exactly as many parts
as the limit.

**4. What goes wrong is proportion, trade-offs and assembly.** With few parts the designs are often too short and too
wide. Of all failed checks, 110 were parts running into each other, 58 were a design in several pieces and 17 were a
design that does not stand; too many parts and wrong parts together were fewer than 10.

**5. The agent stops early.** After the first valid design it made about 2 more revisions (median).

**6. By eye, all 6 originals can still be told at one eighth.** This is an impression from pictures, not a
measurement. Things go in roughly this order: small accessories first, then repeated things become fewer (six wheels
become four), last the overall shape turns into a few large blocks.

(Findings 2 to 5 come from the logs of 42 runs.)

---

## 6. Method (preliminary)

### What it does

Merge the parts of the original, step by step, into N boxes, where N is the part limit. The result is a rough shape of
the original.

1. Take every part of the original that can be seen from outside as a box with its colour.
2. One step merges two neighbouring groups into one box (the box around both), in one of their two colours.
3. The cost of a step is how much farther the boxes then look from the original, seen from above and from the four
   sides. A pixel counts 1 where the outline is wrong (a box where the original has nothing, or the reverse), and the
   colour difference as the eye sees it where the colour is wrong (CIELAB distance divided by 100, so black against
   white is 1). Of the two colours the box takes the one that costs less. The cheapest step is taken; steps that cost
   the same are taken together.
4. Stop when at most N boxes are left.
5. Draw the boxes in one picture (from above and from four sides) and put it in the agent's workspace. The task text
   gains two lines that say what the picture is.

The cost has one term, how different it looks, and no weight set by hand. A merge that cannot be seen is free;
covering a gap that shows costs its area.

The part limit decides only where the merging stops. The agent gets this picture and nothing else: no numbers, shares
or priorities, no score, no new command or requirement, and no statement that one box stands for one part.

### What we saw

The 6 originals at one quarter and one eighth, one run each, 12 runs. All were valid, and the runs took about as long
as without the picture. Compared by eye with the designs made without it:

| | 1/4 | 1/8 |
|---|---|---|
| Clearly better | Brandenburg Gate | Brandenburg Gate |
| Slightly better | none | plane |
| About the same | plane, spaceship, helicopter, Hermione | tanker, Hermione |
| Better in one way, worse in another | tanker | spaceship |
| Worse | none | helicopter (tail rotor gone) |

Mean overlap of outlines (a hint only; unreliable for thin shapes): at one quarter 0.71 without the picture and 0.72
with it; at one eighth 0.66 and 0.67.

**These conclusions are weak.** Each case was run once and judged by eye. With the previous version of the method the
tanker was run a second time under the same conditions, and the two runs differed from each other as much as a run
with the picture differs from a run without it. One thing is stable: the Brandenburg Gate is clearly better at both
levels, as it was with the previous version.

### A finding that bears on the method: with fewer parts the design shrinks, and by how much follows from the part list

Size of the 24 pilot designs relative to the original (cube root of the product of the three sides, median):

| | 3/4 | 1/2 | 1/4 | 1/8 |
|---|---|---|---|---|
| Seen | 1.00 | 0.96 | 0.81 | 0.68 |
| From the part list | 0.98 | 0.93 | 0.83 | 0.72 |

The rule: take the N largest parts of the original; the share of all parts' volume they make up, to the power 1/3.
No number is set by hand, and it is off by 0.06 on average (the cube root of the share of parts is off by 0.14). It
was checked on 6 originals only.

This points at a problem the reference picture has not solved: a box is not a part. The picture is as large as the
original, and N parts cannot build something that large. The Brandenburg Gate looks almost like the original at 45
boxes, so its picture is the same at one half, one quarter and one eighth.

### Tried and dropped

The code of each is kept in `budget/tried/`, with a note on what it was.

| Approach | Outcome | Lesson |
|---|---|---|
| Reduce the original to a coarse grid matched to the limit and give the agent a score of agreement with the grid | Proportions clearly better at one half; at one quarter and one eighth the agent gave up wheels and a statue to raise the score | Give the agent no score to chase |
| Smooth the surface colours while keeping edges, then merge them into N colour areas | Hardly any help | An original has only 8 to 18 colour areas of its own, fewer than the part limit, so the merging did nothing. Few parts limit the shape, not the number of colours |
| Add a table with each area's share of the surface | The helicopter's tail rotor (2%) was left out | Nothing in the material may read as a ranking |
| Merge into N boxes with cost = empty volume added + a hand-set weight times the colour loss | At one eighth the picture's shape went wrong (a few large black blocks); the designs could not be told apart from those of the current version | Price a merge by how different it looks; the hand-set weight is gone |
| Shrink the original to the size computed above and redraw it on the brick grid | The pictures break up: when the factor is not a whole number, part boundaries no longer fall on the grid | Do not resample on the grid; only the size rule was kept |

### Known faults of the method

- A box is not a part (see above). The picture says roughly what the original looks like, not what N parts can build.
- A box can only cover more, never less: the box around an L-shaped group of parts has one corner too many.
- Small things that matter are not protected: the window of the tanker's cab is merged away at one eighth.
- Where the original is not exactly mirrored, two small things that look mirrored can be merged differently
  (Hermione keeps one eye at 16 boxes).
- One number was set by hand and not tuned: how close two groups must be to count as neighbours.

---

## 7. Open points

1. **Evaluation.** Section 3 is not implemented. How the feature lists are made and which model judges are not
   decided.
2. **Repeated runs.** How much two runs of the same item differ has not been measured. Without that number no
   comparison of two versions is reliable.
3. **Whether the method holds.** It must be compared again once the evaluation and repeated runs exist. If there is
   no stable effect, the paper rests on the benchmark and the analysis.
4. **Controls.** No comparison yet with "more revision rounds but no reference picture", and none with guidance
   written by a vision model.
5. **Baselines.** Set aside for now.
6. **Levels.** Whether to add a level with the full part count as a reference, and one at one sixteenth.
7. **Number of originals.** 140 at present; only 3 trains.
8. **"Think" and "build" in the story.** The pilot logs bear on it (the agent thinks correctly; building and
   trade-offs go wrong), but there is no experiment for it yet.
9. Venue and deadline not yet looked up.
