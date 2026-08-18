# Robustness and Transportability of Spatial Perturbation-Associated Effects

Independent secondary computational analysis of public spatial perturbation data.

## Research Question

How stable are apparent spatial perturbation-associated effects when the analysis is challenged with alternative reference definitions, patch-level dependence, selection sensitivity, spatial-reference sensitivity, and external transportability criteria?

## Why This Matters

Spatial observations are correlated, neighboring spots can share local context, and reference choice can change apparent perturbation-associated contrasts. A result that is stable under one internal robustness check is not automatically transportable to another section, another modality, a causal mechanism, or a therapeutic claim.

## Datasets

The primary analysis uses public HT29 Perturb-DBiT materials recovered in the Project 12 source outputs for GEO `GSE319277`, including the `lung1214` section and additional `Bru.LC.*` HT29 sections used for section-level checks. Orthogonal feasibility was assessed against the Xenium processed source recorded as `GSE319123` / `GSM9511110`. A secondary Project 13 data-qualification case study uses public spatial perturbation materials recorded in the source outputs as `GSE274447` and `GSE274058`.

This repository redistributes only compact derived tables, documentation, public scripts, and generated figures. It does not redistribute raw spatial expression matrices.

## Analysis Design

The Project 12 evidence ladder is:

```text
177 spatial catalog pairs
-> 48 comparator-supported primary pairs
-> 5 latent-assignment robust pairs
-> 5 patch-bound robust pairs
-> 5 selection-bound robust pairs
-> 3 passed the frozen CORE-FAR robustness criterion
-> 0 formally transportable pairs
```

![Evidence funnel](figures/figure2_evidence_funnel.png)

## Reference Construction

The source project distinguishes explicit NTC spots, guide-undetected reference observations, local guide-undetected references, and stronger spatial-reference contrasts. `NO_GUIDE_DETECTED` is treated as missing treatment identity, not as an untreated or wild-type control. Reference classes are described in [docs/reference_design.md](docs/reference_design.md).

## Patch-Level Robustness

Patch analysis units are the inferential objects for patch-bound robustness. They are not lineage-confirmed clones and are not independent biological replicates. All five primary pairs entering 12.2 were `PATCH_BOUND_ROBUST` under the frozen epsilon = 0.30 rule.

## Selection Sensitivity

The selection analysis uses a prespecified Gamma sensitivity model. Gamma bounds representation distortion across observed patch-analysis units; it is not an estimated biological selection ratio and does not prove that selection bias is absent. All five primary rows remained `SELECTION_BOUND_ROBUST` across the tested grid.

## Spatial-Reference Sensitivity

The frozen CORE-FAR robustness criterion reduced the evidence set from five to three pairs. The two reference-sensitive exits were `ADAM20/NCKAP5` and `ASAH2/CYP2R1`. The three retained pairs passed the frozen CORE-FAR robustness predicate with `NO_IDENTIFIABLE_NEIGHBOR_GRADIENT`; `SEMA6B/LINC02021` also carried the separate source diagnostic `geometry_status = RING_GEOMETRY_SENSITIVE`. This does not prove an interference-free, neighbor-gradient, or causal effect.

![Candidate robustness matrix](figures/figure3_candidate_robustness_matrix.png)

## Transportability Assessment

No primary pair achieved formal cross-section transportability. Xenium exact-pair orthogonal validation was `ORTHOGONAL_NOT_ESTIMABLE` because required exact features were not available in the processed panel. The 12.5R measurement audit preserves one `INFORMATIVE_NULL_CONTRAST` separately from two candidate-level `VALIDATION_MEASUREMENT_LIMITED` outcomes.

## Evidence Funnel

Five candidate relationships survived patch- and selection-bound robustness checks, three passed the frozen CORE-FAR robustness criterion, but none achieved fully evaluable orthogonal or cross-section validation. The final Project 12 state is `VALIDATION_INFORMATION_LIMITED` with stopping decision `NEW_DATA_REQUIRED_FOR_VALIDATION`.

## Key Findings

- Initial candidate universe: 177 perturbation-response pairs.
- Patch-bound robust: 5 perturbation-response pairs.
- Selection-bound robust: 5 perturbation-response pairs.
- Passed frozen CORE-FAR robustness criterion: 3 perturbation-response pairs.
- Orthogonally or formally transportable: 0 perturbation-response pairs.
- Informative-null candidate cases: 1.
- Measurement-limited candidate cases: 2.
- Pair-level final states marked `NOT_ESTIMABLE`: 42.

## Informative Nulls and Measurement Limits

`INFORMATIVE_NULL_CONTRAST` is information-bearing negative evidence for a measured contrast. `VALIDATION_MEASUREMENT_LIMITED`, `MEASUREMENT_FLOOR_ZERO`, `SPARSITY_LIMITED_ZERO`, and `NOT_ESTIMABLE` are measurement or support limits. They are not collapsed into a single negative validation category.

## Secondary Data-Qualification Case Study

Project 13 is included only as a data-qualification and stopping-rule case study. Its final branch decision is `BRANCH2_TERMINATED_REPLICATION_ONLY` and its final scientific classification is `RESPONSE_ARCHITECTURE_UNSTABLE`. It is not presented as an independent biological replication or discovery project.

## Interpretation

The public conclusion is bounded: several spatial perturbation-associated candidate effects were stable under multiple internal robustness specifications, but stronger spatial-reference and external-validation requirements reduced the evidence set, and available orthogonal data were insufficient to establish transportability. No causal mechanism, causal cell-cell interaction, or validated target is claimed.

## Limitations

Key limitations include one primary spatial context, sparse explicit NTC support, missing treatment identity for guide-undetected observations, patch units that are not biological replicates, adjacent same-tumor sections that are not independent biological replicates, sparse exact-pair validation coverage, and no experimentally identified causal mechanism.

## Reproducibility

Run:

```bash
python -m pytest tests -q
```

Public scripts are lightweight and operate on compact public tables or small user-provided fixtures. They document the frozen logic and do not rerun the private source pipeline or regenerate authoritative source outputs.

## Repository Structure

- `data/`: dataset manifest and data-use notes.
- `docs/`: design, reference, units, sensitivity, transportability, and limitation documentation.
- `results/`: compact public evidence tables.
- `figures/`: figures generated from compact public tables.
- `scripts/`: representative, portable method scripts.
- `audit/`: source mapping, public file inventory, claim/security/unit audits.

## Data Availability

Original public datasets should be obtained from their original repositories or GEO records. This repository does not relicense third-party data and does not redistribute raw matrices.

## Citation

See [CITATION.cff](CITATION.cff). Release metadata includes version `1.0.0`, `repository-code`, and `date-released`; no DOI, ORCID, journal, or affiliation field is included.
