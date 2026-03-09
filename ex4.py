salario = float(input("Digite o salário:"))

if salario < 500.00 :
    reajuste = salario + (salario * 15 / 100)
elif 500 <= salario <= 1000.00 :
    reajuste = salario + (salario * 10 / 100)
else :
    reajuste = salario + (salario * 5 / 100)

print(reajuste)