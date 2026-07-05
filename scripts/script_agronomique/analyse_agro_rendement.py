
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Âge du verger vs rendement
plt.figure(figsize=(8,6))
sns.scatterplot(x="age_verger", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="age_verger", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Âge du verger vs Rendement réel")
plt.xlabel("Âge du verger (années)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "age_vs_rendement.png"))
plt.close()

# 2. Densité de plantation vs rendement
plt.figure(figsize=(8,6))
sns.scatterplot(x="densite_plt", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="densite_plt", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Densité de plantation vs Rendement réel")
plt.xlabel("Densité plantation (pieds/ha)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "densite_vs_rendement.png"))
plt.close()

# 3. Rendement potentiel vs réel
plt.figure(figsize=(8,6))
sns.scatterplot(x="rendement_pot", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="rendement_pot", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Rendement potentiel vs Rendement réel")
plt.xlabel("Rendement potentiel (kg/ha)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "potentiel_vs_reel.png"))
plt.close()

# 4. Calcul de l'écart rendement potentiel - réel
df["ecart_rendement"] = df["rendement_pot"] - df["rendement_reel"]

# Sauvegarder les statistiques descriptives de l'écart
stats_ecart = df["ecart_rendement"].describe()
stats_ecart.to_csv(os.path.join(output_dir, "ecart_rendement_stats.csv"))

# Histogramme de l'écart
plt.figure(figsize=(8,6))
sns.histplot(df["ecart_rendement"], kde=True, color="orange")
plt.title("Distribution de l'écart entre rendement potentiel et réel")
plt.xlabel("Écart (kg/ha)")
plt.savefig(os.path.join(output_dir, "ecart_rendement_hist.png"))
plt.close()

print("\n✅ Analyses agronomiques terminées. Résultats sauvegardés dans le dossier 'outputs'.")
