#Desenvolver um programa que colete dados da altura e o gênero (Masculino ou
#Feminino) de 15 pessoas e apresentar os resultados:
# A maior e a menor altura do grupo;
# A média de altura das pessoas do gênero Masculino;
# O número de pessoas do gênero Feminino.

listaalturas=[]
listageneros=[]



for i in range(15):
    print("Programa para coletar altura e gênero de 15 pessoas")

    altura_str = input("Informe a altura da pessoa: ").replace(',', '.')
    altura = float(altura_str)


    genero = input("Informe o gênero (M para Masculino / F para Feminino): ").upper()


    listaalturas.append(altura)
    listageneros.append(genero)

print("\n--- Coleta finalizada! ---")
print("Os seguintes dados foram armazenados:")
print("Alturas:", listaalturas)
print("Gêneros:", listageneros)


#Maior e menor altura do grupo
maior_altura = max(listaalturas)
menor_altura = min(listaalturas)

print("\n--- Resultados ---")


print(f"A maior altura do grupo é: {maior_altura:.2f}m")
print(f"A menor altura do grupo é: {menor_altura:.2f}m")


alturas_homens = [listaalturas[i] for i in range(15) if listageneros[i] == 'M']

if alturas_homens:
    maior_altura_homens = max(alturas_homens)
    print(f"A maior altura entre os homens é: {maior_altura_homens:.2f}m")
else:
    print("Nenhuma pessoa do gênero masculino foi registrada.")

total_feminino = listageneros.count('F')
print(f"O número de pessoas do gênero feminino é: {total_feminino}")

print("\n Coleta de informações finalizada.")