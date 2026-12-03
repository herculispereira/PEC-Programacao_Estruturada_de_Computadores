'''
Leia uma população e informe as cidades com população maior que o valor lido. 
Veja o exemplo para a leitura de 50000 para a população:
CIDADES COM MAIS DE 50000 HABITANTES:
IBGE: 120040 - Rio Branco(AC) - POPULAÇÃO: 290639
IBGE: 270030 - Arapiraca(AL) - POPULAÇÃO: 202398
IBGE: 270040 - Atalaia(AL) - POPULAÇÃO: 50323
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

def maiores_populacoes(populacao, lista):
    resultado = []

    for linha in lista:

        if linha[5] > populacao:
            resultado.append(f"IBGE: {linha[1]} - {linha[2]}({linha[0]}) - POPULAÇÃO: {linha[5]}")

    return resultado

def main():

    populacao = int(input("Insira a população: ").strip())

    cidades = carrega_cidades()

    print(f"CIDADES COM MAIS DE {populacao} HABITANTES:")

    populacao_max = maiores_populacoes(populacao, cidades)

    for cidade in populacao_max:
        print(cidade)

if __name__ == "__main__":
    main()


