

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------
# 1. Carte de localisation des plantations
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="lon", y="lat", data=df, hue="region", palette="tab10", alpha=0.7)
plt.title("Localisation des plantations de cacao par région")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig(os.path.join(output_dir, "spatial_localisation.png"))
plt.close()

# -------------------------------
# 2. Rendement spatial
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="lon", y="lat", data=df, size="rendement_reel", hue="rendement_reel",
                palette="YlGn", sizes=(20,200), alpha=0.7, legend="brief")
plt.title("Distribution spatiale du rendement réel")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend(title="Rendement (kg/ha)")
plt.savefig(os.path.join(output_dir, "spatial_rendement.png"))
plt.close()

# -------------------------------
# 3. Maladies (pourriture brune)
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="lon", y="lat", data=df, size="pb_severite", hue="pb_severite",
                palette="Reds", sizes=(20,200), alpha=0.7, legend="brief")
plt.title("Distribution spatiale de la pourriture brune")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.legend(title="Sévérité (%)")
plt.savefig(os.path.join(output_dir, "spatial_pb_severite.png"))
plt.close()

# -------------------------------
# 4. Risques spatiaux (palette dynamique)
# -------------------------------
# Créer une palette automatiquement en fonction des catégories présentes
unique_risques = df["risque"].dropna().unique()
palette = dict(zip(unique_risques, sns.color_palette("Set2", len(unique_risques))))

plt.figure(figsize=(8,6))
sns.scatterplot(x="lon", y="lat", data=df, hue="risque", palette=palette, alpha=0.7)
plt.title("Répartition spatiale des niveaux de risque")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig(os.path.join(output_dir, "spatial_risque.png"))
plt.close()

print("\n✅ Analyse spatiale terminée. Résultats sauvegardés dans le dossier 'outputs'.")
