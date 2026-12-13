# Come funziona il Banco digitale

Il Banco digitale è uno strato che si appoggia al WhatsApp Business della farmacia. I pazienti scrivono alla farmacia come fanno già. Claude legge le chat, capisce cosa chiedono e le mette in ordine. Al farmacista propone la risposta e il passo successivo: è lui che decide e invia.

## Perché si parte da WhatsApp

I farmacisti ci hanno detto che i pazienti installano le app a fatica e le usano poco. WhatsApp invece lo usano già tutti, anche gli anziani e i figli che li assistono. Partire da lì ha tre vantaggi:

- il paziente non deve installare niente, né imparare uno strumento nuovo;
- la farmacia non deve convincere nessuno prima di vedere un risultato;
- in farmacia le chat arrivano già, oggi su un telefono al banco: il Banco digitale le rende gestibili.

## Il giro di un messaggio

1. **Arriva.** Un messaggio arriva da WhatsApp, dall'app o dal link: testo, foto della ricetta, foto della tessera sanitaria, a volte un vocale.
2. **Claude lo legge** e capisce di cosa si tratta: una ricetta da preparare, una domanda per il farmacista, una domanda pratica (orari, prezzi), la risposta a un promemoria. Ne ricava i dati che servono: codice fiscale, NRE, ritiro o consegna, orario, chi scrive per conto di chi.
3. **Claude lo smista da solo**, senza passare da una casella di ingresso:
   - una ricetta diventa un ordine in **Ordini**, nella colonna *Da verificare*;
   - una domanda clinica diventa un **consulto** in **Consulti**;
   - un pagamento aggiorna l'ordine;
   - la risposta a un promemoria diventa un ordine in **Ordini** («preparamelo», «portamelo a casa», «va bene così»); «ne ho ancora» rimanda il promemoria di 7 giorni; «mi serve la ricetta» diventa un ordine in attesa della ricetta del medico; il «sì» di chi vuole essere seguito va in cima a **Pazienti**;
   - quello che non riesce a smistare va in **Da chiarire**: i messaggi che non ha capito, le ricette senza un codice fiscale leggibile e le domande generiche (orari, prezzi), con la risposta pronta.

   Smistare non vuol dire rispondere: in ogni sezione il farmacista decide e ogni messaggio al paziente passa da lui. In *Da chiarire*, la scheda *Smistati da Claude* mostra dove è andato ogni messaggio della giornata.
4. **Il lavoro va avanti** nella board degli ordini (*Da verificare*, *Da pagare*, *In preparazione*, *Pronti al banco*, *Consegne*). Ad ogni passo Claude prepara il messaggio per il paziente: link di pagamento, «è pronto», «il fattorino è partito».
5. **Nessun messaggio parte da solo.** Ogni testo passa da una finestra di controllo, dove il farmacista può modificarlo, e parte con la firma di chi è collegato.

Su ogni elemento (ordine, consulto, ritiro, prenotazione) si vede l'ultimo messaggio che lo riguarda, come in una chat. Il farmacista capisce a che punto è senza aprire WhatsApp.

### Esempio: la tessera sanitaria in foto

Una figlia manda la foto della tessera sanitaria del padre: «le ricette le ha già fatte il medico».

- Claude legge il codice fiscale dalla foto e propone «Crea l'ordine».
- L'ordine entra in *Da verificare* con la foto della tessera e il codice fiscale da copiare. Manca l'NRE, quindi il farmacista ha due strade:
  - lo inserisce dopo averlo cercato nel gestionale;
  - lo chiede al paziente con un clic, sempre per messaggio.
- Il link di pagamento si può mandare solo dopo che l'NRE c'è.
- Se la foto è sfocata e il codice non si legge, il messaggio resta in **Da chiarire** con «Chiedi di rimandare la tessera»: un messaggio già scritto chiede una foto migliore o il codice scritto. Quando la nuova foto arriva, Claude la legge e mette l'ordine in **Ordini**.

## Cosa fa Claude e cosa no

| Claude | Il farmacista |
| --- | --- |
| Legge le chat e le foto, ne ricava i dati | Verifica la ricetta nel gestionale |
| Propone dove va ogni messaggio e il passo successivo | Decide e clicca |
| Scrive le risposte e gli avvisi per il paziente | Li controlla, li modifica e li invia con la sua firma |
| Segnala cosa manca (NRE, codice fiscale, foto illeggibile) e cosa è in ritardo | Chiede al paziente o completa |

Claude non verifica le ricette, non dà consigli clinici e non manda niente da solo.

## Il menu, voce per voce

In cima alla pagina c'è la ricerca del paziente, disponibile da ogni voce. Il badge «Ex ASL» accompagna il nome del paziente in Ordini, Da chiarire, Agenda e Pazienti. A sinistra ci sono le voci del lavoro di ogni momento. In fondo, sotto **Gestione**, ci sono quelle che si aprono ogni tanto, e sotto ancora il farmacista collegato. Ogni voce mostra un numero. Un pallino arancione compare solo se lì c'è qualcosa in ritardo. In cima alla pagina una riga dice quante cose sono in ritardo e si apre con un clic.

| Voce | A cosa serve | Cosa ci fa il farmacista | Perché |
| --- | --- | --- | --- |
| **✦ Modalità agente** | La chat con Claude, in un pannello a destra accanto al lavoro. Si ripiega in una striscia sottile con «Chiudi» e si riapre dalla striscia o dalla voce del menu; il pannello ricorda se l'avevi lasciato aperto | Chiede in parole sue: «crea l'ordine di Carla», «avvisa Ivo», «quanti ordini ho?». Claude fa l'operazione e i messaggi passano comunque dal controllo | Fa risparmiare clic a chi è al banco con la fila |
| **Home** | La prima voce del menu e la pagina che si apre. In alto cinque riquadri: valore generato nel mese (compensi e margini) con la differenza da ottobre, il canone (campo modificabile, con un valore d'esempio), il ritorno «× N», le ore di lavoro risparmiate e i cronici attivi. Sotto, *Cose da fare*: una lista unica con ordini, consulti, prestazioni e messaggi da chiarire, prima i ritardi e poi dalla più vecchia. In fondo quello che c'è da sistemare nei dati: prestazioni da rendicontare, sospesi da chiudere, verifiche dei dispositivi, consensi mancanti, campagne in bozza | Guarda quanto rende il banco digitale e apre la cosa più urgente con un clic | Il farmacista vede subito il ritorno sul canone e da dove cominciare |
| **Da chiarire** | Solo quello che Claude non ha saputo smistare: messaggi che non ha capito, ricette senza codice fiscale leggibile, domande generiche. In una seconda scheda, *Smistati da Claude*, dove è finito ogni messaggio | Per i messaggi non capiti manda la domanda di chiarimento già scritta, oppure sceglie lui dove vanno (ordine, consulto, risposta). Per le domande generiche controlla la risposta e la invia | Il farmacista non apre più ogni messaggio per spostarlo: guarda solo i casi dubbi, e il resto lo trova già al suo posto |
| **Ordini** | Una board unica, dalla ricetta alla porta di casa: *Da ricordare*, *Da verificare*, *Da pagare*, *In preparazione*, *Pronti al banco*, *Consegne*. *Da ricordare* è il primo passo della board: terapie e pacchetti che finiscono, piani terapeutici in scadenza, ex ASL da contattare o che non ritirano (le prime tre, le altre con «Vedi tutti») | Verifica la ricetta, mette il totale, manda il link di pagamento, segna pronto, affida il giro al fattorino della farmacia. Nella stessa board ci sono i ritiri DPC, i pacchetti cronici, i farmaci che mancavano e il click & collect | Rendere più snella l'esperienza del paziente: manda la ricetta in chat, paga dal link e ritira quando è pronta o la riceve a casa, senza code né passaggi a vuoto |
| **Consulti** | Le domande per il farmacista: interazioni, dosi dimenticate, sintomi | Legge la domanda, risponde con le frasi pronte o richiama. Il contesto del paziente è a portata di mano | Rendere più snella l'esperienza del paziente: chiede al proprio farmacista per messaggio, senza venire in farmacia o telefonare, e riceve una risposta firmata |
| **Agenda** | Chi passa al banco oggi e domani: vaccini, screening, test, ritiri con orario. Tutto in una pagina, senza schede: *Da confermare*, *Passano oggi*, *Domani*, *Telemedicina* (Holter ed ECG con il referto del cardiologo) e *Da proporre*, i controlli periodici dei pazienti seguiti: quelli che si fanno in farmacia (ECG, test, holter) diventano una prenotazione, per il laboratorio basta il promemoria | Conferma le prenotazioni, chiede il certificato, segna «fatto». Segue Holter ed ECG dall'applicazione al referto e richiama chi ha una segnalazione del cardiologo. A ogni visita trova un prodotto senza ricetta da suggerire a voce | Ogni prestazione è pagata (6,70 € l’antinfluenzale, 10,40 € l’anti-Covid); la telemedicina è un servizio privato con margine (un Holter cardiaco a 60 € con 22 € di refertazione); ogni visita è un’occasione di vendita al banco |
| **Pazienti** *(Gestione)* | Solo la rubrica. In cima chi ha risposto «sì» e vuole essere seguito; poi i pazienti seguiti con anagrafica, terapie, esami periodici, consensi e pacchetti; i contatti non ancora seguiti in fondo | Aggiunge chi ha detto sì, cerca, filtra (cronici, con pacchetto, ex ASL, con sospesi), apre la scheda, propone a un contatto di seguirlo. | Il lavoro sui pazienti si fa in Ordini e Agenda; qui c'è il riepilogo; qui restano i dati. |
| **Prestazioni** *(Gestione)* | Le prestazioni che offre la farmacia: tariffe, prezzi, costo di refertazione e margine, con la rendicontazione alla Regione | Cambia tariffe e prezzi, rendiconta il mese. | L'agenda del giorno è in Agenda. |
| **Dispositivi** *(Gestione)* | Il registro di holter, ECG e strumenti, con matricola, verifica tecnica e stato | Aggiunge un dispositivo, lo mette in manutenzione. | Chi è in manutenzione non compare negli orari prenotabili. |
| **Campagne** *(Gestione)* | Un solo elenco di azioni della farmacia verso i pazienti con il consenso, ognuna con un chip: *Automatica* (messaggio che parte da solo a una condizione, come il vaccino antinfluenzale dai 60 anni), *Consiglio* (quando l'ordine contiene X, proponi Y) e *A mano* (messaggio a un gruppo, quando decidi tu). Sotto, il listino dei prodotti senza ricetta | Crea e modifica con lo stesso modulo: prima l'azione, poi la condizione, poi destinatari e messaggio (o il prodotto, per i consigli). Attiva, mette in pausa, manda. Toglie un prodotto dal listino; i farmaci restano «solo al banco». | I consigli non partono da soli: compaiono nell'ordine e li propone la farmacista. |
| **Magazzino e prezzi** | Quattro schede: *Scadenze e scorte* con il *Radar scadenze* (i lotti che non si venderanno in tempo, ordinati per euro a rischio, con una casella per fare domande), *Riordini*, *Offerte del grossista* e *Regole e guardrail*. Per ogni lotto Claude propone uno sconto entro i limiti e una campagna ai pazienti con il consenso; l'avviso in cassa mostra il prezzo nuovo al banco. Il livello di delega si sceglie in *Regole e guardrail*: manuale, differito o automatico entro limiti fissati dal titolare. Ogni cambio di prezzo resta nel registro e si può annullare | Approva il prezzo e la campagna, solo il prezzo in cassa o ignora. Fissa sconto massimo e margine minimo, prova l'effetto con il simulatore, annulla un cambio dal registro | Meno scaduti e meno magazzino fermo, senza toccare i farmaci con ricetta: prezzi e promozioni valgono solo per OTC, SOP, integratori, dermocosmesi e dispositivi medici. In Home il riquadro *Recuperato dal magazzino* mostra scaduti evitati e magazzino liberato nel mese; le decisioni da prendere sono in **In arrivo** |
| **Catalogo farmaci** *(Strumenti)* | Consultazione del dataset AIFA delle confezioni: 12.501 medicinali e 158.264 confezioni, ricerca per nome, principio attivo, AIC, ATC o ditta, filtri per fornitura, scheda con tutti i dati e le confezioni. I dati sono in `catalogo/`, generati da `../catalogo-aifa/build.py`; in locale serve un server web | | |
| **Farmacista collegato** | Chi è al banco: nome e firma | Entra con il PIN e cambia utente. Ogni messaggio parte con la sua firma | Il paziente sa chi gli ha risposto e resta traccia di chi ha fatto cosa |

## I flussi principali

**Ricetta da WhatsApp, ritiro o consegna**

Il paziente scrive con l'NRE, la foto del promemoria o la tessera sanitaria. Claude crea l'ordine da solo. In **Ordini** l'ordine passa per queste colonne:
1. *Da verificare*: controlla la ricetta, la disponibilità e il totale. Il farmaco lo legge il farmacista nella ricetta (Claude non lo deduce dall'NRE) e lo indica scrivendo il nome o il codice AIC. Dal catalogo del gestionale compaiono il codice AIC, la ditta, la classe, il prezzo, quante confezioni ci sono in magazzino e l'equivalente a prezzo più basso. Se il farmaco non c'è ma l'equivalente sì, lo segnala.
2. *Da pagare*: il link di pagamento parte per messaggio.
3. *In preparazione*: dopo il pagamento.
4. *Pronti al banco*, oppure *Consegne*: giro del fattorino della farmacia (obbligatorio per frigo e stupefacenti).

A ogni passo Claude prepara il messaggio per il paziente.

Nella verifica il farmacista trova il *consiglio del farmacista*: da 2 a 3 prodotti senza ricetta adatti all'ordine, due già scelti. Li propone con un solo messaggio firmato, che non nomina il farmaco ordinato; se il paziente ne vuole uno, «Lo vuole: aggiungi» lo mette nello stesso ordine. Il consiglio non compare per i pazienti fragili e per chi non ha il consenso alle comunicazioni.

Nelle consegne la farmacia chiede € 3,50, gratis sopra € 30 e sempre gratis per chi è segnato come fragile. La scheda dell'ordine e la board mostrano quanto manca alla consegna gratuita, e il messaggio con il link di pagamento lo dice al paziente.

La consegna si chiude solo con una prova: la firma del paziente (o di chi ritira) oppure la foto del pacco, raccolte da Luca sul telefono. La prova resta nell'ordine e nella scheda del paziente.

**Domanda clinica**

Claude apre il consulto da solo. In **Consulti** il farmacista scrive la risposta, partendo dalle frasi pronte, oppure richiama il paziente. Claude segnala i sintomi nuovi da richiamare subito, ma non dà consigli clinici.

**Promemoria e pacchetto cronico**

Il pacchetto cronico ha due parti: quella con ricetta (dispositivi in DPC o con il rimborso) e i prodotti del mese, da 1 a 3 prodotti senza ricetta che il paziente prende comunque (crema per i piedi, salviettine, crema barriera). La scheda del paziente mostra quanto valgono al mese e all'anno. I prodotti si propongono solo a chi ha dato il consenso alle comunicazioni commerciali; ai pazienti fragili non si propone niente in automatico. Il ritiro al banco è la scelta di partenza: la consegna va nel giro del giovedì, gratuita solo per anziani soli, non autosufficienti o in zona rurale, con il motivo scritto.

1. In **Ordini**, nella colonna *Da ricordare*, quando una terapia o un pacchetto sta per finire, parte il promemoria su WhatsApp, con un testo neutro che non nomina il farmaco. Per il pacchetto elenca i prodotti del mese. Se il paziente ha il consenso alle comunicazioni commerciali e non è fragile, il promemoria può portare anche l'offerta del mese (mai legata alla terapia); il farmacista la toglie con un clic.
2. Claude legge la risposta e la smista da solo:
   - «Va bene così» o «Preparamelo»: diventa un ordine tra i Nuovi di **Ordini** (per il pacchetto, con i prodotti del mese);
   - «Senza qualcosa»: l'ordine del pacchetto parte senza quel prodotto;
   - «Portamelo a casa»: l'ordine va nel giro dei cronici del giovedì;
   - «Ne ho ancora»: il promemoria si rimanda di 7 giorni, senza lavoro per il farmacista;
   - «Mi serve la ricetta»: diventa un ordine in **Ordini**, con la ricetta da chiedere al medico.
3. Il pacchetto si lavora in **Ordini** come gli altri.

**Da contatto a paziente seguito**

Chi scrive o ordina per la prima volta è un contatto: compare in fondo alla rubrica, in **Pazienti**, ma non riceve promemoria.
1. Quando il farmacista risponde a un contatto, nella finestra del messaggio Claude suggerisce di aggiungere una frase legata a quello che il paziente ha chiesto. Per esempio: «Se vuole, quando questa confezione sta per finire le scriviamo noi e la trova già pronta. Ci risponda sì e da oggi la seguiamo noi.» Il farmacista la aggiunge con un clic, la toglie o sceglie «Non ora». La proposta parte una volta sola per paziente.
2. Se il paziente risponde sì, la risposta va in cima a **Pazienti**, con «Aggiungi ai pazienti».
3. Il paziente passa tra i seguiti, con le terapie ricavate dai suoi ordini, e riceve un messaggio di conferma che spiega come smettere.

Da **Pazienti** si può anche proporre a un contatto di seguirlo con un messaggio a parte, ma il momento migliore è dentro una risposta.

**Farmaci in DPC e farmaci che mancavano**

Il farmaco si ordina al distributore o al grossista e compare in **Ordini**, colonna *In preparazione*. Quando arriva passa in *Pronti al banco*, con «Avvisa il paziente». Se il paziente ha concordato un orario lo trova anche in **Prestazioni**, tra chi passa oggi.

**Prestazioni**

1. La prenotazione arriva dall'app, dal link o da WhatsApp.
2. In **Agenda** si conferma, chiedendo il certificato se serve.
3. Il giorno stesso si segna «fatto».
4. A fine mese si rendiconta alla Regione dalla **Home**, in fondo alle *Cose da fare*.

**Telemedicina**

Holter pressorio, Holter cardiaco ed ECG sono servizi privati, a prezzo della farmacia, con il referto di un cardiologo a distanza.
1. La prenotazione propone solo gli orari in cui c'è un dispositivo libero. Il registro è in **Dispositivi**, nel gruppo Gestione: chi è in manutenzione non conta.
2. In **Agenda**, sezione *Telemedicina*, la prestazione passa per: prenotato, dispositivo applicato, da riconsegnare, in refertazione, referto arrivato, consegnato al paziente. A ogni passo Claude prepara il messaggio da validare.
3. Il referto si apre dalla prestazione. Al paziente va un link protetto, non il PDF su WhatsApp.
4. Se il cardiologo segnala un'anomalia, la prestazione va in cima come «Da richiamare», con un messaggio che invita a sentire il medico. Claude non interpreta il referto.

**Pazienti passati dalla ASL**

In **Pazienti** ogni paziente ex ASL ha il badge «Ex ASL» e segue tre passi; quelli che chiedono un’azione compaiono in **Ordini**, nella colonna *Da ricordare*:
1. *Da contattare*: messaggio di benvenuto;
2. *Benvenuto inviato*: si aspetta il primo ritiro;
3. *Seguito ogni mese*: con i promemoria.

Chi non ritira da più di 40 giorni viene segnalato, con «Ricontattalo».

## Dall'interprete all'app

WhatsApp resterà a lungo il canale principale: per molti pazienti, gli anziani soprattutto, sarà l'unico. Il Banco digitale deve funzionare bene anche se nessuno installa l'app, e l'app arriva dopo, per chi la vuole. Quando il rapporto c'è, la farmacia propone l'app ai pazienti che tornano spesso: i cronici, chi ha un pacchetto cronico, chi assiste un genitore. Al paziente l'app dà:

- le terapie e le scorte in un posto solo (il motore di Armadietto);
- l'avviso quando un farmaco sta per finire;
- l'ordine con l'NRE già compilato, la prenotazione delle prestazioni, la chat con la farmacia.

Alla farmacia una richiesta dall'app arriva già ordinata, con tutti i dati: non serve interpretarla e non ci sono errori di lettura.

## Il prezzo spinge verso l'app

Gestire una chat WhatsApp costa più di gestire una richiesta dall'app, per due motivi:

- **intelligenza artificiale:** ogni messaggio, foto o vocale va letto e interpretato da Claude;
- **WhatsApp Business:** Meta fa pagare alcuni messaggi della farmacia, in particolare quelli inviati fuori dalle 24 ore dall'ultimo messaggio del paziente (promemoria, avvisi) [da verificare sul listino Meta in vigore].

Per questo l'abbonamento potrebbe avere due voci:

- **richieste da WhatsApp**, con un costo per conversazione o una soglia mensile inclusa;
- **richieste dall'app**, a un costo più basso o comprese nel canone.

Così la farmacia ha un motivo economico per proporre l'app al banco. Il paziente che non la vuole continua a usare WhatsApp, e la farmacia lo serve lo stesso.

**Da stimare:** il costo medio di AI per conversazione (testo, foto, vocale), il costo dei messaggi WhatsApp per farmacia al mese e la quota di pazienti che passano all'app dopo 3 e 6 mesi.

## Come aprirlo

Apri `index.html` nel browser: è un solo file, senza dipendenze, con dati di esempio (Farmacia Rossi, pazienti inventati). Si entra scegliendo il farmacista e scrivendo un PIN qualsiasi di 4 cifre. «Simula arrivo», in alto, fa arrivare messaggi, ordini, consulti e pagamenti. Aperto come artifact su claude.ai, Claude legge davvero i messaggi WhatsApp simulati e risponde in modalità agente.

Il contesto normativo, la concorrenza e il modello di business sono nel [README principale](../README.md).
