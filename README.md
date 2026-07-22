# 🔄 Sitemap Updater - DevSolar

Script em Python projetado para atualizar de forma automática e segura a tag `<lastmod>` do arquivo `sitemap.xml` no servidor da **DevSolar** hospedado na HostGator via FTP. O script registra a execução de cada operação em arquivo de log dedicado.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.11+**
* **[Pyenv](https://github.com/pyenv/pyenv):** Gerenciamento da versão local do Python.
* **[Poetry](https://python-poetry.org/):** Gerenciamento de dependências e ambiente virtual isolado.
* **`ftplib` & `xml.etree.ElementTree`:** Bibliotecas nativas do Python para transferência de arquivos via FTP e manipulação de arquivos XML.
* **`python-dotenv`:** Leitura segura de variáveis de ambiente a partir do arquivo `.env`.

---

## 📁 Estrutura do Projeto

```text
sitemap-updater/
│
├── .env                  # Variáveis de ambiente e credenciais (não versionado)
├── .env.example          # Modelo do arquivo de ambiente para referência
├── .gitignore            # Regras de exclusão de arquivos no Git
├── pyproject.toml        # Configurações do projeto e dependências gerenciadas pelo Poetry
├── poetry.lock           # Trava de versões exatas do ambiente
├── update_sitemap.py     # Script principal em Python
└── sitemap_updater.log   # Histórico de execuções gerado automaticamente
```

## 🚀 Como Configurar o Ambiente

### 1. Pré-requisitos

Certifique-se de ter o **pyenv** e o **Poetry** instalados no seu sistema.

### 2. Configuração do Python e Ambiente Virtual

Clone o repositório e configure a versão local do Python:

```Bash
# Definir a versão do Python no diretório do projeto
pyenv local 3.11.8

# Configurar o Poetry para criar o ambiente (.venv) no projeto
poetry config virtualenvs.in-project true

# Instalar as dependências do projeto
poetry install
```

---

## 🔑 Configuração das Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com base no arquivo `.env.example`:

```Bash
cp .env.example .env
```

Edite o arquivo `.env` e preencha com as credenciais de acesso da HostGator:

```Snippet de código
FTP_HOST=ftp.devsolar.com.br
FTP_PORT=21
FTP_USER=seu_usuario_ftp
FTP_PASS=sua_senha_ftp
FTP_REMOTE_PATH=/public_html/sitemap.xml
```

> ⚠️ **Importante:** Nunca versione o arquivo `.env`. Ele já está listado no `.gitignore` por motivos de segurança.

---

## 💻 Como Executar

Para rodar o script utilizando o ambiente virtual gerenciado pelo Poetry:

```Bash
poetry run python update_sitemap.py
```

---

## 📝 Logs de Execução

Todas as operações efetuadas pelo script (sucessos, alertas e erros de conexão/parse) são exibidas no terminal e gravadas no arquivo `sitemap_updater.log`.

**Exemplo de registro de sucesso:**

```Plaintext
2026-07-21 14:30:00,123 [INFO] Iniciando processo de atualização do sitemap.xml...
2026-07-21 14:30:00,456 [INFO] Conectando ao servidor FTP ftp.devsolar.com.br:21...
2026-07-21 14:30:00,890 [INFO] Autenticação FTP realizada com sucesso.
2026-07-21 14:30:01,012 [INFO] Baixando o arquivo remoto: /public_html/sitemap.xml...
2026-07-21 14:30:01,234 [INFO] Enviando o sitemap.xml atualizado de volta ao servidor...
2026-07-21 14:30:01,567 [INFO] Sucesso! 1 URL(s) atualizada(s) para a data 2026-07-21T14:30:01+00:00.
2026-07-21 14:30:01,789 [INFO] Conexão FTP encerrada com segurança.
```
