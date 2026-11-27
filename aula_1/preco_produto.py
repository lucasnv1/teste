preco_produto = []

for i in range(4): 
    preco = float(input("Digite o valor do produto: "))
    preco_produto.append(preco)
    
total_gasto = sum(preco_produto)
print (f"O total do gasto foi de: {total_gasto:.2f}")