# Catalogo dei medicinali AIFA

È la voce «Strumenti › Catalogo farmaci» del Banco digitale (`prototipo-dashboard-farmacia`).
Questa cartella contiene solo lo script che genera i dati.

Catalogo consultabile di tutti i medicinali del dataset AIFA delle confezioni
(`confezioni_fornitura.csv`): 12.501 medicinali e 158.264 confezioni, dati al 20 luglio 2026.

Si cerca per nome, principio attivo, codice AIC (9 cifre, evidenzia la confezione),
codice farmaco (6 cifre), ATC o ditta, e si filtra per regime di fornitura (OTC, SOP, RR, …),
ricetta, omeopatici e confezioni sospese. La scheda di un medicinale mostra tutti i campi del
dataset: dati del farmaco, principi attivi, link a foglio illustrativo e RCP sul sito AIFA,
e la tabella delle confezioni con dosaggio, unità e volume ricavati dalla descrizione.

## Da dove vengono i dati

La struttura è quella di Armadietto: `armadietto-ios/tools/aifa-catalog/build_catalog.py`
trasforma il CSV AIFA nel database SQLite `armadietto-ios/App/Resources/Catalog/catalog.sqlite`
(tabelle `products`, `packages`, `ingredients`, `meta`). `build.py` legge quel database e
scrive i file statici in `prototipo-dashboard-farmacia/catalogo/`:

- `catalogo/index.json`: un elemento per medicinale, per ricerca e filtri;
- `catalogo/p/000.json` … `199.json`: tutti i dati di medicinali e confezioni, divisi in 200 blocchi
  caricati solo quando si apre una scheda;
- `catalogo/meta.json`: data del dataset e conteggi.

Per aggiornare: rigenerare `catalog.sqlite` in armadietto-ios, poi

```bash
python3 build.py
```

## Aprirlo in locale

Il prototipo legge i file con `fetch`, quindi serve un server web:

```bash
python3 -m http.server 8766 --directory ../prototipo-dashboard-farmacia
```

poi aprire http://localhost:8766 e scegliere Catalogo farmaci.
