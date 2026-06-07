"""Thin LLM abstraction.

We deliberately avoid framework lock-in. The :class:`LLMClient` protocol
is small enough that a contributor can swap in a different provider —
or a deterministic fake for tests — in a few lines.

Concrete clients live in ``providers/`` (added in v0.2). For v0.1 the
default is a stub that returns the prompt with a banner, so the rest of
the pipeline can be exercised end-to-end without consuming API credits.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Message:
    role: str  # "system" | "user" | "assistant"
    content: str


class LLMClient(Protocol):
    """Minimum surface a provider must implement to plug into the
    refinement layer."""

    name: str

    def complete(self, messages: list[Message], *, max_tokens: int = 1500) -> str:
        ...


class StubLLM:
    """Deterministic placeholder used in tests and in the default
    install when no provider is configured.

    It returns a clearly-marked stub so a maintainer immediately notices
    when a real provider was expected but not configured.
    """

    name = "stub"

    def complete(self, messages: list[Message], *, max_tokens: int = 1500) -> str:
        last_user = next(
            (m.content for m in reversed(messages) if m.role == "user"),
            "<no user message>",
        )
        return (
            "[stub LLM output — configure OPENAI_API_KEY or "
            "ANTHROPIC_API_KEY to enable real drafting]\n\n"
            f"Prompt was:\n{last_user[:400]}"
        )


def default_client() -> LLMClient:
    """Return the stub client. Real provider selection is added in v0.2."""
    return StubLLM()
