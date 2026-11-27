notas = []

for i in range(1, 5):
    nota = float(input(f"Digite a nota {i}: "))
    notas.append(nota)

print(notas)

media = sum(notas) / len(notas) 

print (f"Sua média é {media}")

maior_nota = max(notas)

print(f"Sua maior nota é {maior_nota}")

menor_nota = min(notas)

print(f"Sua menor nota é {menor_nota}")
