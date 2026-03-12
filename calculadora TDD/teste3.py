
# nivel 3: teste de aluno

import unittest
from aluno import calcular_desconto, calcular_desconto_vip, calcular_media, aprovado

class TestAlunoService(unittest.TestCase):

    def test_desconto_10_porcento(self):
        self.assertEqual(calcular_desconto(100), 90)
    def test_desconto_vip(self):
        self.assertEqual(calcular_desconto_vip(100), 80)
    def test_media_aluno(self):
        self.assertEqual(calcular_media(6, 7, 8), 7)
    def test_aluno_aprovado(self):
        self.assertTrue(aprovado(7))
    def test_aluno_reprovado(self):
        self.assertFalse(aprovado(5))

if __name__ == "__main__":
    unittest.main()

    #nivel 3 ________________________________________________________ # type: ignore