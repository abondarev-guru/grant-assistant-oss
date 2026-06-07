"""Donor adapter base types.

A donor adapter is the project's main abstraction. It describes a public
funder's application structure in enough detail that the LLM refinement
layer can produce a draft that aligns with that funder's published
criteria — without leaking funder-specific copy or private guidance.

Adapters are intentionally **declarative**. They contain no LLM calls,
no networking, and no secrets — only structure, rubric, and tone notes
derived from publicly available funder documentation.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class DonorSection:
    """A single required section in a donor's application form.

    Attributes:
        id: Stable section identifier (used in YAML and CLI output).
        title: Human-readable section title as it appears in the form.
        word_limit: Maximum word count, or ``None`` if unconstrained.
        guidance: One-paragraph extract paraphrasing public funder
            guidance. Never include verbatim funder copy here.
    """

    id: str
    title: str
    word_limit: int | None
    guidance: str


@dataclass(frozen=True)
class RubricCriterion:
    """A single evaluation criterion published by the funder."""

    id: str
    label: str
    weight: float
    description: str


@dataclass(frozen=True)
class Donor:
    """A public funder we support drafting applications for.

    Attributes:
        slug: Short, kebab-case identifier (``house-of-europe``).
        name: Full public name of the donor.
        homepage: Public URL of the funding programme.
        languages: ISO 639-1 codes the donor accepts (``["en", "uk"]``).
        sections: Ordered list of required sections.
        rubric: Evaluation criteria the funder publishes.
        tone: One-paragraph note on expected register and style.
    """

    slug: str
    name: str
    homepage: str
    languages: tuple[str, ...]
    sections: tuple[DonorSection, ...]
    rubric: tuple[RubricCriterion, ...] = field(default_factory=tuple)
    tone: str = ""

    def section(self, section_id: str) -> DonorSection:
        for s in self.sections:
            if s.id == section_id:
                return s
        raise KeyError(f"Donor '{self.slug}' has no section '{section_id}'")
