idades = []

for i in range (4):
    idade = int(input("Qual é a sua idade? "))
    idades.append (idade)

print (idades)

for idade in idades:
    if idade >= 18:
        print ("Maior de idade")
    else:
        print ("Menor de idade")
        