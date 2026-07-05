
# Importation des librairies
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns
from shapely.geometry import Point

# 1. Charger le fichier CSV
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_pourriture_brune_swollen_shoot-6.csv")

# 2. Aperçu des données
print("Aperçu des données :")
print(df.head())
print("\nInfos générales :")
print(df.info())
print("\nStatistiques descriptives :")
print(df.describe(include="all"))

# 3. Vérification des valeurs manquantes
print("\nValeurs manquantes :")
print(df.isnull().sum())

# 4. Visualisation des distributions pour les colonnes numériques
for col in df.select_dtypes(include="number").columns:
    plt.figure(figsize=(6,4))
    sns.histplot(df[col], kde=True)
    plt.title(f"Distribution de {col}")
    plt.show()

# 5. Corrélations entre variables numériques uniquement
numeric_df = df.select_dtypes(include="number")
if not numeric_df.empty:
    plt.figure(figsize=(10,8))
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
    plt.title("Matrice de corrélation (colonnes numériques)")
    plt.show()
else:
    print("Aucune colonne numérique disponible pour la corrélation.")

# 6. Conversion en GeoDataFrame si latitude/longitude présentes
if "latitude" in df.columns and "longitude" in df.columns:
    df["geometry"] = df.apply(lambda row: Point(row["longitude"], row["latitude"]), axis=1)
    gdf = gpd.GeoDataFrame(df, geometry="geometry", crs="EPSG:4326")

    # Visualisation simple des points
    gdf.plot(figsize=(8,6), color="green", markersize=10)
    plt.title("Localisation des points cacao")
    plt.show()

    # Exemple : colorer selon une variable (si disponible)
    if "infection_rate" in gdf.columns:
        gdf.plot(column="infection_rate", cmap="OrRd", legend=True, figsize=(8,6))
        plt.title("Carte des taux d'infection")
        plt.show()
