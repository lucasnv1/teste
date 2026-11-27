nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media >= 7.0:
    print (f"Sua média é de {media} você está aprovado!")
elif media <= 5:
    print (f"Sua média é de {media} você está de recuperação!")
else:
    print (f"Sua média é de {media} você está reprovado!")