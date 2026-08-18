# Evidence Framework

This repository preserves distinct evidence classes.

- `PATCH_BOUND_ROBUST`: stable under the frozen patch-bound rule.
- `SELECTION_BOUND_ROBUST`: stable under the tested Gamma sensitivity model.
- `INTERFERENCE_REFERENCE_SENSITIVE`: stopped by the frozen CORE-FAR robustness criterion or associated inference/bound requirement.
- `INTERFERENCE_AWARE_BOUND_ROBUST_NO_IDENTIFIABLE_NEIGHBOR_GRADIENT`: passed the frozen CORE-FAR robustness predicate; no identifiable neighbor gradient was established.
- `RING_GEOMETRY_SENSITIVE`: separate source diagnostic for ring-geometry sensitivity; not an authoritative final classification by itself.
- `INFORMATIVE_NULL_CONTRAST`: measured contrast did not support the expected transported effect.
- `VALIDATION_MEASUREMENT_LIMITED`: validation could not adequately test the biological hypothesis because of measurement/support limits.
- `NOT_ESTIMABLE`: required information was unavailable or insufficient.
- `VALIDATION_INFORMATION_LIMITED`: project-level conclusion that internal robustness exists for some pairs but available external evidence is insufficient to establish transportability.

`INFORMATIVE_NULL_CONTRAST`, measurement-limited outcomes, `NOT_ESTIMABLE`, `MISSING`, and `NOT_TESTED` are not merged into one negative category.
