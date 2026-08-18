# Results

All tables are compact summaries derived from the authoritative Project 12 /
Branch 2 outputs. No raw spatial data are redistributed.

| File | Contents | Units |
| --- | --- | --- |
| `evidence_funnel.tsv` | Stage-gated counts of the primary chain | perturbation x gene pairs; exact pair-section analyses |
| `effect_retention_summary.tsv` | 99 attenuated pairs with retention classifications | perturbation x gene pairs |
| `candidate_summary.tsv` | Final 5-pair adjudication + Branch 2 status rows | candidates / targets |
| `patch_robustness_summary.tsv` | Patch-analysis-unit effects and bounds | patch analysis units |
| `selection_sensitivity_summary.tsv` | Gamma-grid joint bounds | pairs; Gamma units |
| `spatial_reference_summary.tsv` | Ring contrasts and classifications | ring units |
| `transportability_summary.tsv` | Section/Xenium validation records | pair-section analyses |
| `key_statistics.tsv` | README metrics with units | mixed (documented per row) |
| `result_provenance.tsv` | Every README number mapped to its source | mixed |

Units (spots, pairs, patches, units, rings, sections, samples, candidates,
validation instances) are never conflated; see `docs/estimands_and_units.md`.
