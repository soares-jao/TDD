
# nivel 4: teste de carrinho de compras

class Carrinho:

    def __init__(self):
        self.itens = []
    def adicionar(self, nome, preco):
        self.itens.append({"nome": nome, "preco": preco})
    def remover(self, nome):
        for item in self.itens:
            if item["nome"] == nome:
                self.itens.remove(item)
                break
    def total(self):
        soma = 0
        for item in self.itens:
            soma += item["preco"]
        return soma
    
    #nivel 4 ________________________________________________________ # type: ignore