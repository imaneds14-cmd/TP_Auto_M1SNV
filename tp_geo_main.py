# -*- coding: utf-8 -*-
import GEOparse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

geo_id = "GSE11121"
BASE_DIR = os.getcwd()
DATA_DIR = os.path.join(BASE_DIR, "data")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
LOG_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "tp_geo_log.txt")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

def log(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"[{timestamp}] {msg}"
    print(message)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")

log(f"Téléchargement du dataset {geo_id}")
gse = GEOparse.get_GEO(geo=geo_id, destdir=DATA_DIR)
log("Téléchargement terminé")

tables = []
for gsm_name, gsm in gse.gsms.items():
    df = gsm.table.copy()
    id_col = None
    for c in ["ID_REF", "ID", "GENE_SYMBOL", "Gene"]:
        if c in df.columns:
            id_col = c
