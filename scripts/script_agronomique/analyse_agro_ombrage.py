
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Score d’ombrage vs rendement
plt.figure(figsize=(8,6))
sns.scatterplot(x="ombrage_score", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="ombrage_score", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Score d’ombrage vs Rendement réel")
plt.xlabel("Score d’ombrage")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "ombrage_score_vs_rendement.png"))
plt.close()

# 2. Type d’ombrage : comparer les systèmes et leur effet sur la santé des arbres
plt.figure(figsize=(10,6))
sns.boxplot(x="ombrage_sys", y="rendement_reel", data=df)
plt.title("Comparaison du rendement par type d’ombrage")
plt.xlabel("Type d’ombrage")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "rendement_par_type_ombrage.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x="ombrage_sys", y="pb_severite", data=df)
plt.title("Sévérité pourriture brune par type d’ombrage")
plt.xlabel("Type d’ombrage")
plt.ylabel("Sévérité (%)")
plt.savefig(os.path.join(output_dir, "pb_severite_par_type_ombrage.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x="ombrage_sys", y="ss_incidence", data=df)
plt.title("Incidence swollen shoot par type d’ombrage")
plt.xlabel("Type d’ombrage")
plt.ylabel("Incidence (%)")
plt.savefig(os.path.join(output_dir, "ss_incidence_par_type_ombrage.png"))
plt.close()

# 3. Interaction climat/ombrage : humidité et température vs rendement
plt.figure(figsize=(10,6))
sns.scatterplot(x="humid_pct", y="rendement_reel", hue="ombrage_sys", data=df, alpha=0.6)
plt.title("Humidité relative vs Rendement réel selon type d’ombrage")
plt.xlabel("Humidité relative (%)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "humidite_vs_rendement_ombrage.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.scatterplot(x="temp_C", y="rendement_reel", hue="ombrage_sys", data=df, alpha=0.6)
plt.title("Température moyenne vs Rendement réel selon type d’ombrage")
plt.xlabel("Température moyenne (°C)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "temperature_vs_rendement_ombrage.png"))
plt.close()

print("\n✅ Analyses sur les systèmes d’ombrage terminées. Résultats sauvegardés dans le dossier 'outputs'.")
