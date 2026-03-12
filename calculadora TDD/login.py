
# nivel 2: teste de login

def login(usuario, senha):
    if usuario == "" or senha == "":
        return False
    if usuario == "admin" and senha == "123":
        return True
    return False
def validar_email(email):
    return "@" in email

#nivel 2 ________________________________________________________ # type: ignore