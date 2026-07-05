
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------
# 1. Analyse temporelle
# -------------------------------
campagne_stats = df.groupby("campagne")[["rendement_reel", "pb_severite", "ss_incidence"]].mean()
campagne_stats.to_csv(os.path.join(output_dir, "campagne_stats.csv"))

plt.figure(figsize=(10,6))
plt.plot(campagne_stats.index, campagne_stats["rendement_reel"], marker="o", label="Rendement réel")
plt.plot(campagne_stats.index, campagne_stats["pb_severite"], marker="o", label="Pourriture brune (%)")
plt.plot(campagne_stats.index, campagne_stats["ss_incidence"], marker="o", label="Swollen shoot (%)")
plt.title("Évolution des rendements et maladies par campagne")
plt.xlabel("Campagne")
plt.ylabel("Valeurs moyennes")
plt.legend()
plt.savefig(os.path.join(output_dir, "campagne_evolution.png"))
plt.close()

# -------------------------------
# 2. Feature importance (Random Forest)
# -------------------------------
X = df[["age_verger", "densite_plt", "ombrage_score", "pluie_mm", "humid_pct", "temp_C", "ph", "alt", "dist_foret"]].apply(pd.to_numeric, errors="coerce").fillna(0)
y = df["rendement_reel"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = RandomForestRegressor(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)

importances = rf.feature_importances_
feat_imp = pd.DataFrame({"Variable": X.columns, "Importance": importances}).sort_values(by="Importance", ascending=False)
feat_imp.to_csv(os.path.join(output_dir, "feature_importance.csv"), index=False)

plt.figure(figsize=(10,6))
sns.barplot(x="Importance", y="Variable", data=feat_imp, palette="viridis")
plt.title("Importance des variables (Random Forest)")
plt.savefig(os.path.join(output_dir, "feature_importance.png"))
plt.close()

# -------------------------------
# 3. Clustering K-means
# -------------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(X_scaled)

df["cluster"] = clusters
df.to_csv(os.path.join(output_dir, "clustering_resultats.csv"), index=False)

plt.figure(figsize=(10,6))
sns.scatterplot(x=X_scaled[:,0], y=X_scaled[:,1], hue=clusters, palette="Set1")
plt.title("Clustering K-means (profils de plantations)")
plt.xlabel("Dimension 1")
plt.ylabel("Dimension 2")
plt.savefig(os.path.join(output_dir, "clustering_kmeans.png"))
plt.close()

# -------------------------------
# 4. Camembert (pie chart)
# -------------------------------
variete_counts = df["variete"].value_counts()
plt.figure(figsize=(8,8))
plt.pie(variete_counts, labels=variete_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Répartition des variétés de cacao")
plt.savefig(os.path.join(output_dir, "camembert_varietes.png"))
plt.close()

risque_counts = df["risque"].value_counts()
plt.figure(figsize=(8,8))
plt.pie(risque_counts, labels=risque_counts.index, autopct="%1.1f%%", startangle=90, colors=["green","orange","red"])
plt.title("Répartition des niveaux de risque")
plt.savefig(os.path.join(output_dir, "camembert_risque.png"))
plt.close()

print("\n✅ Analyses avancées terminées. Résultats sauvegardés dans le dossier 'outputs'.")
