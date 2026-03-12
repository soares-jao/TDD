import unittest
from login import login, validar_email

#nivel 2: teste de login
class TestAuth(unittest.TestCase):

    def test_login_valido(self):
        self.assertTrue(login("admin", "123"))
    def test_login_invalido(self):
        self.assertFalse(login("admin", "999"))
    def test_usuario_vazio(self):
        self.assertFalse(login("", "123"))
    def test_senha_vazia(self):
        self.assertFalse(login("admin", ""))
    def test_email_valido(self):
        self.assertTrue(validar_email("teste@email.com"))
    def test_email_invalido(self):
        self.assertFalse(validar_email("testeemail.com"))

if __name__ == "__main__":
    unittest.main()

#nivel 2 ________________________________________________________ # type: ignore