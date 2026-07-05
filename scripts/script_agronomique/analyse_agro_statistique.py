
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import ols
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\Users\administrateur local\Desktop\Projet_cacao3\outputs"
os.makedirs(output_dir, exist_ok=True)

# 1. Corrélations agronomiques
corr_vars = ["age_verger", "densite_plt", "rendement_reel"]
corr_matrix = df[corr_vars].corr()
corr_matrix.to_csv(os.path.join(output_dir, "correlation_agronomique.csv"))

plt.figure(figsize=(6,5))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm")
plt.title("Corrélations agronomiques")
plt.savefig(os.path.join(output_dir, "correlation_agronomique.png"))
plt.close()

# 2. ANOVA : variétés et systèmes d’ombrage
anova_variete = ols('rendement_reel ~ C(variete)', data=df).fit()
anova_table_variete = sm.stats.anova_lm(anova_variete, typ=2)
anova_table_variete.to_csv(os.path.join(output_dir, "anova_variete.csv"))

anova_ombrage = ols('rendement_reel ~ C(ombrage_sys)', data=df).fit()
anova_table_ombrage = sm.stats.anova_lm(anova_ombrage, typ=2)
anova_table_ombrage.to_csv(os.path.join(output_dir, "anova_ombrage.csv"))

plt.figure(figsize=(10,6))
sns.boxplot(x="variete", y="rendement_reel", data=df)
plt.title("Comparaison rendement par variété (ANOVA)")
plt.xticks(rotation=45)
plt.savefig(os.path.join(output_dir, "rendement_par_variete_anova.png"))
plt.close()

plt.figure(figsize=(10,6))
sns.boxplot(x="ombrage_sys", y="rendement_reel", data=df)
plt.title("Comparaison rendement par type d’ombrage (ANOVA)")
plt.savefig(os.path.join(output_dir, "rendement_par_ombrage_anova.png"))
plt.close()

# 3. Modélisation prédictive
X = df[["age_verger", "densite_plt", "ombrage_score", "pluie_mm", "humid_pct", "temp_C", "ph"]]
X = X.apply(pd.to_numeric, errors="coerce")  # forcer numérique
X = X.fillna(X.mean())  # remplacer NaN par moyenne numérique
y = df["rendement_reel"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

lin_reg = LinearRegression()
lin_reg.fit(X_train, y_train)
y_pred_lin = lin_reg.predict(X_test)

lin_results = {
    "MSE": mean_squared_error(y_test, y_pred_lin),
    "R2": r2_score(y_test, y_pred_lin),
    "Coefficients": dict(zip(X.columns, lin_reg.coef_))
}
pd.DataFrame([lin_results]).to_csv(os.path.join(output_dir, "modele_regression_lineaire.csv"), index=False)

tree = DecisionTreeRegressor(max_depth=5, random_state=42)
tree.fit(X_train, y_train)
y_pred_tree = tree.predict(X_test)

tree_results = {
    "MSE": mean_squared_error(y_test, y_pred_tree),
    "R2": r2_score(y_test, y_pred_tree)
}
pd.DataFrame([tree_results]).to_csv(os.path.join(output_dir, "modele_arbre_decision.csv"), index=False)

# 4. Analyse multivariée PCA
features = ["age_verger", "densite_plt", "ombrage_score", "pluie_mm", "humid_pct", "temp_C", "ph", "alt", "dist_foret"]
X_pca = df[features].apply(pd.to_numeric, errors="coerce").dropna()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_pca)

pca = PCA(n_components=2)
principal_components = pca.fit_transform(X_scaled)

pca_df = pd.DataFrame(principal_components, columns=["PC1", "PC2"])
pca_df["variete"] = df.loc[X_pca.index, "variete"]
pca_df["ombrage_sys"] = df.loc[X_pca.index, "ombrage_sys"]

pca_df.to_csv(os.path.join(output_dir, "pca_resultats.csv"), index=False)

explained_var = pca.explained_variance_ratio_
pd.DataFrame({"Composante": ["PC1", "PC2"], "Variance_expliquee": explained_var}).to_csv(
    os.path.join(output_dir, "pca_variance.csv"), index=False
)

plt.figure(figsize=(10,8))
sns.scatterplot(x="PC1", y="PC2", hue="variete", data=pca_df, alpha=0.7)
plt.title("PCA - par variété")
plt.savefig(os.path.join(output_dir, "pca_variete.png"))
plt.close()

plt.figure(figsize=(10,8))
sns.scatterplot(x="PC1", y="PC2", hue="ombrage_sys", data=pca_df, alpha=0.7)
plt.title("PCA - par type d’ombrage")
plt.savefig(os.path.join(output_dir, "pca_ombrage.png"))
plt.close()

print("\n✅ Analyses statistiques, modèles prédictifs et PCA terminés. Résultats sauvegardés dans le dossier 'outputs'.")
