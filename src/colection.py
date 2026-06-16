import re 
#EXPRESSOES!!

# =========================================================
# CONFIGURAÇÃO DO BANCO DE DADOS (WINDOWS)
# =========================================================
ARQUIVO_40K = r"C:\Users\mauba\Documents\Projetos\Senac\Projetos_marco\Dice-Hobby-Manager.dev\Dice-Hobby-Manager.dev\data\modelos_40k.txt"
ARQUIVO_CATALOGO = r"C:\Users\mauba\Documents\Projetos\Senac\Projetos_marco\Dice-Hobby-Manager.dev\Dice-Hobby-Manager.dev\data\catalogo.txt"

# =========================================================
# FUNÇÃO PARA LER O ARQUIVO DE CATÁLOGO EXTERNO
# =========================================================
def carregar_catalogo_kits():
    """Lê o arquivo de texto do catálogo e retorna um dicionário para o sistema."""
    catalogo = {}
    try:
        arquivo = open(ARQUIVO_CATALOGO, "r", encoding="utf-8")
        linhas = arquivo.readlines()
        arquivo.close()
        
        for linha in linhas:
            if not linha.strip():
                continue
            # Divide apenas nos 3 primeiros '|', preservando as vírgulas do conteúdo interno
            partes = linha.strip().split("|", 3)
            if len(partes) == 4:
                termo, nome_oficial, faccao, qtd_ou_conteudo = partes
                catalogo[termo.lower()] = (nome_oficial, faccao, qtd_ou_conteudo)
            
    except FileNotFoundError:
        print("\n  [!] Aviso: Arquivo 'catalogo.txt' não encontrado. Automação desativada.")
    
    return catalogo

# =========================================================
# SUBSETOR: WARHAMMER 40K
# =========================================================
def colecao_40k():
    em_40k = True
    while em_40k:
        print("\n==============================================")
        print("          WARHAMMER 40K - SUAS MINIS          ")
        print("==============================================")
        
        listar_modelos_40k()
        
        print("----------------------------------------------")
        print("  1 > Cadastrar Novo Modelo")
        print("  2 > Editar/Gerenciar Modelo")
        print("  0 > Voltar ao Menu de Jogos")
        print("----------------------------------------------")
        
        opcao_40k = input(" Escolha a opção: ").strip()
        print("----------------------------------------------")
        
        if opcao_40k == "1":
            cadastro_40k()
            
        elif opcao_40k == "2":
            editar_40k()
            
        elif opcao_40k == "0":
            print("\n Voltando ao menu de jogos...")
            em_40k = False
            
        else:
            print("\n  Opção Inválida! Tente novamente.")
            input("\nPressione [Enter] para tentar de novo...")

def listar_modelos_40k():
    print(f"\n{'ID':<4} | {'Facção':<15} | {'Unidade':<25} | {'Qtd':<12} | {'Status':<15}")
    print("-" * 80)
    
    try:
        with open(ARQUIVO_40K, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if linha.strip():
                    partes = linha.strip().split("|")
                    # partes[5] é a quantidade. Exibe formatado:
                    print(f"{partes[0]:<4} | {partes[3]:<15} | {partes[2]:<25} | {partes[5]:<12} | {partes[4]:<15}")
    except FileNotFoundError:
        print("   [!] Coleção vazia.")
        return

    # Calcula e imprime o total
    total = calcular_total_minis()
    print("-" * 80)
    print(f" >>> TOTAL DE MINIATURAS NA COLEÇÃO: {total} <<<")
def selecionar_status():
    """Menu padronizado para garantir consistência no banco de dados."""
    opcoes = {
        "1": "Lacrado / No Sprue",
        "2": "Montado (No Gray)",
        "3": "Primer",
        "4": "Basecoat",
        "5": "Em Andamento (WIP)",
        "6": "Pronto",
        "7": "Incompleto"
    }
    print("\n--- SELECIONE O STATUS DE PINTURA ---")
    for k, v in opcoes.items():
        print(f"  {k} > {v}")
    
    escolha = input("Escolha o número (1-7): ").strip()
    return opcoes.get(escolha, "Montado (No Gray)")


def cadastro_40k():
    print("\n==============================================")
    print("         CADASTRO INTELIGENTE DE MINIS        ")
    print("==============================================")
    print(" Diga o que deseja cadastrar.")
    entrada = input(" Digite aqui: ").strip().lower()
    
    if not entrada:
        return

    kits_oficiais = carregar_catalogo_kits()

    # --- MOTOR DE INTERPRETAÇÃO ---
    palavras = entrada.split()
    quantidade_caixas = 1 
    if palavras and palavras[0].isdigit():
        quantidade_caixas = int(palavras[0])
        palavras.pop(0) 

    termo_busca = " ".join([p for p in palavras if p not in ["kit", "caixa"]]).strip()

    # --- CONSULTA NO CATÁLOGO ---
    correspondencias = [kits_oficiais[k] for k in kits_oficiais if termo_busca in k]
    modelo_selecionado = None

    if len(correspondencias) == 1:
        modelo_selecionado = correspondencias[0]
    elif len(correspondencias) > 1:
        print("\n[?] Encontrei mais de uma opção:")
        for i, m in enumerate(correspondencias, start=1):
            print(f"  {i} > {m[1]} ({m[0]})")
        escolha = input("Escolha o número (ou 0 para manual): ").strip()
        if escolha.isdigit() and 0 < int(escolha) <= len(correspondencias):
            modelo_selecionado = correspondencias[int(escolha) - 1]

    # --- PROCESSAMENTO ---
    if modelo_selecionado:
        nome_of, facc, cont = modelo_selecionado
        tipo = input("1 > Kit Inteiro | 2 > Registrar Individuais: ").strip()
        
        # Chamada do status para ambos os casos
        print("\nQual o estado deste item?")
        status = selecionar_status()
        
        if tipo == "1":
            salvar_modelo_40k("WH40K_KIT", nome_of, facc, status, f"{quantidade_caixas} cx", f"Conteúdo: {cont}")
        else:
            print("--- Detalhes da Unidade ---")
            nome_mini = input("Nome/Apelido da unidade: ").strip()
            wargear = input("Wargear/Equipamentos: ").strip()
            salvar_modelo_40k("WH40K_MODELO", nome_mini, facc, status, cont, wargear)

    # --- CADASTRO MANUAL ---
    else:
        print("\n[!] Modelo não encontrado no catálogo. Cadastro manual:")
        tipo_manual = input("1 > Individual | 2 > Kit / Caixa: ").strip()
        nome_unidade = input("Nome da Unidade: ").strip()
        faccao = input("Facção: ").strip()
        
        # Chamada do status para ambos os casos
        print("\nQual o estado deste item?")
        status = selecionar_status()
        
        if tipo_manual == "2":
            # FLUXO KIT MANUAL
            qtd_caixas = input("Quantidade de caixas: ").strip()
            cont = input("Conteúdo por caixa (ex: 10 minis): ").strip()
            nome_mini = f"{qtd_caixas} cx ({cont})"
            salvar_modelo_40k("WH40K_KIT", nome_unidade, faccao, status, nome_mini, "Manual")
            
        else:
            # FLUXO INDIVIDUAL MANUAL
            print("--- Detalhes da Unidade Individual ---")
            nome_personagem = input("Nome do Personagem (ou Apelido): ").strip()
            wargear = input("Wargear/Equipamentos: ").strip()
            
            nome_final = f"{nome_unidade} ({nome_personagem})" if nome_personagem else nome_unidade
            salvar_modelo_40k("WH40K_MODELO", nome_final, faccao, status, "1 mini", wargear)

    input("\nSucesso! Pressione [Enter] para continuar...")
def salvar_modelo_40k(tipo_registro, nome_unidade, faccao, status, nome_mini, wargear):
    # --- LÓGICA DE ID SEGURO ---
    try:
        arquivo_leitura = open(ARQUIVO_40K, "r", encoding="utf-8")
        linhas = arquivo_leitura.readlines()
        arquivo_leitura.close()
        
        linhas_validas = [l.strip() for l in linhas if l.strip()]
        
        if linhas_validas:
            ultima_linha = linhas_validas[-1]
            ultimo_id = int(ultima_linha.split("|")[0])
            proximo_id = ultimo_id + 1
        else:
            proximo_id = 1
            
    except FileNotFoundError:
        proximo_id = 1
        
    # --- ESCRITA NO ARQUIVO ---
    arquivo_escrita = open(ARQUIVO_40K, "a", encoding="utf-8")
    linha = f"{proximo_id}|{tipo_registro}|{nome_unidade}|{faccao}|{status}|{nome_mini}|{wargear}\n"
    arquivo_escrita.write(linha)
    arquivo_escrita.close()
    print(f"   [+] '{nome_unidade}' adicionado com sucesso com o ID {proximo_id}!")

def alterar_modelo_40k(id_alvo, novo_nome_unidade, nova_faccao, novo_status, novo_nome_mini, novo_wargear):
    try:
        with open(ARQUIVO_40K, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        
        with open(ARQUIVO_40K, "w", encoding="utf-8") as f:
            for linha in linhas:
                if not linha.strip(): continue
                id_mini, tipo_registro, nome_unidade, faccao, status, nome_mini, wargear = linha.strip().split("|")
                
                if id_mini == id_alvo:
                    f.write(f"{id_mini}|{tipo_registro}|{novo_nome_unidade}|{nova_faccao}|{novo_status}|{novo_nome_mini}|{novo_wargear}\n")
                else:
                    f.write(linha)
        print("\n>>> Modelo atualizado com sucesso! <<<")
    except FileNotFoundError:
        print("  [!] Arquivo nao encontrado.")

def remover_modelo_40k(id_alvo):
    try:
        with open(ARQUIVO_40K, "r", encoding="utf-8") as f:
            linhas = f.readlines()
            
        with open(ARQUIVO_40K, "w", encoding="utf-8") as f:
            for linha in linhas:
                if not linha.strip(): continue
                id_mini, tipo_registro, nome_unidade, faccao, status, nome_mini, wargear = linha.strip().split("|")
                if id_mini != id_alvo:
                    f.write(linha)
        print("\n>>> Modelo removido com sucesso! <<<")
    except FileNotFoundError:
        print("  [!] Arquivo nao encontrado.")

def editar_40k():
    print("\n--- GERENCIAR MODELO ---")
    termo_busca = input("Digite o nome para buscar: ").strip().lower()
    
    if not termo_busca:
        return

    try:
        with open(ARQUIVO_40K, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        
        correspondencias = [dict(zip(["id", "tipo", "unidade", "faccao", "status", "mini", "wargear"], l.strip().split("|"))) 
                            for l in linhas if l.strip() and (termo_busca in l.lower())]

        if not correspondencias:
            print("  [!] Nenhum modelo encontrado.")
            return

        print(f"\n{'ID':<4} | {'Facção':<15} | {'Unidade':<25} | {'Qtd':<18} | {'Status':<15}")
        print("-" * 85)
        for c in correspondencias:
            print(f"{c['id']:<4} | {c['faccao']:<15} | {c['unidade']:<25} | {c['mini']:<18} | {c['status']:<15}")
            
        id_alvo = input("\nDigite o ID exato para gerenciar: ").strip()
        modelo = next((c for c in correspondencias if c["id"] == id_alvo), None)
        
        if not modelo:
            print("  [!] ID inválido.")
            return

        print(f"\nEditando ID {modelo['id']}: {modelo['unidade']}")
        print("1 > Atualizar dados | 2 > Deletar")
        acao = input("Opção: ").strip()
        
        if acao == "2":
            if input("Confirmar exclusão? (S/N): ").upper() == "S":
                remover_modelo_40k(id_alvo)
        elif acao == "1":
            nome = input(f"Nome [{modelo['unidade']}]: ") or modelo['unidade']
            faccao = input(f"Facção [{modelo['faccao']}]: ") or modelo['faccao']
            qtd = input(f"Qtd [{modelo['mini']}]: ") or modelo['mini']
            wargear = input(f"Wargear [{modelo['wargear']}]: ") or modelo['wargear']
            
            print(f"\nStatus atual: {modelo['status']}")
            status = selecionar_status() if input("Alterar status? (s/n): ").lower() == 's' else modelo['status']
            
            alterar_modelo_40k(id_alvo, nome, faccao, status, qtd, wargear)
            
    except FileNotFoundError:
        print("  [!] Arquivo nao encontrado.")
    input("\nPressione [Enter] para continuar...")

# =========================================================
# SELETOR DE JOGOS PRINCIPAL
# =========================================================
def abrir_colecao():
    sistema_ativo = True
    while sistema_ativo:
        print("\n==============================================")
        print("               BIBLIOTECA DE GAMES              ")
        print("==============================================")
        print("  1 > Warhammer 40k")
        print("  2 > Horus Heresy")
        print("  3 > Fantasy")
        print("  4 > Outros")
        print("  0 > Voltar ao Menu Principal")
        print("----------------------------------------------")
        
        game = input(" Escolha o Game: ").strip()
        print("----------------------------------------------")
        
        if game == "1":
            print("\n [Milenium 41] Bem-Vindo ao 41º Milênio!")
            colecao_40k()
            
        elif game == "2":
            print("\n[Heresy] Bem-vindo à Horus Heresy!")
            input("\nPressione [Enter] para continuar...")
            
        elif game == "3":
            print("\n [Fantasy] Bem-vindo à Era da Fantasia!")
            input("\nPressione [Enter] para continuar...")
            
        elif game == "4":
            print("\n [Outros] Exibindo Mais Games!")
            input("\nPressione [Enter] para continuar...")
            
        elif game == "0":
            print("\n  Voltando ao menu principal...") 
            sistema_ativo = False
             
        else:
            print("\n  Opção Inválida! Tente novamente.")
            input("\nPressione [Enter] para tentar de novo...")

def calcular_total_minis():
    total_geral = 0
    try:
        with open(ARQUIVO_40K, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if "|" in linha:
                    partes = linha.strip().split("|")
                    if len(partes) > 5:
                        # Coluna 5 é a de quantidade (ex: "10 minis")
                        coluna_qtd = partes[5].lower()
                        
                        # Extrai todos os números presentes na string
                        import re
                        numeros = re.findall(r'\d+', coluna_qtd)
                        numeros = [int(n) for n in numeros]
                        
                        # Lógica para caixas (cx) ou unidades individuais
                        if "cx" in coluna_qtd and len(numeros) >= 2:
                            # Se for "2 cx (10 minis)", faz 2 * 10
                            total_geral += (numeros[0] * numeros[1])
                        elif numeros:
                            # Se for apenas "10 minis", pega o primeiro número encontrado
                            total_geral += numeros[0]
                            
    except FileNotFoundError:
        return 0
    return total_geral