# Oficina Mecânica Charuri

oficina_geral = []

def cadastrar_ordem_servico():
    print("\n--- NOVA ORDEM E SERVIÇO ---")
    # Capturando os dados iniciais do mundo real
    global cliente
    global modelo_carro
    global quilometragem
    global necessita_revisao_completa
    global lista_precos
    global ano_carro
    cliente = input("Nome do cliente: ")
    modelo_carro = input("Modelo do veículo: ")

    while True:
        try:
            ano_carro = int(input("Ano do veículo (AAAA): "))
            if ano_carro < 1900 or ano_carro > 2026:
                print("Por Favor, Digite um ano válido: ")
                continue
            break
        except ValueError:
            print("Erro: O ano deve ser um número inteiro!")
    while True:
        try:
            quilometragem = int(input("Quilometragem atual: "))
            if quilometragem < 0:
                print("A quilometragem não deve ser negativa.")
                continue
            break
        except ValueError:
            print("Erro: A quilometragem deve ser um número inteiro")

    necessita_revisao_completa = False

    if quilometragem > 10000 or ano_carro < 2020:
        print("\n Alerta do sistema: Veículo necessita de revissão preventiva")
        necessita_revisao_completa = True
    else:
        print("\n Status: Manutenção de rotina.")

    lista_pecas = []
    total_orcamento = 0.00


    print("\n--- LANÇAMENTO DE PEÇAS E SERVIÇOS ---")

    while True:
        peca = input("Nome da peça/serviço (ou 'fim para encarregar): ").strip()
        if peca.lower() == 'fim':
            break # Quebra o laço e envia o fluxo para o fechamento
        try:
            preco = float(input(f"Preço de {peca}: R$ "))
            if preco < 0 :
                print("O preço não pode ser negativo")
                continue
            lista_pecas.append(peca)
            total_orcamento += preco
        except ValueError:
            print("Erro: Preço inválido! Item desconsiderado. Tente novamente.")

#Estruturação de Dados

    cadastrar_ordem_servico= {
        "cliente": cliente,
        "veiculo": modelo_carro,
        "ano": ano_carro,
        "km": quilometragem,
        "alerta_revisao": necessita_revisao_completa,
        "itens": lista_pecas,
        "total": total_orcamento,
        "status": "Em Aberto"

}

# Conexão Final: Adicionarmos o dicionárioda O.S. na nossa lista global(banco de dados)
    oficina_geral.append(cadastrar_ordem_servico)
    print(f"\n Ordem de serviços de {cliente} gerada com sucesso")

# Essa função varre a lista global e exibe os dados estruturados de cada dicionário

def listar_todas_as_ordens():
    print("\n"+ 30*"=")
    print("    RELATÓRIO GERAL DA OFICINA    ")
    print("\n"+ 30*"=")

    if not oficina_geral:
        print("Nenhum veículo em manutenção no momento.")
        return
    # O 'for' percorre a lista de dicionários
    for indice, ordem in enumerate(oficina_geral, 1):
        print(f"\n#OS: {indice} | Cliente: {ordem['cliente']} | Carro; {ordem['veiculo']} ")
        print(f"Ano: {ordem['ano']} | KM: {ordem['km']}")
        print(f"Revisão Crítica: {'SIM' if ordem['alertar_revisao'] else 'NÂO'}")
        print(f"Itens Trocados: {',  '.join(ordem['itens']) if ordem ['itens'] else 'Nenhum item lançado'}")
        print(f"Total: R$ {ordem['total']:.2f}")
        print(f"Status: {ordem['status']}")
        print("-"*45)

# Criação do menu
while True:
    
    print("\n=== SISTEMAS OFICINA INTELIGENTE ===")
    print("1. Cadastrar nova area de serviço")
    print("2. Listar ordens de serviços relatório")
    print("3.sair do sistema")
    
    opcao = input("Escolha um opção")
    if opcao == "1":
        cadastrar_ordem_servico()
    elif opcao == "2":
        listar_todas_as_ordens()
    elif opcao == "3":
        print("Fechando o sistema. Até logo, meu caro!")
        break
    else:
        print("Opção inválida! Tente outra vez e não ")



