"""Implementacoes padrao de agentes do sistema."""

from __future__ import annotations

from dataclasses import dataclass

from .base import AgentResponse


@dataclass(frozen=True)
class EchoAgent:
    """Agente que devolve o prompt sem transformacao."""

    name: str = "echo"

    def handle(self, prompt: str) -> AgentResponse:
        return AgentResponse(
            agent_name=self.name,
            message=prompt,
            metadata={"mode": "echo"},
        )


@dataclass(frozen=True)
class ResumoAgent:
    """Agente simples de resumo por limite de palavras."""

    name: str = "resumo"
    max_words: int = 12

    def handle(self, prompt: str) -> AgentResponse:
        words = prompt.split()
        if len(words) <= self.max_words:
            summary = prompt
        else:
            summary = " ".join(words[: self.max_words]).rstrip(".,;:") + "..."
        return AgentResponse(
            agent_name=self.name,
            message=summary,
            metadata={"max_words": str(self.max_words)},
        )


@dataclass(frozen=True)
class SentimentoAgent:
    """Classificador simples de sentimento por palavras-chave."""

    name: str = "sentimento"

    def handle(self, prompt: str) -> AgentResponse:
        text = prompt.lower()
        positive_tokens = {"bom", "otimo", "excelente", "feliz", "gostei"}
        negative_tokens = {"ruim", "pessimo", "triste", "odiei", "horrivel"}

        positive_score = sum(token in text for token in positive_tokens)
        negative_score = sum(token in text for token in negative_tokens)

        if positive_score > negative_score:
            sentiment = "positivo"
        elif negative_score > positive_score:
            sentiment = "negativo"
        else:
            sentiment = "neutro"

        return AgentResponse(
            agent_name=self.name,
            message=sentiment,
            metadata={
                "positive_hits": str(positive_score),
                "negative_hits": str(negative_score),
            },
        )
