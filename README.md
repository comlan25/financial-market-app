# Financial Market App – Analyse des marchés financiers

## Objectif du projet

Ce projet a pour objectif d’analyser les dynamiques du marché financier à travers l’étude de l’indice **S&P 500**, en combinant :

* Analyse statistique des rendements
* Modélisation des régimes de marché (Markov-Switching)
* Modélisation ARMA des rendements
* Visualisation interactive via **Streamlit**
* Conteneurisation de l’application avec **Docker**

Le projet s’inscrit dans un cadre académique d’économie / finance quantitative.

---

## Structure du projet

```
financial-market-app/
├── app/
│   └── streamlit_app.py
├── src/
│   ├── market_data.py
│   ├── data_processing.py
│   ├── markov_switching.py
│   └── arma_model.py
├── data/
│   ├── raw/
│   └── processed/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .dockerignore
```

---

##  Données

* Source : **Yahoo Finance** via la librairie `yfinance`
* Indice étudié : **S&P 500 (^GSPC)**
* Période : 2015 – 2024

Les rendements logarithmiques sont calculés à partir des prix de clôture.

---

## Méthodologies

### 1Rendements logarithmiques

Les rendements sont calculés selon la formule :

[ r_t = \ln\left(\frac{P_t}{P_{t-1}}\right) ]

Des statistiques descriptives (moyenne, volatilité) sont affichées dans l’application.

---

### Markov-Switching (Régimes de marché)

Un modèle **Markov-Switching à deux régimes** est estimé sur les rendements :

* Régime 0 : faible volatilité
* Régime 1 : forte volatilité

Le modèle estime :

* Les probabilités lissées d’appartenance à chaque régime
* Le régime dominant à chaque date

Les régimes sont visualisés dans Streamlit via un nuage de points coloré.

---

### Modèle ARMA

Un modèle **ARMA(p, q)** est estimé sur les rendements logarithmiques.

* Sélection du meilleur modèle par critère AIC
* Analyse des coefficients
* Diagnostics des résidus (Ljung-Box)

Un warning de convergence peut apparaître, ce qui est courant pour des séries financières volatiles.

---

## 🖥️ Application Streamlit

L’application permet de :

* Visualiser les prix du S&P 500
* Analyser les rendements
* Afficher les statistiques clés
* Visualiser les régimes de marché

L’interface est interactive et accessible via navigateur.

---

## 🐳 Docker

L’application est entièrement conteneurisée.

### Construction de l’image

```bash
docker build -t financial-market-app .
```

### Lancement du conteneur

```bash
docker run -p 8501:8501 financial-market-app
```

Puis ouvrir :

👉 [http://localhost:8501](http://localhost:8501)

---

## ⚙️ Dépendances principales

* Python 3.12
* pandas
* numpy
* yfinance
* statsmodels
* streamlit
* altair
* Docker

---
## 🛠️ Technologies utilisées


## 📌 Conclusion

Ce projet met en œuvre des outils de finance quantitative et de data science afin d’analyser les dynamiques du marché boursier. Il combine rigueur économétrique, visualisation interactive et bonnes pratiques de déploiement.

---

## 👤 Auteur

Projet réalisé par **Cybelle** dans un cadre personnel pour Analyse des données / Finance.
