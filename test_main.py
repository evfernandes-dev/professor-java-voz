"""Testa o laço principal com microfone, Whisper e Ollama de mentira."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import MagicMock, patch

import main


class SairTests(unittest.TestCase):
    def rodar(self, *entradas, resposta="Uma classe é um molde.") -> str:
        audio = MagicMock(**{"transcrever.return_value": "o que é uma classe?"})
        professor = MagicMock(**{"responder.side_effect": [resposta]})
        saida = io.StringIO()
        with patch.dict(sys.modules, audio=audio, professor=professor):
            with patch("builtins.input", side_effect=entradas), redirect_stdout(saida):
                main.main()
        return saida.getvalue()

    def test_ctrl_c_ou_fim_da_entrada_encerra_sem_traceback(self) -> None:
        for sinal in (KeyboardInterrupt, EOFError):
            with self.subTest(sinal=sinal.__name__):
                self.assertTrue(self.rodar(sinal).endswith("Até mais!\n"))

    def test_erro_em_uma_pergunta_nao_derruba_o_programa(self) -> None:
        saida = self.rodar("", KeyboardInterrupt, resposta=RuntimeError("Ollama fora"))
        self.assertIn("Erro: Ollama fora", saida)
        self.assertTrue(saida.endswith("Até mais!\n"))


if __name__ == "__main__":
    unittest.main()
