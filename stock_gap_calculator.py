"""
Stock Gap Calculator

Scarica i dati storici degli ultimi 120 giorni di un ticker di borsa
e calcola il gap tra l'apertura di un giorno e la chiusura del giorno precedente.

Gap = Open(giorno N) - Close(giorno N-1)
"""

import argparse
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def download_data(ticker: str, days: int = 120) -> pd.DataFrame:
    """Scarica i dati storici giornalieri per il ticker specificato."""
    end_date = datetime.today()
    start_date = end_date - timedelta(days=days)
    df = yf.download(ticker, start=start_date, end=end_date, interval="1d")
    if df.empty:
        raise ValueError(f"Nessun dato trovato per il ticker '{ticker}'")
    return df


def calculate_gap(df: pd.DataFrame) -> pd.DataFrame:
    """Calcola il gap: Open(giorno) - Close(giorno precedente)."""
    result = pd.DataFrame(index=df.index)
    result["Close_prev"] = df["Close"].shift(1)
    result["Open"] = df["Open"]
    result["Gap"] = df["Open"] - df["Close"].shift(1)
    result["Gap_%"] = (result["Gap"] / result["Close_prev"]) * 100
    # La prima riga non ha un giorno precedente
    result = result.iloc[1:]
    return result


def main():
    parser = argparse.ArgumentParser(
        description="Calcola il gap giornaliero di un titolo di borsa"
    )
    parser.add_argument("ticker", help="Ticker del titolo (es. AAPL, MSFT, TSLA)")
    parser.add_argument(
        "--days", type=int, default=120, help="Numero di giorni storici (default: 120)"
    )
    args = parser.parse_args()

    print(f"Scaricamento dati per {args.ticker} (ultimi {args.days} giorni)...\n")
    df = download_data(args.ticker, args.days)

    gaps = calculate_gap(df)

    pd.set_option("display.float_format", "{:.4f}".format)
    pd.set_option("display.max_rows", None)

    print(f"{'='*60}")
    print(f"  Gap giornaliero per {args.ticker.upper()}")
    print(f"  Gap = Apertura(oggi) - Chiusura(ieri)")
    print(f"{'='*60}\n")
    print(gaps.to_string())

    print(f"\n{'='*60}")
    print(f"  Statistiche riassuntive")
    print(f"{'='*60}")
    print(f"  Gap medio:    {gaps['Gap'].mean():.4f}")
    print(f"  Gap mediano:  {gaps['Gap'].median():.4f}")
    print(f"  Gap max:      {gaps['Gap'].max():.4f}")
    print(f"  Gap min:      {gaps['Gap'].min():.4f}")
    print(f"  Gap medio %:  {gaps['Gap_%'].mean():.4f}%")
    print(f"  Giorni con gap positivo: {(gaps['Gap'] > 0).sum()}")
    print(f"  Giorni con gap negativo: {(gaps['Gap'] < 0).sum()}")
    print(f"  Giorni con gap zero:     {(gaps['Gap'] == 0).sum()}")


if __name__ == "__main__":
    main()
