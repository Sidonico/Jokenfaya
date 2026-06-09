import random

escolhas = ["erva", "faya","cop"]

enzao = random.choice(escolhas)

quest = input("Você vai dar uma volta, escolha seu companheiro: cop, erva ou faya\n")

method = ["a", "b"]
metodo = random.choice(method)

rule = {
    "faya" : "cop",
    "cop" : "erva",
    "erva" : "faya"
 } 

if metodo == "a":
    if quest == enzao:
        print("Deu em nada!")
    elif rule[quest] == enzao:
        print(f"Menor, chegou {enzao}, ta debas")
    else: print(f"Chegou {enzao}, fudeu!")
else:
    if enzao == quest:
        print("Deu em nada!")
    elif quest == "cop" and enzao == "erva":
        print(f"Menor, chegou {enzao}, ta debas")
    elif quest == "faya" and enzao == "cop":
        print(f"Menor, chegou {enzao}, ta debas")
    elif quest == "erva" and enzao == "faya":
        print(f"Menor, chegou {enzao}, ta debas")
    else:
        print(f"Chegou {enzao}, fudeu!")