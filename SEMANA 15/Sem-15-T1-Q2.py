'''
Utilizando a definição de valor da temperatura com tupla da questão anterior, desenvolva uma função que soma
duas temperaturas que podem estar em Celsius ou em Fahrenheit.

Se as duas temperaturas estiverem na mesma escala, a resposta deve estar na mesma escala. 
Se as temperaturas estiverem em escalas diferentes, a resposta deve
ser dada na escala da segunda temperatura. Considere até 4 (quatro) casas decimais.
'''

def insercao():
	temperatura = float(input("Temperatura: ").strip())
	escala = input("Escala: ").strip().upper()[0]

	return (temperatura, escala)

def conversao(t1, t2):
	temp_1 = 0

	if t1[1] == "C":
		temp_1 = (t1[0] * (9/5)) + 32


	else:
		temp_1 = (t1[0] - 32) * (5/9)

	return (round(temp_1 + t2[0], 4), t2[1])


def soma_temperatura(t1, t2):

	if t1[1] == t2[1]:
		return (round(t1[0] + t2[0], 4), t2[1] )
	
	else:
		return conversao(t1, t2)

def main():
	temperatura_1 = insercao()
	temperatura_2 = insercao()

	print("A Soma das temperaturas é",soma_temperatura(temperatura_1, temperatura_2))

if __name__ == "__main__":
	main()