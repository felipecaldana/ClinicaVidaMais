pacientes = []


def cadastrar_paciente():
    nome = input("Nome do paciente: ").strip()
    if nome == "":
        print("O nome não pode ficar em branco.")
        return

    try:
        idade = int(input("Idade: "))
    except ValueError:
        print("Idade inválida. Digite apenas números.")
        return

    if idade < 0 or idade > 120:
        print("Idade inválida. Digite um valor entre 0 e 120.")
        return

    telefone = input("Telefone: ").strip()
    if telefone == "":
        print("O telefone não pode ficar em branco.")
        return

    paciente = {"nome": nome, "idade": idade, "telefone": telefone}
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")


def ver_estatisticas():
    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.")
        return

    total = len(pacientes)
    soma_idades = 0
    mais_novo = pacientes[0]
    mais_velho = pacientes[0]

    for paciente in pacientes:
        soma_idades += paciente["idade"]
        if paciente["idade"] < mais_novo["idade"]:
            mais_novo = paciente
        if paciente["idade"] > mais_velho["idade"]:
            mais_velho = paciente

    media = soma_idades / total

    print("\n--- ESTATÍSTICAS ---")
    print(f"Total de pacientes: {total}")
    print(f"Idade média: {media:.1f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)")


def buscar_paciente():
    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.")
        return

    busca = input("Digite o nome do paciente: ").strip().lower()
    if busca == "":
        print("Digite um nome para buscar.")
        return

    # procura o texto digitado dentro do nome de cada paciente
    encontrados = []
    for paciente in pacientes:
        if busca in paciente["nome"].lower():
            encontrados.append(paciente)

    if len(encontrados) == 0:
        print("Paciente não encontrado.")
    else:
        print(f"{len(encontrados)} paciente(s) encontrado(s):")
        for paciente in encontrados:
            print(f"Nome: {paciente['nome']} | Idade: {paciente['idade']} | Telefone: {paciente['telefone']}")


def listar_pacientes():
    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.")
        return

    print("\n--- PACIENTES CADASTRADOS ---")
    print(f"{'Nº':<4}{'Nome':<25}{'Idade':<8}{'Telefone'}")
    numero = 1
    for paciente in pacientes:
        print(f"{numero:<4}{paciente['nome']:<25}{paciente['idade']:<8}{paciente['telefone']}")
        numero += 1


def menu():
    while True:
        print("\n=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente()
        elif opcao == "2":
            ver_estatisticas()
        elif opcao == "3":
            buscar_paciente()
        elif opcao == "4":
            listar_pacientes()
        elif opcao == "5":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida! Escolha uma opção de 1 a 5.")


menu()
