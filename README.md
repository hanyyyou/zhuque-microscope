<div align="center">

<img src="./assets/hero-comparison.svg" alt="Zhuque Microscope V6.0 Architecture" width="100%">

# 🦅 Zhuque Microscope (`zhuque-microscope` V6.0)

**White-Box Mathematical Reverse-Engineering of Production Neural AI Text Detection (`K=2` Paired Block Convolution, Exact `softmax` Equations, 12-Group Orthogonal Ablation) & A 100% Clean-Orthography Verifiable Agent Skill**

[![CI](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml/badge.svg)](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)](./LICENSE)
[![Version](https://img.shields.io/badge/release-v6.0.0-6366f1?style=flat-square)](https://github.com/hanyyyou/zhuque-microscope)
[![Python](https://img.shields.io/badge/python-3.9%2B_%7C_0_dependencies-3b82f6?style=flat-square)](#cli-microscope--live-k2-deconvolver)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Claude_Code_%7C_Cursor_%7C_Codex-f59e0b?style=flat-square)](#1-line-agent-skill-install)

[**English**](./README.md) · [**简体中文 (Chinese Flagship Docs)**](./README_CN.md) · [**Full Whitepaper (EN)**](./paper/whitepaper_en.md) · [**双代白盒数学白皮书 (CN)**](./paper/whitepaper_cn.md)

</div>

---

## Overview

**Zhuque Microscope** is an empirical reverse-engineering study and deterministic verification toolkit for Tencent's **Zhuque** neural AIGC text detector—covering **both** its commercial cloud API (**Gen-1**: `@makers/zhuque-text`) and its upgraded November 25, 2026 public web detector (**Gen-2**: `matrix.tencent.com/ai-detect`).

Across **89+40 controlled white-box API experiments** (`is_merge=false` unmerged atomic probing + 12-group orthogonal ablations + 55 closed-loop iterations) and **43 official web reports (`205+` labeled segments across 11 charting human novels)**, this project:

1. **Solves the Exact 4-Stage Backend Equations** (`L_min = 257c/259c` buffer cuts, `K=2` overlapping paired 512-token neural block convolution closed to `±0.0003`, unweighted label run-length merging closed to `±0.00006`, and odd-grid `softmax_confidence` closed to `±0.00018`);
2. **Explains Both Industry Mysteries**: Why pure pre-LLM human novels get falsely flagged (`17.6x` sensory camera density, cross-book zero-shot `AUC = 0.835`), and why drafts passing the commercial Cloud API (`100%` Green) crash to `32.97%` or rebound to `0.8500` on the upgraded Web UI;
3. **Eliminates Brittle Punctuation & Typo Hacks (V6.0 Clean-Orthography Standard)**: Proves that **100% standard Chinese orthography** (grammatical `的/地/得`, standard `……`, natural colons `：`) achieves **uncut single-segment `100.00%` Full-Green** across both full-length ancient suspense ([`seizi_v6_clean_orthography.md`](./benchmarks/specimens/seizi_v6_clean_orthography.md): `14,624c`, `52/52` green windows, `softmax = 0.0552`) and modern urban crime fiction ([`urban_suspense_raw_ai.md`](./benchmarks/specimens/urban_suspense_raw_ai.md) `0.9997` Pure Red → [`urban_suspense_v6_clean.md`](./benchmarks/specimens/urban_suspense_v6_clean.md) `5/5` `100.00%` Green).

---

## Exact White-Box Backend Mathematics

### 1. Atomic Windowing & `K=2` Paired Block Convolution

Input text is segmented at sentence terminators `[。！？][”’"]*\n*` once $` \mathrm{len}(\mathrm{buf}) \ge 257 `$ (`> 2^8 = 256`; `259c` infimum on paragraph-aligned Web cuts). Given `N` atomic windows $` W_1, \dots, W_N `$ , the backend evaluates `N - 1` overlapping paired blocks $` B_k = W_k \oplus W_{k+1} `$ (`<= 512` tokens) to obtain raw neural probabilities $` b_1, \dots, b_{N-1} `$ , projecting back onto each window via:

$$
p_1 = b_1, \qquad p_i = \frac{b_{i-1} + b_i}{2}\quad (2 \le i \le N-1), \qquad p_N = b_{N-1}
$$

Using the inverse recurrence $` b_1 = p_1,\ b_k = 2p_k - b_{k-1} `$ (`--live-api` mode), **18/18** multi-window runs satisfy $` b_{N-1} = p_N `$ within **`±0.0003`**.

### 2. Run-Length Merger & `softmax_confidence` Operator

- **Segment Merger (`is_merge=true`)**: Merges adjacent windows iff $` \mathrm{label}(W_i) = \mathrm{label}(W_{i+1}) `$ (`Green < 0.50`; `Red >= 0.99` on Gen-1 API `[0.9896, 0.9910]` vs `>= 0.90` on Gen-2 Web), reporting exact unweighted mean $` \mathrm{conf}(S_{a..b}) = \frac{1}{b-a+1}\sum_{i=a}^b p_i `$ (**13/13** exact to `±0.00006`).
- **Source-Code Exact `softmax_confidence` Closed-Form (`33/33` multi-window runs exact to `±0.00018`)**: Over non-overlapping odd-indexed primary blocks $` \mathbf{e} = (b_1, b_3, \dots, b_{2K-1}) `$ (where $` K = \lfloor N/2 \rfloor `$ ):

$$
\text{softmax\_confidence}(\mathbf{e}) = \begin{cases} b_1, & K = 1 \\ \dfrac{1}{K}\displaystyle\sum_{m=1}^{K} b_{2m-1}, & K \ge 2 \ \land \ \forall m,\ b_{2m-1} \lt 0.50 \\ \min\!\left(0.9999,\ \dfrac{\displaystyle\sum_{m=1}^{K} \mathbb{I}(b_{2m-1} \ge 0.50)\,e^{b_{2m-1}}}{\displaystyle\sum_{m=1}^{K} e^{b_{2m-1}}}\right), & K \ge 2 \ \land \ \exists\, m,\ b_{2m-1} \ge 0.50 \end{cases}
$$

---

## 12-Group Single-Variable Orthogonal Ablation Matrix

| ID & Perturbation (on `2,758c` 10-Window Control Baseline) | $` \bar{p}_{\mathrm{atom}} `$ | $` \Delta\bar{p} `$ | $` \max(b_k) `$ | `softmax` | Green % | Takeaway |
|---|---:|---:|---:|---:|---:|---|
| **`T0` Baseline** | `0.0582` | `0.0000` | `0.1419` | `0.0442` | **`100.00%`** | Control reference |
| **`T1` `......` → Standard `……`** | `0.0601` | `+0.0019` | `0.1419` | `0.0399` | **`100.00%`** | ASCII dots unnecessary |
| **`T2` `，“` → Standard `：“`** | `0.0602` | `+0.0020` | `0.1522` | `0.0445` | **`100.00%`** | Zero-colon rule unnecessary |
| **`T3` Restore `地/得` on Choppy `c/p=7.1`** | `0.4267` | `+0.3685` | `0.8043` | `0.2978` | `58.56%` | Collides with choppy commas |
| **`T4` `T1+T2+T3` on Choppy `c/p=7.1`** | `0.4684` | `+0.4102` | `0.7868` | `0.5118` | `48.83%` | Naive clean-up fails |
| **`T5` Natural Clauses (`c/p: 7.1 → 2.46`)** | `0.0216` | `-0.0367` | `0.0603` | `0.0153` | **`100.00%`** | Eliminates choppy cadence |
| **`T6` Clean `……`+`：“`+`地/得` + `c/p=1.96`** | **`0.1668`** | `+0.1085` | `0.6733` | `0.1025` | **`100.00%`** | **`2×2` Interaction `Δ = -0.2650`!** |
| **`T7` Tier-1 Melodrama Clichés** | `0.0736` | `+0.0153` | `0.1574` | `0.0675` | `100.00%` | Mild on Gen-1, high on Gen-2 |
| **`T8` Stage Micro-Gestures + Mid-Quote** | `0.0773` | `+0.0191` | `0.2727` | `0.0839` | `100.00%` | `+6.8σ` outlier on Gen-2 Web |
| **`T9` Weather/Lighting/Anatomy Camera** | `0.1113` | `+0.0531` | `0.5165` | `0.0657` | `100.00%` | `17.6x` human FP trigger on Gen-2 |
| **`T10` `INC` Plot-Hole Q + `HUM` Slop** | `0.0645` | `+0.0063` | `0.2560` | `0.0400` | `100.00%` | Blind on Gen-1, `0.85` on Gen-2! |
| **`T11` Synonym Cycling (`rep60 → 1.88%`)** | `0.1471` | `+0.0889` | `0.5725` | `0.0867` | `100.00%` | Top non-orthographic penalty |

---

## 1-Line Agent Skill Install

Send this line directly to **Claude Code, Cursor, Codex, Antigravity, or OpenClaw**:
```text
Install this skill: https://github.com/hanyyyou/zhuque-microscope/tree/main/skills/webnovel-anti-zhuque
```

Or via `npx skills`:
```bash
npx skills add hanyyyou/zhuque-microscope
```

---

## CLI Microscope & Live `K=2` Deconvolver

Zero external Python dependencies (`Python 3.9+` standard library only):

```bash
# 1. Verify empirical segmentation & human false-positive theorems across 249 anonymized slices
python3 benchmarks/verify_theorems.py

# 2. V6.0 Clean-Orthography 6-Gate Critic (--strict returns Exit Code 0 = PASS / 1 = BLOCKED)
python3 engine/zhuque_fusion_audit.py --strict benchmarks/specimens/seizi_v6_clean_orthography.md

# 3. Dual-Generation Drift Contrast (Gen-1 Cloud API vs Gen-2 Nov-2026 Web V5.0)
python3 engine/zhuque_fusion_audit.py --dual benchmarks/specimens/v4b_legacy_crash_excerpt.md

# 4. Live Official API White-Box K=2 Deconvolver (pinpoints exact 512-token culprit pair b_k!)
export ZHUQUE_API_KEY="sk-your-edgeone-makers-key"
python3 engine/zhuque_fusion_audit.py --live-api your_draft.md

# 5. Phase-Locked Patch Verifier (checks Δchars ≈ 0 to prevent K=2 downstream phase shift)
python3 engine/zhuque_fusion_audit.py --diff old_draft.md patched_draft.md
```

---

## Star ⭐ & Citation

Released under the **[MIT License](./LICENSE)** by **韩士琦 (Shiqi Han)**. If these white-box derivations, ablation benchmarks, or Agent Skills helped your research or protected your writing from false-positive flags, please click **⭐ Star** to follow ongoing detector drift tracking!

```bibtex
@misc{zhuque_microscope_2026,
  title  = {Zhuque Microscope V6.0: Unified Dual-Generation White-Box Reverse-Engineering and Clean-Orthography Stylometry for Neural AI Text Detection},
  author = {韩士琦 (Shiqi Han)},
  year   = {2026},
  url    = {https://github.com/hanyyyou/zhuque-microscope}
}
```
