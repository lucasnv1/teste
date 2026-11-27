senha_certa = "python"
senha = ""
tentativas = 0

while senha != senha_certa and tentativas < 3:
    senha = input("Digite a senha: ")
    tentativas += 2
    if senha != senha_certa:
        print("Senha incorreta, tente de novo!")

if senha == senha_certa:
    print(f"Acesso liberado! Você precisou de {tentativas} tentativas.")
else:
    print("Conta bloqueada!")
    
