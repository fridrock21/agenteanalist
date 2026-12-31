"""Importação local de arquivos tabulares, sem alterar os originais."""

import argparse
import csv
import zipfile
from pathlib import Path

import pandas as pd
from openpyxl.utils.exceptions import InvalidFileException

from src.config import SAMPLES_DIR

MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_XLSX_EXPANDED_BYTES = 100 * 1024 * 1024
SAMPLE_PATH = SAMPLES_DIR / "vendas.csv"
SUPPORTED_SUFFIXES = {".csv", ".xlsx"}


class IngestionError(ValueError):
    """Erro de validação ou leitura de um arquivo de dados."""


def validate_file(path: str | Path) -> Path:
    """Verifica arquivo local, extensão e tamanho antes de ler."""
    file = Path(path)
    if file.suffix.lower() not in SUPPORTED_SUFFIXES:
        raise IngestionError("Formato não suportado. Use CSV ou XLSX.")
    try:
        if not file.is_file():
            raise IngestionError("Arquivo não encontrado ou não é um arquivo regular.")
        size = file.stat().st_size
    except OSError as exc:
        raise IngestionError("Não foi possível acessar o arquivo.") from exc
    if size == 0:
        raise IngestionError("O arquivo está vazio.")
    if size > MAX_FILE_BYTES:
        raise IngestionError("O arquivo excede o limite de 10 MiB.")
    return file


def _validate_csv_rows(file: Path, sep: str, encoding: str) -> None:
    """Rejeita linhas com quantidade incorreta de campos ou aspas inválidas."""
    if sep not in (",", ";", "\t"):
        raise IngestionError(
            "Use vírgula, ponto e vírgula ou tabulação como separador."
        )
    with file.open(encoding=encoding, newline="") as handle:
        reader = csv.reader(handle, delimiter=sep, strict=True)
        width = None
        for row in reader:
            if not row or (len(row) == 1 and not row[0].strip()):
                continue
            if width is None:
                width = len(row)
            elif len(row) != width:
                raise IngestionError(
                    "CSV contém uma linha com número incorreto de campos."
                )


def _validate_xlsx_archive(file: Path) -> None:
    """Limita o tamanho descompactado de uma planilha antes da leitura."""
    with zipfile.ZipFile(file) as archive:
        if sum(info.file_size for info in archive.infolist()) > MAX_XLSX_EXPANDED_BYTES:
            raise IngestionError("A planilha descompactada excede o limite de 100 MiB.")


def load_data(
    path: str | Path,
    *,
    sep: str = ",",
    encoding: str = "utf-8-sig",
    sheet_name: str | int = 0,
) -> pd.DataFrame:
    """Lê CSV ou uma aba XLSX e retorna um DataFrame não vazio."""
    file = validate_file(path)
    try:
        if file.suffix.lower() == ".csv":
            _validate_csv_rows(file, sep, encoding)
            frame = pd.read_csv(file, sep=sep, encoding=encoding, on_bad_lines="error")
        else:
            if not isinstance(sheet_name, (str, int)):
                raise IngestionError("Selecione uma única aba por nome ou índice.")
            _validate_xlsx_archive(file)
            frame = pd.read_excel(file, engine="openpyxl", sheet_name=sheet_name)
    except IngestionError:
        raise
    except (
        OSError,
        ValueError,
        LookupError,
        csv.Error,
        zipfile.BadZipFile,
        InvalidFileException,
        KeyError,
        TypeError,
        SyntaxError,
        RuntimeError,
    ) as exc:
        raise IngestionError(
            "Não foi possível ler o arquivo. Verifique formato, conteúdo e opções."
        ) from exc
    if frame.empty:
        raise IngestionError("O arquivo não contém registros de dados.")
    return frame


def summarize_data(frame: pd.DataFrame) -> dict:
    """Apresenta dimensões, nomes e tipos inferidos sem modificar os dados."""
    rows, columns = frame.shape
    return {
        "registros": rows,
        "colunas": columns,
        "nomes": list(frame.columns),
        "tipos": [str(dtype) for dtype in frame.dtypes],
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Inspeciona dados CSV ou Excel locais."
    )
    parser.add_argument("path", nargs="?", type=Path, default=SAMPLE_PATH)
    parser.add_argument("--sep", default=",")
    parser.add_argument("--encoding", default="utf-8-sig")
    parser.add_argument(
        "--sheet", default=None, help="Nome da aba Excel (padrão: primeira)."
    )
    args = parser.parse_args()
    try:
        frame = load_data(
            args.path,
            sep=args.sep,
            encoding=args.encoding,
            sheet_name=args.sheet if args.sheet is not None else 0,
        )
    except IngestionError as exc:
        parser.exit(2, f"Erro de importação: {exc}\n")
    print("Primeiras linhas:", frame.head().to_string(index=False), sep="\n")
    print("Últimas linhas:", frame.tail().to_string(index=False), sep="\n")
    for label, value in summarize_data(frame).items():
        print(f"{label}: {value}")


if __name__ == "__main__":
    main()
