from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

# Localizar o arquivo de instruções
base_dir = Path(__file__).resolve().parent
arquivo = base_dir / "prompts" / "analyst.md"

# Ler as instruções
instrucoes = arquivo.read_text(encoding="utf-8")

# Criar o template do prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", instrucoes),
    ("human", "{pergunta}")
])

# Inserir uma pergunta
mensagens = prompt.format_messages(
    pergunta="Qual foi o faturamento total das vendas?"
)

# Exibir as mensagens
for mensagem in mensagens:
    print("=" * 60)
    print(mensagem.type.upper())
    print("=" * 60)
    print(mensagem.content)