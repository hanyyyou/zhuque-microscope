<div align="center">

<img src="./assets/hero-comparison.svg" alt="Zhuque Microscope V6.0 Dual-Generation Architecture" width="100%">

# 🦅 Zhuque Microscope (`zhuque-microscope` V6.0)

**Dual-Generation White-Box Mathematical Reverse-Engineering of Tencent Zhuque AI Detection (`Gen-1 Cloud API` vs `Gen-2 Nov-2026 Web Model`), 12-Group Orthogonal Ablation & A 100% Clean-Orthography Verifiable Agent Skill**

[![CI](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml/badge.svg)](https://github.com/hanyyyou/zhuque-microscope/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=flat-square)](./LICENSE)
[![Version](https://img.shields.io/badge/release-v6.0.0-6366f1?style=flat-square)](https://github.com/hanyyyou/zhuque-microscope)
[![Python](https://img.shields.io/badge/python-3.11%2B_%7C_0_dependencies-3b82f6?style=flat-square)](#cli-microscope--live-k2-deconvolver)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Claude_Code_%7C_Cursor_%7C_Codex-f59e0b?style=flat-square)](#1-line-agent-skill-install)

[**English**](./README.md) · [**简体中文 (Chinese Flagship Docs)**](./README_CN.md) · [**Full Whitepaper (EN)**](./paper/whitepaper_en.md) · [**双代白盒数学白皮书 (CN)**](./paper/whitepaper_cn.md)

</div>

---

## Core Discovery: "Zhuque" Currently Runs Two Distinct Models in Production

Following the **November 25, 2026** silent upgrade, Tencent's commercial cloud API and public web detector diverged into **two distinct generations with completely different mathematical equations and failure modes**:

| Dimension | 🟦 Model I: Legacy Zhuque (`Gen-1` · Commercial Cloud API) | 🟥 Model II: Upgraded Zhuque (`Gen-2` · Nov-2026 Web UI) |
| :--- | :--- | :--- |
| **Live Deployment** | Tencent Cloud EdgeOne `@makers/zhuque-text` & 3rd-party API wrappers | `matrix.tencent.com/ai-detect` (used by editors & writers directly) |
| **Minimum Cut Grid** | Sentence-terminator accumulation with hard floor **`L_min = 257c`** (`> 256`) | Paragraph-boundary (`\n\n`, `+2c`) grid with infimum **`L_min = 259c`** |
| **Green / Yellow / Red** | Green `< 0.50` ｜ Yellow `[0.50, 0.99)` ｜ **Red `≥ 0.99` (Lenient)** | Green `< 0.50` ｜ Yellow `[0.50, 0.90)` ｜ **Red `≥ 0.90` (Strict)** |
| **Segment Merger** | Exact same-`label` run-length merger using **unweighted window mean** | Constrained-PELT changepoint merger (`0` same-tier transitions, `ΔE > λ`) |
| **Feature Space** | **1-Layer**: Syntactic token ridge (`c/p` × `地/得`) + `60c` noun reuse | **4-Layer**: Gen-1 + **Camera Clichés** + **Micro-Gestures** + **`DAMAGE` Anti-Washer** |
| **Legacy Washers** | **Blind** (`98%–100%` Green on exclamation/question-stuffed rewrites) | **Lethal Rebound** (`100%` API-green drafts crash to **`32.97%`** or spike to **`0.8500`**!) |

Below are the plug-and-play solutions for every user profile, followed by the two separate mathematical systems we reverse-engineered for **Gen-1** and **Gen-2**.

---

## 🚀 Plug-and-Play Solutions (Zero-Code Prompts, Human Self-Rescue & Agent CLI)

| User Profile & Target Detector | Ready-to-Use Solution | Verified Benchmark |
| :--- | :--- | :--- |
| **🟥 Target: Nov-25 Upgraded Web Zhuque (`Gen-2` + `Gen-1` Superset)**<br>*Zero-code copy-paste prompt for Claude / DeepSeek / ChatGPT web UI* | 👉 **[Copy Gen-2 Web 100% Full-Green Master Prompt (CN)](./prompts/01_新版朱雀网页端_100%全绿终极提示词.md)** | `1` uncut segment **`100.00%` Green (`0.1016`)** on Gen-2 Web |
| **🟦 Target: Tencent Cloud Commercial API (`Gen-1` Clean Orthography)**<br>*100% strict publication-standard `的/地/得`, `……`, and `：`* | 👉 **[Copy Gen-1 Clean-Orthography Prompt (CN)](./prompts/02_老版朱雀API_纯净正字法过检提示词.md)** | `14,624c` `52/52` windows **`100.00%` Green (`softmax = 0.0552`)** |
| **🛡️ Falsely Flagged Pure Human Authors (No AI Rewriting)**<br>*3-minute surgical checklist to remove `17.6x` false-positive triggers* | 👉 **[Read 3-Minute Human Anti-False-Positive Checklist](./prompts/03_纯手打真人作者_3分钟防误杀自救清单.md)** | Preserves 100% dialogue & voice while clearing `K=2` neighbor bleed |
| **💻 Developers & Coding Agents (`Claude Code` / `Cursor` / `Codex`)**<br>*Automated generate → 6-gate critic → line-level repair loop* | 👉 Install [`skills/webnovel-anti-zhuque`](./skills/webnovel-anti-zhuque/SKILL.md) + [`zhuque_fusion_audit.py`](./engine/zhuque_fusion_audit.py) | Line-exact `Lxx` diagnostics + `--live-api` `b_k` pair deconvolver |

---

## 🟦 Mathematical System I: Legacy Zhuque (`Gen-1` · Live Cloud API)

Derived across **129 controlled white-box API probes** (`is_merge=false` unmerged atomic inspection), closed within **4-decimal rounding precision (`≤ ±0.0003`)**:

### 1. Sentence Partitioning & `K=2` Overlapping Paired Block Convolution (`18/18` exact to `≤ ±0.0003`)

Once sentence buffer length satisfies $` \mathrm{len}(\mathrm{buf}) \ge 257 `$ , `N` atomic windows $` W_1, \dots, W_N `$ are paired into `N - 1` overlapping `≤ 512`-token blocks $` B_k = W_k \oplus W_{k+1} `$ yielding raw Transformer probabilities $` b_k `$ , projected back onto each window via:

$$
p_1^{\mathrm{Gen1}} = b_1, \qquad p_i^{\mathrm{Gen1}} = \frac{b_{i-1} + b_i}{2} \quad (2 \le i \le N-1), \qquad p_N^{\mathrm{Gen1}} = b_{N-1}
$$

### 2. Gen-1 Block Discriminator Equation $` b_k^{\mathrm{Gen1}} `$

$$
b_k^{\mathrm{Gen1}}(B_k) = \sigma\!\Big(\beta_0 + \beta_{\mathrm{syn}}\,\Phi_{\mathrm{syntax}}(c/p,\ D_{\text{地/得}}) + \beta_{\mathrm{idiom}}\,D_{\mathrm{idiom}} - \beta_{\mathrm{rep}}\,\mathrm{rep}_{60} - \beta_{\mathrm{calc}}\,D_{\mathrm{calc}}\Big)
$$

### 3. Run-Length Merger & Exact Closed-Form `softmax_confidence` (`33/33` exact to `≤ ±0.00018`)

- **Merged Segment Score (`is_merge=true`)**: Merges iff $` \mathrm{label}(W_i) = \mathrm{label}(W_{i+1}) `$ , outputting unweighted mean $` \mathrm{conf}(S_{a..b}) = \frac{1}{b-a+1}\sum_{i=a}^b p_i^{\mathrm{Gen1}} `$ .
- **Document `softmax_confidence`**: Samples **only non-overlapping odd-indexed blocks** $` \mathbf{e} = (b_1, b_3, \dots, b_{2K-1}) `$ (where $` K = \lfloor N/2 \rfloor `$ ):

$$
\text{softmax\_confidence}(\mathbf{e}) = \begin{cases} b_1, & K = 1 \\ \dfrac{1}{K}\displaystyle\sum_{m=1}^{K} b_{2m-1}, & K \ge 2 \ \land \ \forall m,\ b_{2m-1} \lt 0.50 \\ \min\!\left(0.9999,\ \dfrac{\displaystyle\sum_{m=1}^{K} \mathbb{I}(b_{2m-1} \ge 0.50)\,e^{b_{2m-1}}}{\displaystyle\sum_{m=1}^{K} e^{b_{2m-1}}}\right), & K \ge 2 \ \land \ \exists\, m,\ b_{2m-1} \ge 0.50 \end{cases}
$$

---

## 🟥 Mathematical System II: Upgraded Zhuque (`Gen-2` · Nov-2026 Web Model)

Derived across **43 official web reports (`205+` labeled slices across 11 charting human bestsellers & 17 controlled single-source iterations)**:

### 1. Four-Layer Coupled Window Discriminator $` p^{\mathrm{Gen2}}(W) `$

$$
p^{\mathrm{Gen2}}(W) = \sigma\!\Big(\underbrace{z^{\mathrm{Gen1}}(W)}_{\text{Layer 1: Syntax & Noun Reuse}} + \underbrace{\gamma_{\mathrm{cam}}\,D_{\mathrm{cam}} + \gamma_{\mathrm{act}}\,(D_{\mathrm{act}} + I_{\mathrm{mid\_q}})}_{\text{Layer 2: Camera Filter & Micro-Gestures}} + \underbrace{\gamma_{\mathrm{inc}}\,I_{\mathrm{INC}} + \gamma_{\mathrm{hum}}\,D_{\mathrm{HUM}}}_{\text{Layer 3: DAMAGE Anti-Washer & INC Qs}} + \underbrace{\gamma_{\mathrm{prop}}\,H_{\mathrm{props/100}}}_{\text{Layer 4: 259c Prop Crowding Entropy}}\Big)
$$

- **Layer 2 (`Zero-Shot Human FP AUC = 0.835`)**: Penalizes weather/lighting/anatomy camera words $` D_{\mathrm{cam}} `$ (**`17.6x` higher** in misjudged human bestseller slices: `3.53/1k` vs `0.20/1k`) and stage micro-gestures + mid-quote splits (`+6.8σ`).
- **Layer 3 (`DAMAGE` Anti-Humanizer Head)**: Targets performative wash-slop exclamations $` D_{\mathrm{HUM}} `$ and outline-patching rhetorical questions $` I_{\mathrm{INC}} `$ (`，，？` `r = +0.470`), driving washed slices from `0.5420` up to **`0.8500`**.
- **Layer 4 (`259c` Entity Entropy)**: Distinct concrete props per 100 chars (`props/100`) exhibits `Pearson r = +0.766` with official AIGC scores.

### 2. Constrained-PELT Changepoint Merger & Edge-Dilution Conservation

1. **Paragraph-Grid Dwell Floor**: Cuts occur strictly on `\n\n` (`+2c`), satisfying $` c(S_k) = \mathrm{len}(\mathrm{raw\_slice}_k) + 2 \ge 259 `$ .
2. **Zero Same-Regime Transitions & Split Energy**: `0` `Green→Green` and `0` `Yellow→Yellow` transitions across `173` boundaries (`Red >= 0.90`). Cross-tier splits require variance-reduction energy:

$$
\Delta\mathcal{E}(W_1, W_2) = \frac{c_1 c_2}{c_1 + c_2}\left(\bar{p}_{W_1}^{\mathrm{Gen2}} - \bar{p}_{W_2}^{\mathrm{Gen2}}\right)^2 \gt \lambda
$$

3. **Weighted Linear Conservation (`300c` Edge-Dilution Law)**: Merged blocks satisfy $` S(A \cup B) = \frac{c_A S(A) + c_B S(B)}{c_A + c_B} `$ — disguising a `269c @ 0.5532` yellow boundary slice inside a `12.6k @ 0.0604` green prefix with just a `+0.0103` shift. Bounding every `≥ 259c` window below `0.45` guarantees collapse into **1 uncut Full-Green segment**.

---

## 12-Group Orthogonal Ablation Matrix (`Gen-1` vs `Gen-2` Response)

| ID & Perturbation (`2,758c` 10-Window Control Baseline) | Gen-1 $` \bar{p} `$ | Gen-1 $` \Delta\bar{p} `$ | Gen-1 Green | Gen-2 Web Behavior & Cross-Gen Takeaway |
|---|---:|---:|---:|---|
| **`T0` Baseline** | `0.0582` | `0.0000` | **`100.00%`** | `1` uncut segment **`100.00%` Green (`0.1016`)** on Gen-2 Web |
| **`T1` `......` → Standard `……`** | `0.0601` | `+0.0019` | **`100.00%`** | Negligible on both; ASCII dots hack discarded |
| **`T2` `，“` → Standard `：“`** | `0.0602` | `+0.0020` | **`100.00%`** | Negligible on both; zero-colon hack discarded |
| **`T3` Restore `地/得` on Choppy `c/p=7.1`** | `0.4267` | `+0.3685` | `58.56%` | Collides with mechanical short-comma chains |
| **`T4` `T1+T2+T3` on Choppy `c/p=7.1`** | `0.4684` | `+0.4102` | `48.83%` | Naive orthography restoration fails without cadence fix |
| **`T5` Natural Clauses (`c/p: 7.1 → 2.46`)** | `0.0216` | `-0.0367` | **`100.00%`** | Removes synthetic comma-chopping |
| **`T6` Clean `……`+`：“`+`地/得` + `c/p=1.96`** | **`0.1668`** | `+0.1085` | **`100.00%`** | **`2×2` Interaction `Δ = -0.2650` restores `100%` Green!** |
| **`T7` Tier-1 Melodrama Clichés** | `0.0736` | `+0.0153` | `100.00%` | Mild on Gen-1, **`>0.90` Red on Gen-2 Web** |
| **`T8` Stage Micro-Gestures + Mid-Quote** | `0.0773` | `+0.0191` | `100.00%` | **False-Green Trap**: passes API, **`+6.8σ` Yellow on Gen-2** |
| **`T9` Weather/Lighting/Anatomy Camera** | `0.1113` | `+0.0531` | `100.00%` | **False-Green Trap**: passes API, **crashes to `32.97%` on Gen-2** |
| **`T10` `INC` Plot-Hole Q + `HUM` Slop** | `0.0645` | `+0.0063` | `100.00%` | **Biggest Drift**: Gen-1 blind, **Gen-2 spikes to `0.8500`!** |
| **`T11` Synonym Cycling (`rep60 → 1.88%`)** | `0.1471` | `+0.0889` | `100.00%` | Penalized across both generations (`max b_k = 0.5725`) |

---

## 🏆 Unified Intersection Solution: V6.0 Clean-Orthography Benchmarks

By satisfying the **strict intersection of Gen-1 and Gen-2 constraints**, V6.0 achieves `100.00%` Full-Green with **100% standard Chinese orthography** (zero artificial typos or punctuation tricks):
- **Ancient Court Suspense (`14,624c`)** ([`seizi_v6_clean_orthography.md`](./benchmarks/specimens/seizi_v6_clean_orthography.md)): `49` `地` · `76` `得` · `45` `：` · `13` `……` (`0` `......`, `0` Gen-2 violations) → **`52/52` atomic windows Green, `1` uncut segment (`softmax = 0.0552`)**!
- **Modern Corporate Crime (`1,576c`)**: [`urban_suspense_raw_ai.md`](./benchmarks/specimens/urban_suspense_raw_ai.md) (`0.9997` Pure Red) → [`urban_suspense_v6_clean.md`](./benchmarks/specimens/urban_suspense_v6_clean.md) (**`5/5` windows `100.00%` Green**)!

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

Zero external Python dependencies (`Python 3.11+` standard library only):

```bash
# 1. Verify empirical segmentation & human false-positive theorems across 249 anonymized slices
python3 benchmarks/verify_theorems.py

# 2. V6.0 Dual-Gen Intersection Critic (--strict returns Exit Code 0 = PASS / 1 = BLOCKED)
python3 engine/zhuque_fusion_audit.py --strict benchmarks/specimens/seizi_v6_clean_orthography.md

# 3. Side-by-Side Model I (Gen-1 Cloud API) vs Model II (Gen-2 Web V5.0) Drift Contrast
python3 engine/zhuque_fusion_audit.py --dual benchmarks/specimens/v4b_legacy_crash_excerpt.md

# 4. Live Official API White-Box K=2 Deconvolver (pinpoints exact 512-token culprit pair b_k!)
export ZHUQUE_API_KEY="sk-your-edgeone-makers-key"
python3 engine/zhuque_fusion_audit.py --live-api your_draft.md

# 5. Phase-Locked Patch Verifier (checks Δchars ≈ 0 to prevent K=2 downstream phase shift)
python3 engine/zhuque_fusion_audit.py --diff old_draft.md patched_draft.md
```

---

## Star ⭐ & Citation

Released under the **[MIT License](./LICENSE)** by **韩士琦 (Shiqi Han)**. If these dual-generation derivations, ablation benchmarks, or Agent Skills helped your research or protected your writing from false-positive flags, please click **⭐ Star** to follow ongoing detector drift tracking!

```bibtex
@misc{zhuque_microscope_2026,
  title  = {Zhuque Microscope V6.0: Dual-Generation White-Box Reverse-Engineering and Clean-Orthography Stylometry for Neural AI Text Detection},
  author = {韩士琦 (Shiqi Han)},
  year   = {2026},
  url    = {https://github.com/hanyyyou/zhuque-microscope}
}
```
