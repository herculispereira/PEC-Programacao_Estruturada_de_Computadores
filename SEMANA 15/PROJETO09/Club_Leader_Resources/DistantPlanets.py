distances = {
    "mercurio"   : 91700000,
    "venus"   : 81700000,
    "marte"      : 54600000,
    "jupiter"   : 64700000,
    "saturno"   : 7680000,
    "urano"   : 89700000,
    "netuno"   : 9990000
}

def distancia_planetas():
    print("-------Distancia entre Planetas------")
    print("====================")
    planet = input("Digite um planeta: ").lower()
    distance = distances[planet]

    if planet not in distances:
        print("planeta Inexistente!")

    else:
        print(planet , "está a" , distance , "km da Terra")
