print("Bem vindo ao nosso app, para acessar é necessario se cadastrar. Digite o seu nome e idade")

try:
    usuario = str(input("Digite seu nome de usuario: "))
    idade = int(input("Digite a sua idade: "))
except ValueError:
    print("Dados incorretos, tente novamente!")
else:
    print("Parabens, voce foi cadastrado em nosso app:) ")