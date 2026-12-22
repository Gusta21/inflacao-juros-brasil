"""Coleta de séries temporais da API pública do Banco Central (SGS).

Uso:
    python src/coleta.py

Gera:
    data/raw/<nome>.csv          uma série por arquivo, como veio da API
    data/processed/macro.csv     todas as séries juntas, mensais e limpas
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parents[1]
RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"

URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

# Códigos do SGS: https://www3.bcb.gov.br/sgspub
SERIES = {
    "ipca_mensal": 433,      # IPCA - variação mensal (%)
    "selic_anual": 4189,     # Selic acumulada no mês, anualizada (% a.a.)
    "dolar_medio": 3698,     # Dólar comercial (venda) - média mensal (R$)
    "desemprego": 24369,     # Taxa de desocupação - PNAD Contínua (%)
}

INICIO = 2003


def baixar_serie(codigo: int, inicio: int = INICIO) -> pd.DataFrame:
    """Baixa uma série do SGS em blocos de 10 anos (limite da API)."""
    partes = []
    hoje = date.today()
    for ano in range(inicio, hoje.year + 1, 10):
        fim = min(ano + 9, hoje.year)
        params = {
            "formato": "json",
            "dataInicial": f"01/01/{ano}",
            "dataFinal": f"31/12/{fim}",
        }
        resp = requests.get(URL.format(codigo=codigo), params=params, timeout=60)
        resp.raise_for_status()
        partes.append(pd.DataFrame(resp.json()))
    return pd.concat(partes, ignore_index=True)


def limpar(df: pd.DataFrame, nome: str) -> pd.Series:
    """Converte datas e valores e devolve uma série mensal indexada pela data."""
    df = df.copy()
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    serie = (
        df.drop_duplicates("data")
        .set_index("data")["valor"]
        .resample("MS")
        .mean()
        .rename(nome)
    )
    return serie


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)

    series = []
    for nome, codigo in SERIES.items():
        print(f"Baixando {nome} (SGS {codigo})...")
        bruto = baixar_serie(codigo)
        bruto.to_csv(RAW / f"{nome}.csv", index=False)
        series.append(limpar(bruto, nome))

    macro = pd.concat(series, axis=1)
    macro.index.name = "data"
    macro.to_csv(PROCESSED / "macro.csv")
    print(f"OK: {len(macro)} meses, de {macro.index.min():%m/%Y} a {macro.index.max():%m/%Y}")


if __name__ == "__main__":
    main()
