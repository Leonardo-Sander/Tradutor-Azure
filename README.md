# Tradutor Azure 🌐

Aplicação web para traduzir textos em **seis idiomas** usando a API do Azure Translator. O usuário escreve um texto, escolhe o idioma de destino e recebe a tradução na mesma página. O idioma de origem é identificado automaticamente pelo serviço.

> Projeto desenvolvido em equipe na disciplina de Computação em Nuvem da Fatec Taquaritinga.

## O que o projeto faz

- Traduz para inglês, espanhol, português, chinês simplificado, hindi e francês.
- Valida texto vazio, idioma inválido e limite de 2.000 caracteres antes de chamar a API.
- Mostra mensagens específicas para erros de autenticação, limite de uso e falhas de conexão com o Azure.
- Mantém a chave da API em um arquivo `.env` local, fora do repositório.

## Tecnologias

**Python · Flask · Azure Translator REST API · Requests · HTML · CSS**

O navegador envia o formulário ao servidor Flask. O servidor valida os dados, faz a requisição à API do Azure e devolve a tradução ou uma mensagem de erro para a página. A chave do Azure é usada apenas no servidor.

## Executar localmente

É necessário ter Python 3.10 ou superior e uma chave do recurso Azure Translator.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite o arquivo `.env` criado:

```text
AZURE_TRANSLATOR_KEY=sua_chave_aqui
AZURE_TRANSLATOR_REGION=sua_regiao
```

Preencha a região conforme a configuração do seu recurso Azure. Em seguida, execute:

```powershell
.\.venv\Scripts\python.exe app.py
```

Acesse **http://127.0.0.1:5000**. O arquivo `.env` é ignorado pelo Git; publique somente `.env.example`.

## Organização do código

| Arquivo | Função |
| --- | --- |
| `app.py` | Validação, rota Flask e integração com o Azure Translator |
| `templates/index.html` | Formulário e exibição do resultado |
| `static/style.css` | Estilos da interface |
| `.env.example` | Modelo das variáveis de ambiente necessárias |

## Equipe

Leonardo Amato Sander Silva · Valentino Amato Sander Silva · João Francisco Polezi · Jaime Brambila

## Referência

[Documentação da API do Azure Translator](https://learn.microsoft.com/pt-br/azure/ai-services/translator/text-translation/how-to/use-rest-api)
