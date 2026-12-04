from Club_Leader_Resources.PasswordProtection import senha
from Club_Leader_Resources.DistantPlanets import distancia_planetas
from Club_Leader_Resources.TextSpeakFinished import menu_speak

def main():
        # senha e login são admin admin
        acesso = senha()  

        if acesso:

            while True:
                print("Escolha uma das opções abaixo")
                print("=" * 26)
                print("Menu:")
                print("  1 = Distância entre planetas")
                print("  2 = Tradução de Girias")
                print("  0 = sair")

                opcao = int(input(">_: "))

                if opcao == 1:
                    distancia_planetas()

                elif opcao == 2:
                    menu_speak()

                elif opcao == 0:
                    break

                else:
                    print("Opção inexistente")

if __name__ == "__main__":
    main()