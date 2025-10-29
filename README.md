# Desafio DIO: Tradutor de Artigos Técnicos

Projeto desenvolvido para o desafio Tradutor de Artigos Técnicos com Azure AI da DIO.

Este projeto permite extrair textos de artigos online e traduzi-los automaticamente.  
A tradução é atualmente **simulada**, mas o projeto está pronto para usar **Azure OpenAI** caso você tenha credenciais.

## Estrutura

- `src/`
  - `extractor.py` : extrai texto de artigos via URL
  - `translator.py` : traduz o texto (simulação)
  - `main.py` : roda o programa
- `config/settings.py` : arquivo de configuração do projeto
- `requirements.txt` : dependências necessárias
- `.env.example` : exemplo de credenciais Azure

## Como executar

1. Instale as dependências:
```bash
pip install -r requirements.txt

Rode o programa:

python src/main.py

Cole a URL do artigo e escolha o idioma da tradução.

Exemplo de execução
URL do artigo: https://www.example.com/artigo-tecnico
Idioma da tradução: pt


Saída simulada:

[Simulação de tradução para pt]:
Este é o texto extraído do artigo... (primeiros 200 caracteres)


A tradução é simulada, mas o projeto está pronto para usar Azure OpenAI se você tiver credenciais.
Isso permite que você teste o fluxo completo do programa mesmo sem chave Azure.

Observações

O projeto é modular e pode ser facilmente expandido para suportar APIs de tradução reais.

Caso queira usar Azure OpenAI, basta preencher o .env com suas credenciais e descomentar o código correspondente no translator.py.
