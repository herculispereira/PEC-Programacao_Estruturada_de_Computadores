'''
Considere uma tupla que guarde temperaturas em Celsius (C) ou Fahrenheit (F) como um valor em duas partes:
temperatura e escala. Por exemplo: 32,5 graus Celsius é representado como (32.5, ‘C’) e 45,2 graus Fahrenheit é
representado como (45.2, ‘F’). 

Crie uma função que recebe duas temperaturas e retorna a mais alta. 
Caso as temperaturas sejam de escalas diferentes, a função deve fazer a conversão antes de compará-las. 

Faça a leitura de duas temperaturas, na forma temperatura e escala (t, e) separadamente, e mostre qual é a maior. Considere até 4
(quatro) casas decimais).
Use upper() e colchetes [] para garantir a leitura correta da escala com apenas um caractere, por exemplo:
escala = input('Escala : ').upper()[0]
As fórmulas, a seguir, mostram como realizar a conversão entre as escalas solicitadas::
°F = (°C * (9/5)) + 32 | °C = (°F - 32) * (5/9)
'''

def insercao():
	temperatura = float(input("Temperatura: ").strip())
	escala = input("Escala: ").strip().upper()[0]

	return (temperatura, escala)

def conversao(t1, t2):

	if t1[1] == "C":
		temp_1 = t1[0]
		temp_2 = (t2[0] - 32) * (5/9)

		if temp_1 > temp_2:
			return t1
		return t2

	else:
		temp_1 = t1[0]
		temp_2 = (t2[0] * (9/5)) + 32

		if temp_1 > temp_2:
			return t1
		return t2

def maior_temperatura(t1, t2):

	if t1[1] == t2[1]:
		if t1[0] > t2[0]:
			return t1
		return t2 
	
	else:
		return conversao(t1, t2)

def main():
	temperatura_1 = insercao()
	temperatura_2 = insercao()

	print(f"A Maior temperatura é",maior_temperatura(temperatura_1, temperatura_2))

if __name__ == "__main__":
	main()