# Mappa dei Player di Mercato, Gestionali e Modello di Business

## 1. I Software Gestionali per Farmacia in Italia

Il mercato italiano dei software gestionali per farmacie (banco, magazzino, contabilità e ricette) è un settore maturo e fortemente verticale, presidiato da player storici:

### Leader di Mercato (Tier 1)

* **Wingesfar (CompuGroup Medical - CGM):** Uno dei gestionali più diffusi sul territorio nazionale. Riconosciuto per la solidità dell'integrazione con i sistemi sanitari regionali (SOLE/Sogei) e per l'ampio ecosistema di moduli aggiuntivi dedicati alla business intelligence e all'automazione del magazzino.
* **Winfarm Evoluzione (Gruppo Pharmaservice):** Colosso storico del settore con una vastissima base installata. Offre una suite completa che copre vendita al banco, tariffazione ricette, contabilità fiscale e analisi dei margini commerciali.
* **id. (Pharmagest Italia - Gruppo Equasens):** Parte di un primario gruppo europeo della sanità digitale. Si distingue per la modernizzazione dell'interfaccia utente, l'orientamento alle reti/catene di farmacie e i moduli integrati di CRM e gestione dei servizi al paziente.
* **Sistema F Platinum (CSF Sistemi):** Soluzione molto radicata soprattutto nel Nord e Centro Italia, apprezzata per l'affidabilità nell'interfacciamento con i magazzini robotizzati e per le statistiche di vendita.

### Altri Player Rilevanti e Soluzioni Emergenti

* **Apodesk (S'moove Software):** Gestionale di nuova generazione progettato con un'architettura moderna e cloud-oriented, scelto dalle farmacie che ricercano interfacce più snelle e native digitali.
* **Facile (Innovasoft):** Molto diffuso nel Sud Italia, apprezzato per la rapidità operativa al banco e la semplicità d'uso.
* **Genius (ItalFarma):** Piattaforma completa con forte integrazione tra funzioni di banco, programmi fedeltà ed e-commerce.
* **EasyPharma (Svemu Informatica) & Planet (Siteam):** Soluzioni storiche consolidate, particolarmente orientate alle farmacie indipendenti.

---

## 2. Modalità di Integrazione con l'Ecosistema Esistente

Per posizionare una nuova soluzione verticale (es. piattaforma AI per la Farmacia dei Servizi), esistono due approcci architetturali rispetto ai gestionali installati:

### Approccio 1: Integrazione a valle del Gestionale (Scenario B)

* **Come funziona:** Il gestionale rimane l'unico punto di contatto con SOLE/Sogei. Il software esterno legge i dati dal database locale del gestionale (SQL Server, PostgreSQL, Firebird) o tramite flussi di interscambio standardizzati di settore (protocollo **Farmaclick**, file CSV/XML) oppure tramite API proprietarie.
* **Pro e Contro:** Non richiede accreditamento pubblico presso la Regione, ma comporta costi di licenza/partnership per l'accesso alle API ufficiali delle software house Tier 1 e limita l'operatività ai soli dati già transitati nel gestionale.

### Approccio 2: Accreditamento Diretto ai Servizi Regionali (Scenario A / Piano A)

* **Come funziona:** La piattaforma si accredita direttamente presso **Lepida / Sistema SOLE** sul verticale *Farmacia dei Servizi / FSE 2.0*, dialogando autonomamente con i dispositivi medicali in cabina e con il Fascicolo Sanitario Elettronico, e limitandosi a inviare al gestionale di cassa il solo codice prestazione per l'emissione dello scontrino parlante.
* **Pro e Contro:** Richiede 6–12 mesi tra sviluppo HL7/FHIR e collaudo regionale, ma crea una **barriera all'ingresso (moat) elevata**, elimina la dipendenza dalle software house storiche e permette di costruire un prodotto nativamente AI-first.

---

## 3. Posizionamento Commerciale, Pricing e ROI

Il titolare di farmacia è abituato a canoni SaaS prevedibili (tipicamente tra 150 € e 350 €/mese per il gestionale principale). L'offerta commerciale deve essere strutturata come un **modello SaaS ibrido** che garantisca certezza di spesa e scalabilità:

### Struttura dell'Offerta

1. **Setup & Onboarding (Una tantum): 290 € – 490 €**
   * Configurazione cabina servizi, collegamento dispositivi diagnostici (ECG/Holter/POCT), attivazione certificati SOLE/FSE 2.0 e formazione del team. *(Azzerabile per i primi clienti pilota in Emilia-Romagna in cambio di case study).*
2. **Piano "Core" (Automazione & FSE) – 99 € / mese**
   * *Target:* Farmacie focalizzate su vaccinazioni, tamponi e autoanalisi.
   * *Include:* Triage e consensi su tablet, generazione automatica tracciati HL7, invio silente a SOLE/FSE 2.0 fino a **100 prestazioni/mese** (oltre soglia: 0,50 €/prestazione).
3. **Piano "Pro" (Telemedicina & AI Copilot) – 179 € / mese**
   * *Target:* Farmacie con cabina telemedicina attiva (ECG, Holter cardiaco/pressorio, spirometria).
   * *Include:* Tutto il Piano Core + *AI Signal Quality Check* per ECG, sintesi automatica dei referti per il paziente, *AI Recall* proattivo per cronici e rendicontazione automatica AUSL fino a **250 prestazioni/mese**.
4. **Opzione "All-Inclusive" (Software + Telerefertazione) – Modello a Consumo**
   * Canone software ridotto (**49 €/mese**) + **fee a referto** (es. 9 € ECG, 14 € Holter pressorio, 18 € Holter cardiaco), sfruttando accordi all'ingrosso con una centrale di telerefertazione cardiologica partner.

### Calcolo del ROI (Argomento di Vendita al Titolare)

Su una farmacia media che eroga **80 prestazioni al mese** (~3-4 al giorno):

* **Risparmio tempo-farmacista:** 8 minuti risparmiati a prestazione = **10,6 ore/mese liberate**. Al costo medio di 32 €/ora, equivale a **~340 € / mese** di costo-lavoro recuperato per l'attività al banco.
* **Recupero tracciati scartati:** L'intercettazione preventiva di almeno 3 ECG difettosi al mese evita **~30 € / mese** di referti pagati a vuoto e preserva la soddisfazione del cliente.
* **Generazione nuovi margini (AI Recall):** Il richiamo automatico recupera almeno 2 Holter pressori privati al mese = **~80 € / mese** di margine netto aggiuntivo.
* **Bilancio Economico:** **~450 € / mese** di beneficio diretto contro un canone di **179 € / mese** (payback nella prima metà del mese, ulteriormente agevolabile tramite gli incentivi fiscali per la digitalizzazione e l'interconnessione dei beni strumentali).