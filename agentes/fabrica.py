"""Funcoes de criacao para agentes do sistema."""

from __future__ import annotations

from .base import AgentRegistry
from .implementacoes import EchoAgent, ResumoAgent, SentimentoAgent


def criar_registro_padrao() -> AgentRegistry:
    """Cria um registro com os agentes padrao do sistema."""
    registry = AgentRegistry()
    registry.register(EchoAgent())
    registry.register(ResumoAgent())
    registry.register(SentimentoAgent())
    return registry
