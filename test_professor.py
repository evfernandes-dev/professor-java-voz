import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import main
import professor


class ProfessorTest(unittest.TestCase):
    @patch("professor.requests.post")
    def test_resposta_do_ollama(self, post):
        resposta = post.return_value
        resposta.json.return_value = {"message": {"content": "  Uma classe. "}}
        self.assertEqual(professor.responder("Classe?"), "Uma classe.")

        for dados in ({}, {"message": None}, {"message": {"content": " "}}):
            with self.subTest(dados=dados), self.assertRaises(RuntimeError):
                resposta.json.return_value = dados
                professor.responder("Classe?")

        resposta.json.side_effect = ValueError()
        with self.assertRaises(RuntimeError):
            professor.responder("Classe?")

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["", KeyboardInterrupt])
    def test_remove_gravacao_se_transcricao_falhar(self, entrada, saida):
        audio = Mock()
        audio.sd.PortAudioError = OSError

        def gravar(pasta):
            caminho = Path(pasta) / "teste.wav"
            caminho.touch()
            return str(caminho)

        audio.gravar.side_effect = gravar
        audio.transcrever.side_effect = RuntimeError("Falha na transcrição")
        with patch.dict("sys.modules", audio=audio):
            main.main()

        caminho = audio.transcrever.call_args.args[0]
        self.assertFalse(Path(caminho).exists())
