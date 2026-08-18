# Human Review Checklist

Publication authorization phrase `APPROVE_SPATIAL_PUBLIC_RELEASE` has not been provided.

Human methodological review status: 26/26 mandatory scientific-understanding gates PASS.

| # | Mandatory human gate | Status | Evidence note |
|---:|---|---|---|
| 1 | dataset/provenance understanding | PASS | Public HT29 Project 12 and Project 13 source provenance reviewed; internal robustness is not transportability. |
| 2 | spatial unit understanding | PASS | Spatial observations are not independent biological replicates. |
| 3 | perturbation-unit understanding | PASS | Candidate unit is perturbation-response pair; validation uses exact pair-section where available. |
| 4 | reference-design understanding | PASS | C1 = LOCAL_NT; C2 = BUFFERED_LOCAL_NT. |
| 5 | NT/local/reference distinction | PASS | Guide-undetected reference observations are missing treatment identity, not untreated controls. |
| 6 | interference limitation understanding | PASS | No causal spillover or causal spatial effect is established. |
| 7 | patch-bound method understanding | PASS | Epsilon grid = [0, 0.05, 0.10, 0.20, 0.30]; patch final criterion uses epsilon 0.30. |
| 8 | patch inferential-unit understanding | PASS | Patch-analysis units are not biological replicates; LOPO direction consistency required. |
| 9 | selection-sensitivity understanding | PASS | Gamma grid = [1.0, 1.25, 1.5, 2.0, 3.0]. |
| 10 | Gamma interpretation | PASS | Gamma is representation-distortion sensitivity, not a biological ratio; final selection criterion evaluated at Gamma 3.0. |
| 11 | spatial-reference sensitivity understanding | PASS | Near/far primary threshold = 1.5*d0; geometry re-split = 1.05*d0. |
| 12 | CORE/RING/FAR interpretation where applicable | PASS | 3/5 passed frozen CORE-FAR robustness; SEMA6B/LINC02021 has separate RING_GEOMETRY_SENSITIVE diagnostic. |
| 13 | evidence-funnel understanding | PASS | 177 -> 48 -> 5 -> 5 -> 5 -> 3 CORE-FAR pass -> 0 transportable. |
| 14 | candidate-count/unit understanding | PASS | Three CORE-FAR surviving pairs have NO_IDENTIFIABLE_NEIGHBOR_GRADIENT. |
| 15 | informative-null interpretation | PASS | INFORMATIVE_NULL_CONTRAST is evidence-bearing and distinct from measurement-limited categories. |
| 16 | measurement-limited interpretation | PASS | Informative null != measurement limited. |
| 17 | NOT_ESTIMABLE interpretation | PASS | NOT_ESTIMABLE != negative. |
| 18 | external transportability interpretation | PASS | Internal robustness != transportability. |
| 19 | VALIDATION_INFORMATION_LIMITED interpretation | PASS | Final Project 12 status remains VALIDATION_INFORMATION_LIMITED. |
| 20 | Project 13 stopping-rule interpretation | PASS | Project 13 is a qualification/stopping-rule case, not biological replication. |
| 21 | pseudoreplication limitation | PASS | Patch-analysis units and same-tumor adjacent sections are not biological replicates. |
| 22 | causal-boundary understanding | PASS | No causal mechanism established. |
| 23 | therapeutic-boundary understanding | PASS | No therapeutic, target-discovery, or clinical claim is made. |
| 24 | three-script explainability | PASS | Representative public scripts reviewed for purpose, inputs, and outputs. |
| 25 | data-attribution review | PASS | Dataset attribution and non-redistribution boundaries reviewed. |
| 26 | limitations review | PASS | Limitations reviewed: reference identity, selection sensitivity, spatial dependence, measurement limits, transportability, and no causal mechanism. |