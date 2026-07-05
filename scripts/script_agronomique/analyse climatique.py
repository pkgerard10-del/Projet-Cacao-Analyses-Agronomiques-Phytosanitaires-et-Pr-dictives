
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
# 1. Pluviométrie vs rendement
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="pluie_mm", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="pluie_mm", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Pluviométrie vs Rendement réel")
plt.xlabel("Pluviométrie annuelle (mm)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "climat_pluie_vs_rendement.png"))
plt.close()

# -------------------------------
# 2. Humidité vs maladies
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="humid_pct", y="pb_severite", data=df, alpha=0.6, color="brown")
sns.regplot(x="humid_pct", y="pb_severite", data=df, scatter=False, color="red")
plt.title("Humidité relative vs Sévérité pourriture brune")
plt.xlabel("Humidité relative (%)")
plt.ylabel("Sévérité pourriture brune (%)")
plt.savefig(os.path.join(output_dir, "climat_humidite_vs_pb.png"))
plt.close()

plt.figure(figsize=(8,6))
sns.scatterplot(x="humid_pct", y="ss_incidence", data=df, alpha=0.6, color="orange")
sns.regplot(x="humid_pct", y="ss_incidence", data=df, scatter=False, color="red")
plt.title("Humidité relative vs Incidence swollen shoot")
plt.xlabel("Humidité relative (%)")
plt.ylabel("Incidence swollen shoot (%)")
plt.savefig(os.path.join(output_dir, "climat_humidite_vs_ss.png"))
plt.close()

# -------------------------------
# 3. Température vs rendement
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="temp_C", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="temp_C", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Température moyenne vs Rendement réel")
plt.xlabel("Température moyenne (°C)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "climat_temperature_vs_rendement.png"))
plt.close()

# -------------------------------
# 4. Altitude et distance forêt
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="alt", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="alt", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Altitude vs Rendement réel")
plt.xlabel("Altitude (m)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "env_altitude_vs_rendement.png"))
plt.close()

plt.figure(figsize=(8,6))
sns.scatterplot(x="dist_foret", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="dist_foret", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("Distance forêt vs Rendement réel")
plt.xlabel("Distance à la forêt (km)")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "env_foret_vs_rendement.png"))
plt.close()

# -------------------------------
# 5. pH du sol vs rendement
# -------------------------------
plt.figure(figsize=(8,6))
sns.scatterplot(x="ph", y="rendement_reel", data=df, alpha=0.6)
sns.regplot(x="ph", y="rendement_reel", data=df, scatter=False, color="red")
plt.title("pH du sol vs Rendement réel")
plt.xlabel("pH du sol")
plt.ylabel("Rendement réel (kg/ha)")
plt.savefig(os.path.join(output_dir, "env_ph_vs_rendement.png"))
plt.close()

print("\n✅ Analyse climatique et environnementale terminée. Résultats sauvegardés dans le dossier 'outputs'.")
