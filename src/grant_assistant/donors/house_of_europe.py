"""Donor adapter: House of Europe.

Based on publicly available calls and guidance from the House of Europe
programme (https://houseofeurope.org.ua/). All section names and rubric
items are paraphrased from public sources; nothing in this file is a
verbatim reproduction of funder documentation.
"""

from __future__ import annotations

from grant_assistant.donors.base import Donor, DonorSection, RubricCriterion

DONOR = Donor(
    slug="house-of-europe",
    name="House of Europe",
    homepage="https://houseofeurope.org.ua/",
    languages=("uk", "en"),
    sections=(
        DonorSection(
            id="summary",
            title="Project summary",
            word_limit=200,
            guidance=(
                "One paragraph capturing what will happen, for whom, where, "
                "and why it matters now. Keep numbers concrete and avoid "
                "abstract mission language."
            ),
        ),
        DonorSection(
            id="context",
            title="Context and problem statement",
            word_limit=500,
            guidance=(
                "Describe the problem with evidence — preferably from "
                "publicly available data on the Ukrainian and European "
                "context. Show why the problem is urgent now and why "
                "European cooperation specifically helps to address it."
            ),
        ),
        DonorSection(
            id="objectives",
            title="Objectives and expected results",
            word_limit=400,
            guidance=(
                "Use SMART objectives. Distinguish outputs (what you will "
                "produce), outcomes (what changes for your beneficiaries), "
                "and impact (long-term contribution). Include indicators."
            ),
        ),
        DonorSection(
            id="activities",
            title="Planned activities and timeline",
            word_limit=600,
            guidance=(
                "Walk through the activities in chronological order. For "
                "each, name the responsible team, the deliverable, and the "
                "month range. Avoid filler — every activity should map to a "
                "stated outcome."
            ),
        ),
        DonorSection(
            id="european_dimension",
            title="European dimension and cooperation",
            word_limit=300,
            guidance=(
                "Explain how the project strengthens links between Ukraine "
                "and the EU. Concrete partnerships, exchange, transfer of "
                "practice, or joint products are more credible than "
                "generic appeals to European values."
            ),
        ),
        DonorSection(
            id="sustainability",
            title="Sustainability and continuation",
            word_limit=300,
            guidance=(
                "What will continue after funding ends, and how? Funder "
                "preference is for results that outlive the grant — "
                "publications, communities, methodologies, partnerships."
            ),
        ),
        DonorSection(
            id="budget_narrative",
            title="Budget narrative",
            word_limit=400,
            guidance=(
                "Justify the budget line by line. Show value for money: "
                "salaries proportional to roles, procurement at market "
                "rates, no opaque overheads."
            ),
        ),
    ),
    rubric=(
        RubricCriterion(
            id="relevance",
            label="Relevance to the call",
            weight=0.25,
            description=(
                "Direct fit with the announced call priorities and target "
                "audiences. Generic civic-society language is penalised."
            ),
        ),
        RubricCriterion(
            id="methodology",
            label="Methodology and feasibility",
            weight=0.25,
            description=(
                "Activities, timeline, and team capacity are realistic and "
                "internally consistent."
            ),
        ),
        RubricCriterion(
            id="impact",
            label="Impact and sustainability",
            weight=0.25,
            description=(
                "Measurable change for beneficiaries and a credible plan "
                "for what survives the end of funding."
            ),
        ),
        RubricCriterion(
            id="european_dimension",
            label="European dimension",
            weight=0.15,
            description=(
                "Substantive cooperation with EU partners, not symbolic."
            ),
        ),
        RubricCriterion(
            id="budget",
            label="Value for money",
            weight=0.10,
            description=(
                "Costs are proportional to the proposed activities and "
                "outcomes."
            ),
        ),
    ),
    tone=(
        "Direct, evidence-based Ukrainian or English. Prefer concrete "
        "verbs and named beneficiaries to abstract civic-society "
        "vocabulary. Avoid superlatives ('unique', 'revolutionary') — "
        "they are read as weakness."
    ),
)
