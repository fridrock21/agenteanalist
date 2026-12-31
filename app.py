from src.config import (
    AUTHOR,
    BASE_DIR,
    DATA_DIR,
    DATABASE_PATH,
    PROJECT_NAME,
    VERSION,
)


def main():
    print("=" * 50)
    print(f"Projeto: {PROJECT_NAME}")
    print(f"Versão: {VERSION}")
    print(f"Autor: {AUTHOR}")
    print("=" * 50)

    print("Configurações do ambiente:")
    print(f"Diretório principal: {BASE_DIR}")
    print(f"Diretório de dados: {DATA_DIR}")
    print(f"Banco de dados: {DATABASE_PATH}")

    print("=" * 50)
    print("Configurações carregadas com sucesso!")


if __name__ == "__main__":
    main()