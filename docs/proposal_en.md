# Video2Manual: Recovering LEGO Instruction Manuals from Assembly Videos

Sep 27, 2026 · @Xiucheng Zhang

## Summary

**Claim: from a single video of a person building a LEGO model, we can recover an instruction manual that is exact down to each brick's part number, position and orientation. The key is to integrate evidence that arrives late, across time, rather than to recognize each frame on its own.**

Evidence in an assembly video is naturally staggered. A brick's identity is clearest when it is picked up. Its position becomes visible only after the hand moves away. Bricks placed early are permanently hidden by later ones. Existing work either handles rendered manuals (no hands, no occlusion) or annotates only action labels and coarse poses. None outputs an exact, executable assembly structure.

This project will deliver three things:

1. **Task and benchmark**: define the video-to-manual task. For the real test set, people build official sets by following the official manual. The manual's steps and the official LDraw model form the ground truth directly; only deviations from the manual need annotation.
2. **Method**: keep a belief state over assembly graphs that is updated over time. Prune hypotheses with stud-connection rules and physical stability, verify them by render-and-compare, and revise earlier decisions when later frames bring new evidence.
3. **Synthetic data engine**: animate and render step-by-step assembly videos from the LDraw part library, the official model repository and a hand model. Use them for training, and test transfer from synthetic to real.

## Motivation

Recovering how something was put together from video is a shared core problem behind furniture assembly, mechanical assembly, lab procedures and robot imitation learning. It is hard for three reasons:

- **The output is a discrete structure**: we need which part, where, in what orientation and in what order, not a continuous geometric reconstruction.
- **Occlusion is the norm**: hands hide parts, parts hide parts, and interior parts end up completely invisible.
- **Evidence is staggered in time**: identity, position and orientation each become clear at different moments, so no single frame decides a step.

LEGO is the cleanest instance of this problem. The part vocabulary is known (LDraw has CAD models of over 20,000 parts), connections are discrete stud couplings, and official sets come with step-by-step manuals and exact models, so correctness can be judged strictly. Furniture datasets have few parts and short sequences, and cannot reach this difficulty or annotation precision.

On the application side, this is "learn by watching someone build it once": turning a build video into a manual, into an assembly plan for a robot, or into shareable steps for an original creation.

## Problem definition

**Input**: an assembly video V (egocentric or fixed camera, optionally multi-view) and a set of available parts P. P has two settings: the known part list of a set (easy), or the whole LDraw vocabulary (hard).

**Output**: a manual M = (s₁, …, sₙ). Each step sₖ is a group of parts placed together. Each part is recorded as (part number, colour, position, orientation, which existing part it connects to). Position and orientation are expressed in the current model's frame, discretized to the stud grid and 90° rotations.

**Sub-assemblies**: real manuals often build a small component separately and then attach it to the main body. M is therefore a tree-structured program that allows several local frames in parallel, merged at the end.

**Two sub-tasks**, evaluated separately:

1. **Step segmentation**: the time span of each "pick up → attach" in the video.
2. **Structure recovery**: what was attached at each step, and where.

**Scope** (first version): small sets (50–200 pieces); basic bricks, plates, slopes and common Technic parts; no flexible tubes, stickers or minifigures yet.

## Related work and differences

A quick novelty check as of 2026-09-27 found no work that combines real assembly video with a brick-accurate manual as output. The closest are Neural Assembler (static multi-view images) and IKEA Video Manuals (an annotated furniture-video dataset). The check was not systematic; run a fuller one before committing.

| Work | Input → output | Difference from this project |
| --- | --- | --- |
| [IKEA Video Manuals](https://arxiv.org/abs/2411.11409) (NeurIPS 2024 D&B) | Internet furniture assembly videos, annotated with part segmentation, per-frame pose and an assembly tree | Few parts and short sequences; an annotated dataset without a method that recovers structure from video; the paper itself lists occlusion, viewpoint changes and long sequences as open challenges |
| [Neural Assembler](https://arxiv.org/abs/2404.16423) (2024) | Multi-view still images of a finished model → parts, poses, assembly order | Closest prior work. It sees only the finished model, so interior parts are in principle invisible; order is inferred rather than observed; no video, no hands |
| [MEPNet](https://arxiv.org/abs/2207.12572) (ECCV 2022) | Rendered manual images → executable assembly plan | Input is already clean step-by-step images, with no hands, occlusion or step segmentation; our output is exactly its input |
| [Break and Make / LTRON](https://arxiv.org/abs/2207.13738) (ECCV 2022) | Interactive simulation: inspect by disassembling, then rebuild | The agent acts inside a simulator; no real video. Its simulator and data are reusable |
| [SCANet](https://arxiv.org/abs/2403.18195) (2024) | Manual images + assembly error examples → correction | Based on 2D manual illustrations, not real video |
| [LEGO Co-builder](https://arxiv.org/abs/2507.05515) (ICMI 2026) | Programmatically generated multimodal scenes → VLM instruction following and state detection | A VLM evaluation; GPT-4o reaches only 40.5% F1 on state detection, supporting the point that general VLMs struggle here |
| [StableText2Lego / LegoGPT](https://arxiv.org/abs/2505.05469), [BrickNet](https://arxiv.org/abs/2604.22984) | Text or image → generated buildable structure | Generation, not perception; their stability checks and graph representations can serve as structural constraints |

General assembly video datasets (Assembly101, IKEA-ASM, etc.) annotate action classes or coarse poses, not an exact final structure. Hand-object reconstruction handles hands and object poses under occlusion but does not output a discrete assembly program.

## Dataset

Training uses synthetic data only; real data is used only for testing and can stay small.

| Subset | Source | Use | Target size | Ground truth |
| --- | --- | --- | --- | --- |
| Synth | Official LDraw models (OMR) animated step by step with a hand model, rendered in Blender Cycles | Training, ablations | ~500 models × several views and build orders | Exported at render time, no annotation |
| Real-Follow | People build official sets by following the official manual | Main test set | ~20 small sets × 2–3 builders, ~50 videos | Manual steps + OMR model; only deviations from the manual are annotated |
| Real-Free | People freely build small models of their own design | Generalization test | ~10 videos | Designed first in BrickLink Studio and exported to LDraw, then built from that design |

**Synthetic engine**: reuses the existing Blender + Cycles pipeline (on the order of 10 s per frame on an M4 GPU, so video needs lower sampling or EEVEE). Three additions are needed:

1. LDraw import (existing open-source Blender add-on).
2. Assembly animation: parts are picked from a pile, moved and pressed into place; order follows the manual, with random order within a step.
3. Hands: a MANO hand model grips the part, producing realistic occlusion patterns. This is the largest piece of work; the first version can use simplified occluders instead.

**Real data collection**: borrow sets from classmates and rebuild them to their original state from the manual afterwards; the sets must be in OMR. Record with a phone on a fixed top-down mount plus a head- or chest-mounted view. Step boundaries are logged by the builder pressing a key while building, or annotated quickly afterwards.

## Method

Core idea: instead of committing to each step from a single frame, keep a set of candidate assembly graphs and let later evidence revise earlier decisions.

```mermaid
flowchart LR
    V["Assembly video<br/>egocentric or fixed camera"] --> P["Perception<br/>hand and part masks, ID parts at pick-up"]
    P --> E["Step events<br/>pick / place times"]
    E --> B["Belief state<br/>candidate graphs, delayed decisions"]
    C["Constraints<br/>stud connections, stability pruning"] --> B
    B -- candidates --> R["Render & compare<br/>match later frames"]
    R -- mismatch: revise --> B
    B --> M["Manual M<br/>part and pose per step"]
```

1. **Per-frame perception**: segment hands and parts; retrieve the part (number + colour) over the frames where it is picked up and moves with the hand, returning top-k candidates rather than one answer.
2. **Step events**: find each "pick up → place" from hand motion and changes in the model's appearance; each event is one pending assembly action.
3. **Assembly belief state**: maintain several candidate assembly graphs with beam search or a particle filter. Each event expands a few hypotheses (which part, which studs, which orientation).
4. **Structural constraints**: keep only hypotheses whose studs line up, that do not interpenetrate and that are physically stable. This shrinks the search from arbitrary poses to a finite set of discrete stud positions.
5. **Render-and-compare**: render each candidate graph and compare it with later frames once the hand has moved away. Down-weight or drop hypotheses that do not match, and backtrack to reorder earlier steps when needed.

**Key comparison**: the same perception module paired with greedy per-frame decisions versus belief state with delayed decisions. The gap between them is the size of the method's contribution. Structural constraints and render-and-compare are ablated separately.

**Optional**: use a VLM to propose candidates from manual-style renders or key frames, as a prior for the search, without depending on it.

## Evaluation protocol and metrics

**Metrics**

| Level | Metric | Meaning |
| --- | --- | --- |
| Step segmentation | F1 on step boundaries (±1 s tolerance) | Did we find the moments when a brick was added |
| Part | Part-number accuracy; part + colour accuracy | Was the right part attached at each step |
| Pose | Exact stud-position accuracy; orientation accuracy | Exact match after discretization, no continuous error |
| Whole structure | Part-level F1 and voxel IoU of the final model | Is the finished model correct |
| Sequence | Edit distance to the GT sequence (insensitive to order within a step) | Are the manual's steps correct |
| Executability | Success rate of rebuilding from the predicted manual in LTRON or a similar simulator | Can the manual actually be built |

**Baselines**

- **Finished model only**: multi-view reconstruction from the last frames (the Neural Assembler approach), then infer the order. Shows how much more information watching the process gives, especially for interior parts.
- **Greedy per frame**: commit to each event immediately, no backtracking.
- **Key frames + MEPNet**: treat the key frames after the hand moves away as "manual images" and feed them to MEPNet.
- **General VLMs**: sample frames from the video and ask GPT / Gemini / Claude for a step list.

**Ablations**: belief-state width (beam width 1 is greedy); without structural constraints; without render-and-compare; known part list vs full vocabulary; synthetic data with vs without the hand model; one camera vs two.

**Report by difficulty**: interior vs exterior parts, small (1×1) vs large parts, sub-assembly steps vs ordinary steps. This shows where delayed evidence helps.

## Risks and mitigations

The biggest risk is engineering effort: synthetic assembly videos (especially hands) and the search algorithm are both sizeable, so weeks 1–2 test feasibility with a minimal version first.

| Risk / likely objection | Mitigation |
| --- | --- |
| "LEGO is a toy problem" | Frame it as recovering discrete structure programs from occluded video; run a transfer experiment on IKEA Video Manuals to show the method does not depend on LEGO |
| Search space explodes | First version limited to small sets and known part lists; stud discretization + beam search; the full vocabulary is the hard setting |
| Synthetic-to-real gap | Real data is test-only, and the synthetic-real gap is reported; add light fine-tuning on real data if needed |
| Small parts are only a few pixels in video | Two cameras (top-down + close-up); prove the idea on sets with larger parts first |
| Synthetic hands are too much work | First version uses simplified occluders; an ablation decides whether real hands are needed |
| Not enough sets to borrow | Real-Free needs only loose bricks; borrowed sets are rebuilt from the manual afterwards, so lenders lose nothing |
| Concurrent work | Run a systematic novelty check before starting; release the benchmark early |

## References

Closest work

- [IKEA Manuals at Work: 4D Grounding of Assembly Instructions on Internet Videos](https://arxiv.org/abs/2411.11409) · [Neural Assembler](https://arxiv.org/abs/2404.16423) · [MEPNet: Translating a Visual LEGO Manual to a Machine-Executable Plan](https://arxiv.org/abs/2207.12572)

LEGO and assembly

- [Break and Make / LTRON](https://arxiv.org/abs/2207.13738) · [SCANet](https://arxiv.org/abs/2403.18195) · [LEGO Co-builder](https://arxiv.org/abs/2507.05515) · [StableText2Lego / LegoGPT](https://arxiv.org/abs/2505.05469) · [BrickNet](https://arxiv.org/abs/2604.22984)

Data and tools

- [LDraw](https://www.ldraw.org/) · [LTRON code](https://github.com/aaronwalsman/ltron) · [awesome-lego-machine-learning](https://github.com/360er0/awesome-lego-machine-learning)
