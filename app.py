import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from flask import Flask, render_template, request

# Carrega a chave que foi salva no arquivo .env.
load_dotenv(Path(__file__).with_name('.env'))

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 32_000


IDIOMAS = {
    'en': 'Inglês',
    'es': 'Espanhol',
    'pt': 'Português',
    'zh-Hans': 'Chinês mandarim (simplificado)',
    'hi': 'Hindi',
    'fr': 'Francês',
}


@app.route('/', methods=['GET', 'POST'])
def inicio():
    texto = ''
    idioma = 'en'
    traducao = ''
    erro = ''

    if request.method == 'POST':
        # Pega o que a pessoa preencheu no formulário.
        texto = request.form.get('texto', '').strip()
        idioma = request.form.get('idioma', 'en')
        chave = os.getenv('AZURE_TRANSLATOR_KEY', '').strip()
        regiao = os.getenv('AZURE_TRANSLATOR_REGION', '').strip()

        if not texto:
            erro = 'Digite um texto para traduzir.'
        elif len(texto) > 2000:
            erro = 'Use um texto com até 2.000 caracteres.'
        elif idioma not in IDIOMAS:
            erro = 'Escolha um dos idiomas da lista.'
        elif not chave:
            erro = 'Falta configurar a conexão com o Azure. Veja o arquivo README.md.'
        else:
            cabecalhos = {'Ocp-Apim-Subscription-Key': chave}
            if regiao:
                cabecalhos['Ocp-Apim-Subscription-Region'] = regiao

            try:
                # Envia o texto e o idioma de destino para o Azure.
                resposta = requests.post(
                    'https://api.cognitive.microsofttranslator.com/translate',
                    params={'api-version': '3.0', 'to': idioma},
                    headers=cabecalhos,
                    json=[{'Text': texto}],
                    timeout=15,
                )

                if resposta.status_code in (401, 403):
                    erro = 'Confira a chave e a região do Azure no arquivo .env.'
                elif resposta.status_code == 429:
                    erro = 'O Azure atingiu o limite de uso. Tente novamente mais tarde.'
                else:
                    resposta.raise_for_status()
                    dados = resposta.json()
                    traducao = dados[0]['translations'][0]['text']
                    if not isinstance(traducao, str) or not traducao:
                        raise ValueError('Tradução ausente')
            except (ValueError, KeyError, IndexError, TypeError):
                traducao = ''
                erro = 'Não consegui ler a resposta do Azure. Tente novamente.'
            except requests.RequestException:
                erro = 'Não consegui conectar ao serviço de tradução. Confira a internet e tente de novo.'

    # Abre a página com o texto, a tradução ou a mensagem de erro.
    return render_template(
        'index.html',
        texto=texto,
        idioma=idioma,
        idiomas=IDIOMAS,
        traducao=traducao,
        erro=erro,
    )


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
