"""Tests du pipeline. À lancer depuis partie1-2_etl/ : python test_etl.py"""
import shutil

import pandas as pd

from etl_pipeline import etl

# ---- Étape 1 : jeu de test (résultat prédit AVANT de lancer, Partie 1) ----
NB_ATTENDU = None  # COMPLÉTEZ

shutil.rmtree("output_test", ignore_errors=True)
for d in ["2020-01-01", "2020-01-02", "2020-01-03"]:
    etl(d, path_input="data_test", path_output="output_test", log_path="log/etl_test.log")
res = pd.read_csv("output_test/posts_reddit.csv", dtype={"id_post": str})
print(f"Posts uniques : {len(res)} (attendu {NB_ATTENDU})")
assert len(res) == NB_ATTENDU, "Le résultat ne correspond pas à votre prédiction"
assert not res["id_post"].duplicated().any(), "Doublons dans le fichier final"

# ---- Étape 2 : vraies données, comparées aux valeurs de contrôle du sujet ----
shutil.rmtree("output", ignore_errors=True)
for d in ["2026-01-03", "2026-01-04", "2026-01-05", "2026-01-06"]:
    etl(d)
    df = pd.read_csv("output/posts_reddit.csv", dtype={"id_post": str})
    print(f"{d} : {len(df)} posts cumulés, forums = {sorted(df['forum'].unique())}")

# ---- Étape 3 : idempotence ----
r = etl("2026-01-06")
print(f"Relance du 2026-01-06 : {r['nouvelles_lignes']} ligne(s) ajoutée(s) (attendu : 0)")
