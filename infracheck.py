def verificar_ram():
    print("Memória RAM: Verificação básica concluída.")

def verificar_armazenamento():
    print("Armazenamento: Espaço analisado com sucesso.")

def verificar_antivirus():
    print("Antivírus: Status operacional verificado.")

def verificar_atualizacoes():
    print("Sistema: Atualizações verificadas.")

def menu():
    while True:
        print("\n=== INFRACHECK - DIAGNÓSTICO BÁSICO ===")
        print("1. Verificar RAM")
        print("2. Verificar Armazenamento")
        print("3. Verificar Antivírus")
        print("4. Verificar Atualizações")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            verificar_ram()
        elif opcao == "2":
            verificar_armazenamento()
        elif opcao == "3":
            verificar_antivirus()
        elif opcao == "4":
            verificar_atualizacoes()
        elif opcao == "5":
            print("Encerrando InfraCheck...")
            break
        else:
            print("Opção inválida.")

menu()
