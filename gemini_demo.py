import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Carregar variáveis de ambiente
load_dotenv()

# Verificar chave de API
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("Chave de API não encontrada")

# Configurar modelo de linguagem
modelo = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
    )

# Criar pergunta
pergunta = "Explique em português o que é análise de dados."

# Enviar pergunta ao modelo
resposta = modelo.invoke(pergunta)

# Exibir resposta
print("=" * 60)
print("RESPOSTA DO GEMINI")
print("=" * 60)
print(resposta.text)