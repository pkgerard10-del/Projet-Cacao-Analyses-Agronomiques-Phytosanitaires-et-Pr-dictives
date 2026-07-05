
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Comparaison des variétés : rendements moyens, pertes et risque
variete_stats = df.groupby("variete")[["rendement_reel", "pertes_pct"]].mean()
variete_stats["risque_count"] = df.groupby("variete")["risque"].value_counts().unstack().fillna(0).sum(axis=1)

# Sauvegarder les stats
variete_stats.to_csv(os.path.join(output_dir, "variete_stats.csv"))

# Visualisation rendements moyens par variété
plt.figure(figsize=(10,6))
sns.barplot(x="variete", y="rendement_reel", data=df, estimator="mean", ci=None)
plt.title("Rendement moyen par variété de cacao")
plt.xticks(rotation=45)
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "rendement_par_variete.png"))
plt.close()

# Visualisation pertes moyennes par variété
plt.figure(figsize=(10,6))
sns.barplot(x="variete", y="pertes_pct", data=df, estimator="mean", ci=None, color="orange")
plt.title("Pertes moyennes par variété de cacao")
plt.xticks(rotation=45)
plt.ylabel("Pertes estimées (%)")
plt.savefig(os.path.join(output_dir, "pertes_par_variete.png"))
plt.close()

# 2. Résilience aux maladies : pourriture brune et swollen shoot
maladie_stats = df.groupby("variete")[["pb_severite", "ss_incidence"]].mean()
maladie_stats.to_csv(os.path.join(output_dir, "maladie_resilience.csv"))

plt.figure(figsize=(10,6))
sns.barplot(x="variete", y="pb_severite", data=df, estimator="mean", ci=None, color="brown")
plt.title("Sévérité moyenne de la pourriture brune par variété")
plt.xticks(rotation=45)
plt.ylabel("Sévérité (%)")
plt.savefig(os.path.join(output_dir, "pb_severite_par_variete.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.barplot(x="variete", y="ss_incidence", data=df, estimator="mean", ci=None, color="red")
plt.title("Incidence moyenne du swollen shoot par variété")
plt.xticks(rotation=45)
plt.ylabel("Incidence (%)")
plt.savefig(os.path.join(output_dir, "ss_incidence_par_variete.png"))
plt.close()

# 3. Adaptation environnementale : altitude et pluviométrie vs rendement par variété
plt.figure(figsize=(10,6))
sns.scatterplot(x="alt", y="rendement_reel", hue="variete", data=df, alpha=0.6)
plt.title("Altitude vs Rendement réel par variété")
plt.xlabel("Altitude (m)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "altitude_vs_rendement_variete.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.scatterplot(x="pluie_mm", y="rendement_reel", hue="variete", data=df, alpha=0.6)
sns.regplot(x="pluie_mm", y="rendement_reel", data=df, scatter=False, color="black")
plt.title("Pluviométrie vs Rendement réel par variété")
plt.xlabel("Pluviométrie annuelle (mm)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "pluie_vs_rendement_variete.png"))
plt.close()

print("\n✅ Analyses agronomiques par variété terminées. Résultats sauvegardés dans le dossier 'outputs'.")
