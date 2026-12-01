# Brainstorming — Corrieri e Farmacia dei Servizi (Emilia-Romagna)

Dec 1, 2026 · @Mattia

## Contesto

Partiamo in Emilia-Romagna con un software per farmacie che porta i servizi digitali al paziente con il nome della farmacia. Il paziente entra tramite app (Armadietto esteso), link o WhatsApp.

Questo brainstorming raccoglie tre filoni emersi finora:

- **Consegna a domicilio:** come gestire i corrieri e cosa permette la normativa.
- **Farmacia dei servizi:** cosa prevede l'accordo integrativo regionale 2026–2029 e cosa porta davvero soldi alla farmacia.
- **Promemoria su WhatsApp:** avvisare il paziente quando un farmaco sta per finire.

Sono idee da validare con titolari e Federfarma, non decisioni prese.

## Gestione dei corrieri

La consegna dei farmaci con ricetta è possibile solo se la ricetta viene spedita in farmacia e il corriere si limita a trasportare un pacco sigillato. Il software porta il numero di ricetta (NRE) al farmacista: non riconosce né valida la ricetta.

**Cosa dice la normativa**

- La vendita online dei farmaci con ricetta è vietata (art. 112-quater, d.lgs. 219/2006). La consegna a domicilio da una farmacia fisica è un'altra cosa.
- In Emilia-Romagna le farmacie convenzionate possono organizzare la consegna, ma la ricetta va spedita in farmacia. Il servizio è soggetto ai controlli dell'AUSL.
- L'accordo regionale 2026–2029 non parla di consegna a domicilio.
- Modelli simili esistono già: Pharmap (anche con Poste Italiane) e Pharmercure accettano il numero di ricetta e consegnano.

**Il nodo Glovo**

- Gli accordi Glovo–farmacie trovati riguardano solo prodotti senza ricetta e parafarmaco.
- Da verificare con Glovo: esiste un servizio di solo trasporto via API? Le condizioni ammettono farmaci con ricetta? Chi risponde di smarrimenti o consegne sbagliate?

**Idee**

- Un livello "corriere" intercambiabile: Glovo, Uber Direct, Stuart, PonyU, corriere proprio della farmacia. Se un corriere dice no, il prodotto non si ferma.
- Pacco sigillato e anonimo: il rider non vede ricetta né contenuto.
- Pagamento (ticket e quota del paziente) incassato prima, nell'app, mai dal rider.
- Codice di conferma alla consegna, per sapere chi ha ritirato.
- Esclusi o da valutare: stupefacenti, farmaci da frigo (catena del freddo), farmaci molto costosi.
- Consegne raggruppate per i pacchetti mensili dei pazienti cronici: un giro programmato costa meno di tante consegne urgenti.
- Prima versione: ritiro in farmacia per i farmaci con ricetta, consegna solo per i prodotti senza ricetta. La consegna dei farmaci con ricetta arriva dopo la verifica legale.

## Farmacia dei servizi in Emilia-Romagna

I soldi veri per la farmacia arrivano dai volumi ricorrenti (pazienti cronici, DPC, pacchetti mensili) e dalle visite in farmacia, non dalle tariffe dei singoli servizi. La "farmacia dei servizi" è il modello che fa della farmacia un presidio sanitario: dal 2026 è stabile nel SSN, con 50 milioni l'anno a livello nazionale, e ogni Regione decide servizi e tariffe con un accordo integrativo.

**Cosa paga la Regione (accordo 2026–2029, IVA esclusa)**

| Servizio | Compenso alla farmacia |
| --- | --- |
| DPC farmaci, per confezione | 3,20 € (2026) → 3,57 € (2027) → 3,77 € (2028) → 3,97 € (2029) |
| DPC farmaci, tariffa maggiorata (farmacie piccole o nuove) | da 3,88 € (2026) a 4,86 € (2029) |
| Vaccino anti-Covid | 10,40 € a dose |
| Antinfluenzale e dTpa | 6,70 € a dose, 7,50 € dal 2028 |
| Dispositivi (diabete, incontinenza, stomie) in DPC | 5,74 € per pacchetto mensile a paziente (6,40 € maggiorata) |
| Dispositivi forniti dalla farmacia | prezzo al pubblico meno il 18% |
| FarmaCUP, telerefertazione cardiologica, test | tariffe in delibere precedenti, da recuperare |
| Screening colon-retto | tariffa da definire entro il 31/12/2026 |

**Cosa porta soldi, in ordine**

1. **7.400 pazienti che passano dalla ASL alla farmacia** (farmaci di fascia A extra PHT). Si dispensano come ricette SSN, con un margine di solito più alto della tariffa DPC. Sono cronici che tornano ogni mese.
2. **DPC:** poco a confezione, ma tanti volumi. La farmacia non anticipa il costo del farmaco.
3. **Pacchetti mensili di dispositivi:** ricorrenti, fino a due mesi di fabbisogno alla volta.
4. **Vaccini e altri servizi:** rendono poco, ma portano gente in farmacia.
5. **Guadagno indiretto:** ogni visita è un'occasione di vendita di parafarmaco e prodotti senza ricetta, con margine deciso dal titolare.

**Altri spunti dall'accordo**

- **Ministock:** la Regione fisserà una lista di farmaci e dispositivi da tenere sempre in scorta minima.
- **Piani terapeutici informatizzati:** un'infrastruttura regionale collegata ai gestionali delle farmacie, senza piattaforma unica. La nostra integrazione passa dai gestionali.
- **Vaccini:** solo dai 18 anni; per la dTpa va verificato prima il certificato vaccinale.
- **Nessun compenso regionale** per aderenza alla terapia o telefarmacia: se li offriamo, sono servizi a pagamento o valore aggiunto per la farmacia.

Fonte: schema di accordo integrativo regionale tra Regione Emilia-Romagna, Federfarma e Assofarm (DGR 1117/2026), in vigore dal 1° luglio 2026.

## Promemoria su WhatsApp: "sta per finire"

La farmacia avvisa il paziente su WhatsApp qualche giorno prima che un farmaco o un pacchetto mensile finisca, e il paziente risponde con un tocco. È il canale che i pazienti usano già con la farmacia, e trasforma un'urgenza ("l'ho finito, ce l'avete?") in un ritiro programmato.

&#91;embedded content: flusso del promemoria WhatsApp · 3 risposte possibili\]

In ogni caso il percorso finisce con una busta preparata in anticipo, non con un paziente al banco che scopre il farmaco mancante.

**Da dove sappiamo che sta per finire**

- Dalla data dell'ultimo ritiro + confezioni + posologia: il calcolo che fa già Armadietto.
- Dal piano terapeutico dei dispositivi (pacchetto mensile) e dai ritiri DPC.
- Dal paziente stesso, che può dire "ne ho ancora per una settimana".

**Come risponde il paziente**

- **"Preparamelo":** la farmacia prepara la busta e avvisa quando è pronta.
- **"Mi serve la ricetta":** promemoria per chiederla al medico, poi invio del numero di ricetta.
- **"Ne ho ancora":** il promemoria si sposta in avanti.
- **"Portamelo a casa":** se la consegna è attiva per quel farmaco.

**Perché vale per la farmacia**

- Tiene il paziente cronico legato alla farmacia.
- Ordini programmati al grossista invece di urgenze, meno mancanti.
- Buste preparate nelle ore tranquille, meno attesa al banco.
- Ogni ritiro è una visita in più in farmacia.

**Vincoli da verificare**

- Serve la WhatsApp Business Platform (API), non l'app normale: messaggi su modello approvato, con un costo per messaggio.
- Consenso esplicito del paziente a ricevere i promemoria (GDPR, dati sanitari).
- Messaggi "neutri": niente nome del farmaco nel testo ("un prodotto della tua terapia sta per finire"), dettagli solo nell'app o al banco.
- Le policy di Meta sui contenuti sanitari e sui farmaci vanno lette prima di costruire il flusso.
- Il software non prescrive né rinnova ricette: ricorda solo di chiederle al medico.

## Idee di prodotto e priorità

Il filo comune è un unico flusso per i pazienti cronici: richiesta, pacchetto pronto, ritiro o consegna. Tutto il resto si appoggia lì sopra.

**Prima versione**

- Ricezione del numero di ricetta da app, link o WhatsApp, pronta da validare per il farmacista.
- Pazienti cronici e pacchetti mensili, con il promemoria "sta per finire".
- Ritiri DPC: prenotazione, avviso "è arrivato", ritiro.
- Farmaci mancanti: lista d'attesa e avviso automatico.
- Sospesi: farmaci dati in anticipo senza ricetta, con sollecito al paziente e vista del valore aperto per il titolare.

**Seconda fase**

- Prenotazione dei servizi (vaccini, telerefertazione, test) con verifica dei requisiti, per esempio età e certificato vaccinale.
- Chat con il farmacista, con smistamento dell'agente AI.
- Consegna a domicilio tramite il livello corriere intercambiabile.

**Terza fase**

- Click & collect per parafarmaco e farmaci senza ricetta.
- Campagne verso i pazienti iscritti (con consenso marketing separato).
- Dashboard per il titolare: pazienti cronici attivi, sospesi aperti, avvisi di scorta minima (ministock), quaderno delle consegne tra i turni.

**Messaggio commerciale**

"Prendi e tieni i pazienti cronici, gestisci più ritiri con lo stesso personale, togli i dati sanitari da WhatsApp personali."

## Domande aperte e prossimi passi

- [ ] Federfarma Bologna: tariffe di FarmaCUP, telerefertazione e test; regole sulla consegna a domicilio; serve una comunicazione all'AUSL?
- [ ] Verifica legale sulla consegna dei farmaci con ricetta e sul trattamento dei dati sanitari (GDPR, accordo con la farmacia come responsabile del trattamento).
- [ ] Glovo e altri corrieri: solo trasporto via API? Farmaci con ricetta ammessi? Responsabilità?
- [ ] WhatsApp Business Platform: costi per messaggio, modelli approvabili, policy Meta sui contenuti sanitari.
- [ ] Gestionali delle farmacie: quali usano le farmacie emiliane e come ci si integra (almeno export)?
- [ ] 5–10 interviste a titolari di Bologna e provincia, urbane e rurali. Domande chiave: quanti sospesi avete aperti? Quante telefonate al giorno per ricette e mancanti? Quanti pazienti cronici?
- [ ] Stimare il margine sui 7.400 pazienti che passano dalla ASL alla farmacia, per costruire il caso economico.
