import pandas as pd
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression


def fit_markov_switching(
    data_path: str = "data/processed/sp500_processed.csv"
):
    """
    Estime un modèle Markov-Switching à 2 régimes
    sur les rendements logarithmiques du S&P 500.
    """
    df = pd.read_csv(data_path)
    returns = df["log_return"]

    model = MarkovRegression(
        returns,
        k_regimes=2,
        trend="c",          # constante
        switching_variance=True
    )

    result = model.fit()
    return result, df


if __name__ == "__main__":
    result, _ = fit_markov_switching()
    print(result.summary())


import pandas as pd
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression


import pandas as pd
from statsmodels.tsa.regime_switching.markov_regression import MarkovRegression


def fit_markov_switching(
    data_path: str = "data/processed/sp500_processed.csv"
) -> pd.DataFrame:
    """
    Estime un modèle Markov-Switching à 2 régimes
    et ajoute les probabilités et le régime dominant au DataFrame.
    """
    df = pd.read_csv(data_path)
    returns = df["log_return"]

    model = MarkovRegression(
        returns,
        k_regimes=2,
        trend="c",
        switching_variance=True
    )

    result = model.fit()

    probs = result.smoothed_marginal_probabilities

    df["prob_regime_0"] = probs[0]
    df["prob_regime_1"] = probs[1]

    df["regime"] = probs.idxmax(axis=1).astype(int)

    df.to_csv("data/processed/sp500_with_regime.csv", index=False)

    print("✅ Fichier sauvegardé : data/processed/sp500_with_regime.csv")
    print(result.summary())

    return df


if __name__ == "__main__":
    df = fit_markov_switching()
    print(df[["date", "log_return", "regime"]].head())
