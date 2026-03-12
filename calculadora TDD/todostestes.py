
#todos os testes de uma vez
import unittest

arquivos_teste = ["teste", "teste2", "teste3", "teste4"]
loader = unittest.TestLoader()
suite = unittest.TestSuite()

for arquivo in arquivos_teste:
    suite.addTests(loader.loadTestsFromName(arquivo))

runner = unittest.TextTestRunner(verbosity=2)
runner.run(suite)

#todos os testes de uma vez ________________________________________________________ # type: ignore