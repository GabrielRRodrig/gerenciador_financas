from database import criar_tabela
import manager

def exibir_menu():
    print("\n" + "="*30)
    print("💰 GERENCIADOR DE FINANÇAS 💰")
    print("="*30)
    print("1. Adicionar Receita")
    print("2. Adicionar Despesa")
    print("3. Ver Extrato")
    print("4. Ver Saldo Atual")
    print("5. Deletar Transação")
    print("6. Sair")
    print("="*30)

def main():
    # Garante que a tabela exista antes de iniciar o programa
    criar_tabela() 
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            descricao = input("Descrição da receita (ex: Salário): ")
            valor = float(input("Valor: R$ "))
            manager.adicionar_transacao('Receita', descricao, valor)
            print("✅ Receita adicionada com sucesso!")
            
        elif opcao == '2':
            descricao = input("Descrição da despesa (ex: Conta de Luz): ")
            valor = float(input("Valor: R$ "))
            manager.adicionar_transacao('Despesa', descricao, valor)
            print("✅ Despesa adicionada com sucesso!")
            
        elif opcao == '3':
            transacoes = manager.ver_transacoes()
            print("\n--- Extrato ---")
            print("ID | Tipo | Descrição | Valor | Data")
            for t in transacoes:
                # Formatando o valor para ter 2 casas decimais (.2f)
                print(f"{t[0]} | {t[1]} | {t[2]} | R$ {t[3]:.2f} | {t[4]}")
                
        elif opcao == '4':
            saldo = manager.calcular_saldo()
            print(f"\n💵 Saldo Atual: R$ {saldo:.2f}")
            
        elif opcao == '5':
            id_del = int(input("Digite o ID da transação para deletar: "))
            manager.deletar_transacao(id_del)
            print("🗑️ Transação deletada com sucesso!")
            
        elif opcao == '6':
            print("Saindo do gerenciador... Até mais!")
            break
            
        else:
            print("⚠️ Opção inválida. Tente novamente.")

# O código abaixo garante que o programa só rode se for executado diretamente
if __name__ == "__main__":
    main()