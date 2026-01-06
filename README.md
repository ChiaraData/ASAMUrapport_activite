# 🏆 Rapport d'Activité Interactif – AS Aix-Marseille Université

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-%23FF4B4B.svg)
![Plotly](https://img.shields.io/badge/plotly-%233F4F75.svg)

## 📝 Présentation du projet
Dans le cadre de mon engagement au sein de l'**Association Sportive d'Aix-Marseille Université (AS AMU)**, j'ai conçu un tableau de bord interactif destiné à piloter le développement des partenariats stratégiques de l'association (Janvier 2026).

L'outil transforme les registres de licenciés bruts en indicateurs visuels clairs, permettant une analyse fine de la base des adhérents pour valoriser l'impact de l'AS auprès des partenaires institutionnels et privés.

## 🚀 Fonctionnalités
* **Vue Globale** : Indicateur du nombre total de licenciés sur l'ensemble du réseau AS AMU.
* **Filtres par Section** : Analyse dynamique par antenne (Aix ALLSH, Droit, Marseille Luminy, Santé Timone, Étoile, etc.).
* **Démographie et Mixité** : Calcul automatique de la répartition Hommes/Femmes avec visualisation par camembert intégré.
* **Analyse Sportive** : Classement des disciplines les plus pratiquées au sein de chaque section.
* **Suivi Administratif** : Visualisation de l'état des dossiers (paiements et licences validées) et taux de nouveaux adhérents (fidélisation).

## 🛠️ Stack Technique
* **Langage** : Python
* **Interface** : [Streamlit](https://streamlit.io/)
* **Traitement de données** : Pandas
* **Visualisation** : Plotly Express (Graphiques interactifs)

## 📁 Structure du projet

```text
.
├── app.py              # Code principal de l'application Streamlit
├── data/               # Dossier de données (exclu du dépôt distant)
│   └── adherents2425_clean.csv
├── .gitignore          # Fichier de protection des données sensibles
├── requirements.txt    # Dépendances du projet
└── README.md           # Documentation
```

## ⚙️ Installation et Lancement local

### Cloner le projet

git clone [https://github.com/votre-utilisateur/as-amu-report.git](https://github.com/votre-utilisateur/as-amu-report.git)
cd as-amu-report

### installer les dépendances: 
pip install -r requirements.txt

### Lancer l'application
streamlit run app.py

## 🔒 Confidentialité & RGPD
Important : Par mesure de sécurité et de conformité RGPD, les fichiers CSV contenant les données réelles des licenciés sont listés dans le fichier .gitignore et ne sont jamais poussés sur les serveurs publics de GitHub.

Projet réalisé par Chiara Masi en Janvier 2026
