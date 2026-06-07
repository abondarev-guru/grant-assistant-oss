# Contributing a donor template

The project is most useful when the registered donor adapters reflect
the funders that nonprofits actually apply to. You **do not need to be
a developer** to contribute a template — pair with a maintainer using
the issue template and we will translate your knowledge into code.

## What we need from a contributor

1. **A public link to the call or programme guide.** We never reproduce
   funder copy verbatim; we paraphrase from public guidance.
2. **A list of required sections** with word limits where the funder
   publishes them.
3. **The evaluation rubric** — usually published in the call documents.
4. **A short note on tone** — what kind of language do successful
   applications use? (Direct vs. formal, evidence-led vs. narrative-led,
   etc.)

## What an adapter looks like

Each adapter is a single Python file in
[`src/grant_assistant/donors/`](../src/grant_assistant/donors). The
structure is declarative — there are no LLM calls or networking inside
an adapter.

See [`house_of_europe.py`](../src/grant_assistant/donors/house_of_europe.py)
for a worked example.

## What we will not accept

- Private funder guidance, leaked review feedback, or any non-public
  material.
- Adapters that recommend over-promising or hedging language. The tool
  should never train people to misrepresent their projects.
- Donor-specific copy reproduced verbatim. Paraphrase only.

## Reviewing an adapter

A maintainer will check that:

- Every section maps to a publicly documented field.
- The rubric weights sum to ~1.0.
- The tone description does not encourage exaggeration.
- A smoke test exercises the adapter end-to-end with the stub LLM
  client.

We aim to review adapter PRs within 5 working days.
