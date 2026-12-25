from __future__ import annotations
from typing import Any
from .rules import WEIGHTS, HOUSE_GROUPS, SIGNATURES, RULESET_VERSION


def _clamp(v: float, lo: float = 0, hi: float = 100) -> float:
    return max(lo, min(hi, float(v)))


def _mean(values: list[float], default: float = 50) -> float:
    return sum(values) / len(values) if values else default


def _house_score(houses: dict[str, float], house_numbers: list[int]) -> float:
    return _mean([float(houses.get(str(h), 50)) for h in house_numbers])


def _planet_score(planets: dict[str, dict[str, Any]], name: str) -> float:
    p = planets.get(name, {})
    # Strength is a user-supplied normalized research input (0–100), not a Shadbala unit.
    return _clamp(p.get("strength_score", 50))


def _combination_evidence(planets: dict[str, dict[str, Any]], combinations: list[list[str]]) -> tuple[float, list[str]]:
    """Small, capped evidence modifier. Presence is based on explicit conjunction/aspect tags."""
    present = []
    for pair in combinations:
        a, b = pair
        pa, pb = planets.get(a, {}), planets.get(b, {})
        rel_a = set(pa.get("connected_with", []))
        rel_b = set(pb.get("connected_with", []))
        if b in rel_a or a in rel_b:
            present.append(f"{a.title()} connected with {b.title()}")
    return min(5.0, len(present) * 1.25), present


def score_signature(payload: dict[str, Any], kind: str) -> dict[str, Any]:
    planets = payload.get("planets", {})
    houses = payload.get("houses", {})
    weights = WEIGHTS[kind]
    components = {
        "mercury": _planet_score(planets, "mercury"),
        "jupiter": _planet_score(planets, "jupiter"),
        "saturn": _planet_score(planets, "saturn"),
        "sun": _planet_score(planets, "sun"),
        "mars": _planet_score(planets, "mars"),
        "venus": _planet_score(planets, "venus"),
        "house_8": _house_score(houses, HOUSE_GROUPS["house_8"]),
        "strategic_houses": _house_score(houses, HOUSE_GROUPS["strategic_houses"]),
        "financial_gains": _house_score(houses, HOUSE_GROUPS["financial_gains"]),
    }
    weighted = {k: components[k] * weights[k] / 100 for k in weights}
    base = sum(weighted.values())
    combo_bonus, combinations = _combination_evidence(planets, SIGNATURES[kind]["planetary_combinations"])
    # D10 is central to professional manifestation; D24 informs education. These are
    # explicitly kept as a separate small modifier so the source weights remain auditable.
    divisional = payload.get("divisional", {})
    d10 = _clamp(divisional.get("d10_professional_support", 50))
    d24 = _clamp(divisional.get("d24_education_support", 50))
    d1 = _clamp(divisional.get("d1_promise_support", 50))
    divisional_modifier = ((d1 - 50) * 0.06) + ((d10 - 50) * 0.10) + ((d24 - 50) * 0.04)
    final = _clamp(base + combo_bonus + divisional_modifier)
    return {
        "kind": kind, "label": SIGNATURES[kind]["label"],
        "score": round(final, 2), "base_score": round(base, 2),
        "weighted_components": {k: round(v, 2) for k, v in weighted.items()},
        "component_inputs": components, "combination_bonus": round(combo_bonus, 2),
        "observed_combinations": combinations,
        "divisional_modifier": round(divisional_modifier, 2),
        "roles_to_investigate": SIGNATURES[kind]["roles"],
        "key_houses": SIGNATURES[kind]["houses"],
    }


def confidence_assessment(payload: dict[str, Any]) -> dict[str, Any]:
    """Evidence completeness, deliberately not a probability of career success."""
    checks = {
        "birth_data_verified": bool(payload.get("birth_data", {}).get("verified", False)),
        "planetary_inputs_present": len(payload.get("planets", {})) >= 7,
        "house_inputs_present": len(payload.get("houses", {})) >= 8,
        "d1_assessed": "d1_promise_support" in payload.get("divisional", {}),
        "d10_assessed": "d10_professional_support" in payload.get("divisional", {}),
        "d24_assessed": "d24_education_support" in payload.get("divisional", {}),
        "dasha_assessed": bool(payload.get("dasha", {}).get("current_period")),
    }
    pct = round(sum(checks.values()) / len(checks) * 100)
    return {"evidence_coverage": pct, "checks": checks,
            "interpretation": "Evidence completeness only; not a statistical confidence or guaranteed prediction."}


def analyze(payload: dict[str, Any]) -> dict[str, Any]:
    cfa = score_signature(payload, "cfa")
    mba = score_signature(payload, "mba")
    gap = round(cfa["score"] - mba["score"], 2)
    threshold = float(payload.get("settings", {}).get("hybrid_gap_threshold", 10))
    if max(cfa["score"], mba["score"]) < 40:
        classification = "Neither signature is sufficiently supported"
    elif abs(gap) < threshold:
        classification = "Combined / Hybrid Career Potential"
    elif gap > 0:
        classification = "CFA-dominant signature"
    else:
        classification = "MBA-dominant signature"
    dasha = payload.get("dasha", {})
    active = dasha.get("active_signature") or "not_assessed"
    return {
        "ruleset_version": RULESET_VERSION,
        "classification": classification,
        "cfa": cfa, "mba": mba, "score_difference_cfa_minus_mba": gap,
        "hybrid_gap_threshold": threshold,
        "dasha_activation": {"current_period": dasha.get("current_period"), "active_signature": active,
                             "note": "Dasha activation is recorded separately; it does not alter the aptitude score in this ruleset."},
        "evidence": confidence_assessment(payload),
        "methodology_warning": "Research framework only. Planetary meanings and weights are interpretative hypotheses, not universally established classical rules. Validate against verified outcomes before predictive use.",
    }
