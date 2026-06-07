"""Donor adapter: generic EU Horizon Europe project grant.

Modelled on the standard EU Horizon Europe Research and Innovation Action
proposal structure (excellence / impact / implementation). Paraphrased
from the publicly available Horizon Europe Programme Guide. Specific
calls may add or override sections — fork this adapter rather than
editing it for a single call.
"""

from __future__ import annotations

from grant_assistant.donors.base import Donor, DonorSection, RubricCriterion

DONOR = Donor(
    slug="eu-horizon",
    name="EU Horizon Europe (RIA, generic template)",
    homepage="https://research-and-innovation.ec.europa.eu/funding/funding-opportunities/funding-programmes-and-open-calls/horizon-europe_en",
    languages=("en",),
    sections=(
        DonorSection(
            id="excellence_objectives",
            title="Excellence — Objectives and ambition",
            word_limit=None,
            guidance=(
                "State the specific, measurable objectives of the project "
                "and how they go beyond the state of the art. Reviewers "
                "look for both ambition and credibility — do not over-claim."
            ),
        ),
        DonorSection(
            id="excellence_concept",
            title="Excellence — Methodology and concept",
            word_limit=None,
            guidance=(
                "Explain the soundness of the methodology. Include "
                "interdisciplinarity, gender dimension (where relevant), "
                "and how open science practices are embedded."
            ),
        ),
        DonorSection(
            id="impact_pathway",
            title="Impact — Pathways to impact",
            word_limit=None,
            guidance=(
                "Show the chain from project results to outcomes to "
                "long-term impact, aligned with the destination's expected "
                "impacts. Use a diagram where possible."
            ),
        ),
        DonorSection(
            id="impact_dissemination",
            title="Impact — Dissemination, exploitation, communication",
            word_limit=None,
            guidance=(
                "Differentiate dissemination (academic), exploitation "
                "(uptake by industry / policy), and communication (public). "
                "Each needs concrete channels and KPIs."
            ),
        ),
        DonorSection(
            id="implementation_workplan",
            title="Implementation — Work plan and resources",
            word_limit=None,
            guidance=(
                "Break the project into work packages with deliverables, "
                "milestones, and risks. Resources must be commensurate "
                "with the proposed work."
            ),
        ),
        DonorSection(
            id="implementation_consortium",
            title="Implementation — Consortium",
            word_limit=None,
            guidance=(
                "Describe complementarity between partners. Each partner "
                "must have a clear, non-decorative role."
            ),
        ),
    ),
    rubric=(
        RubricCriterion(
            id="excellence",
            label="Excellence",
            weight=1 / 3,
            description="Clarity and ambition of objectives; soundness of methodology.",
        ),
        RubricCriterion(
            id="impact",
            label="Impact",
            weight=1 / 3,
            description="Credibility of the pathway from results to long-term impact.",
        ),
        RubricCriterion(
            id="implementation",
            label="Quality and efficiency of implementation",
            weight=1 / 3,
            description="Coherence of work plan, capacity of consortium, fit of resources.",
        ),
    ),
    tone=(
        "Formal English, present tense, third person. Use the controlled "
        "vocabulary of the Horizon Europe Programme Guide where possible. "
        "Avoid hedging — Horizon reviewers read uncertainty as risk."
    ),
)
