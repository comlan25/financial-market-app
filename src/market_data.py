

import yfinance as yf
import pandas as pd


def download_sp500(
    start: str = "2015-01-01",
    end: str = "2024-01-01"
) -> pd.DataFrame:
    """
    Télécharge les données historiques du S&P 500 depuis Yahoo Finance.
    """
    sp500 = yf.download("^GSPC", start=start, end=end)
    sp500 = sp500.reset_index()
    sp500 = sp500[["Date", "Close"]]
    sp500.columns = ["date", "price"]
    return sp500

# --- C'EST CETTE PARTIE QU'IL TE MANQUE ---
if __name__ == "__main__":
    df = download_sp500()
    print("Aperçu des données téléchargées :")
    print(df.head()) # Affiche les 5 premières lignes


