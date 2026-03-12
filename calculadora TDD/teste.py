import unittest
from calculadoraTDD import somar, subtrair, multiplicar, dividir

#nivel 1: teste de soma

class TestCalculadoraTDD(unittest.TestCase):

    def test_soma_positivos(self):
        self.assertEqual(somar(2,3), 5)
    def test_soma_negativo(self):
        self.assertEqual(somar(5,-2), 3)
    def test_subtracao(self):
        self.assertEqual(subtrair(7,3), 4)
    def test_multiplicacao(self):
        self.assertEqual(multiplicar(4,3), 12)
    def test_divisao(self):
        self.assertEqual(dividir(10,2), 5)
    def test_divisao_por_zero(self):
        with self.assertRaises(ZeroDivisionError):
            dividir(10,0)
if __name__ == "__main__":
    unittest.main()

 # nivel 1 ________________________________________________________ # type: ignore

 

