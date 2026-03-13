import json

def carregar_dados():
    try:
        with open("dados.json", "r") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar_dados(transacoes):
    with open("dados.json", "w") as arquivo:
        json.dump(transacoes, arquivo, indent=4)

def exibir_extrato(transacoes):
    print("\n--- EXTRATO ATUAL ---")
    saldo = 0
    if not transacoes:
        print("Nenhuma transação registrada.")
    for t in transacoes:
        tipo = "Ganho" if t['valor'] > 0 else "Gasto"
        print(f"{t['descricao']}: R$ {t['valor']:.2f} ({tipo})")
        saldo += t['valor']
    print(f"---------------------\nSALDO TOTAL: R$ {saldo:.2f}")

def main():
    transacoes = carregar_dados()
    
    while True:
        print("\n=== GERENCIADOR FINANCEIRO ADS ===")
        print("1. Adicionar Transação")
        print("2. Ver Extrato")
        print("3. Limpar Tudo")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            desc = input("Descrição: ")
            try:
                valor = float(input("Valor (ex: 50.00 ou -20.00 para gastos): "))
                transacoes.append({"descricao": desc, "valor": valor})
                salvar_dados(transacoes)
                print("Registrado com sucesso!")
            except ValueError:
                print("Erro: Digite um valor numérico válido.")

        elif opcao == "2":
            exibir_extrato(transacoes)

        elif opcao == "3":
            confirmar = input("Tem certeza que deseja apagar tudo? (s/n): ")
            if confirmar.lower() == 's':
                transacoes = []
                salvar_dados(transacoes)
                print("Dados apagados.")

        elif opcao == "4":
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
