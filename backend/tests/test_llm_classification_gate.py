"""Tests for state-grade LLM classification gating.

Validates that the LLMAdapter:
  1. Refuses CONFIDENTIAL+ to external providers (OpenAI/Anthropic/OpenRouter)
  2. Routes UNCLASSIFIED to whichever provider is configured + eligible
  3. Fails closed when no eligible provider is available
  4. Honours STATE_GRADE_MODE / ENABLE_EXTERNAL_FALLBACK invariants
"""

from __future__ import annotations

from dataclasses import dataclass
from unittest.mock import AsyncMock

import pytest

from app.core.security.classification import ClassificationLevel
from app.llm.adapter import (
    AllProvidersFailed,
    ClassificationViolationError,
    LLMAdapter,
    LLMTask,
)
from app.llm.providers.base import LLMMessage, LLMProvider, LLMResponse


@dataclass
class _FakeConfig:
    """Minimal config object that satisfies LLMAdapter."""

    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    OPENROUTER_API_KEY: str = ""
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_DEFAULT_MODEL: str = "llama3.1"
    OPENAI_DEFAULT_MODEL: str = "gpt-4o-mini"
    ANTHROPIC_DEFAULT_MODEL: str = "claude-haiku-4-5-20251001"
    OPENROUTER_DEFAULT_MODEL: str = "meta-llama/llama-3.1-8b-instruct:free"
    LLM_DEFAULT_PROVIDER: str = "ollama"
    LLM_DEFAULT_MODEL: str = "llama3.1"
    ENABLE_EXTERNAL_FALLBACK: bool = False
    STATE_GRADE_MODE: bool = True


def _make_response(provider: str) -> LLMResponse:
    return LLMResponse(
        content="ok",
        provider=provider,
        model="x",
        input_tokens=5,
        output_tokens=5,
        cost_usd=0.0,
        duration_ms=10.0,
    )


def _mock_ollama(adapter: LLMAdapter, success: bool = True) -> None:
    """Replace ollama provider with an AsyncMock."""
    mock = AsyncMock()
    if success:
        mock.complete.return_value = _make_response(LLMProvider.OLLAMA)
    else:
        mock.complete.side_effect = RuntimeError("ollama down")
    adapter.providers[LLMProvider.OLLAMA] = mock


@pytest.mark.asyncio
async def test_state_grade_default_only_ollama_registered() -> None:
    """ENABLE_EXTERNAL_FALLBACK=False ⇒ only Ollama active."""
    cfg = _FakeConfig(
        OPENAI_API_KEY="sk-anything",
        ANTHROPIC_API_KEY="sk-ant-anything",
        OPENROUTER_API_KEY="or-anything",
    )
    adapter = LLMAdapter(cfg)
    assert set(adapter.providers.keys()) == {LLMProvider.OLLAMA}


@pytest.mark.asyncio
async def test_classified_blocked_for_external_providers() -> None:
    """Even if external providers are registered, CONFIDENTIAL routes locally."""
    cfg = _FakeConfig(
        ENABLE_EXTERNAL_FALLBACK=True,
        STATE_GRADE_MODE=False,
        OPENAI_API_KEY="sk-fake",
        ANTHROPIC_API_KEY="sk-ant-fake",
    )
    adapter = LLMAdapter(cfg)
    _mock_ollama(adapter, success=True)

    # Stub external providers so we'd notice if they were called
    adapter.providers[LLMProvider.OPENAI] = AsyncMock()
    adapter.providers[LLMProvider.ANTHROPIC] = AsyncMock()

    task = LLMTask(
        messages=[LLMMessage(role="user", content="anything")],
        classification=ClassificationLevel.CONFIDENTIAL,
    )
    response = await adapter.complete_task(task)

    # Must have used Ollama
    assert response.provider == LLMProvider.OLLAMA
    adapter.providers[LLMProvider.OPENAI].complete.assert_not_called()
    adapter.providers[LLMProvider.ANTHROPIC].complete.assert_not_called()


@pytest.mark.asyncio
async def test_classified_violation_when_no_local_eligible() -> None:
    """Removing Ollama and asking for SECRET ⇒ ClassificationViolationError."""
    cfg = _FakeConfig(ENABLE_EXTERNAL_FALLBACK=True, STATE_GRADE_MODE=False, OPENAI_API_KEY="sk")
    adapter = LLMAdapter(cfg)
    # Strip Ollama, leave only an external one
    adapter.providers = {LLMProvider.OPENAI: AsyncMock()}

    task = LLMTask(
        messages=[LLMMessage(role="user", content="x")],
        classification=ClassificationLevel.SECRET,
    )
    with pytest.raises(ClassificationViolationError):
        await adapter.complete_task(task)


@pytest.mark.asyncio
async def test_unclassified_can_use_external_if_fallback_enabled() -> None:
    cfg = _FakeConfig(ENABLE_EXTERNAL_FALLBACK=True, STATE_GRADE_MODE=False, OPENAI_API_KEY="sk")
    adapter = LLMAdapter(cfg)
    # Force eligible-only OpenAI by removing Ollama
    openai_mock = AsyncMock()
    openai_mock.complete.return_value = _make_response(LLMProvider.OPENAI)
    adapter.providers = {LLMProvider.OPENAI: openai_mock}

    task = LLMTask(
        messages=[LLMMessage(role="user", content="hi")],
        classification=ClassificationLevel.UNCLASSIFIED,
    )
    response = await adapter.complete_task(task)
    assert response.provider == LLMProvider.OPENAI


@pytest.mark.asyncio
async def test_all_providers_failed_propagates() -> None:
    cfg = _FakeConfig()
    adapter = LLMAdapter(cfg)
    _mock_ollama(adapter, success=False)

    task = LLMTask(
        messages=[LLMMessage(role="user", content="x")],
        classification=ClassificationLevel.UNCLASSIFIED,
    )
    with pytest.raises(AllProvidersFailed):
        await adapter.complete_task(task)


@pytest.mark.asyncio
async def test_legacy_complete_wrapper_passes_classification() -> None:
    """The legacy `complete()` wrapper must respect classification."""
    cfg = _FakeConfig()
    adapter = LLMAdapter(cfg)
    _mock_ollama(adapter, success=True)

    msgs = [LLMMessage(role="user", content="hi")]
    response = await adapter.complete(
        msgs,
        classification=ClassificationLevel.SECRET,
    )
    assert response.provider == LLMProvider.OLLAMA
