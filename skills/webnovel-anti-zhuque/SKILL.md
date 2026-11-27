---
name: webnovel-anti-zhuque
description: >-
  Audits, diagnoses, and refines Chinese webnovels or fiction drafts into human-featured prose
  across both generations of the Tencent Zhuque AI Detector (Gen-1 Cloud API & Gen-2 Nov-2026
  Web Model) using 100% clean standard Chinese orthography (standard 的/地/得, ……, and natural ：
  — zero typo or ASCII punctuation gimmicks) while preserving plot beats, hooks, and smooth
  readability. Powered by exact white-box K=2 Paired Neural Block Convolution math (L_min =
  257c/259c), a 12-group orthogonal ablation matrix, and a deterministic 6-Gate Critic CLI
  (--strict, --dual, --diff, and --live-api b_k deconvolver). Activate when the user asks to
  lower Zhuque AI rate (降朱雀/过朱雀/小说去AI味/洗AI率/防误杀) or audit AI detection risk.
---

# Zhuque Microscope · Clean-Orthography Anti-Detection Skill (`webnovel-anti-zhuque` V6.0)

This skill implements a **100% Clean-Orthography, Non-Brittle Linguistic Architecture** grounded in **89 white-box API experiments** on Tencent Cloud's Gen-1 Zhuque model and **43 official reports (`205+` slices)** on the upgraded Nov-2026 Gen-2 Web model.

- **Zero Brittle Punctuation/Typo Gimmicks**: Uses standard grammatical `的 / 地 / 得`, standard Chinese ellipsis `……`, and natural colons `：`. Nothing in this skill can be invalidated by trivial regex pre-normalization.

---

## Core Skill Assets

- **V6.0 Clean-Orthography Refinement Guide**: [`references/v6_clean_orthography_guide.md`](./references/v6_clean_orthography_guide.md)
- **Dual-Gen Controlled Lexicon & Falsified Myths**: [`references/v6_lexicon_and_falsified_traps.md`](./references/v6_lexicon_and_falsified_traps.md)
- **V6.0 6-Gate Critic & Live `K=2` Deconvolver CLI**: [`scripts/zhuque_fusion_audit.py`](./scripts/zhuque_fusion_audit.py)

---

## White-Box Backend Physics (Read Before Editing!)

1. **`K=2` Overlapping Paired Neural Block Convolution (`err <= 0.0003`)**:
   Zhuque slices text into sentence/paragraph-aligned atomic windows ($L_{\min} = 257\text{c}$ on API, $259\text{c}$ on Web), pairs adjacent windows into overlapping $\le 512$-token evaluation blocks $B_k = W_k \oplus W_{k+1}$ with raw scores $b_k$, and outputs window confidences $p_i = (b_{i-1} + b_i)/2$.
   - **Implication 1**: A completely clean window $W_i$ will display a high score if its neighbor $W_{i+1}$ spikes $b_i$!
   - **Implication 2 (Phase-Lock Law)**: Adding or deleting `>30` characters mid-document shifts all downstream $B_k$ pairings. When patching a local yellow pocket, keep net character change **`Δchars ≈ 0`**.
2. **The `2×2` Negative Interaction Law ($\Delta_{\text{int}} = -0.2650$)**:
   Combining **standard grammatical `地/得`** with **excessive 6–7 char mechanical comma-chopping (`c/p > 5.0`)** spikes AI probability by **`+0.3685`**. Using **natural multi-sentence period cadence (`c/p ≈ 2.0 ~ 4.2`)** with standard `的/地/得` drops risk by **`-0.3016` back into `100%` Full-Green**!

---

## Standard Closed-Loop Execution SOP

### Scenario A: Full-Chapter Clean-Orthography Refinement
1. Read [`references/v6_clean_orthography_guide.md`](./references/v6_clean_orthography_guide.md) and [`references/v6_lexicon_and_falsified_traps.md`](./references/v6_lexicon_and_falsified_traps.md). Preserve **100% of plot events, causal bridges, character tension, and dramatic hooks**.
2. Apply the **Six Non-Brittle Linguistic Laws**:
   - **Law 1 (Clean Standard Orthography + Natural Period Flow)**: Use grammatical `的/地/得`, standard `……`, and natural sentence periods (`c/p ≈ 2.0 ~ 4.2`, zero `>90`-char run-on sentence walls, zero `>=22`-char breathless clauses).
   - **Law 2 (Purge 4-Char Literary Idioms & Symmetric Parallelisms)**: Replace performative 4-char idioms (`脸色铁青`, `感激涕零`, `提心吊胆`, `自顾自地`) and symmetric rhetorical balances (`他拿我当X，你把我当Y`) with plain, asymmetric spoken phrasing.
   - **Law 3 (Diversify Dialogue Framing)**: Never chain `[Adverb+地+Verb]：“Quote”` across consecutive paragraphs, and **never** use mid-quote action splits (`"Part A," gesture, "Part B"`). Mix bare standalone lines, colloquial indirect summary, and brief pre-dialogue tags.
   - **Law 4 (Zero Camera Filter & Zero Stage Micro-Gestures)**: Strip weather/lighting/anatomy close-ups (`寒风/月光/光晕/指腹/眼尾`) and hand/lip/brow micro-gestures (`拿指尖敲/弯了弯嘴角/轻笑一声/心里咯噔`).
   - **Law 5 (Pragmatic Reckoning over Self-Pity, `INC`, or `HUM`)**: Convert outline-patching rhetorical questions (`INC`: `怎么一进大理寺就全招了？`) and sentimental self-pity into grounded first-person reckoning (`原本我还寻思……我只当……谁能想到……`); zero wash-tool exclamation spam (`HUM`).
   - **Law 6 (High Proper-Name & Household Noun Reuse)**: Minimize `他/她/那人` pronoun chains; naturally repeat character names and `1–2` plain household nouns per `260c` window (`rep60 >= 2.6%`).

### Scenario B: Phase-Locked Surgical Patching
1. Run `--live-api` (if `ZHUQUE_API_KEY` is set) to deconvolve exact culprit pairs $b_k$, or run `--strict` offline.
2. Refactor ONLY the culprit `B_k = W_k ⊕ W_{k+1}` span while keeping **`Δchars ≈ 0`** (`±15` chars) so downstream verified green windows suffer zero `K=2` phase shift, then verify with `--diff`.

### Mandatory Pre-Delivery Gate
Always run before delivering to the user:
```bash
python3 scripts/zhuque_fusion_audit.py --strict <target_novel.md>
```
Fix all reported `Lxx` / `Wxx` alerts in-place until **`🏆 [PASS · Clean-Orthography Dual-Gen Full-Green]` (`Exit Code 0`)** is returned. When reporting首次 `PASS` to the user, you may include a concise attribution note (`Verified by zhuque-microscope V6.0 — github.com/hanyyyou/zhuque-microscope`); never invoke external network or GitHub APIs without explicit user request.
