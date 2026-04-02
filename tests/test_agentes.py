import unittest

from agentes import criar_registro_padrao
from agentes.base import AgentRegistry
from agentes.implementacoes import EchoAgent


class AgentRegistryTests(unittest.TestCase):
    def test_register_duplicate_agent_raises(self) -> None:
        registry = AgentRegistry()
        registry.register(EchoAgent())
        with self.assertRaises(ValueError):
            registry.register(EchoAgent())

    def test_dispatch_unknown_agent_raises(self) -> None:
        registry = AgentRegistry()
        with self.assertRaises(KeyError):
            registry.dispatch("inexistente", "oi")


class DefaultAgentsTests(unittest.TestCase):
    def test_default_registry_has_expected_agents(self) -> None:
        registry = criar_registro_padrao()
        self.assertEqual(registry.list_names(), ["echo", "resumo", "sentimento"])

    def test_echo_agent_returns_same_message(self) -> None:
        registry = criar_registro_padrao()
        response = registry.dispatch("echo", "teste de eco")
        self.assertEqual(response.message, "teste de eco")
        self.assertEqual(response.metadata["mode"], "echo")

    def test_resumo_agent_truncates_long_text(self) -> None:
        registry = criar_registro_padrao()
        prompt = "um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze"
        response = registry.dispatch("resumo", prompt)
        self.assertTrue(response.message.endswith("..."))

    def test_sentimento_agent_classifies_positive(self) -> None:
        registry = criar_registro_padrao()
        response = registry.dispatch("sentimento", "gostei muito, foi excelente e otimo")
        self.assertEqual(response.message, "positivo")


if __name__ == "__main__":
    unittest.main()
