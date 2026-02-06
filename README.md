# INADIMPLENTES_EXTERNOS

Pipeline automatizado para **extração, consolidação e envio de mailing de inadimplentes externos**, com execução local e via **Jenkins**.

O projeto conecta-se a um banco SQL Server, executa uma query parametrizada, gera um arquivo Excel com os dados retornados e envia esse arquivo por e-mail, incluindo métricas consolidadas no corpo da mensagem.

---

## 📌 Objetivo

* Extrair dados de inadimplentes externos do CRM
* Consolidar os dados em um arquivo Excel
* Calcular métricas-chave:

  * **Clientes únicos** (CPF distinto)
  * **Valor potencial** (soma de VALOR_TITULO)
* Enviar o mailing automaticamente por e-mail
* Executar de forma confiável em ambiente **Jenkins**

---

## 📁 Estrutura do Projeto

```
INADIMPLENTES_EXTERNOS/
│
├─ mods/
│  ├─ sql_server.py      # Conexão e execução de queries SQL Server
│  ├─ excel.py           # Exportação de DataFrame para Excel
│  ├─ mailer.py          # Envio de e-mail com anexo
│  └─ logger.py          # Logger padronizado (stdout / Jenkins)
│
├─ sql/
│  └─ inadimplentes_externos.sql
│
├─ tests/
│  └─ MAILING_INADIMPLENTES.xlsx   # Gerado automaticamente
│
├─ .env                  # Variáveis de ambiente (NÃO versionar)
├─ main.py               # Orquestrador do pipeline
└─ README.md
```

---

## ⚙️ Variáveis de Ambiente (.env)

Exemplo:

```
DB_CRM_CONN_STR="DRIVER={ODBC Driver 18 for SQL Server};SERVER=ip;DATABASE=db;UID=user;PWD=pass;Encrypt=no;TrustServerCertificate=yes"

EMAIL_USER="email@dominio.com"
EMAIL_PASS="senha"
EMAIL_HOST="mail.dominio.com"
EMAIL_PORT="465"
EMAIL_TO="dest1@dominio.com,dest2@dominio.com"
```

> ⚠️ O arquivo `.env` **não deve ser commitado**.

---

## 📦 Dependências

Recomendado uso de `requirements.txt`:

```
pandas
pyodbc
python-dotenv
openpyxl
```

Instalação:

```bash
pip install -r requirements.txt
```

---

## ▶️ Execução Local

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

### 2. Ativar

Windows (PowerShell):

```bash
venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar

```bash
python main.py
```

---

## 🤖 Execução no Jenkins

* O Jenkins deve:

  * Criar o `venv`
  * Instalar dependências
  * Executar `python main.py`

O script é **stateless**, não depende de paths absolutos e usa apenas variáveis de ambiente.

Todos os logs são enviados para **stdout**, compatível com o console do Jenkins.

---

## 📊 Métricas Calculadas

No `main.py`:

* **Clientes únicos**

  * Contagem distinta da coluna `CPF`
* **Valor potencial**

  * Soma simples da coluna `VALOR_TITULO`
  * Cada linha representa uma parcela

Essas informações são incluídas no corpo do e-mail enviado.

---

## 🛡️ Boas Práticas Aplicadas

* Separação de responsabilidades (`mods/`)
* Logger centralizado
* Uso de `try/except` no fluxo principal
* Paths relativos (`pathlib`)
* Pronto para execução automatizada

---

## 📝 Observações

* O arquivo Excel é sobrescrito a cada execução
* Caso a query retorne zero linhas, o processo continua e o envio ocorre normalmente
* Recomenda-se validar colunas obrigatórias caso o SQL seja alterado

---

## 👤 Autor

Projeto desenvolvido por **Gabriel Medina**