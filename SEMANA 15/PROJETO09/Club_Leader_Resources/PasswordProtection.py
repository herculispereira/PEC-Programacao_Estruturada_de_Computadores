passwordDictionary = {

        "herculis" : "admin",
        "admin" : "admin"
    
    }

def senha():

    loginAttempts = 0

    while loginAttempts < 3:

        print("-------Login------")
        print("====================")

        name = input("Nome : ").lower()
        password = input("Senha : ").lower()

        if name in passwordDictionary and passwordDictionary[name] == password:

            print("\n---BEM-VINDO!---")
            return True

        else:
            print("\nSenha ou login incorreto!\ntente novamente\n")
        loginAttempts += 1

    print("Acesso negado!")
    return False


