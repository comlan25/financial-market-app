import os
from market_data import download_sp500
import pandas as pd

def save_market_data(path: str) -> None: # Ajout du type hint -> None
    """
    Récupère les données et les sauvegarde dans un fichier CSV.
    """
    # Créer le dossier s'il n'existe pas
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    df = download_sp500()
    df.to_csv(path, index=False)
    print(f"✅ Données sauvegardées avec succès dans : {path}")

if __name__ == "__main__":
    # Utilisation du chemin suggéré dans le PDF 
    save_market_data("data/raw/sp500_raw.csv")


import pandas as pd
import numpy as np
from market_data import download_sp500


def compute_log_returns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_values("date").copy()
    df["log_return"] = np.log(df["price"] / df["price"].shift(1))
    return df.dropna()


def save_market_data():
    df = download_sp500()
    df = compute_log_returns(df)
    df.to_csv("data/processed/sp500_processed.csv", index=False)
    print("Données avec rendements sauvegardées")


if __name__ == "__main__":
    save_market_data()

DATA_PATH = "data/processed/sp500_processed.csv"

st.write("### Rendements logarithmiques")

st.line_chart(data=df, x="date", y="log_return")

st.write("### Statistiques des rendements")

st.metric("Moyenne", f"{df['log_return'].mean():.5f}")
st.metric("Volatilité", f"{df['log_return'].std():.5f}")


