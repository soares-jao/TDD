
# nivel 4: teste de carrinho de compras

import unittest
from carrinho import Carrinho

class TestCarrinho(unittest.TestCase):

    def test_adicionar_item(self):
        carrinho = Carrinho()
        carrinho.adicionar("Mouse", 50)
        self.assertEqual(len(carrinho.itens), 1)
    def test_remover_item(self):
        carrinho = Carrinho()
        carrinho.adicionar("Mouse", 50)
        carrinho.remover("Mouse")
        self.assertEqual(len(carrinho.itens), 0)
    def test_total_carrinho(self):
        carrinho = Carrinho()
        carrinho.adicionar("Mouse", 50)
        carrinho.adicionar("Teclado", 100)
        self.assertEqual(carrinho.total(), 150)

if __name__ == "__main__":
    unittest.main()

    #nivel 4 ________________________________________________________ # type: ignore