# Contributing to Zhuque Microscope

Thank you for your interest in contributing to **Zhuque Microscope**! We maintain strict **scientific falsifiability** and **clean-orthography** standards so every rule in this repository reflects measurable detector behavior rather than superstition.

## Core Principles for Pull Requests

1. **Controlled Single-Variable Evidence Required**:
   Any proposed addition to the controlled lexicon or syntactic gates must include a **controlled Before/After pair** (`Δ` of only the target feature) demonstrating a measurable shift in atomic window probability $p_i$ or deconvolved pair score $b_k$.
2. **Zero Brittle Typo / Unicode Obfuscation Tricks**:
   We do **not** accept PRs introducing homoglyphs, zero-width characters, intentional `的/地/得` grammatical errors, or abnormal ASCII punctuation substitutions. All benchmarks and skills must produce clean, publication-grade Chinese prose.
3. **Zero Copyrighted Third-Party Text or Credentials**:
   - Never commit full-text copyrighted commercial novels; submit anonymized numeric slice telemetry only.
   - Never commit API keys (`sk-...`) or personal official report IDs.
4. **Run the Test Suite Before Submitting**:
   ```bash
   python3 benchmarks/verify_theorems.py
   python3 -m unittest discover -s tests -v
   ```
