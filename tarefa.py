import random

energia = 100
distancia = 0
inventario = []
clima = "Bom"
jogando = True

while jogando and energia > 0:

    print("\n=== DIMENSÃO ZERO ===")
    print(f"Status -> Energia: {energia}% | Distância: {distancia}km | Clima: {clima}")
    print("1. Explorar | 2. Descansar | 3. Desistir")

    escolha = input("Escolha: ")

    match escolha:
        case "1":
            if energia > 20 and clima != "Tempestade":
                distancia += 10
                energia -= 15
                print("\n> Você avançou 10km!")

                evento = random.choice(["Nada", "Item", "Monstro"])
                print(f"> Evento: {evento}")

                if evento == "Item":
                    inventario.append("Espada")
                    print("> Você encontrou uma Espada!")

                elif evento == "Monstro":
                    if "Espada" in inventario or energia > 50:
                        energia -= 20
                        print("> Você sobreviveu ao monstro!")
                    else:
                        print("> Você foi derrotado...")
                        jogando = False
            else:
                print("\n> Não dá pra explorar agora")

        case "2":
            energia += 25
            if energia > 100:
                energia = 100

            print("\n> Você descansou")

            clima = random.choice(["Bom", "Tempestade", "Frio"])
            print(f"> Clima agora: {clima}")

        case "3":
            print("\n> Você desistiu")
            jogando = False

        case _:
            print("\n> Opção inválida")

    if distancia >= 50:
        print("\nVocê escapou da Dimensão Zero!")
        jogando = False

if energia <= 0:
    print("\nSua energia acabou. Game Over.")