# Script Walkthrough

The public scripts are representative, portable demonstrations. They are traceable to the frozen source implementations, but they do not rerun the private source pipelines or regenerate authoritative outputs.

## `scripts/04_patch_robustness.py`

- Input: user-provided `coordinates.tsv` and `focal_spots.tsv` fixture, or compact public tables for demonstration.
- Unit: patch-analysis unit.
- Transformation: forms spatially connected components of focal spots under a distance multiplier.
- Statistical procedure: documents the patch-unit construction used before the frozen epsilon-bound decision.
- Output: patch concentration summary.
- Interpretation: illustrates why spot counts are not the inferential unit.
- What it cannot prove: clone identity, biological replication, causality, or transportability.
- Source trace: `<PROJECT12_SOURCE>/12.2 Patch-aware robustness under latent treatment uncertainty/code/pipeline.py`.

## `scripts/05_selection_sensitivity.py`

- Input: `unit_effects.tsv` with pair, unit, and effect columns.
- Unit: patch-analysis unit.
- Transformation: evaluates Gamma-constrained weighted-mean extrema.
- Statistical procedure: sensitivity bound over representation distortion.
- Output: selection-weight bounds by pair and Gamma.
- Interpretation: demonstrates how sensitivity bounds can be computed.
- What it cannot prove: absence of hidden selection bias or causal identification.
- Source trace: `<PROJECT12_SOURCE>/12.3 Endpoint selection sensitivity/code/pipeline.py`.

## `scripts/08_evidence_synthesis.py`

- Input: compact public evidence tables.
- Unit: perturbation-response pair and exact pair-section validation analysis.
- Transformation: combines stage statuses into final evidence classes.
- Statistical procedure: rule-based frozen evidence synthesis.
- Output: final candidate table and project-level stopping decision.
- Interpretation: demonstrates why internal robustness and transportability are separate.
- What it cannot prove: external validation, mechanism, target discovery, or therapeutic relevance.
- Source trace: `<PROJECT12_SOURCE>/12.6 Final evidence synthesis/code/synthesis_pipeline.py`.
