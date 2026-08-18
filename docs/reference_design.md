# Reference Design

Source-defined reference classes are preserved rather than rewritten from generic spatial-transcriptomics assumptions.

- Explicit NTC: guide-positive non-targeting observations. Valid but sparse.
- Guide-undetected observations: missing treatment identity, not untreated controls.
- LOCAL_NT / comparator C1: local guide-undetected reference observations used for the frozen primary comparator universe.
- BUFFERED_LOCAL_NT / comparator C2: local guide-undetected references with guide-adjacent observations removed under the frozen 1.05*d0 proximity buffer.
- Spatial-reference sensitivity: frozen CORE-FAR robustness predicate using near/far reference splitting; primary near/far threshold = 1.5*d0, with a separate geometry re-split diagnostic at 1.05*d0.
- mSafe: Project 13 formal control class; barcode-negative cells are not treated as wild-type controls.

Reference classes address different bias risks: sparse explicit controls, local contamination, spatial neighborhood dependence, and hidden treatment identity. None of them eliminates interference completely.
