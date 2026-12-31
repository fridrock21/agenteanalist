"""Testes locais do módulo de ingestão."""

import zipfile

import pandas as pd
import pytest

from src import ingestion
from src.ingestion import IngestionError, load_data, summarize_data, validate_file


def test_sample_csv():
    frame = load_data(ingestion.SAMPLE_PATH)
    assert frame.shape == (8, 5)
    assert frame.head().iloc[0]["id"] == 1
    assert frame.tail().iloc[-1]["id"] == 8
    assert frame.iloc[3]["produto"] == "Lápis"
    summary = summarize_data(frame)
    assert summary["registros"] == 8
    assert summary["colunas"] == 5
    assert summary["nomes"] == ["id", "data", "produto", "quantidade", "valor_unitario"]
    assert "int" in summary["tipos"][0]
    assert "float" in summary["tipos"][-1]


def test_csv_semicolon_and_bom(tmp_path):
    file = tmp_path / "vendas.CSV"
    file.write_text("produto;quantidade\nLápis;2\n", encoding="utf-8-sig")
    assert load_data(file, sep=";").iloc[0].to_dict() == {
        "produto": "Lápis",
        "quantidade": 2,
    }


def test_csv_explicit_encoding(tmp_path):
    file = tmp_path / "vendas.csv"
    file.write_text("produto,quantidade\nLápis,2\n", encoding="latin-1")
    assert load_data(file, encoding="latin-1").iloc[0]["produto"] == "Lápis"
    with pytest.raises(IngestionError):
        load_data(file)


def test_csv_quoted_fields(tmp_path):
    file = tmp_path / "quoted.csv"
    file.write_text('nome,valor\n"Lápis, azul",2\n', encoding="utf-8")
    assert load_data(file).iloc[0]["nome"] == "Lápis, azul"


def test_excel(tmp_path):
    file = tmp_path / "vendas.xlsx"
    expected = pd.DataFrame({"produto": ["Lápis", "Caneta"], "quantidade": [2, 3]})
    with pd.ExcelWriter(file, engine="openpyxl") as writer:
        expected.to_excel(writer, sheet_name="Vendas", index=False)
        expected.iloc[:1].to_excel(writer, sheet_name="Resumo", index=False)
    pd.testing.assert_frame_equal(load_data(file), expected)
    pd.testing.assert_frame_equal(
        load_data(file, sheet_name="Resumo"), expected.iloc[:1]
    )
    with pytest.raises(IngestionError):
        load_data(file, sheet_name="inexistente")


@pytest.mark.parametrize(
    "contents", ["", "a,b\n", "a,b\n1,2,3\n", "a,b\n1\n", 'a,b\n"1,2\n']
)
def test_invalid_csv(tmp_path, contents):
    file = tmp_path / "invalid.csv"
    file.write_text(contents, encoding="utf-8")
    with pytest.raises(IngestionError):
        load_data(file)


def test_missing_or_invalid_extension(tmp_path):
    with pytest.raises(IngestionError, match="não encontrado"):
        load_data(tmp_path / "missing.csv")
    file = tmp_path / "invalid.txt"
    file.write_text("a,b\n1,2\n", encoding="utf-8")
    with pytest.raises(IngestionError, match="Formato"):
        load_data(file)
    directory = tmp_path / "folder.csv"
    directory.mkdir()
    with pytest.raises(IngestionError):
        validate_file(directory)


def test_size_limit(tmp_path, monkeypatch):
    file = tmp_path / "large.csv"
    file.write_text("a,b\n1,2\n", encoding="utf-8")
    monkeypatch.setattr(ingestion, "MAX_FILE_BYTES", 3)
    with pytest.raises(IngestionError, match="limite"):
        load_data(file)


def test_invalid_excel(tmp_path):
    file = tmp_path / "bad.xlsx"
    file.write_bytes(b"not a spreadsheet")
    with pytest.raises(IngestionError):
        load_data(file)


def test_excel_expansion_limit(tmp_path, monkeypatch):
    file = tmp_path / "large.xlsx"
    with zipfile.ZipFile(file, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("test.xml", "x" * 1000)
    monkeypatch.setattr(ingestion, "MAX_XLSX_EXPANDED_BYTES", 100)
    with pytest.raises(IngestionError, match="descompactada"):
        load_data(file)


def test_preserves_original(tmp_path):
    file = tmp_path / "original.csv"
    contents = b"a,b\n1,2\n1,2\n3,\n"
    file.write_bytes(contents)
    frame = load_data(file)
    assert len(frame) == 3 and frame.duplicated().sum() == 1
    assert frame.isna().sum().sum() == 1
    assert file.read_bytes() == contents
