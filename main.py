from servisos.us_servisos import insert_user, login
from view.admin_veiw import panel


while True:
    print("\n======== SISTEMA DE LOGIN ========")
    print("1. Cadastrar usuário")
    print("2. Fazer login")
    print("3. Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome: ")
        email = input("Digite o email: ")
        senha = input("Digite a senha: ")
        insert_user(nome, email, senha)
    elif opcao == "2":
        email = input("Digite o email: ")
        senha = input("Digite a senha: ")
        user_authenticated = login(email, senha)
        if user_authenticated:
            panel(user_authenticated)
    elif opcao == "3":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")