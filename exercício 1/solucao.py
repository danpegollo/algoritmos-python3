salario = float(input("Coloque seu salário bruto: "))
parcela = float(input("Coloque o valor da parcela: "))
tempo = int(input("Coloque o tempo de serviço em meses: "))
score = int(input("Coloque o seu score: "))

if parcela <= salario * 0.30:
    if tempo >= 12 or score > 800:
        print("Empréstimo aprovado")
    else:
        print("Empréstimo negado")
else:
    print("Empréstimo negado, parcela maior que 30% do salário")