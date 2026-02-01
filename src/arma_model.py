import pandas as pd
import itertools
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.stats.diagnostic import acorr_ljungbox


DATA_PATH = "data/processed/sp500_processed.csv"


def find_best_arma(max_p=4, max_q=4):
    df = pd.read_csv(DATA_PATH)
    returns = df["log_return"]

    best_aic = float("inf")
    best_order = None
    best_model = None

    for p, q in itertools.product(range(max_p + 1), range(max_q + 1)):
        if p == 0 and q == 0:
            continue
        try:
            model = ARIMA(returns, order=(p, 0, q))
            result = model.fit()

            if result.aic < best_aic:
                best_aic = result.aic
                best_order = (p, q)
                best_model = result

        except:
            continue

    return best_model, best_order


def diagnostics(model_result):
    resid = model_result.resid

    lb_test = acorr_ljungbox(resid, lags=[10], return_df=True)

    print("\n📊 Diagnostics des résidus")
    print(lb_test)


if __name__ == "__main__":
    model, order = find_best_arma()
    print(f"✅ Meilleur modèle ARMA{order}")
    print(model.summary())

    diagnostics(model)
