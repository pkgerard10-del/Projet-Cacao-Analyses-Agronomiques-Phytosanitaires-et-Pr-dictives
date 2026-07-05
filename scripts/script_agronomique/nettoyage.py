
import pandas as pd

# Charger le fichier original
df = pd.read_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_pourriture_brune_swollen_shoot-6.csv")

# 1. Supprimer les doublons
print("Doublons avant nettoyage :", df.duplicated().sum())
df = df.drop_duplicates()

# 2. Gestion des valeurs manquantes (remplissage par moyenne pour certaines colonnes numériques)
for col in ["temperature_moy_C", "ph_sol", "distance_foret_m", "densite_mirides_par_arbre"]:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].mean())

# 3. Conversion des dates
df["date_observation"] = pd.to_datetime(df["date_observation"], errors="coerce")

# 4. Normalisation des colonnes texte (minuscules, suppression espaces)
text_cols = ["region", "variete_cacao", "systeme_ombrage", "pratique_phytosanitaire",
             "pourriture_brune_statut", "swollen_shoot_statut", "niveau_risque_global"]
for col in text_cols:
    df[col] = df[col].str.strip().str.lower()

# 5. Réduction des noms de colonnes pour analyses plus claires
rename_dict = {
    "id_parcelle": "id",
    "date_observation": "date_obs",
    "campagne_agricole": "campagne",
    "region": "region",
    "latitude": "lat",
    "longitude": "lon",
    "altitude_m": "alt",
    "variete_cacao": "variete",
    "age_verger_annees": "age_verger",
    "densite_plantation_pieds_ha": "densite_plt",
    "systeme_ombrage": "ombrage_sys",
    "score_ombrage": "ombrage_score",
    "pratique_phytosanitaire": "phyto",
    "pluviometrie_annuelle_mm": "pluie_mm",
    "humidite_relative_moy_pct": "humid_pct",
    "temperature_moy_C": "temp_C",
    "ph_sol": "ph",
    "distance_foret_m": "dist_foret",
    "fourmis_mutualistes_presentes": "fourmis",
    "densite_cochenilles_par_arbre": "cochenilles",
    "densite_mirides_par_arbre": "mirides",
    "foreurs_cabosses_presence": "foreurs",
    "pourriture_brune_severite_pct": "pb_severite",
    "pourriture_brune_statut": "pb_statut",
    "swollen_shoot_incidence_pct": "ss_incidence",
    "swollen_shoot_statut": "ss_statut",
    "rendement_potentiel_kg_ha": "rendement_pot",
    "rendement_reel_kg_ha": "rendement_reel",
    "pertes_estimees_pct": "pertes_pct",
    "niveau_risque_global": "risque"
}
df = df.rename(columns=rename_dict)

# 6. Réindexation
df = df.reset_index(drop=True)

# Vérification finale
print("\nColonnes après nettoyage et renommage :")
print(df.columns)

# 7. Sauvegarde du fichier nettoyé
df.to_csv(r"C:\Users\administrateur local\Desktop\Projet_cacao3\data\cacao_clean.csv", index=False)

print("\n✅ Fichier nettoyé sauvegardé sous : data/cacao_clean.csv")
