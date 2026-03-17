print("Bem vindo ao AppCentenário")
print("Aqui você saberá quanto tempo falta para seu cententário.")
nomeUsuario = input("Para começar, digite seu nome: ")
print(f"Olá {nomeUsuario}! Vamos prosseguir.")
idadeUsuario = int(input("Digite sua idade: "))
print("Ótimo! \nEstamos processando suas informações...")
centenario = 100 - idadeUsuario
print(f"Muito bem {nomeUsuario}! Como você tem {idadeUsuario} anos, faltam {centenario} anos para o seu centenátrio! \nVocê consegue esperar até lá?")