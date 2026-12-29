# Chiedere meno per ottenere di più?

**Cosa dicono 369.959 campagne Kickstarter su obiettivo, durata e successo**

Immagina di avere un'idea: un disco, un gioco da tavolo, uno spettacolo di danza. Ti mancano i soldi e apri una campagna su Kickstarter. Prima di premere "pubblica" devi rispondere a due domande:

> **Quanto chiedo?**
> **Per quanti giorni tengo aperta la raccolta?**

Sbagliare costa caro, perché su Kickstarter vale la regola del *tutto o niente*: se chiedi 10.000 dollari e ne raccogli 9.900, torni a casa con zero.

Solo **36 campagne su 100** ce la fanno. Questo progetto prova a capire se quelle due scelte c'entrano qualcosa.

## La risposta in trenta secondi

**Sì, c'entrano.** Ecco la probabilità di riuscire stimata dal modello, a parità di settore:

| Se chiedi... | ...e la campagna dura 30 giorni | ...e dura 60 giorni |
|---|---|---|
| 500 dollari | **52%** | **40%** |
| 10.000 dollari | **33%** | **24%** |
| 100.000 dollari | **22%** | **15%** |

Più chiedi, più la probabilità scende. E a parità di cifra, la campagna più lunga parte sempre svantaggiata: in media, **ogni giorno in più** si accompagna a circa **0,34 punti percentuali in meno**, e chiedere **il 10% in più** a circa **0,5 in meno**.

La campagna riuscita "tipica" (la mediana) aveva chiesto **3.838 dollari**. Quella fallita ne aveva chiesti **7.500**. Quella ritirata prima della fine, **10.000**.

![Campagne riuscite per obiettivo e durata: tre linee che scendono al crescere dell'obiettivo, con quella dei 60 giorni sempre sotto le altre](grafico.png)

**Come si legge.** Ogni linea è una durata. Vai da sinistra a destra e chiedi sempre di più: tutte e tre le linee scendono, senza mai risalire. Con 30 giorni si passa da 43 successi su 100 (fino a 1.000 dollari) a 5 su 100 (oltre 100.000).

Ora guarda la linea scura, quella dei 60 giorni: sta sempre sotto. Ma 30 e 45 giorni sono quasi la stessa linea. **La durata conta, però non un po' ogni giorno: il salto si vede a 60.**

## Cosa mi aspettavo, cosa ho trovato

Ho scritto le aspettative prima di guardare i risultati.

| Mi aspettavo che... | È andata così |
|---|---|
| chiedere di più riducesse le probabilità di successo | ✅ Sì, e il calo si ripete in ogni fascia di obiettivo |
| la durata potesse aiutare (più tempo) **oppure** danneggiare (meno urgenza) | ⚠️ Vince il lato negativo, ma in modo irregolare |
| chi si ritira avesse chiesto più di chi fallisce | ✅ Sì: 10.000 dollari contro 7.500 |
| i settori fossero molto diversi | ✅ Molto: riesce il 63% delle campagne di danza e il 20% di quelle di tecnologia |

## La domanda, per esteso

> In che misura la dimensione dell'obiettivo finanziario e la durata della campagna influenzano la probabilità di successo rispetto al fallimento e al ritiro, controllando per i 15 macro-settori?

## Da dove vengono i dati

Dal dataset pubblico [Kickstarter Projects](https://www.kaggle.com/datasets/kemical/kickstarter-projects) su Kaggle, file `ks-projects-201801.csv`. Ogni riga è **una campagna**, non un'impresa. Sono 378.661, dal 2009 a gennaio 2018.

Non le ho usate tutte, ed è giusto dire perché:

| Passaggio | Campagne |
|---|---|
| Nel file originale | 378.661 |
| Tolte quelle senza un esito definitivo (in corso, sospese, non definite) | −8.207 |
| Tolte quelle con una durata impossibile, fuori da 1–90 giorni | −495 |
| **Analizzate** | **369.959** |

## Come ho ragionato

1. **Prima un assaggio.** Ho estratto 10.000 campagne a caso con `.sample()` e ho provato lì tutta la pulizia. È servito: è saltata fuori una campagna che risultava durare più di 40 anni.
2. **Poi la pulizia.** Trova, decidi, correggi, verifica: ogni riga tolta è contata e motivata nel notebook.
3. **Poi i confronti semplici.** Mediane, settori, classi di durata.
4. **Poi il modello.** Chi chiede tanto spesso sta anche in un settore difficile. Una regressione logistica separa le due cose e confronta campagne *a parità di settore*.
5. **Infine la traduzione.** I coefficienti di una regressione logistica dicono il segno, ma non si leggono come probabilità. Li ho tradotti in due modi: con gli effetti marginali medi (`get_margeff()`: −5,56 punti percentuali per il logaritmo dell'obiettivo, −0,34 per ogni giorno) e chiedendo al modello *quante campagne riuscirebbero se tutte avessero lo stesso obiettivo e la stessa durata*. La tabella in alto è la sua risposta.

### Due trappole che non danno errore

- **Il giorno sparito.** La data di partenza contiene l'ora, quella di scadenza no. Con la sottrazione più ovvia una campagna di 30 giorni risulta di 29. Nessun messaggio, solo un numero sbagliato.
- **I soldi diventati orari.** Aprendo il CSV in un foglio di calcolo con impostazioni italiane, `1533.95` dollari è stato letto come "1533 ore e 95 minuti". Morale: il CSV si legge direttamente con Python.

## Cosa questi dati *non* dicono

- **Non dicono che abbassare l'obiettivo farà riuscire la tua campagna.** Obiettivo e durata li sceglie il creatore: chi ha esperienza potrebbe scegliere cifre realistiche *e* riuscire per altri motivi. È un'associazione, non una causa.
- **Non dicono perché.** Una cifra alta può spaventare i finanziatori, oppure essere semplicemente più lontana da raggiungere. Qui le due cose non si distinguono.
- **Non vedono tutto.** La qualità dell'idea, il video, gli amici che condividono il link: niente di questo è nel file.
- **Il modello è ottimista sulle cifre alte.** Tra 50.000 e 100.000 dollari, a 30 giorni, riesce davvero solo il 12% delle campagne: meno di quanto stima. Per questo il grafico mostra i dati osservati.
- **Non parlano di oggi.** Si fermano a gennaio 2018.

## Rifallo da te

**In Colab.** Apri [`E12_task.ipynb`](E12_task.ipynb) e scegli *Runtime → Riavvia ed esegui tutto*. I dati si scaricano da soli.

**Sul tuo computer:**

```
pip install -r requirements.txt
python progetto.py
```

Se leggi `-5.56` e `-0.34`, e poi una tabella che va da `52.0` a `14.8`, hai rifatto la mia analisi.

## Cosa trovi in questa cartella

| File | Cosa contiene |
|---|---|
| [`E12_task.ipynb`](E12_task.ipynb) | il ragionamento completo, passo per passo |
| [`progetto.py`](progetto.py) | solo il codice che porta al risultato |
| [`requirements.txt`](requirements.txt) | le librerie da installare |
| [`grafico.png`](grafico.png) | il grafico che vedi qui sopra |

---

**Autore:** Mattia Spaccarotella · Mini-progetto finale di *Informatica per economisti*, SIMA 2026 · Docente: Andrea Lorenzon

Codice e testi sono stati preparati con l'aiuto di un assistente AI.
