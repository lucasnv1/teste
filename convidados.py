convidados = []

for i in range(1, 11):
    convidado = (input(f"Digite o nome do convidado {i}: "))
    convidados.append(convidado)

print(convidados) 

print (f"Os convidados são {convidados}")

print (f"O primeiro convidado é: {convidados[0]}")

print (f"O ultimo convidado é: {convidados[len(convidados) - 1]}")

print (f"O total dos convidados é: {len(convidados)}")