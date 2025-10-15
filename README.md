
-----

## ⚠️ Aviso Importante
    Este código é um projeto de portfólio e foi originalmente desenvolvido para uso pessoal do autor, automatizando as interações com um portal específico de emissão de NFE.

    Uso Pessoal: As classes e seletores do Selenium foram customizados para o fluxo de trabalho exato e a interface do portal de NFE utilizado pelo autor.

    Fins Didáticos/Portfólio: O repositório serve como material de pesquisa, portfólio e prova de conceito sobre automação web (RPA) utilizando Python e Selenium.

    Adaptação Necessária: Se você deseja utilizar este código, será necessário ajustar todos os seletores e lógica de navegação (IDs, classes, XPATHS) para o portal de NFE que você utiliza.


# Emissor-NFE

## 📝 Descrição do Projeto

Este projeto é um *bot* de automação desenvolvido em **Python** utilizando a biblioteca **Selenium**. Seu principal objetivo é simplificar e agilizar o processo mensal de emissão de Notas Fiscais Eletrônicas (NFE) de valores fixos, geralmente para prestadores de serviço ou MEIs com faturamento recorrente.

Ao automatizar as interações com o portal de emissão fiscal (o URL específico deve ser configurado), o projeto elimina a necessidade de preenchimento manual repetitivo, economizando tempo e minimizando erros.

## 🚀 Tecnologias Utilizadas

O projeto utiliza as seguintes tecnologias:

| Tecnologia | Descrição |
| :--- | :--- |
| **Python** | Linguagem de programação principal. |
| **Selenium** | Framework para automação de navegadores (web scraping). |

As dependências exatas estão listadas no arquivo `requirements.txt`.

## ✨ Funcionalidades

  * **Automação de Login:** Acessa o portal de emissão de NFE usando credenciais seguras (variáveis de ambiente).
  * **Emissão Recorrente:** Preenche automaticamente os campos da NFE com valores fixos e dados recorrentes definidos.
  * **Agilidade:** Reduz o processo de emissão de minutos para segundos.
  * **Configurável:** Fácil adaptação dos dados da NFE, como valor, descrição do serviço e dados do cliente/tomador (dependendo da implementação no código-fonte).

## 💻 Instalação e Configuração

Siga os passos abaixo para configurar e executar o projeto:

### 1\. Clonar o Repositório

```bash
git clone https://github.com/Arth-26/Emissor-NFE.git
cd Emissor-NFE
```

### 2\. Criar e Ativar o Ambiente Virtual

É uma boa prática isolar as dependências do projeto:

```bash
# Cria o ambiente virtual
python -m venv venv

# Ativa o ambiente virtual (Linux/macOS)
source venv/bin/activate

# Ativa o ambiente virtual (Windows)
.\venv\Scripts\activate
```

### 3\. Instalar as Dependências

Instale todas as bibliotecas necessárias listadas no `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4\. Configurar Variáveis de Ambiente

Crie um arquivo chamado `.env` na raiz do projeto, baseado no arquivo `env_example`. Este arquivo irá armazenar suas credenciais e dados fixos para a emissão da NFE.

Crie o arquivo `.env` e preencha com suas informações:

```dotenv
# .env

# DADOS DE ACESSO AO PORTAL DA NFE
PORTAL_URL="https://url-do-seu-portal-nfe.gov.br"
LOGIN_USER="Seu_CPF_ou_CNPJ"
LOGIN_PASS="Sua_Senha_Secreta"

# DADOS DA NOTA FISCAL (AJUSTE CONFORME NECESSÁRIO)
# Os nomes das variáveis abaixo são sugestões e devem ser checados com o uso no código (em src/)
VALOR_NFE="500.00"
DESCRICAO_SERVICO="Prestação de Serviços de Desenvolvimento de Software - Mês/Ano"
TOMADOR_CNPJ="CNPJ_do_cliente"
TOMADOR_RAZAO_SOCIAL="Razão Social do Cliente"
```

## ▶️ Como Usar

Com as dependências instaladas e o arquivo `.env` configurado, você pode executar o script de automação:

```bash
# Certifique-se de estar com o ambiente virtual ativado
python src/emissor_nfe.py
```

O script irá inicializar o navegador Chrome (via Selenium) e começar o processo automatizado de emissão da nota fiscal. Acompanhe a janela do navegador e o console para verificar o status da emissão.

-----

## 📂 Estrutura do Projeto

A estrutura do diretório é simples e visa a clareza do código:

```
Emissor-NFE/
├── src/                      # Contém o código-fonte principal do bot de automação
│   └── emissor_nfe.py               # Script principal com a lógica do Selenium
│   └── gerar_pdf_nfe.py             # Script com código para geração de pdf de uma NFE baseado no seu xml
├── .env.example              # Exemplo de arquivo para variáveis de ambiente
├── .gitignore                # Arquivo para ignorar arquivos desnecessários no Git (como o .env)
├── requirements.txt          # Lista de dependências Python
└── README.md                 # Este arquivo
```