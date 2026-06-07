"""grant-assistant-oss — open-source AI co-pilot for nonprofit grant writing.

Public API surface (alpha — subject to change before 1.0):

    from grant_assistant import Donor, draft_application, match_donors

The full developer documentation lives in the project README and in
``docs/``. See ``examples/`` for end-to-end usage walkthroughs.
"""

from grant_assistant.donors.base import Donor, DonorSection
from grant_assistant.pipeline import draft_application, match_donors

__all__ = [
    "Donor",
    "DonorSection",
    "draft_application",
    "match_donors",
]

__version__ = "0.1.0a1"
