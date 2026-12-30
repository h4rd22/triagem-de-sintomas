import unittest
from unittest import mock

import triagem


class TestTriagem(unittest.TestCase):
    def test_limites_da_febre(self):
        casos = [(37.4, "normal"), (37.5, "moderada"), (38.9, "moderada"), (38.95, "moderada"), (39.0, "alta")]
        for temp, esperado in casos:
            with self.subTest(temp=temp):
                self.assertIn(esperado, triagem.classificar_febre(temp))

    def test_limites_da_dor(self):
        casos = [(0, "Sem dor"), (1, "leve"), (4, "leve"), (5, "moderada"), (7, "moderada"), (8, "intensa")]
        for dor, esperado in casos:
            with self.subTest(dor=dor):
                self.assertIn(esperado, triagem.classificar_dor_cabeca(dor))

    def test_um_sinal_grave_torna_a_triagem_urgente(self):
        self.assertIn("urgente", triagem.diagnostico_combinado(39.5, 0, None))
        self.assertIn("urgente", triagem.diagnostico_combinado(36.5, 9, None))

    def test_tosse_com_catarro_pede_observacao(self):
        self.assertIn("observação", triagem.diagnostico_combinado(36.5, 0, "com catarro"))

    def test_sem_sintomas(self):
        self.assertEqual(triagem.diagnostico_combinado(36.5, 0, None), "Nenhum sintoma relevante detectado.")

    def test_aviso_de_emergencia_sempre_aparece(self):
        self.assertIn("emergência", triagem.recomendacoes(36.5, 0, None)[-1])

    def test_entrada_invalida_pergunta_de_novo(self):
        with mock.patch("builtins.input", side_effect=["abc", "99", "38,95"]), mock.patch("builtins.print"):
            self.assertEqual(triagem.ler_numero("Temperatura: ", 30, 45), 38.95)


if __name__ == "__main__":
    unittest.main()
