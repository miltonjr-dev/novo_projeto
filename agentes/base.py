"""Componentes base para agentes."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Mapping, Protocol


@dataclass(frozen=True)
class AgentResponse:
    """Resposta padronizada de um agente."""

    agent_name: str
    message: str
    metadata: Mapping[str, str] = field(default_factory=dict)


class Agent(Protocol):
    """Contrato mínimo para qualquer agente do sistema."""

    name: str

    def handle(self, prompt: str) -> AgentResponse:
        """Processa um prompt e retorna uma resposta."""


class AgentRegistry:
    """Registro em memória para criação e consulta de agentes."""

    def __init__(self) -> None:
        self._agents: Dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        if agent.name in self._agents:
            raise ValueError(f"Agente '{agent.name}' já está registrado.")
        self._agents[agent.name] = agent

    def get(self, name: str) -> Agent:
        try:
            return self._agents[name]
        except KeyError as exc:
            raise KeyError(f"Agente '{name}' não encontrado.") from exc

    def dispatch(self, name: str, prompt: str) -> AgentResponse:
        return self.get(name).handle(prompt)

    def list_names(self) -> list[str]:
        return sorted(self._agents.keys())
