🤖 Bot de Recrutamento: Automação de Cadastro de Candidatos
Este projeto demonstra a aplicação de RPA (Robotic Process Automation) para otimizar o fluxo de entrada de dados em processos de RH. O robô automatiza a leitura de uma base de candidatos e realiza o preenchimento em uma aplicação web, eliminando o erro humano e o trabalho repetitivo.

📋 O Problema
Em processos seletivos com grande volume de inscritos, muitas vezes é necessário migrar dados de planilhas para sistemas de gestão (ATS). Fazer isso manualmente para 100 ou mais candidatos é ineficiente e sujeito a falhas.

💡 A Solução
Desenvolvi um script em Python que integra as bibliotecas Pandas e PyAutoGUI para:

Ler uma base de dados estruturada em .csv.

Interagir com a interface do navegador de forma automática.

Cadastrar informações como: Nome, Idade, Cidade, Graduação e Telefone.

Alimentar um banco de dados SQL via interface web (Streamlit).

🛠️ Tecnologias e Ferramentas
Python: Linguagem base.

Pandas: Manipulação e leitura da base de dados dos candidatos.

PyAutoGUI: Automação da interface gráfica e controle de periféricos (mouse e teclado).

Time: Gestão de pausas para sincronização com o tempo de carregamento da página.

⚙️ Fluxo de Funcionamento
Leitura do CSV: O robô carrega o arquivo dados_100_entradas.csv.

Acesso ao Sistema: Abre o Google Chrome e navega até a URL do formulário (Localhost).

Loop de Cadastro: * Clica na posição exata do campo inicial.

Preenche os dados do candidato linha por linha.

Utiliza comandos de teclado (Tab, Enter) para navegação rápida.

Realiza o scroll da página para garantir que o formulário esteja sempre visível.

📂 Como utilizar
Preparação: Certifique-se de que o sistema de destino (Formulário Streamlit) está rodando.

Configuração de Tela: O código utiliza coordenadas específicas (x=829, y=312). Essas coordenadas podem variar dependendo da resolução do monitor.

Execução:

Bash
python nome_do_arquivo.py
Dica: O recurso FAILSAFE do PyAutoGUI está ativo. Para parar o robô imediatamente, mova o mouse para qualquer canto da tela.
