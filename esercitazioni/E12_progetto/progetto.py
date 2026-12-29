"""Obiettivo, durata e successo delle campagne Kickstarter.

Autore: Mattia Spaccarotella
Data: 29/12/2026
Dati: ks-projects-201801.csv
      https://www.kaggle.com/datasets/kemical/kickstarter-projects
Cosa fa: pulisce i dati, stima un logit a parità di settore, stampa gli
         effetti marginali e le probabilità stimate e salva risultati.csv e grafico.png
"""
import shutil
from pathlib import Path
import matplotlib
matplotlib.use("Agg")          # salva il grafico senza aprire finestre
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


def pulisci(tabella):
    """Tiene le campagne concluse, tra 1 e 90 giorni, e crea le variabili."""
    conclusa = (tabella["state"] == "successful") | (tabella["state"] == "failed") | (tabella["state"] == "canceled")
    d = tabella[conclusa].copy()
    d["success"] = (d["state"] == "successful").astype(int)
    d["launched"] = pd.to_datetime(d["launched"])
    d["deadline"] = pd.to_datetime(d["deadline"])
    d["durata_giorni"] = (d["deadline"] - d["launched"].dt.normalize()).dt.days
    d = d[(d["durata_giorni"] >= 1) & (d["durata_giorni"] <= 90)].copy()
    d["ln_goal"] = np.log(d["usd_goal_real"])
    return d


# 1. carica i dati
file = Path("ks-projects-201801.csv")
if not file.exists():
    import kagglehub
    cartella = kagglehub.dataset_download("kemical/kickstarter-projects")
    shutil.copy(Path(cartella) / file.name, file)
ks = pd.read_csv(file)
print("Righe iniziali:", len(ks))

# 2. pulisci
df = pulisci(ks)
print("Righe dopo la pulizia:", len(df))

# 3. stima il modello
modello = smf.logit("success ~ ln_goal + durata_giorni + C(main_category)", data=df).fit(disp=False)
print("Osservazioni nel modello:", int(modello.nobs))

# 4. effetti marginali medi (punti percentuali) e probabilità di successo stimate
effetti = modello.get_margeff().summary_frame()
print((effetti.loc[["ln_goal", "durata_giorni"], "dy/dx"] * 100).round(2))

righe = []
for giorni in [30, 60]:
    for obiettivo in [500, 1_000, 5_000, 10_000, 50_000, 100_000]:
        ipotesi = df[["main_category"]].copy()
        ipotesi["ln_goal"] = np.log(obiettivo)
        ipotesi["durata_giorni"] = giorni
        righe.append({"obiettivo": obiettivo, "giorni": giorni, "probabilita": modello.predict(ipotesi).mean() * 100})

curve = pd.DataFrame(righe).pivot_table(index="obiettivo", columns="giorni", values="probabilita").round(1)
curve.to_csv("risultati.csv")
print(curve)

# 5. grafico: campagne riuscite per obiettivo, a 30, 45 e 60 giorni
df["classe_obiettivo"] = pd.cut(df["usd_goal_real"],
                                [0, 1_000, 5_000, 10_000, 25_000, 50_000, 100_000, np.inf],
                                labels=["fino a 1", "1-5", "5-10", "10-25", "25-50", "50-100", "oltre 100"])
tre = df[(df["durata_giorni"] == 30) | (df["durata_giorni"] == 45) | (df["durata_giorni"] == 60)]
tab = tre.pivot_table(index="classe_obiettivo", columns="durata_giorni", values="success", observed=True) * 100
tab.plot(marker="o", figsize=(8, 5), color=["#7fb0ec", "#257de0", "#0f3f78"])
plt.title("Più si chiede, meno si riesce. E a 60 giorni va ancora peggio")
plt.xlabel("Obiettivo della campagna (migliaia di dollari)")
plt.ylabel("Campagne riuscite (%)")
plt.ylim(0, 50)
plt.legend(title="Durata in giorni")
plt.savefig("grafico.png", dpi=150, bbox_inches="tight")
print("Salvati: risultati.csv, grafico.png")
