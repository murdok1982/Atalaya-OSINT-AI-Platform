"""Smoke tests for the unified 6-level ClassificationLevel enum."""

from __future__ import annotations

import pytest

from app.core.security.classification import (
    AdmiraltyCredibility,
    AdmiraltyReliability,
    ClassificationLevel,
    TLP,
    can_user_access,
    enforce_classification,
    redact_for_clearance,
)


def test_six_levels_ordered() -> None:
    assert ClassificationLevel.UNCLASSIFIED < ClassificationLevel.CUI
    assert ClassificationLevel.CUI < ClassificationLevel.RESTRICTED
    assert ClassificationLevel.RESTRICTED < ClassificationLevel.CONFIDENTIAL
    assert ClassificationLevel.CONFIDENTIAL < ClassificationLevel.SECRET
    assert ClassificationLevel.SECRET < ClassificationLevel.TOP_SECRET


def test_from_any_accepts_string_and_int() -> None:
    assert ClassificationLevel.from_any("SECRET") is ClassificationLevel.SECRET
    assert ClassificationLevel.from_any("TOP_SECRET") is ClassificationLevel.TOP_SECRET
    assert ClassificationLevel.from_any("top secret") is ClassificationLevel.TOP_SECRET
    assert ClassificationLevel.from_any(4) is ClassificationLevel.SECRET


def test_from_any_rejects_unknown() -> None:
    with pytest.raises(ValueError):
        ClassificationLevel.from_any("MOST_SECRET")


def test_can_user_access_baseline() -> None:
    assert can_user_access("SECRET", "CONFIDENTIAL") is True
    assert can_user_access("CONFIDENTIAL", "SECRET") is False
    assert can_user_access("UNCLASSIFIED", "UNCLASSIFIED") is True


def test_enforce_classification_raises_on_insufficient() -> None:
    with pytest.raises(PermissionError):
        enforce_classification("CUI", "SECRET")
    enforce_classification("TOP_SECRET", "SECRET")  # no raise


def test_redact_for_clearance_hides_high_class_content() -> None:
    payload = {
        "classification": "SECRET",
        "content": "compromising-data",
        "metadata": "ok",
    }
    redacted = redact_for_clearance(payload, ClassificationLevel.CUI)
    assert redacted["classification"] == "SECRET"
    assert "compromising" not in redacted.get("content", "")
    # Original payload not mutated
    assert payload["content"] == "compromising-data"


def test_redact_for_clearance_passes_through_when_authorized() -> None:
    payload = {"classification": "UNCLASSIFIED", "content": "public-data"}
    out = redact_for_clearance(payload, ClassificationLevel.TOP_SECRET)
    assert out["content"] == "public-data"


def test_tlp_values_canonical() -> None:
    assert TLP.CLEAR.value == "TLP:CLEAR"
    assert TLP.AMBER_STRICT.value == "TLP:AMBER+STRICT"
    assert TLP.RED.value == "TLP:RED"


def test_admiralty_reliability_letters() -> None:
    assert AdmiraltyReliability.A.value == "A"
    assert AdmiraltyReliability.F.value == "F"


def test_admiralty_credibility_range() -> None:
    assert AdmiraltyCredibility.ONE == 1
    assert AdmiraltyCredibility.SIX == 6
