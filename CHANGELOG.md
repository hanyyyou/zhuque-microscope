# Changelog

All notable scientific discoveries, falsifications, and engineering updates to **Zhuque Microscope** are documented here.

---

## [6.0.0] — 2026-11-27 · Unified Dual-Generation White-Box Math & Clean-Orthography Release

### Added
- **Exact 4-Stage White-Box Mathematical Pipeline**:
  - Solved sentence-grid buffer cut condition $` \mathrm{len}(\mathrm{buf}) \ge 257 \Longleftrightarrow \mathrm{len}(\mathrm{buf}) \gt 2^8 = 256 `$ (`259c` paragraph-grid infimum on Web UI).
  - Discovered and proved **`K=2` Overlapping Paired Neural Block Convolution** ($B_k = W_k \oplus W_{k+1}$, $p_i = (b_{i-1}+b_i)/2$, closed within `±0.0003` across 18/18 multi-window sequences).
  - Proved unweighted arithmetic window mean on merged segments (`±0.00006` across 13/13 runs) and exact non-overlapping odd-grid `softmax_confidence` equations.
- **12-Group Single-Variable Orthogonal Ablation Matrix (`T0–T11`)** & **`c/p` Response Curve**.
- **`--live-api` White-Box `K=2` Deconvolver**: Directly deconvolves blurred API window scores $p_i$ into raw `512`-token pair scores $b_k = 2p_k - b_{k-1}$ using the user's own `ZHUQUE_API_KEY`.
- **Cross-Genre Verified Clean-Orthography Benchmark Suite**: Full `14.6k`-char Ancient Court Suspense novel + Modern Urban Crime Suspense + Eastern Xianxia Fantasy Before/After pairs, all live-verified at `100.00%` Full-Green with standard `的/地/得`, `……`, and `：`.
- **GitHub Actions CI & Unit Test Suite (`tests/test_microscope.py`)**.

### Changed (Paradigm Shift)
- **Eliminated All Brittle Punctuation & Typo Workarounds**: Exploiting the newly discovered **`2×2` Negative Interaction Law ($\Delta_{\text{int}} = -0.2650$)**, V6.0 drops artificial `地→的` replacements, ASCII `......`, and forced zero-colon rules in favor of natural sentence-period cadence (`c/p ≈ 1.8 ~ 3.8`), zero 4-char LLM literary idioms, zero symmetric parallelisms, and high proper-name reuse.
- **Unified Pure `MIT License`**: Simplified repository licensing to standard permissive MIT.

---

## [5.0.0] — 2026-11-27 · Nov-2026 Upgraded Web Model (Gen-2) Breakthrough

### Added
- Reverse-engineered the Nov 25, 2026 upgraded Tencent Zhuque Web model across 43 official reports (`205+` slices) and 11 charting human novels.
- Proved **Cross-Book Zero-Shot Human False-Positive Equivalence (`AUC = 0.835`)** driven by weather/lighting/anatomy camera words (`17.6x` higher in misjudged human slices) and stage micro-gestures.
- Identified **`DAMAGE`-class Anti-Humanizer Heads** (`HUM` exclamation ping-pong & `INC` plot-hole rhetorical questions) and the `300c` Edge-Dilution Illusion.
- Falsified the "dialogue ratio penalty" myth via double orthogonal `100.00%` Full-Green completions (`44%` direct quotes `0.1016` vs `19%` indirect `0.1051`).

---

## [4.2.0] — 2026-11-25 · Legacy Pre-Upgrade Baseline (Gen-1)

### Added
- Controlled single-model A/B proof (`10.84%` vs `100.00%` Green) on Gen-1 Zhuque and initial 4-gate line-level scanner.
