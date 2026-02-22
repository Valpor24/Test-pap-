# Stock Gap Calculator

Scarica i dati storici di un titolo di borsa e calcola il **gap giornaliero**, ovvero la differenza tra l'apertura di un giorno e la chiusura del giorno precedente.

```
Gap = Open(giorno N) - Close(giorno N-1)
```

## Requisiti

- Python 3.8+
- [yfinance](https://github.com/ranaroussi/yfinance)
- [pandas](https://pandas.pydata.org/)

## Installazione

```bash
pip install -r requirements.txt
```

## Utilizzo

```bash
python stock_gap_calculator.py <TICKER> [--days N]
```

### Parametri

| Parametro | Descrizione | Default |
|-----------|-------------|---------|
| `ticker`  | Simbolo del titolo (es. `AAPL`, `MSFT`, `TSLA`) | obbligatorio |
| `--days`  | Numero di giorni storici da analizzare | `120` |

### Esempi

```bash
# Calcola i gap degli ultimi 120 giorni per Apple
python stock_gap_calculator.py AAPL

# Calcola i gap degli ultimi 60 giorni per Tesla
python stock_gap_calculator.py TSLA --days 60
```

## Output

Lo script stampa:

1. **Tabella dei gap giornalieri** con le colonne:
   - `Close_prev` — chiusura del giorno precedente
   - `Open` — apertura del giorno corrente
   - `Gap` — differenza assoluta (valuta)
   - `Gap_%` — differenza percentuale

2. **Statistiche riassuntive**:
   - Gap medio e mediano
   - Gap massimo e minimo
   - Gap medio percentuale
   - Conteggio giorni con gap positivo, negativo e zero

### Esempio di output

```
============================================================
  Gap giornaliero per AAPL
  Gap = Apertura(oggi) - Chiusura(ieri)
============================================================

            Close_prev    Open    Gap   Gap_%
Date
2024-09-03  226.8400  222.5000 -4.3400 -1.9131
2024-09-04  222.7700  220.5700 -2.2000 -0.9876
...

============================================================
  Statistiche riassuntive
============================================================
  Gap medio:    0.1234
  Gap mediano:  0.0800
  Gap max:      5.2100
  Gap min:     -4.3400
  Gap medio %:  0.0542%
  Giorni con gap positivo: 65
  Giorni con gap negativo: 52
  Giorni con gap zero:     0
```
