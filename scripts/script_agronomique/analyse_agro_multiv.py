
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# Sélection des variables agronomiques et environnementales pertinentes
features = ["age_verger", "densite_plt", "ombrage_score", "pluie_mm", 
            "humid_pct", "temp_C", "ph", "alt", "dist_foret"]

X = df[features].dropna()

# Standardisation
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA
pca = PCA(n_components=2)
principal_components = pca.fit_transform(X_scaled)

# Créer un DataFrame avec les composantes principales
pca_df = pd.DataFrame(data=principal_components, columns=["PC1", "PC2"])
pca_df["variete"] = df.loc[X.index, "variete"]
pca_df["ombrage_sys"] = df.loc[X.index, "ombrage_sys"]

# Sauvegarder les valeurs PCA
pca_df.to_csv(os.path.join(output_dir, "pca_resultats.csv"), index=False)

# Variance expliquée
explained_var = pca.explained_variance_ratio_
pd.DataFrame({"Composante": ["PC1", "PC2"], "Variance_expliquee": explained_var}).to_csv(
    os.path.join(output_dir, "pca_variance.csv"), index=False
)

# Visualisation PCA par variété
plt.figure(figsize=(10,8))
sns.scatterplot(x="PC1", y="PC2", hue="variete", data=pca_df, alpha=0.7)
plt.title("Analyse en Composantes Principales (PCA) - par variété")
plt.savefig(os.path.join(output_dir, "pca_variete.png"))
plt.close()

# Visualisation PCA par type d’ombrage
plt.figure(figsize=(10,8))
sns.scatterplot(x="PC1", y="PC2", hue="ombrage_sys", data=pca_df, alpha=0.7)
plt.title("Analyse en Composantes Principales (PCA) - par type d’ombrage")
plt.savefig(os.path.join(output_dir, "pca_ombrage.png"))
plt.close()

print("\n✅ Analyse multivariée (PCA) terminée. Résultats sauvegardés dans le dossier 'outputs'.")
