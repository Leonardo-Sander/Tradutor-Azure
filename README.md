# Tradutor de textos com Azure

Aplicação web em Flask que traduz textos para inglês, espanhol, português, chinês simplificado, hindi e francês com a API do Azure Translator. O idioma de origem é detectado automaticamente pelo serviço.

Projeto da disciplina de Computação em Nuvem da Fatec Taquaritinga.

## Tecnologias

- Python e Flask para a aplicação web
- Requests para chamar a API REST do Azure Translator
- HTML e CSS para a interface
- python-dotenv para carregar a configuração local

## Como executar

Requer Python 3.10 ou mais recente e uma chave válida do Azure Translator.

1. Crie e ative um ambiente virtual:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copie `.env.example` para `.env` e preencha sua chave. Informe também a região quando ela for exigida pelo recurso do Azure:

   ```text
   AZURE_TRANSLATOR_KEY=sua_chave_aqui
   AZURE_TRANSLATOR_REGION=sua_regiao
   ```

4. Execute `python app.py` e abra <http://127.0.0.1:5000>.

O arquivo `.env` contém credenciais locais e não deve ser enviado ao GitHub.

## Funcionamento

O formulário envia o texto e o idioma escolhido ao servidor Flask. O servidor valida a entrada, chama a API de tradução e mostra o resultado ou uma mensagem de erro. O texto é limitado a 2.000 caracteres na interface e no servidor.

## Estrutura

- `app.py`: rotas, validação e chamada ao Azure Translator
- `templates/index.html`: página e formulário
- `static/style.css`: estilos da página
- `.env.example`: nomes das variáveis de ambiente necessárias

## Integrantes

- Leonardo Amato Sander Silva
- Valentino Amato Sander Silva
- João Francisco Polezi
- Jaime Brambila

## Referências

- [Azure Translator REST API](https://learn.microsoft.com/pt-br/azure/ai-services/translator/text-translation/how-to/use-rest-api)
- [Flask Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/)
