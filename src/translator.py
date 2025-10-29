import os
# Comentamos as linhas do Azure para não gerar erro sem credenciais
# from azure.ai.openai import OpenAIClient
# from azure.core.credentials import AzureKeyCredential

def translate_text(text, target_language="pt"):
    """
    Traduz o texto para o idioma alvo.
    Atualmente, a tradução é simulada.
    """
    try:
        # Se tiver Azure, você poderia descomentar estas linhas
        # endpoint = os.getenv("AZURE_ENDPOINT")
        # api_key = os.getenv("API_KEY")
        # deployment_name = os.getenv("DEPLOYMENT_NAME", "gpt-4o-mini")
        # client = OpenAIClient(endpoint, AzureKeyCredential(api_key))
        # prompt = f"Traduza o seguinte texto para {target_language}:\n\n{text}"
        # response = client.chat_completions.create(
        #     deployment_name=deployment_name,
        #     messages=[{"role": "user", "content": prompt}]
        # )
        # return response.choices[0].message.content

        # Simulação de tradução
        return f"[Simulação de tradução para {target_language}]:\n{text[:200]}..."
    
    except Exception as e:
        print(f"Erro na tradução: {e}")
        return ""
