"""Donor adapter registry.

Each public funder we support has a :class:`Donor` instance describing its
application structure, evaluation rubric, and tone guidance. Adapters are
loaded by string id from :data:`REGISTRY`.

Adding a new donor:
    1. Create ``<donor_slug>.py`` next to this file.
    2. Define a module-level ``DONOR: Donor`` instance.
    3. Register it in :data:`REGISTRY` below.
"""

from grant_assistant.donors.base import Donor
from grant_assistant.donors.eu_horizon import DONOR as EU_HORIZON
from grant_assistant.donors.house_of_europe import DONOR as HOUSE_OF_EUROPE

REGISTRY: dict[str, Donor] = {
    "house-of-europe": HOUSE_OF_EUROPE,
    "eu-horizon": EU_HORIZON,
}


def get(slug: str) -> Donor:
    """Return the donor adapter for ``slug`` or raise ``KeyError`` with a
    helpful message listing the registered donors."""
    try:
        return REGISTRY[slug]
    except KeyError as exc:
        available = ", ".join(sorted(REGISTRY))
        raise KeyError(
            f"Unknown donor '{slug}'. Available: {available}"
        ) from exc
