DIAS_NO_MES = 30

# Base de equipamentos elétricos: nome -> (categoria, potência em watts)
BASE_EQUIPAMENTOS = {
    "Chuveiro Elétrico": ("Aquecimento", 5500),
    "Geladeira": ("Refrigeração", 150),
    "Ar Condicionado": ("Climatização", 1200),
    "Micro-ondas": ("Cozinha", 1200),
    "Máquina de Lavar": ("Lavanderia", 500),
    "TV": ("Eletrônicos", 120),
    "Ventilador": ("Climatização", 100),
    "Computador": ("Eletrônicos", 200),
    "Lâmpada LED": ("Iluminação", 10),
    "Ferro de Passar": ("Lavanderia", 1000),
}

imovel = {}          # dados do imóvel cadastrado
equipamentos_uso = []  # lista de equipamentos selecionados para o imóvel


def cadastrar_imovel():
    print("\n--- Cadastro do Imóvel ---")
    imovel["nome"] = input("Nome/identificação do imóvel: ")
    imovel["endereco"] = input("Endereço: ")
    imovel["proprietario"] = input("Proprietário: ")
    print("Imóvel cadastrado com sucesso!\n")


def listar_equipamentos():
    print("\n--- Equipamentos Disponíveis ---")
    for nome, (categoria, potencia) in BASE_EQUIPAMENTOS.items():
        print(f"- {nome} | {categoria} | {potencia} W")
    print()


def adicionar_equipamento():
    if not imovel:
        print("\nCadastre o imóvel primeiro!\n")
        return

    listar_equipamentos()
    nome = input("Nome do equipamento (como está na lista): ").strip()

    if nome not in BASE_EQUIPAMENTOS:
        print("Equipamento não encontrado na base.\n")
        return

    categoria, potencia = BASE_EQUIPAMENTOS[nome]
    quantidade = int(input("Quantidade: "))
    horas = float(input("Horas de uso por dia: "))

    equipamentos_uso.append({
        "nome": nome,
        "potencia": potencia,
        "quantidade": quantidade,
        "horas": horas,
    })
    print(f"{nome} adicionado ao imóvel!\n")


def calcular_consumo():
    if not imovel:
        print("\nCadastre o imóvel primeiro!\n")
        return

    if not equipamentos_uso:
        print("\nNenhum equipamento cadastrado ainda.\n")
        return

    print(f"\n--- Relatório de Consumo: {imovel['nome']} ---")
    total = 0

    for item in equipamentos_uso:
        consumo = (item["potencia"] * item["horas"] * DIAS_NO_MES / 1000) * item["quantidade"]
        total += consumo
        print(f"{item['nome']} (x{item['quantidade']}): {consumo:.2f} kWh/mês")

    print(f"\nCONSUMO TOTAL ESTIMADO: {total:.2f} kWh/mês\n")


def menu():
    while True:
        print("=== SISTEMA DE CONSUMO DE ENERGIA ===")
        print("1 - Cadastrar imóvel")
        print("2 - Ver equipamentos disponíveis")
        print("3 - Adicionar equipamento ao imóvel")
        print("4 - Calcular consumo mensal")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_imovel()
        elif opcao == "2":
            listar_equipamentos()
        elif opcao == "3":
            adicionar_equipamento()
        elif opcao == "4":
            calcular_consumo()
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.\n")


if __name__ == "__main__":
    menu()