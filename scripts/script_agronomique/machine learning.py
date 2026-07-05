
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import numpy as np

# Charger le fichier nettoyé
df = pd.read_csv(r"C:\\Users\\administrateur local\\Desktop\\Projet_cacao3\\data\\cacao_clean.csv")

# Créer le dossier outputs s'il n'existe pas
output_dir = r"C:\\Users\\administrateur local\\Desktop\\Projet_cacao3\\outputs"
os.makedirs(output_dir, exist_ok=True)

# -------------------------------
# 1. Préparation des données
# -------------------------------
features = ["age_verger", "densite_plt", "ombrage_score", "pluie_mm", 
            "humid_pct", "temp_C", "ph", "alt", "dist_foret", 
            "cochenilles", "mirides", "foreurs"]

X = df[features].apply(pd.to_numeric, errors="coerce").fillna(0)
y = df["rendement_reel"]

# Split train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -------------------------------
# 2. Régression Linéaire
# -------------------------------
lin_reg = LinearRegression()
lin_reg.fit(X_train, y_train)
y_pred_lin = lin_reg.predict(X_test)

lin_results = {
    "MSE": mean_squared_error(y_test, y_pred_lin),
    "R2": r2_score(y_test, y_pred_lin),
    "Coefficients": dict(zip(X.columns, lin_reg.coef_))
}
pd.DataFrame([lin_results]).to_csv(os.path.join(output_dir, "modele_regression_lineaire.csv"), index=False)

# -------------------------------
# 3. Random Forest
# -------------------------------
rf = RandomForestRegressor(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

rf_results = {
    "MSE": mean_squared_error(y_test, y_pred_rf),
    "R2": r2_score(y_test, y_pred_rf)
}
pd.DataFrame([rf_results]).to_csv(os.path.join(output_dir, "modele_random_forest.csv"), index=False)

# Importance des variables
importances = rf.feature_importances_
feat_imp = pd.DataFrame({"Variable": X.columns, "Importance": importances}).sort_values(by="Importance", ascending=False)
feat_imp.to_csv(os.path.join(output_dir, "feature_importance_rf.csv"), index=False)

plt.figure(figsize=(10,6))
sns.barplot(x="Importance", y="Variable", data=feat_imp, palette="viridis")
plt.title("Importance des variables (Random Forest)")
plt.savefig(os.path.join(output_dir, "feature_importance_rf.png"))
plt.close()

# -------------------------------
# 4. XGBoost (si disponible)
# -------------------------------
try:
    from xgboost import XGBRegressor
    xgb = XGBRegressor(n_estimators=300, learning_rate=0.1, max_depth=5, random_state=42)
    xgb.fit(X_train, y_train)
    y_pred_xgb = xgb.predict(X_test)

    xgb_results = {
        "MSE": mean_squared_error(y_test, y_pred_xgb),
        "R2": r2_score(y_test, y_pred_xgb)
    }
    pd.DataFrame([xgb_results]).to_csv(os.path.join(output_dir, "modele_xgboost.csv"), index=False)

    # Importance des variables XGBoost
    xgb_importances = xgb.feature_importances_
    feat_imp_xgb = pd.DataFrame({"Variable": X.columns, "Importance": xgb_importances}).sort_values(by="Importance", ascending=False)
    feat_imp_xgb.to_csv(os.path.join(output_dir, "feature_importance_xgb.csv"), index=False)

    plt.figure(figsize=(10,6))
    sns.barplot(x="Importance", y="Variable", data=feat_imp_xgb, palette="magma")
    plt.title("Importance des variables (XGBoost)")
    plt.savefig(os.path.join(output_dir, "feature_importance_xgb.png"))
    plt.close()

except ImportError:
    print("⚠️ XGBoost non installé, étape ignorée.")

print("\n✅ Analyse prédictive (Machine Learning) terminée. Résultats sauvegardés dans le dossier 'outputs'.")
