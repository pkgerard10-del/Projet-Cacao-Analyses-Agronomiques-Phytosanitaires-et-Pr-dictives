

# Projet Cacao - Analyses Agronomiques, Phytosanitaires et Prédictives

##  Description

Ce projet vise à analyser les données agronomiques, phytosanitaires, climatiques et environnementales des plantations de cacao en Côte d’Ivoire.  
Il combine des **analyses statistiques**, des **modèles prédictifs (Machine Learning)**, des **analyses spatiales et temporelles**, ainsi que des **visualisations interactives**.

---

##  Structure du projet
_data
-scripts
outputs
README


---

##  Scripts disponibles

### Nettoyage

- `nettoyage.py` : supprime doublons, harmonise colonnes, génère `cacao_clean.csv`.

### Analyses agronomiques

- `analyse_agro_rendement.py` : rendements et pertes.
- `analyse_agro_variete.py` : comparaison par variété.
- `analyse_agro_ombrage.py` : impact des systèmes d’ombrage.
- `analyse_agro_phyto.py` : pratiques phytosanitaires, fourmis, ravageurs.

### Analyses statistiques et multivariées

- `analyse_agro_statistique.py` : corrélations, ANOVA, modèles prédictifs.
- `analyse_agro_multiv.py` : ACP (Analyse en Composantes Principales).
- `acp.py` : cercle des corrélations.

### Analyses avancées

- `analyse_agro_avancée.py` : clustering K-means, feature importance, analyse temporelle, camemberts.
- `analyse_spatiale.py` : cartographie des plantations, rendements, maladies, risques.
- `analyse_climat_env.py` : climat (pluie, humidité, température) et environnement (altitude, forêt, pH).
- `analyse_predictive.py` : modèles prédictifs (Régression, Random Forest, XGBoost).

---

##  Résultats

Tous les résultats sont sauvegardés dans le dossier `outputs/` :
- **CSV** : statistiques agronomiques, importance des variables, résultats de clustering, modèles prédictifs.
- **PNG** : graphiques de rendements, maladies, ACP, cercle des corrélations, cartes spatiales, camemberts.
- **Modèles** : performances (MSE, R²) des modèles de prédiction.

---

##  Prochaines étapes

- Développer un **tableau de bord interactif** (Power BI).
- Intégrer une **analyse temporelle avancée** (séries chronologiques).
- Ajouter une **carte interactive Folium** pour explorer les plantations.

---

##  Auteur

Projet développé pour l’analyse agronomique et phytosanitaire des plantations de cacao en Côte d’Ivoire.  
