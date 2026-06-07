"""High-level drafting and matching pipelines.

These are the two entry points the CLI calls. They are intentionally
small — most of the logic lives in donor adapters (declarative) and the
LLM refinement layer (replaceable).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from grant_assistant import donors
from grant_assistant.donors.base import Donor
from grant_assistant.llm import LLMClient, Message, default_client


@dataclass
class DraftSection:
    section_id: str
    title: str
    content: str


@dataclass
class Draft:
    donor_slug: str
    language: str
    sections: list[DraftSection]

    def render(self) -> str:
        """Render the draft as a single Markdown document."""
        out: list[str] = [f"# Draft application — {self.donor_slug} ({self.language})", ""]
        for section in self.sections:
            out.append(f"## {section.title}")
            out.append("")
            out.append(section.content)
            out.append("")
        return "\n".join(out)


def _section_prompt(donor: Donor, section_id: str, brief: str, language: str) -> list[Message]:
    section = donor.section(section_id)
    word_limit = section.word_limit or "no explicit limit"
    system = (
        f"You are drafting the '{section.title}' section of an application "
        f"to {donor.name}. Output language: {language}. Word limit: "
        f"{word_limit}. Tone: {donor.tone}"
    )
    user = (
        f"Project brief:\n{brief}\n\n"
        f"Section guidance:\n{section.guidance}\n\n"
        f"Produce a single self-contained section. Do not include headings."
    )
    return [Message("system", system), Message("user", user)]


def draft_application(
    *,
    donor_slug: str,
    brief: str,
    language: str = "en",
    client: LLMClient | None = None,
) -> Draft:
    """Draft a full application against a registered donor.

    Args:
        donor_slug: Registered donor id, e.g. ``"house-of-europe"``.
        brief: Short Markdown brief describing the project.
        language: ISO 639-1 language code for the output.
        client: Optional LLM client. Defaults to the stub client so the
            pipeline can be exercised offline.

    Returns:
        A :class:`Draft` containing one entry per donor section.
    """
    donor = donors.get(donor_slug)
    if language not in donor.languages:
        accepted = ", ".join(donor.languages)
        raise ValueError(
            f"Donor '{donor_slug}' does not accept language '{language}'. "
            f"Accepted: {accepted}"
        )

    llm = client or default_client()
    sections: list[DraftSection] = []
    for section in donor.sections:
        content = llm.complete(_section_prompt(donor, section.id, brief, language))
        sections.append(DraftSection(section.id, section.title, content))
    return Draft(donor_slug=donor_slug, language=language, sections=sections)


def match_donors(brief: str, *, top: int = 5) -> list[tuple[str, float, str]]:
    """Rank registered donors by fit with the given brief.

    The v0.1 implementation is a transparent keyword-overlap score that
    serves as a baseline. v0.2 replaces it with an embedding-based scorer.

    Returns:
        A list of ``(donor_slug, score, rationale)`` tuples sorted by
        descending score, limited to ``top`` entries.
    """
    brief_lc = brief.lower()
    ranked: list[tuple[str, float, str]] = []
    for slug, donor in donors.REGISTRY.items():
        hits = [s.title.lower() for s in donor.sections if s.title.lower() in brief_lc]
        score = len(hits) / max(len(donor.sections), 1)
        rationale = (
            f"Brief mentions {len(hits)} of {len(donor.sections)} sections "
            f"by name."
        )
        ranked.append((slug, score, rationale))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return ranked[:top]


def load_brief(path: str | Path) -> str:
    """Read a brief from disk. Trivial helper kept for CLI clarity."""
    return Path(path).read_text(encoding="utf-8")
