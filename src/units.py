UNIT_SPOT = "spot"
UNIT_PAIR = "perturbation-response pair"
UNIT_PATCH_UNIT = "patch-analysis unit"
UNIT_EXACT_PAIR_SECTION = "exact pair-section validation analysis"
UNIT_DATASET_STAGE = "dataset/stage qualification status"

VALID_UNITS = {
    UNIT_SPOT,
    UNIT_PAIR,
    UNIT_PATCH_UNIT,
    UNIT_EXACT_PAIR_SECTION,
    UNIT_DATASET_STAGE,
}

def valid_unit(value: str) -> bool:
    return value in VALID_UNITS
