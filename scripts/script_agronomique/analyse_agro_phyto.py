
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Impact des pratiques phytosanitaires : comparer rendements et pertes
pratiques_stats = df.groupby("phyto")[["rendement_reel", "pertes_pct"]].mean()
pratiques_stats.to_csv(os.path.join(output_dir, "pratiques_stats.csv"))

plt.figure(figsize=(10,6))
sns.boxplot(x="phyto", y="rendement_reel", data=df)
plt.title("Rendement réel par pratique phytosanitaire")
plt.xlabel("Pratique phytosanitaire")
plt.ylabel("Rendement réel (kg/ha)")
plt.xticks(rotation=45)
plt.savefig(os.path.join(output_dir, "rendement_par_pratique.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x="phyto", y="pertes_pct", data=df, color="orange")
plt.title("Pertes estimées par pratique phytosanitaire")
plt.xlabel("Pratique phytosanitaire")
plt.ylabel("Pertes (%)")
plt.xticks(rotation=45)
plt.savefig(os.path.join(output_dir, "pertes_par_pratique.png"))
plt.close()

# 2. Présence de fourmis mutualistes vs sévérité des maladies
plt.figure(figsize=(8,6))
sns.boxplot(x="fourmis", y="pb_severite", data=df)
plt.title("Sévérité pourriture brune selon présence de fourmis")
plt.xlabel("Fourmis mutualistes (0=absentes, 1=présentes)")
plt.ylabel("Sévérité (%)")
plt.savefig(os.path.join(output_dir, "pb_severite_fourmis.png"))
plt.close()

plt.figure(figsize=(8,6))
sns.boxplot(x="fourmis", y="ss_incidence", data=df)
plt.title("Incidence swollen shoot selon présence de fourmis")
plt.xlabel("Fourmis mutualistes (0=absentes, 1=présentes)")
plt.ylabel("Incidence (%)")
plt.savefig(os.path.join(output_dir, "ss_incidence_fourmis.png"))
plt.close()

# 3. Ravageurs vs rendement
plt.figure(figsize=(8,6))
sns.scatterplot(x="cochenilles", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="cochenilles", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Densité de cochenilles vs Rendement réel")
plt.xlabel("Cochenilles par arbre")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "cochenilles_vs_rendement.png"))
plt.close()

plt.figure(figsize=(8,6))
sns.scatterplot(x="mirides", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="mirides", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Densité de mirides vs Rendement réel")
plt.xlabel("Mirides par arbre")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "mirides_vs_rendement.png"))
plt.close()

plt.figure(figsize=(8,6))
sns.boxplot(x="foreurs", y="rendement_reel", data=df)
plt.title("Présence de foreurs vs Rendement réel")
plt.xlabel("Foreurs cabosses (0=absents, 1=présents)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "foreurs_vs_rendement.png"))
plt.close()

print("\n✅ Analyses phytosanitaires terminées. Résultats sauvegardés dans le dossier 'outputs'.")
