
import pandas as pd
import matplotlib.pyplot as plt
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

X = df[features].apply(pd.to_numeric, errors="coerce").dropna()

# Standardisation
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA
pca = PCA(n_components=2)
principal_components = pca.fit_transform(X_scaled)

# Cercle des corrélations
components = pca.components_
explained_var = pca.explained_variance_ratio_

plt.figure(figsize=(8,8))
plt.axhline(0, color='grey', lw=1)
plt.axvline(0, color='grey', lw=1)

for i, feature in enumerate(features):
    plt.arrow(0, 0, components[0, i], components[1, i],
              head_width=0.05, head_length=0.05, fc='red', ec='red')
    plt.text(components[0, i]*1.1, components[1, i]*1.1, feature, color='blue', ha='center', va='center')

# Cercle unité
circle = plt.Circle((0,0), 1, color='black', fill=False)
plt.gca().add_artist(circle)

plt.xlabel("PC1 (%.2f%%)" % (explained_var[0]*100))
plt.ylabel("PC2 (%.2f%%)" % (explained_var[1]*100))
plt.title("Cercle des corrélations (ACP)")
plt.axis('equal')
plt.savefig(os.path.join(output_dir, "pca_cercle.png"))
plt.close()

print("\n✅ Cercle des corrélations PCA sauvegardé dans le dossier 'outputs'.")
