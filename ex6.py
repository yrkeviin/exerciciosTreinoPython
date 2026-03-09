preco = float(input("Digite o preço do produto:"))

if preco > 100 :
    print(f'O preço do produto ganhou um desconto de 10%! Agora está custando: {preco - (preco * 10 / 100)}')
else : 
    print(f'Esse produto não tem desconto!  preço é de: {preco}')