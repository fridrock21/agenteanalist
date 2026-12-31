"""Verificações locais do ambiente de desenvolvimento (sem chamadas a APIs)."""

from importlib import import_module
from pathlib import Path

import pandas as pd
import pytest
from sqlalchemy import create_engine, text


@pytest.mark.parametrize(
    "module",
    [
        "pandas", "numpy", "openpyxl", "sqlalchemy", "plotly", "streamlit",
        "langchain", "langchain_google_genai", "dotenv", "pydantic", "jupyterlab",
    ],
)
def test_dependency_import(module):
    assert import_module(module) is not None


def test_pandas_sqlite():
    engine = create_engine("sqlite:///:memory:")
    try:
        with engine.begin() as connection:
            pd.DataFrame({"valor": [100, 125]}).to_sql(
                "vendas", connection, index=False
            )
            assert connection.execute(
                text("SELECT SUM(valor) FROM vendas")
            ).scalar_one() == 225
    finally:
        engine.dispose()


def test_analyst_prompt():
    prompt = (Path(__file__).resolve().parents[1] / "prompts" / "analyst.md").read_text(
        encoding="utf-8"
    )
    assert "Limitações da análise" in prompt
    assert "Não afirmar relações de causa e efeito sem evidências" in prompt
