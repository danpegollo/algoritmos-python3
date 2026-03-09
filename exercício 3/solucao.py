peso = float(input("Coloque o peso dos peixes em kg: "))

if peso > 50:
    excesso = peso - 50
    multa = excesso * 4
    print("Peso excedente:", excesso, "kg")
    print("Valor da multa: R$", multa)
else:
    print("Dentro do regulamento")