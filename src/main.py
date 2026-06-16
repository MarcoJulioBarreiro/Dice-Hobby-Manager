import colection

usuario_conectado = True

# Menu Principal -- Pós Login
def menu_01():
    sistema_ativo = True
    while sistema_ativo == True:
        print("\n==============================================")
        print("              MENU PRINCIPAL                  ")
        print("==============================================")
        print("  1 > Coleção")
        print("  2 > Tintas")
        print("  3 > Projetos")
        print("  4 > Relatório")
        print("  0 > Sair / Desconectar")
        print("----------------------------------------------")
        
        opcao_menu01 = input(" Escolha a opção: ").strip()
        print("----------------------------------------------")
        
        if opcao_menu01 == "1":
            print("\n Entrando em Coleção...")
            colection.abrir_colecao()
            
        elif opcao_menu01 == "0":
            sistema_ativo = False
            print("\n Desconectando usuário...")  
            
        else:
            print("\n  Opção inválida!!! Tente novamente.")
            input("\nPressione [Enter] para continuar...")

# Tela de Login / Início
print("\n==============================================")
print("             DICE HOBBY MANAGER               ")
print("==============================================")

while usuario_conectado == True:
    print("\n----------------------------------------------")
    print("  1 > Entrar no Sistema")
    print("  0 > Sair do Programa")
    print("----------------------------------------------")
    
    opcao = input(" Escolha a opção: ").strip()
    print("----------------------------------------------")
    
    if opcao == "1":
        print("\n Iniciando sessão....")
        menu_01()
        
    elif opcao == "0":
        usuario_conectado = False
        print("\n Fechando o Dice Hobby Manager. Até a próxima!")
        
    else:
        print("\n  Opção inválida!!! Tente novamente.")
        input("\nPressione [Enter] para continuar...")