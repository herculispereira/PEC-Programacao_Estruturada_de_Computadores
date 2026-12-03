'''
Leia um dia e um mês como números inteiros distintos e informe as cidades que fazem aniversário nessa data.
Veja o exemplo para o dia 9 e mês 1:

CIDADES QUE FAZEM ANIVERSÁRIO EM 9 DE JANEIRO:
São Miguel do Passa Quatro(GO)
Centralina(MG)
Itaporanga(PB)
'''

def carrega_cidades():
    resultado = []
    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:

        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.split(';')
            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )

    arquivo.close()
    return resultado

def cidades_aniversariantes(dia, mes, lista):
    resultado = []

    for linha in lista:

        if linha[3] == dia and linha[4] == mes :
            resultado.append(f"{linha[2]}({linha[0]})")

    return resultado

def main():

    meses = ("JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO", 
        "JULHO", "AGOSTO", "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO")

    dia = int(input("Insira o dia: ").strip())
    mes= int(input("Insira o mês: ").strip())

    cidades = carrega_cidades()

    print(f"CIDADES QUE FAZEM ANIVERSÁRIO EM {dia} DE {meses[mes-1]}:")

    cdd_aniversariantes = cidades_aniversariantes(dia, mes, cidades)


    for cidade in cdd_aniversariantes:
        print(cidade)

if __name__ == "__main__":
    main()


