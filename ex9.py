idade = int(input('Digite a idade do lutador:'))

peso = float(input('Digite o peso:'))

if idade < 18 :
    print('Categoia juvenil')
elif idade >= 18 and  peso < 80:
    print('Peso médio')
else :
    print('Peso pesado')