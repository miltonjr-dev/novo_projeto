"""Pacote de agentes do sistema."""

from .base import AgentRegistry, AgentResponse
from .fabrica import criar_registro_padrao

__all__ = ["AgentRegistry", "AgentResponse", "criar_registro_padrao"]
