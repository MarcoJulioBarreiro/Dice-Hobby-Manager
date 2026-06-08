# Dice-Hobby-Manager
Dice Hobby Manager is a management system designed to help miniature hobbyists track, catalog, and optimize their journey through the hobby. Acting as a comprehensive digital hobby diary, the application solves the common community problem of the "Pile of Shame" by providing full visibility over collections, paint progress, and material supplies.
🎲 Dice Hobby Manager (English Version)

The Dice Hobby Manager is a digital log and management system designed for miniature hobbyists and tabletop wargamers. It was created to solve the infamous "Pile of Shame" problem by organizing collections, painting progress, and inventory tracking.

    🚀 Developer Note: This project is currently in Phase 1 (MVP). The current goal is purely educational: to build a CRUD system's logic from scratch using only native Python and raw text files (.txt), without any external libraries or frameworks. All data validation and system intelligence are being hard-coded by hand!

🗺️ Project Roadmap (Future Plans)

The Dice Hobby Manager was architecturally designed to evolve from a terminal script into a full-scale platform. Below is the project's scaling roadmap:
🌟 Phase 2: Interface & Database (Next Step)

    Data Migration: Replace local .txt files with a robust relational database (SQL), enabling secure, fast, and optimized queries.

    Graphical User Interface (GUI): Creation of a visual user interface, abandoning the terminal and replacing text tables with image displays.

    Web Portability: Development of a web-based version accessible from any browser.

📱 Phase 3: Mobile App & Ecosystem (Final Version)

    Native Application: Publishing the app in .apk (Android) format and for iOS.

    Gallery & Showcase Module: Allow users to add models directly via their phone's camera/gallery and create a virtual showcase of their finished pieces.

    Social Sharing: A system to post photos of models and share hobby progress with other hobbyists.

🎮 Phase 4: Gameplay Intelligence & Advanced Tools

    System Subdivision: Internal organization to separate different game systems (Warhammer 40k, Age of Sigmar, Kill Team, Star Wars, etc.).

    Wargear and Point Manager: A system that automatically calculates army points based on selected models and equipment.

    AI/Algorithm Powered Generators: * Color scheme and recipe generator.

        Name generator based on faction/army lore.

        Custom mission, scenario, and lore generator for leaders and units (with RPG-style integration).

    Consumer Support: Integrated links to retail stores (GW, Amazon), a smart wishlist, and a paint brand color comparator.

⚙️ Current System Modules (Terminal CRUD)

Currently, the system manages information through native Python data structures:

    1. Manage Models: Full CRUD to catalog miniatures by Faction and Unit, and update their Status (Unassembled, Assembled, Base Coated, Detailing, Finished).

    2. Manage Paints: Simple inventory control by Name, Brand, Type, Color, and Quantity.

    3. Paint Schemes: A structured notepad to save color recipes by faction.

    4. Ongoing Projects: A log to group models into specific painting goals (e.g., "Tactical Squad Alpha").

    5. Progress Report: Scans the text files to calculate total miniatures and display the overall hobby completion percentage.

🧠 Business Rules and Error Handling (Logic Layer)

Even without a traditional database, the pure Python code ensures that the following rules are met before saving any information to the .txt file:

    Paint Validation: The system prevents saving paints that do not have a Name or Color. The Quantity can be zero, but the system blocks negative values.

    Project Consistency: A project can have multiple models (including duplicates), but the system validates whether the factions and color schemes are compatible with the selected army.

    Native Exception Handling: The system includes safeguards to prevent crashes if the user types letters into numerical fields (IDs/Quantities), enters empty fields, or searches for an ID that does not exist.

    Secure Persistence: The program checks if the .txt files exist on the computer at startup. If they are missing, Python creates the files and sets up the initial structure.

⚖️ License

This project is licensed under the MIT License - feel free to clone, study, and modify the code.
⚠️ Disclaimer / Legal Notice

The Dice Hobby Manager is an independent collection management tool developed exclusively for educational and personal organization purposes. This project is not affiliated with, sponsored by, or endorsed by any game or miniature manufacturing companies, such as Games Workshop Limited, Fantasy Flight Games, or any other registered trademark. All product names, factions, or universes mentioned within the system belong to their respective copyright holders.
🎲 Dice Hobby Manager (Versão em Português)

O Dice Hobby Manager é um sistema de gerenciamento e diário digital projetado para hobbistas de miniaturas e jogos de tabuleiro de guerra (wargames). Ele foi criado para resolver o famoso problema da "Pilha da Vergonha" (Pile of Shame), organizando coleções, progresso de pintura e estoques.

    🚀 Nota do Desenvolvedor: Este projeto está em sua Fase 1 (MVP). O objetivo atual é puramente educacional: construir a lógica de um sistema CRUD do zero utilizando apenas Python nativo e arquivos de texto brutos (.txt), sem o uso de frameworks ou bibliotecas externas. Toda a inteligência e validação de dados estão sendo programadas na raça!

🗺️ O Roadmap do Projeto (Planos Futuros)

O Dice Hobby Manager foi projetado arquitetonicamente para evoluir de um script de terminal para uma plataforma completa. Abaixo está o planejamento de escala do projeto:
🌟 Fase 2: Interface & Banco de Dados (Próximo Passo)

    Migração de Dados: Substituir os arquivos .txt locais por um banco de dados relacional robusto (SQL), permitindo consultas seguras, rápidas e otimizadas.

    Interface Gráfica (GUI): Criação de uma interface visual para o usuário, abandonando o terminal e substituindo tabelas de texto por exibição de imagens.

    Portabilidade Web: Desenvolvimento de uma versão acessível pelo navegador de qualquer lugar.

📱 Fase 3: App Mobile & Ecossistema (Versão Final)

    Aplicativo Nativo: Publicação do app em formato .apk (Android) e para iOS.

    Módulo de Galeria & Vitrine: Permitir que o usuário adicione modelos diretamente pela câmera/galeria do celular e crie uma vitrine virtual de suas peças finalizadas.

    Compartilhamento Social: Sistema para publicar fotos dos modelos e compartilhar o status do progresso com outros hobbistas.

🎮 Fase 4: Inteligência de Jogo & Ferramentas Avançadas

    Subdivisão de Sistemas: Organização interna para separar diferentes jogos (Warhammer 40k, Age of Sigmar, Kill Team, Star Wars, etc.).

    Gerenciador de Armas e Pontos (Wargear): Sistema que calcula automaticamente os pontos do exército com base nos modelos e equipamentos selecionados.

    Geradores Inteligentes com IA/Algoritmos: * Gerador de esquemas de cores e receitas.

        Gerador de nomes de acordo com a facção/exército.

        Gerador de missões, cenários e lore personalizado para líderes e unidades (com integração estilo RPG).

    Suporte ao Consumidor: Links integrados para lojas (GW, Amazon), lista de desejos inteligente e comparador de marcas de tintas.

⚙️ Módulos Atuais do Sistema (Terminal CRUD)

Atualmente, o sistema gerencia as informações através de estruturas de dados nativas do Python:

    1. Gerenciar Modelos: CRUD completo para catalogar miniaturas por Facção, Unidade e alterar seu Status (Não Montada, Montada, Base Coated, Detalhamentos, Finalizada).

    2. Gerenciar Tintas: Controle de estoque simples por Nome, Marca, Tipo, Cor e Quantidade.

    3. Esquemas de Pintura: Bloco de notas estruturado para salvar receitas de cores por facção.

    4. Projetos em Andamento: Diário para agrupar modelos em metas específicas de pintura (ex: "Esquadrão Tático Alpha").

    5. Relatório de Progresso: Varredura nos arquivos de texto para calcular o total de miniaturas e exibir o percentual de conclusão do hobby.

🧠 Regras de Negócio e Tratamento de Erros (Camada Lógica)

Mesmo sem um banco de dados tradicional, o código em Python puro garante que as seguintes regras sejam cumpridas antes de salvar qualquer informação no arquivo .txt:

    Validação de Tintas: O sistema impede o cadastro de tintas que não tenham Nome ou Cor. A Quantidade pode ser zero, mas o sistema bloqueia valores negativos.

    Consistência de Projetos: Um projeto pode ter múltiplos modelos (inclusive repetidos), mas o sistema valida se as facções e esquemas de cores são compatíveis com o exército selecionado.

    Tratamento de Exceções Nativo: O sistema conta com travas para evitar que o programa feche sozinho caso o usuário digite letras em campos numéricos (IDs/Quantidades), insira campos vazios ou tente buscar um ID que não existe.

    Persistência Segura: O programa verifica se os arquivos .txt existem no computador ao iniciar. Se não existirem, o próprio Python cria os arquivos e monta a estrutura inicial.

⚖️ Licença

Este projeto está licenciado sob a Licença MIT - sinta-se livre para clonar, estudar e modificar o código.
⚠️ Disclaimer / Aviso Legal

O Dice Hobby Manager é uma ferramenta independente de gerenciamento de coleções desenvolvida exclusivamente para fins educacionais e de organização pessoal. O projeto não possui qualquer vínculo, afiliação, patrocínio ou endosso de empresas fabricantes de jogos ou miniaturas, como a Games Workshop Limited, Fantasy Flight Games ou qualquer outra marca registrada. Todos os nomes de produtos, facções ou universos citados no uso do sistema pertencem aos seus respectivos detentores de direitos autorais.
