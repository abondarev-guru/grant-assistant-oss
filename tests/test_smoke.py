"""Smoke tests — fast checks that the public surface is intact.

These tests use the stub LLM client (no network, no API key), so they
run in under a second and are safe to run in CI on every push.
"""

from __future__ import annotations

import pytest

from grant_assistant import donors
from grant_assistant.pipeline import draft_application, match_donors


def test_registry_is_populated() -> None:
    assert donors.REGISTRY, "donor registry should not be empty"
    for slug, donor in donors.REGISTRY.items():
        assert donor.slug == slug
        assert donor.sections, f"donor {slug} has no sections"
        assert donor.languages, f"donor {slug} declares no languages"


def test_draft_uses_stub_client() -> None:
    draft = draft_application(
        donor_slug="house-of-europe",
        brief="Pilot a youth digital-skills programme in three Ukrainian oblasts.",
        language="uk",
    )
    assert draft.donor_slug == "house-of-europe"
    assert draft.language == "uk"
    assert len(draft.sections) == len(donors.get("house-of-europe").sections)
    rendered = draft.render()
    assert "Draft application" in rendered
    # The stub marks its output so reviewers immediately see no real LLM ran.
    assert "[stub LLM output" in rendered


def test_draft_rejects_unsupported_language() -> None:
    with pytest.raises(ValueError):
        draft_application(
            donor_slug="eu-horizon",
            brief="A research and innovation action on adaptive learning.",
            language="uk",  # EU Horizon adapter is English-only
        )


def test_match_returns_ranked_list() -> None:
    results = match_donors(
        "A European cooperation project supporting youth in Ukraine.",
        top=10,
    )
    assert results, "match should return at least one donor"
    scores = [r[1] for r in results]
    assert scores == sorted(scores, reverse=True), "results must be sorted"
