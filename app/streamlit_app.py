import streamlit as st

st.title("📊 Financial Market Analyzer")
st.write("Bienvenue dans mon application data finance ")


import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Financial Market App", layout="wide")

st.title("Analyse du S&P 500")


st.markdown("""
## Objectif de l’application

Cette application a pour objectif d’analyser les dynamiques du marché financier
à partir de l’indice **S&P 500**, en combinant des outils statistiques et économétriques.

Elle permet de :
- Étudier les **rendements logarithmiques**
- Identifier des **régimes de marché** via un modèle de **Markov-Switching**
- Modéliser la dynamique des rendements avec un **modèle ARMA**
- Visualiser les résultats de manière **interactive**

---

## Intérêt économique

L’identification de régimes de marché permet de :
- Détecter des périodes de **faible / forte volatilité**
- Mieux comprendre les phases de **stress financier**
- Aider à la prise de décision en finance et en gestion des risques

---
""")


# Chemin vers tes données générées par src/data_processing.py
DATA_PATH = "data/raw/sp500_raw.csv"

if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
    df['date'] = pd.to_datetime(df['date'])
    
    st.write("### Aperçu des dernières données")
    st.dataframe(df.tail(10))
    
else:
    st.error(f"Fichier {DATA_PATH} non trouvé. Lance d'abord 'python src/data_processing.py'")


import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Financial Market App", layout="wide")
st.title("Analyse du S&P 500")

# ================================
# Chargement des données finales
# ================================
DATA_PATH = "data/processed/sp500_with_regime.csv"

df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])
df["regime"] = df["regime"].astype(str)


# ================================
# Régimes de marché
# ================================
st.write("### Régimes de marché (Markov-Switching)")

chart = (
    alt.Chart(df)
    .mark_circle(size=20)
    .encode(
        x="date:T",
        y="log_return:Q",
        color=alt.Color(
            "regime:N",
            legend=alt.Legend(title="Régime"),
            scale=alt.Scale(range=["#1f77b4", "#d62728"])
        ),
        tooltip=["date", "log_return", "regime"]
    )
    .interactive()
)



from statsmodels.tsa.arima.model import ARIMA
tab1, tab2, tab3 = st.tabs(
    ["📈 Vue générale", "🔁 Régimes de marché", "📉 ARMA & Prévisions"]
)
#Onglet vu général
with tab1:
    st.write("### Évolution du S&P 500")
    st.line_chart(df, x="date", y="price")

    st.write("### Rendements logarithmiques")
    st.line_chart(df, x="date", y="log_return")

    col1, col2 = st.columns(2)
    col1.metric("Moyenne", f"{df['log_return'].mean():.5f}")
    col2.metric("Volatilité", f"{df['log_return'].std():.5f}")
#Onglet markov_Switching
with tab2:
    st.write("### Tableau des rendements et régimes de marché")

    st.dataframe(
        df[["date", "log_return", "regime"]]
        .sort_values("date", ascending=False)
        .head(20)
    )

    st.write("### Répartition des régimes sur toute la période")
    st.write(df["regime"].value_counts())

    st.write("### Régimes de marché (Markov-Switching)")
    st.altair_chart(chart, use_container_width=True)



#ONGLET 3 — ARMA & Prévision
#On refait l’ARMA directement dans Streamlit (simple et propre)

with tab3:
    st.write("### Modèle ARMA(3,2)")

    returns = df["log_return"]

    model = ARIMA(returns, order=(3, 0, 2))
    result = model.fit()

    st.text(result.summary())

    # Prévision
    st.write("### Prévision des rendements (30 jours)")

    forecast = result.forecast(steps=30)

    forecast_df = pd.DataFrame({
        "date": pd.date_range(
            start=df["date"].iloc[-1],
            periods=30,
            freq="B"
        ),
        "forecast": forecast
    })

    st.line_chart(forecast_df, x="date", y="forecast")

