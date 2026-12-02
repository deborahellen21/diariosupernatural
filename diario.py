# DIÁRIO DE CAÇADA - SUPERNATURAL

# MATRIZ: armazena todas as caçadas
cacadas = []

# FUNÇÃO: manipular strings
def tratar_texto(texto):
    texto = texto.strip()
    texto = texto.title()
    return texto

# PROCEDIMENTO: exibir cabeçalho
def exibir_cabecalho():
    print("\n" + "=" * 50)
    print("DIÁRIO DE CAÇADA - SUPERNATURAL")
    print("DIÁRIO DOS WINCHESTERS")
    print("=" * 50)

# PROCEDIMENTO: exibir menu
def menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1 - Registrar nova caçada")
    print("2 - Listar todas as caçadas")
    print("3 - Pesquisar criatura")
    print("4 - Mostrar estatísticas")
    print("5 - Sair do diário")
    print("==================================")

# FUNÇÃO: cadastrar uma nova caçada
def cadastrar_cacada():

    print("\n--- NOVA CAÇADA ---")

    criatura = tratar_texto(input("Nome da criatura: "))

    while criatura == "":
        print("O nome não pode ficar vazio.")
        criatura = tratar_texto(input("Digite novamente: "))

    tipo = tratar_texto(input("Tipo de criatura: "))

    while tipo == "":
        print("O tipo não pode ficar vazio.")
        tipo = tratar_texto(input("Digite novamente: "))

    cidade = tratar_texto(input("Cidade da caçada: "))

    while cidade == "":
        print("A cidade não pode ficar vazia.")
        cidade = tratar_texto(input("Digite novamente: "))

    data = input("Data da caçada (DD/MM/AAAA): ").strip()

    while data == "":
        print("A data não pode ficar vazia.")
        data = input("Digite novamente: ").strip()

    # WHILE TRUE: simulação de DO-WHILE
    while True:

        print("\nStatus da caçada:")
        print("1 - Em andamento")
        print("2 - Concluída")

        opcao_status = input("Escolha: ").strip()

        if opcao_status == "1":
            status = "Em andamento"
            break

        elif opcao_status == "2":
            status = "Concluída"
            break

        else:
            print("Opção inválida! Tente novamente.")

    relato = input("Relato da caçada: ").strip()

    while relato == "":
        print("O relato não pode ficar vazio.")
        relato = input("Digite novamente: ").strip()

    # VETOR: armazena os dados de uma caçada
    nova_cacada = [
        criatura,
        tipo,
        cidade,
        data,
        status,
        relato
    ]

    # MATRIZ: adiciona o vetor na matriz principal
    cacadas.append(nova_cacada)

    print("\nCaçada registrada com sucesso!")

# PROCEDIMENTO: listar todas as caçadas
def listar_cacadas():

    print("\n--- CAÇADAS REGISTRADAS ---")

    # IF-ELSE: verifica se existem registros
    if len(cacadas) == 0:
        print("Nenhuma caçada cadastrada.")

    else:
        # FOR: percorre a matriz
        for i, cacada in enumerate(cacadas, start=1):

            print("\nCaçada", i)
            print("Criatura:", cacada[0])
            print("Tipo:", cacada[1])
            print("Cidade:", cacada[2])
            print("Data:", cacada[3])
            print("Status:", cacada[4])
            print("Relato:", cacada[5])
            print("-" * 40)

# FUNÇÃO: pesquisar criatura
def pesquisar_criatura():

    print("\n--- PESQUISAR CRIATURA ---")

    pesquisa = tratar_texto(input("Digite o nome da criatura: "))

    encontrada = False

    # FOR: percorre todas as caçadas
    for cacada in cacadas:

        if cacada[0] == pesquisa:

            print("\nCriatura encontrada!")
            print("Nome:", cacada[0])
            print("Tipo:", cacada[1])
            print("Cidade:", cacada[2])
            print("Data:", cacada[3])
            print("Status:", cacada[4])
            print("Relato:", cacada[5])

            encontrada = True

    # IF-ELSE: verifica o resultado da pesquisa
    if encontrada == False:
        print("Criatura não encontrada no diário.")

# PROCEDIMENTO: mostrar estatísticas
def mostrar_estatisticas():

    print("\n--- ESTATÍSTICAS DO DIÁRIO ---")

    total = len(cacadas)
    concluidas = 0
    andamento = 0

    # VETOR: armazena os tipos de criaturas
    tipos = []

    # FOR: percorre a matriz de caçadas
    for cacada in cacadas:

        if cacada[4] == "Concluída":
            concluidas += 1

        else:
            andamento += 1

        # Evita repetir os tipos no vetor
        if cacada[1] not in tipos:
            tipos.append(cacada[1])

    print("Total de caçadas:", total)
    print("Caçadas concluídas:", concluidas)
    print("Caçadas em andamento:", andamento)

    print("\nTipos de criaturas registrados:")

    # FOR: percorre o vetor de tipos
    for tipo in tipos:
        print("-", tipo)

    # IF-ELSE: verifica se existe algum registro
    if total > 0:
        print("\nO diário possui registros de caçadas.")

    else:
        print("\nO diário ainda está vazio.")

# PROCEDIMENTO PRINCIPAL
def iniciar_diario():

    exibir_cabecalho()

    # WHILE TRUE: mantém o menu funcionando
    while True:

        menu()
        opcao = input("Escolha uma opção: ").strip()

        # MATCH-CASE: seleciona a opção do menu
        match opcao:

            case "1":
                cadastrar_cacada()

            case "2":
                listar_cacadas()

            case "3":
                pesquisar_criatura()

            case "4":
                mostrar_estatisticas()

            case "5":
                print("\nEncerrando o diário...")
                print("Boa sorte na próxima jornada!")
                break

            case _:
                print("Opção inválida! Escolha de 1 a 5.")

# EXECUÇÃO DO PROGRAMA
iniciar_diario()