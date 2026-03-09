a = int(input("Coloque o valor do lado A: "))
b = int(input("Coloque o valor do lado B: "))
c = int(input("Coloque o valor do lado C: "))

if a + b > c and b + c > a and a + c > b:
    if a == b == c:
        print("Triângulo equilátero")
    elif a == b or a == c or b == c:
        print("Triângulo isoceles")
    else:
        print("Triângulo escaleno")
else:
    print("Esse triângulo não existe")