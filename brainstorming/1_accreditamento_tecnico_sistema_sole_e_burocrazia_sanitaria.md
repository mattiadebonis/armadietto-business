# Accreditamento Tecnico, Sistema SOLE/FSE 2.0 e Burocrazia Sanitaria

## 1. Architettura Sanitaria Nazionale e Regionale (SAC vs SAR)

In Italia, il dialogo digitale tra la farmacia e il Servizio Sanitario Nazionale (SSN) è governato da un'infrastruttura a due livelli:

* **SAC (Sistema di Accoglienza Centrale):** Gestito dal Ministero dell'Economia e delle Finanze (MEF) tramite **Sogei** (Sistema Tessera Sanitaria). Funge da nodo centrale nazionale e gestisce direttamente le regioni prive di infrastruttura autonoma.
* **SAR (Sistema di Accoglienza Regionale):** Infrastruttura autonoma gestita dalla singola Regione che dialoga con le farmacie sul territorio e si sincronizza in tempo reale con il SAC centrale di Sogei (garantendo anche la circolarità delle ricette fuori regione).

### Il caso Emilia-Romagna: Il Sistema SOLE e Lepida

In Emilia-Romagna il SAR è rappresentato dal **Sistema SOLE** (*Sanità On Line*), gestito dalla società in-house della Regione **Lepida S.c.p.A.**

* **Funzione di Hub:** SOLE riceve in tempo reale le prescrizioni da Medici di Medicina Generale (MMG), Pediatri (PLS) e specialisti ospedalieri, le rende disponibili alle farmacie e trasmette i flussi rendicontati al Sistema TS centrale.
* **Perimetro di integrazione:** Oltre alla ricetta dematerializzata, SOLE governa la **Distribuzione Per Conto (DPC)**, le prenotazioni **CUP**, l'**Anagrafe Vaccinale Regionale** e l'alimentazione del **Fascicolo Sanitario Elettronico (FSE 2.0)**.

---

## 2. Burocrazia e Ciclo di Vita delle Ricette e dei Flussi SSN

Per operare in convenzione SSN, il software della farmacia deve gestire rigorosi adempimenti burocratici e flussi di rendicontazione:

### Ciclo operativo della Ricetta Dematerializzata (NRE)

1. **Presa in carico (Visualizzazione):** Il software invia NRE (Numero di Ricetta Elettronica) e Codice Fiscale del paziente al gateway SOLE. Il sistema verifica l'esistenza e la validità della ricetta, la "blocca" temporaneamente per quella farmacia e restituisce l'XML con i principi attivi/prestazioni prescritte, le esenzioni e le eventuali note AIFA.
2. **Validazione e Tariffazione:** Scansionando i codici AIC e le targature (DataMatrix) dei farmaci o codificando la prestazione specialistica (es. ECG/Holter su ricetta SSN), il sistema verifica la congruenza con la prescrizione e calcola le quote di partecipazione (ticket regionale o differenza di prezzo rispetto al farmaco equivalente).
3. **Chiusura / Erogazione:** Alla chiusura dell'operazione, il software invia il messaggio sincrono di "Erogazione" a SOLE con i codici delle fustelle dispensate o gli estremi della prestazione eseguita. La ricetta viene chiusa a livello nazionale per impedirne il doppio utilizzo.
4. **Annullamento / Ripristino:** Gestione dei flussi di storno in caso di errore materiale dell'operatore, con riapertura della ricetta sul nodo regionale/centrale.

### Gestione DPC, Flussi Contabili (DCR) e Art. 50

* **DPC (Distribuzione Per Conto):** In Emilia-Romagna i farmaci ad alto costo acquistati direttamente dalle AUSL ma dispensati dalle farmacie richiedono web services specifici per gestire la giacenza virtuale AUSL, il riordino automatico ai depositi e la rendicontazione separata.
* **Rendicontazione Mensile (DCR - Distinta Contabile Riepilogativa):** A fine mese, i dati delle ricette farmaceutiche e delle prestazioni della Farmacia dei Servizi erogate in convenzione vengono aggregati per singola AUSL di competenza (es. AUSL Bologna, AUSL Modena, AUSL Romagna) per generare i tracciati contabili necessari alla liquidazione dei rimborsi.
* **Flusso Art. 50 e Spese Sanitarie (730 Precompilato):** Trasmissione periodica al Sistema TS dei dati relativi alle ricette SSN e agli scontrini parlanti/fatture per la detraibilità fiscale del cittadino.

---

## 3. Specifiche Tecniche di Sicurezza, Identità e Rete

Per collegarsi ai Web Services di SOLE / Lepida e al FSE 2.0, l'infrastruttura software deve soddisfare stringenti requisiti di sicurezza:

* **Connettività di Rete:** L'accesso agli ambienti di produzione in Emilia-Romagna avviene tramite **Rete Lepida** (connettività certificata della farmacia) oppure tramite tunnel **VPN IPsec/SSL** censiti e autorizzati.
* **Certificati Digitali X.509 (mTLS):** Tutte le comunicazioni viaggiano su protocollo HTTPS con **mutua autenticazione SSL/TLS**. Ogni farmacia possiede un certificato digitale X.509 rilasciato dall'ente regionale/MEF che firma il canale di trasporto.
* **Autenticazione Forte Operatore (2FA / SAML 2.0 / JWT):** In conformità alle direttive MEF e FSE 2.0, non è sufficiente identificare la farmacia; ogni chiamata deve attestare l'identità del singolo farmacista operatore al banco:
  * Integrazione con **SPID Professionale (Livello 2/3)**, **CIE** o **Smart Card / CNS** (tramite lettore locale e middleware PKCS#11).
  * Generazione di **asserzioni SAML 2.0** o **token JWT (JSON Web Token)** firmati, inseriti negli header delle richieste SOAP/REST.

---

## 4. Standard Clinici e Interoperabilità FSE 2.0 (HL7 / IHE)

Nell'architettura **FSE 2.0** (regolata dai decreti attuativi PNRR e recepita da Lepida), i referti di telemedicina, gli esiti POCT e le vaccinazioni devono essere inviati come documenti clinici strutturati e validati semanticamente:

### Formati Documentali e API

* **HL7 CDA Rel. 2 (Clinical Document Architecture):** Standard XML obbligatorio per i referti clinici (Referto di Specialistica Ambulatoriale per ECG/Holter, Referto di Laboratorio per autoanalisi, Certificato Vaccinale).
  * **Header CDA2:** Contiene i metadati strutturati (dati anagrafici paziente, codice farmacia erogatrice, dati del medico refertante, identificativo univoco del documento).
  * **Body CDA2:** Contiene sia i dati codificati sia il documento visibile in formato **PDF/A**.
* **HL7 FHIR (R4) e API REST/JSON:** Utilizzati per le interazioni moderne con il gateway FSE 2.0, come la verifica sincrona del consenso dell'assistito (`Consent`), la registrazione degli eventi e la gestione dei metadati (`DiagnosticReport`, `Observation`, `Immunization`, `Patient`).
* **Profili IHE XDS.b (SOAP/XML):** Utilizzati per il deposito e la registrazione dei documenti nel repository del Fascicolo Sanitario (`Provide and Register Document Set-b`).

### Vocabolari Controllati e Firma Digitale

* **Codifiche Obbligatorie:** Ogni prestazione e risultato deve essere mappato con terminologie standard: **LOINC** (per esami e osservazioni cliniche), **ICD-9-CM / Nomenclatore Tariffario Regionale RER** (per prestazioni SSN), **AIC / ATC** (per farmaci e vaccini).
* **Firma Digitale dei Referti:** I referti medici (es. cardiologici) devono essere firmati digitalmente dal medico specialista in formato **PAdES** (PDF firmato) o **CAdES** (`.p7m`) prima dell'incapsulamento nel file HL7 CDA2.

---

## 5. Iter Step-by-Step per l'Accreditamento e il Collaudo

Esistono due strade per operare: integrarsi a valle di un gestionale esistente (nessun accreditamento pubblico, ma accordi commerciali/API con le software house) oppure accreditarsi direttamente presso la Regione

### Fasi dell'Accreditamento Diretto

1. **Registrazione come Software House:**
   * Iscrizione sul portale del **Sistema Tessera Sanitaria (MEF)** come produttore di software sanitario.
   * Apertura del tavolo tecnico con **Lepida S.c.p.A.** (Area Sanità Digitale / Rete SOLE) per richiedere i pacchetti di specifiche tecniche (WSDL, schemi XSD, file **Schematron** per la validazione degli XML HL7 CDA2 e guide FSE 2.0).
2. **Sviluppo del Gateway Sanitario Isolato:**
   * Si consiglia di isolare tutta la logica certificata (gestione certificati X.509, token SAML/JWT, conversione HL7 CDA2/FHIR, chiamate SOAP/REST) in un microservizio dedicato, separato dal cuore AI/UI, per evitare di dover ripetere i collaudi ad ogni aggiornamento applicativo.
   * Integrazione di validatori locali (es. Schematron / Gazelle) per verificare la conformità formale e semantica degli XML prima dell'invio.
3. **Esecuzione della Suite di Collaudo (*SOLE Test / FSE Test*):**
   * Lepida fornisce credenziali, certificati X.509 di prova ed endpoint di collaudo.
   * Il software deve superare una batteria di **casi d'uso obbligatori**: verifica consenso paziente (presente vs negato), invio referto HL7 CDA2 e ricezione protocollo FSE, sostituzione/annullamento documento già inviato, gestione degli errori terminologici e circolarità assistiti fuori regione (via INI).
4. **Consegna dei Log e Nulla Osta:**
   * Esportazione dei log completi (buste SOAP/HTTP Request e Response firmate e timestampate) e trasmissione al team tecnico di Lepida.
   * Dopo la verifica positiva, rilascio della certificazione di conformità e abilitazione agli endpoint di produzione.
5. **Delega Operativa della Singola Farmacia (Go-Live):**
   * Il titolare di ogni farmacia cliente accede al portale regionale SOLE / Sistema TS, associa il software come **applicativo delegato** per la propria sede e carica il certificato X.509 di produzione della farmacia.
