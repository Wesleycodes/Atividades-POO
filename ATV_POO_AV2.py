# 1.
nome = str(input("Digite o seu nome: "))
idade = int(input("Digite a sua idade: "))
salario = int(input("Digite o seu salário: "))
genero = str(input("Digite seu genero: M ou F: "))
estado_civil = str(input("Digite o seu estado civil: s, c, v, d"))

while len(nome) <=3:
    nome = str(input("Digite seu nome novamente: "))

if idade <1:
    idade = int(input("Digite sua idade novamente: "))

elif idade >=150:
    idade = int(input("Digite sua idade novamente: "))
else:
    pass
 
if salario <=0:
    salario = int(input("Digite o salario novamente: "))
else:
    pass

if genero == "m":
    pass
elif genero == "f":
    pass
else:
    genero = str(input("Digite seu genero novamente usando f ou m: "))

if estado_civil == "s":
    pass
elif estado_civil == "c":
    pass
elif estado_civil == "d":
    pass
elif estado_civil == "v":
    pass
else:
    estado_civil = str(input("Digite seu estado civil novamente usando s, c, d, v: "))

# 2.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if num1 > num2:
    print(f"O maior número é {num1}")
elif num2 > num1:
    print(f"O maior número é {num2}")
else:
    print("Os dois números são iguais.")

# 3.

valor = float(input("Digite um valor: "))

if valor > 0:
    print("O valor é positivo.")
elif valor < 0:
    print("O valor é negativo.")
else:
    pass