import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Carregar credenciais
load_dotenv()

# Validar chave de API
if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("Chave de API não encontrada")

# Identificar diretório do projeto
base_dir = Path(__file__).resolve().parent

# Localizar prompt especializado
arquivo = base_dir / "prompts" / "analyst.md"

# Ler instruções do agente
instrucoes = arquivo.read_text(encoding="utf-8")

# Configurar modelo Gemini
modelo = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)
# Estruturar o prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", instrucoes),
    ("human", "{pergunta}")
])

# Conectar prompt ao modelo
chain = prompt | modelo

# Inicializar assistente
print("=" * 60)
print("AI DATA ANALYST")
print("=" * 60)

# Receber pergunta
pergunta = input("Digite sua pergunta: ")

# Processar pergunta
resposta = chain.invoke({
    "pergunta": pergunta
})

# Exibir resposta
print("=" * 60)
print("RESPOSTA DO ANALISTA")
print("=" * 60)

print(resposta.text)