bruto = float(input('Salário bruto:'))

prestacao = float(input('Prestação:'))

tempoTrabalho = int(input('Anos na empresa:'))

if prestacao > bruto * 30 / 100 :
    print('Negado!')
elif tempoTrabalho > 2 :
    print('Aprovado com bônus!')
else :
    print('Aprovado')