# White-Box Reverse-Engineering & Unified Dual-Generation Mathematics of the Tencent Zhuque Neural AI Detector (V6.0 Whitepaper)

> **Author**: 韩士琦 (Shiqi Han) (`https://github.com/hanyyyou/zhuque-microscope`)  
> **License**: MIT License  
> **Empirical Basis**: **89+40 controlled white-box API experiments** (`is_merge=false` & `is_merge=true`) on the Tencent Cloud EdgeOne Zhuque API (**Gen-1**) + **43 official reports (`205+` labeled segments)** across 11 charting human webnovels and 17 controlled single-source iterations on the upgraded Nov 25, 2026 Web Detector (**Gen-2**).

---

## 1. Executive Summary: Two Generations Under One Roof

In late November 2026, creators and researchers encountered a perplexing paradox: manuscripts scoring `98%–100%` Human-Featured on commercial API tools crashed to `32.97%`—or rebounded from `0.54` to `0.85` when edited with popular "AI humanizers"—on Tencent's public web detector (`matrix.tencent.com/ai-detect`). Meanwhile, pure human novels written years before ChatGPT were flagged yellow and red.

By combining controlled multi-model experiments on the **Gen-2 Web UI** with direct unmerged atomic probing (`is_merge=false`) on the **Gen-1 Tencent Cloud EdgeOne API** (`@makers/zhuque-text`), we solved both generations to four-decimal-place mathematical precision and eliminated brittle punctuation/typo workarounds (`地→的`, ASCII `......`, zero-colon rules) in favor of a **100% Clean-Orthography Linguistic Framework (V6.0)**.

---

## 2. Exact Four-Stage White-Box Mathematical Pipeline

### Stage 1: Sentence/Paragraph Atomic Window Partitioning (`L_min = 257c / 259c`)

The tokenizer-preprocessor accumulates input text along sentence-ending boundaries `[。！？][”’"]*\n*` (counting `\n\n` as `2` characters):
- **Exact Threshold Proof**: Controlled boundary probes at `255c` and `256c` did not split, whereas `257c` windows split cleanly across multiple runs:

$$
\mathrm{len}(\mathrm{buffer}) \ge 257 \quad \Longleftrightarrow \quad \mathrm{len}(\mathrm{buffer}) \gt 2^8 = 256
$$

  (Under paragraph-grid `\n\n` alignment on the Web UI, rounding up to paragraph end yields empirical infimum `min(c_i) = 259c` across 206 non-terminal slices.)
- **Short-Beat Attachment**: Standalone ultra-short trailing sentences (`≤ 8~10` chars, e.g., `我屏住了气。\n\n`) are absorbed into the preceding window prior to evaluation.

### Stage 2: `K=2` Overlapping Paired Neural Block Convolution (`18/18` Runs Exact to `≤ ±0.0003`)

Single-variable perturbations revealed a striking non-local phenomenon: modifying Window 4 while leaving Window 3 **byte-for-byte identical** shifted Window 3's reported `conf` from `0.0924` to `0.6967` (`+0.6043`). Forward-reverse order inversion proved the exact underlying architecture:

Given `N` atomic windows $` W_1, W_2, \dots, W_N `$ , the backend concatenates adjacent pairs into `N - 1` overlapping `≤ 512`-token Transformer evaluation blocks $` B_k = W_k \oplus W_{k+1} `$ (`k = 1, ..., N-1`), producing raw neural probabilities $` b_k \in (0, 1) `$ . Each atomic window's score $` p_i `$ is the arithmetic mean of all blocks covering it:

$$
p_1 = b_1, \qquad p_i = \frac{b_{i-1} + b_i}{2} \quad (2 \le i \le N-1), \qquad p_N = b_{N-1}
$$

Applying the exact inverse deconvolution recurrence $` b_1 = p_1,\ b_k = 2p_k - b_{k-1} `$ across all **18** multi-window experiments (`N = 3 ... 13`) satisfied the terminal boundary condition $` b_{N-1} = p_N `$ within **`±0.0003`** (pure 4-decimal rounding error).

### Stage 3: Tier Classification & Exact Run-Length Merger (`13/13` Merged Segments Exact to `≤ ±0.00006`)

1. **Regime Cutoffs**:
   - **Green (`label = 0`)**: $` p_i \lt 0.50 `$ (exact bisection bracket: `(0.4989, 0.5082]`)
   - **Yellow (`label = 2`)**: $` 0.50 \le p_i \lt \theta_{\mathrm{red}} `$
   - **Red (`label = 1`)**: $` p_i \ge \theta_{\mathrm{red}} `$ , where **Gen-1 API `θ_red = 0.99`** (exact bisection bracket: `(0.9896, 0.9910]`) vs **Gen-2 Web `θ_red = 0.90`**.
2. **Run-Length Adjacency Merger (`is_merge=true`)**:
   Adjacent windows merge **if and only if $` \mathrm{label}(W_i) = \mathrm{label}(W_{i+1}) `$** (yielding `0` `Green→Green` and `0` `Yellow→Yellow` transitions across `173` Web transitions and all API runs). The merged segment score is the **exact unweighted arithmetic mean of its constituent window scores**:

$$
\mathrm{conf}\!\left(\bigcup_{i=a}^b W_i\right) = \frac{1}{b - a + 1}\sum_{i=a}^b p_i, \qquad \text{ratio\_confidence} = 1 - \frac{\sum_{i:\mathrm{label}_i=0} c_i}{\sum_{i=1}^N c_i}
$$

*(Note: Over large macro-blocks of uniform `~270c` windows, unweighted window mean approximates character-weighted mean, creating the **`300c` Edge-Dilution Illusion** where a single `269c @ 0.5532` yellow window absorbed into a `12.6k` green prefix shifts the macro score by only `+0.0103`.)*

### Stage 4: Source-Code Exact Closed-Form `softmax_confidence` (`33/33` Multi-Window Runs Exact to `≤ ±0.00018`)

The document-level `softmax_confidence` operates strictly on the **non-overlapping odd-indexed primary block vector** $` \mathbf{e} = (b_1, b_3, \dots, b_{2K-1}) `$ (where $` K = \lfloor N/2 \rfloor `$ , discarding trailing $` W_N `$ when `N ≥ 3` is odd). Whenever any odd-grid block crosses `0.50`, the backend computes a unit-temperature **Softmax weight sum** over the `≥ 0.50` subset (explaining why the JSON field itself is named `softmax_confidence`!):

$$
\text{softmax\_confidence}(\mathbf{e}) = \begin{cases} b_1, & K = 1 \\ \dfrac{1}{K}\displaystyle\sum_{m=1}^{K} b_{2m-1}, & K \ge 2 \ \land \ \forall m,\ b_{2m-1} \lt 0.50 \\ \min\!\left(0.9999,\ \dfrac{\displaystyle\sum_{m=1}^{K} \mathbb{I}(b_{2m-1} \ge 0.50)\,e^{b_{2m-1}}}{\displaystyle\sum_{m=1}^{K} e^{b_{2m-1}}}\right), & K \ge 2 \ \land \ \exists\, m,\ b_{2m-1} \ge 0.50 \end{cases}
$$

Across 10 controlled multi-block probes (`K = 2..5`), predictions matched live server outputs to **`±0.00003`** (e.g., `[0.7930, 0.0306] → 0.6819`, `[0.7930, 0.0306, 0.0218] → 0.5184`, `[0.7930, 0.0306, 0.0218, 0.0854] → 0.4129`, `[0.9932, 0.0232] → 0.7251`).

### Stage 5: Nov 25, 2026 Upgraded Web Model (`Gen-2`) Separate Equation System

Whereas **Model I (`Gen-1` Cloud API)** relies on single-layer syntactic ridge + noun reuse scoring (`Red >= 0.99`), the **Nov-25 Upgraded Web UI (`Gen-2`)** introduces a separate **4-Layer Coupled Discriminator** and **Paragraph-Aligned Constrained-PELT Merger** (`L_min = 259c`, `Red >= 0.90`):

$$
p^{\mathrm{Gen2}}(W) = \sigma\!\Big(\underbrace{z^{\mathrm{Gen1}}(W)}_{\text{Layer 1: Syntax & Reuse}} + \underbrace{\gamma_{\mathrm{cam}}\,D_{\mathrm{cam}} + \gamma_{\mathrm{act}}\,(D_{\mathrm{act}} + I_{\mathrm{mid\_q}})}_{\text{Layer 2: Camera Filter & Micro-Gestures}} + \underbrace{\gamma_{\mathrm{inc}}\,I_{\mathrm{INC}} + \gamma_{\mathrm{hum}}\,D_{\mathrm{HUM}}}_{\text{Layer 3: DAMAGE Anti-Washer & INC Qs}} + \underbrace{\gamma_{\mathrm{prop}}\,H_{\mathrm{props/100}}}_{\text{Layer 4: 259c Prop Entropy}}\Big)
$$

$$
\Delta\mathcal{E}(W_1, W_2) = \frac{c_1 c_2}{c_1 + c_2}\left(\bar{p}_{W_1}^{\mathrm{Gen2}} - \bar{p}_{W_2}^{\mathrm{Gen2}}\right)^2 \gt \lambda, \qquad S(A \cup B) = \frac{c_A S(A) + c_B S(B)}{c_A + c_B}
$$

---

## 3. Single-Variable Orthogonal Ablation Matrix & The `2×2` Interaction Breakthrough

Starting from a controlled 10-window (`2,758c`) full-green baseline (`T0`), each row perturbs **strictly one variable**:

| ID & Single-Variable Perturbation | `N` | $` \bar{p}_{\mathrm{atom}} `$ | $` \Delta\bar{p}_{\mathrm{atom}} `$ | $` \max(p_i) `$ | $` \max(b_k) `$ | `softmax` | Green % |
|---|---:|---:|---:|---:|---:|---:|---:|
| **`T0` Baseline** | `10` | `0.0582` | `0.0000` | `0.0924` | `0.1419` | `0.0442` | **`100.00%`** |
| **`T1` Standard Chinese Ellipsis (`...... → ……`)** | `10` | `0.0601` | `+0.0019` | `0.0951` | `0.1419` | `0.0399` | **`100.00%`** |
| **`T2` Standard Quote Colon (`，“ → ：“`)** | `10` | `0.0602` | `+0.0020` | `0.0956` | `0.1522` | `0.0445` | **`100.00%`** |
| **`T3` Restore `地/得` on Choppy `c/p=7.1` Text** | `10` | `0.4267` | **`+0.3685`** | `0.7680` | `0.8043` | `0.2978` | `58.56%` |
| **`T4` All Clean Punctuation (`T1+T2+T3`) on `c/p=7.1`** | `10` | `0.4684` | **`+0.4102`** | `0.7722` | `0.7868` | `0.5118` | `48.83%` |
| **`T5` Natural Longer Clauses (`c/p: 7.1 → 2.46`)** | `9` | `0.0216` | **`-0.0367`** | `0.0447` | `0.0603` | `0.0153` | **`100.00%`** |
| **`T6` Clean `……`+`：“`+`地/得` + Natural `c/p=1.96` (`T4+T5`)** | `9` | **`0.1668`** | **`+0.1085`** | `0.3998` | `0.6733` | `0.1025` | **`100.00%`** |
| **`T7` Tier-1 Melodrama Clichés (`26`x)** | `10` | `0.0736` | `+0.0153` | `0.1317` | `0.1574` | `0.0675` | `100.00%` |
| **`T8` Tier-2 Micro-Gestures + Mid-Quote Splits** | `10` | `0.0773` | `+0.0191` | `0.1790` | `0.2727` | `0.0839` | `100.00%` |
| **`T9` Tier-3 Weather/Lighting/Anatomy Camera (`37`x)** | `10` | `0.1113` | `+0.0531` | `0.3071` | **`0.5165`** | `0.0657` | `100.00%` |
| **`T10` `INC` Plot-Hole Qs + `HUM` Wash-Slop (`15`x)** | `10` | `0.0645` | `+0.0063` | `0.1523` | `0.2560` | `0.0400` | `100.00%` |
| **`T11` Synonym Cycling (`rep60: 4.50% → 1.88%`)** | `10` | `0.1471` | **`+0.0889`** | `0.3665` | **`0.5725`** | `0.0867` | `100.00%` |

### Key Insights from the Matrix
1. **Brittle Punctuation Myths Debunked (`T1`, `T2`)**: ASCII `......` and zero-colon rules contribute `< 0.002` and can be discarded permanently.
2. **The `2×2` Negative Interaction Law (`Δ_int = -0.2650`)**: Why did restoring grammatical `地/得` fail in `T4` (`48.83%` green) yet succeed at **`100.00%` green (`0.1668`)** in `T6`? Because **mechanical 6-char comma-chopping (`c/p = 7.1`) + formal `地/得`** looks to the Transformer like synthetic short-clause AI translationese, whereas **colloquial diction + standard `的/地/得` + natural period cadence (`c/p ≈ 1.96`)** matches native human webnovel serials (`c/p = 1.44 ~ 2.05`, `0.0006 ~ 0.04` green)!
3. **Generational Drift Matrix (`Gen-1 Cloud API` vs `Gen-2 Web V5.0`)**:

| Linguistic Dimension | Gen-1 (Tencent Cloud API) | Gen-2 (Nov-2026 Web UI) | Cross-Gen Strategy |
|---|---|---|---|
| **Synonym Cycling / Low Noun Reuse (`rep60`)** | **High Penalty** (`max b_k = 0.5725`) | **Top Penalty** (`props/100 r = +0.766`) | Reuse character names & 1–2 plain nouns (`rep60 >= 2.8%`) |
| **Atmospheric / Anatomy Camera (`T3`)** | Moderate (`max b_k = 0.5165`) | **Severe** (`17.6x` higher in human FPs, `AUC=0.835`) | Strip camera close-ups (`<= 0.6/1k`); write actions & stakes |
| **Stage Micro-Gestures & Mid-Quote Splits (`T2`)** | Mild (`+0.0191`) | **Severe** (`+6.8σ` yellow/red trigger) | Zero mid-quote splits; mix bare quotes & indirect speech |
| **4-Char Literary Idioms & Parallelisms** | **Severe under clean `地/得`** (`0.87+`) | **Severe** | Replace 4-char idioms & symmetric antithesis with plain prose |
| **Anti-Humanizer `HUM` Slop & `INC` Questions** | **Blind** (`+0.0063`) | **Lethal** (`0.54 → 0.85` `DAMAGE` head rebound) | Use pragmatic hindsight reckoning (`原本我还寻思…谁能想到…`) |

---

## 4. Full-Novel & Cross-Genre Clean-Orthography Live Verification

Applying these exact non-brittle laws achieved **100.00% Full-Green passes** across both full-length ancient suspense and modern urban crime fiction with **zero artificial typos or punctuation tricks**:

| Benchmark Specimen | Genre & Length | Clean Orthography Counts (`的/地/得/：/……`) | Live API Unmerged Windows (`is_merge=false`) | Live API Merged Output (`is_merge=true`) |
|---|---|---|---|---|
| [`seizi_v6_clean_orthography.md`](../benchmarks/specimens/seizi_v6_clean_orthography.md) | Ancient Court Suspense (`14,624c`) | `328` `的` · `49` `地` · `76` `得` · `45` `：` · `13` `……` (`0` `......`) | **`52 / 52` Windows `label=0` (`100.00%` Green, `min=0.0413`, `max=0.3946`)** | **`1` Uncut Segment (`100.00%` Green, `softmax = 0.0552`, `conf = 0.1977`)** |
| [`urban_suspense_raw_ai.md`](../benchmarks/specimens/urban_suspense_raw_ai.md) *(Before)* | Modern Corporate Crime (`1,406c`) | `50` `的` · `10` `地` · `4` `得` · `2` `：` | `0 / 5` Green (`5/5` Pure Red `label=1`, `0.9996 ~ 0.9997`) | `0.00%` Green (`softmax = 0.9999`, `conf = 0.9996` Red) |
| [`urban_suspense_v6_clean.md`](../benchmarks/specimens/urban_suspense_v6_clean.md) *(After)* | Modern Corporate Crime (`1,576c`) | `37` `的` · `8` `地` · `2` `得` · `2` `：` · `2` `……` (`0` `......`) | **`5 / 5` Windows `label=0` (`100.00%` Green, `ratio = 0.0000`)** | **`100.00%` Green (`softmax = 0.3771`, opening `717c` `mean = 0.1810`)** |
