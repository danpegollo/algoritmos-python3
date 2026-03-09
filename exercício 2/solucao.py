produto = float(input("Coloque o valor do produto: "))

if produto < 20:
    venda = produto * 1.45
else:
    venda = produto * 1.30

print("A revenda será de:", venda)