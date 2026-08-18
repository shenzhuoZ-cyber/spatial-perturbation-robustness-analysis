NOT_ESTIMABLE_LABELS = {
    "NOT_ESTIMABLE",
    "ORTHOGONAL_NOT_ESTIMABLE",
    "NOT_ELIGIBLE",
    "NOT_EXECUTED",
}

EVIDENCE_STATES = {
    "REFERENCE_SENSITIVE",
    "INFORMATIVE_NON_REPLICATION",
    "VALIDATION_MEASUREMENT_LIMITED",
    "INFORMATIVE_NULL_CONTRAST",
    "MEASUREMENT_FLOOR_ZERO",
    "SPARSITY_LIMITED_ZERO",
    "NOT_ESTIMABLE",
    "VALIDATION_INFORMATION_LIMITED",
    "BRANCH2_TERMINATED_REPLICATION_ONLY",
    "RESPONSE_ARCHITECTURE_UNSTABLE",
}

BRANCH2_FINAL_STATUS = "RESPONSE_ARCHITECTURE_UNSTABLE"
BRANCH2_DECISION = "BRANCH2_TERMINATED_REPLICATION_ONLY"
BRANCH2_CAUSAL_READY = 0

def is_not_estimable(value: str) -> bool:
    return "NOT_ESTIMABLE" in value.upper() or value.upper() in NOT_ESTIMABLE_LABELS

def is_replicated(value: str) -> bool:
    upper = value.upper()
    return "REPLICATED" in upper and not is_not_estimable(upper)

def valid_evidence_state(value: str) -> bool:
    upper = value.upper()
    return upper in EVIDENCE_STATES or any(token in upper for token in EVIDENCE_STATES)

def valid_retention_class(value: str) -> bool:
    return value in {"EFFECT_LARGELY_RETAINED", "EFFECT_PARTIALLY_RETAINED", "EFFECT_COLLAPSED"}

def branch2_downstream_eligible(causal_ready: int, atlas_stable: bool, future_gate: str) -> bool:
    return causal_ready > 0 and atlas_stable and future_gate == "ELIGIBLE"
