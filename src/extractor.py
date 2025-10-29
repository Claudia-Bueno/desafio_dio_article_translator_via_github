import requests
from bs4 import BeautifulSoup

def extract_article_text(url):
    """
    Recebe a URL de um artigo e retorna o texto limpo.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Garante que a requisição deu certo
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Extrai texto dos parágrafos
        paragraphs = soup.find_all("p")
        text = "\n\n".join([p.get_text() for p in paragraphs])
        return text
    except requests.RequestException as e:
        print(f"Erro ao acessar a URL: {e}")
        return ""
