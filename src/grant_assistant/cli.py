"""Command-line interface.

Three top-level commands:

* ``draft``     — produce a donor-aligned draft from a brief.
* ``match``     — rank donors by fit with a brief.
* ``logframe``  — produce a stand-alone logframe / Theory of Change.

Run ``grant-assistant --help`` for usage. Run ``grant-assistant draft
--help`` for per-command flags.
"""

from __future__ import annotations

import sys
from pathlib import Path

import click

from grant_assistant import donors as donor_registry
from grant_assistant.pipeline import draft_application, load_brief, match_donors


@click.group(help="Open-source AI co-pilot for nonprofit grant writing.")
@click.version_option(package_name="grant-assistant-oss")
def main() -> None:
    """Entry point — see ``--help`` on each subcommand."""


@main.command("donors", help="List registered donor adapters.")
def cmd_donors() -> None:
    for slug in sorted(donor_registry.REGISTRY):
        d = donor_registry.REGISTRY[slug]
        click.echo(f"{slug:25s}  {d.name}  ({', '.join(d.languages)})")


@main.command("draft", help="Draft a grant application against a donor.")
@click.option("--donor", "donor_slug", required=True, help="Donor slug, e.g. 'house-of-europe'.")
@click.option("--brief", "brief_path", required=True, type=click.Path(exists=True))
@click.option("--language", default="en", show_default=True)
@click.option("--output", "output_path", type=click.Path(), default=None)
def cmd_draft(donor_slug: str, brief_path: str, language: str, output_path: str | None) -> None:
    brief = load_brief(brief_path)
    draft = draft_application(donor_slug=donor_slug, brief=brief, language=language)
    rendered = draft.render()
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(rendered, encoding="utf-8")
        click.echo(f"Draft written to {output_path}")
    else:
        click.echo(rendered)


@main.command("match", help="Rank donors by fit with a project brief.")
@click.option("--project", "brief_path", required=True, type=click.Path(exists=True))
@click.option("--top", default=5, show_default=True, type=int)
def cmd_match(brief_path: str, top: int) -> None:
    brief = load_brief(brief_path)
    results = match_donors(brief, top=top)
    if not results:
        click.echo("No donors registered. Add adapters in src/grant_assistant/donors/.")
        sys.exit(1)
    for slug, score, rationale in results:
        click.echo(f"{score:0.2f}  {slug:25s}  {rationale}")


@main.command("logframe", help="Produce a logframe scaffold from a problem statement.")
@click.option("--problem", required=True, help="One-sentence problem statement.")
@click.option("--output", "output_path", type=click.Path(), default=None)
def cmd_logframe(problem: str, output_path: str | None) -> None:
    # v0.1 emits a structured Markdown scaffold; v0.2 fills it via the LLM
    # refinement layer using the same Donor.tone vocabulary as `draft`.
    scaffold = (
        f"# Logframe scaffold\n\n"
        f"**Problem statement.** {problem}\n\n"
        f"## Goal (long-term impact)\n_TBD — what change in the world?_\n\n"
        f"## Outcomes (medium-term change for beneficiaries)\n- _TBD_\n- _TBD_\n\n"
        f"## Outputs (what the project produces)\n- _TBD_\n- _TBD_\n\n"
        f"## Activities (what we do)\n- _TBD_\n- _TBD_\n\n"
        f"## Indicators\n| Level | Indicator | Means of verification |\n"
        f"|---|---|---|\n| Goal | _TBD_ | _TBD_ |\n| Outcome | _TBD_ | _TBD_ |\n"
        f"| Output | _TBD_ | _TBD_ |\n\n"
        f"## Assumptions and risks\n- _TBD_\n"
    )
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(scaffold, encoding="utf-8")
        click.echo(f"Logframe written to {output_path}")
    else:
        click.echo(scaffold)


if __name__ == "__main__":  # pragma: no cover
    main()
