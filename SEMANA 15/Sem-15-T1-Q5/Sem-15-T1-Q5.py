'''
Leia um mês e uma população. Mostre as cidades com população maior que o valor lido fazem aniversário no mês
informado.
Veja o exemplo para o mês com valor 4 e 50000 para a população:

CIDADES COM MAIS DE 50000 HABITANTES E ANIVERSÁRIO EM ABRIL:
Penedo(AL) tem 59020 habitantes e faz aniversário em 12 de abril.
Itacoatiara(AM) tem 84676 habitantes e faz aniversário em 25 de abril.
Araci(BA) tem 51912 habitantes e faz aniversário em 7 de abril.
Fortaleza(CE) tem 2431415 habitantes e faz aniversário em 13 de abril.
...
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

def maiores_no_mes(mes, populacao, lista):
    meses = ("JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO", 
        "JULHO", "AGOSTO", "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO")
    resultado = []

    for linha in lista:

        if linha[5] > populacao and linha[4] == mes :
            resultado.append(f"{linha[2]}({linha[0]}) tem {linha[5]} habitantes e faz aniversário em {linha[3]} de {meses[mes-1].lower()}.")

    return resultado

def main():

    meses = ("JANEIRO", "FEVEREIRO", "MARÇO", "ABRIL", "MAIO", "JUNHO", 
        "JULHO", "AGOSTO", "SETEMBRO", "OUTUBRO", "NOVEMBRO", "DEZEMBRO")

    mes= int(input("Insira o mês: ").strip())
    populacao = int(input("Insira a população: ").strip())

    cidades = carrega_cidades()

    print(f"CIDADES COM MAIS DE {populacao} HABITANTES E ANIVERSÁRIO EM {meses[mes-1]}:")

    populacao_max_no_mes = maiores_no_mes(mes, populacao, cidades)

    for cidade in populacao_max_no_mes:
        print(cidade)

if __name__ == "__main__":
    main()


