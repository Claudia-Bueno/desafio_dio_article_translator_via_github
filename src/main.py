from extractor import extract_article_text
from translator import translate_text

def main():
    print("=== Tradutor de Artigos Técnicos ===")
    
    # Pede a URL do artigo
    url = input("Cole a URL do artigo: ").strip()
    
    # Pede o idioma alvo
    target_language = input("Idioma para tradução (ex: pt, en, es): ").strip() or "pt"
    
    # Extrai o texto do artigo
    article_text = extract_article_text(url)
    if not article_text:
        print("Não foi possível extrair o texto do artigo.")
        return
    
    # Traduz o texto
    translated_text = translate_text(article_text, target_language)
    
    # Mostra o resultado
    print("\n=== Texto Traduzido ===\n")
    print(translated_text)

if __name__ == "__main__":
    main()
