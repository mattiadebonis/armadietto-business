# Come funziona il Banco digitale

Il Banco digitale è uno strato che si appoggia al WhatsApp Business della farmacia. I pazienti scrivono alla farmacia come fanno già. Claude legge le chat, capisce cosa chiedono e le mette in ordine. Al farmacista propone la risposta e il passo successivo: è lui che decide e invia.

## Perché si parte da WhatsApp

I farmacisti ci hanno detto che i pazienti installano le app a fatica e le usano poco. WhatsApp invece lo usano già tutti, anche gli anziani e i figli che li assistono. Partire da lì ha tre vantaggi:

- il paziente non deve installare niente, né imparare uno strumento nuovo;
- la farmacia non deve convincere nessuno prima di vedere un risultato;
- in farmacia le chat arrivano già, oggi su un telefono al banco: il Banco digitale le rende gestibili.

## Il giro di un messaggio

1. **Arriva.** Un messaggio WhatsApp entra in **In arrivo**: testo, foto della ricetta, foto della tessera sanitaria, a volte un vocale.
2. **Claude lo legge** e capisce di cosa si tratta: una ricetta da preparare, una domanda per il farmacista, una domanda pratica (orari, prezzi), la risposta a un promemoria. Ne ricava i dati che servono: codice fiscale, NRE, ritiro o consegna, orario, chi scrive per conto di chi.
3. **Il farmacista smista con un clic**, sull'azione proposta:
   - una ricetta diventa un ordine in **Ordini**, nella colonna *Da verificare*;
   - una domanda clinica diventa un **consulto**;
   - a una domanda pratica Claude prepara la risposta.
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
- Se la foto è sfocata e il codice non si legge, la scorciatoia in In arrivo è «Chiedi di rimandare la tessera»: un messaggio già scritto chiede una foto migliore o il codice scritto. Quando la nuova foto arriva, torna in In arrivo già letta.

## Cosa fa Claude e cosa no

| Claude | Il farmacista |
| --- | --- |
| Legge le chat e le foto, ne ricava i dati | Verifica la ricetta nel gestionale |
| Propone dove va ogni messaggio e il passo successivo | Decide e clicca |
| Scrive le risposte e gli avvisi per il paziente | Li controlla, li modifica e li invia con la sua firma |
| Segnala cosa manca (NRE, codice fiscale, foto illeggibile) e cosa è in ritardo | Chiede al paziente o completa |

Claude non verifica le ricette, non dà consigli clinici e non manda niente da solo.

## Il menu, voce per voce

A sinistra ci sono le voci del lavoro di ogni momento. In fondo, sotto **Gestione**, ci sono quelle che si aprono ogni tanto, e sotto ancora il farmacista collegato. Ogni voce mostra un numero. Un pallino arancione compare solo se lì c'è qualcosa in ritardo. In cima alla pagina una riga dice quante cose sono in ritardo e si apre con un clic.

| Voce | A cosa serve | Cosa ci fa il farmacista | Perché |
| --- | --- | --- | --- |
| **✦ Modalità agente** | La chat con Claude a tutta pagina | Chiede in parole sue: «crea l'ordine di Carla», «avvisa Ivo», «quanti ordini ho?». Claude fa l'operazione e i messaggi passano comunque dal controllo | Fa risparmiare clic a chi è al banco con la fila |
| **In arrivo** | Solo i messaggi nuovi, da smistare | Legge il messaggio intero e quello che Claude ne ha capito (codice fiscale, NRE, problemi), poi clicca l'azione proposta. Il resto del lavoro si fa nelle altre voci | Centralizza l’ingresso di tutte le richieste (WhatsApp, app, link) in un solo posto, già lette e smistate da Claude: un aiuto al farmacista, che risparmia tempo |
| **Ordini** | Una board unica, dalla ricetta alla porta di casa: *Da verificare*, *Da pagare*, *In preparazione*, *Pronti al banco*, *Consegne* | Verifica la ricetta, mette il totale, manda il link di pagamento, segna pronto, affida al fattorino o al rider. Nella stessa board ci sono i ritiri DPC, i pacchetti mensili, i farmaci che mancavano e il click & collect | Rendere più snella l'esperienza del paziente: manda la ricetta in chat, paga dal link e ritira quando è pronta o la riceve a casa, senza code né passaggi a vuoto |
| **Consulti** | Le domande per il farmacista: interazioni, dosi dimenticate, sintomi | Legge la domanda, risponde con le frasi pronte o richiama. Il contesto del paziente è a portata di mano | Rendere più snella l'esperienza del paziente: chiede al proprio farmacista per messaggio, senza venire in farmacia o telefonare, e riceve una risposta firmata |
| **Prestazioni** | Chi passa al banco oggi e domani: vaccini, ECG, screening, test, ritiri con orario | Conferma le prenotazioni, chiede il certificato, segna «fatto». A ogni visita trova un prodotto senza ricetta da suggerire a voce | Ogni prestazione è pagata (6,70 € l’antinfluenzale, 10,40 € l’anti-Covid) e ogni visita è un’occasione di vendita al banco |
| **Pazienti** *(Gestione)* | I cronici, i pacchetti mensili, i sospesi, i pazienti passati dalla ASL | Manda i promemoria «sta per finire», segue la presa in carico degli ex ASL, decide se un pacchetto va in DPC o dalla farmacia guardando quanto rende | Fidelizzazione: un cronico torna ogni mese per anni. Il promemoria evita che compri altrove; un pacchetto in DPC vale 5,74 € al mese; circa 7.400 pazienti ex ASL in Emilia-Romagna, con margine più alto della DPC |
| **Servizi** *(Gestione)* | Le prestazioni fatte nel mese e i compensi regionali | Prepara la distinta per la Regione con «Rendiconta» | La Regione finanzia i servizi della farmacia, ma vanno organizzati e rendicontati: se non si rendicontano, non vengono pagati |
| **Campagne** *(Gestione)* | I messaggi della farmacia ai pazienti con il consenso | Attiva le campagne automatiche (a una data o a un gruppo, come il vaccino antinfluenzale dai 60 anni), manda quelle a mano e imposta i suggerimenti negli ordini | Vendere di più: le campagne automatiche riempiono l’agenda delle prestazioni, i suggerimenti negli ordini portano margine pieno su prodotti senza ricetta |
| **Farmacista collegato** | Chi è al banco: nome e firma | Entra con il PIN e cambia utente. Ogni messaggio parte con la sua firma | Il paziente sa chi gli ha risposto e resta traccia di chi ha fatto cosa |

## I flussi principali

**Ricetta da WhatsApp, ritiro o consegna**

Il paziente scrive con l'NRE, la foto del promemoria o la tessera sanitaria. In **In arrivo** clicca «Crea l'ordine». In **Ordini** l'ordine passa per queste colonne:
1. *Da verificare*: controlla la ricetta, la disponibilità e il totale.
2. *Da pagare*: il link di pagamento parte per messaggio.
3. *In preparazione*: dopo il pagamento.
4. *Pronti al banco*, oppure *Consegne*: giro del fattorino della farmacia (obbligatorio per frigo e stupefacenti) o rider di un corriere.

A ogni passo Claude prepara il messaggio per il paziente.

**Domanda clinica**

Il messaggio arriva in **In arrivo** e il farmacista clicca «Apri come consulto». In **Consulti** scrive la risposta, partendo dalle frasi pronte, oppure richiama il paziente. Claude segnala i sintomi nuovi da richiamare subito, ma non dà consigli clinici.

**Cronici e pacchetto mensile**

1. In **Pazienti**, quando una terapia o un pacchetto sta per finire, parte il promemoria su WhatsApp, con un testo neutro che non nomina il farmaco.
2. La risposta torna in **In arrivo** con l'azione giusta:
   - «Preparamelo»: il pacchetto si prepara e il ritiro va in agenda;
   - «Portamelo a casa»: entra nel giro dei cronici del giovedì;
   - «Mi serve la ricetta»: messaggio per chiederla al medico;
   - «Ne ho ancora»: il promemoria si rimanda di 7 giorni.
3. Il pacchetto si lavora in **Ordini** come gli altri.

**Farmaci in DPC e farmaci che mancavano**

Il farmaco si ordina al distributore o al grossista e compare in **Ordini**, colonna *In preparazione*. Quando arriva passa in *Pronti al banco*, con «Avvisa il paziente». Se il paziente ha concordato un orario lo trova anche in **Prestazioni**, tra chi passa oggi.

**Prestazioni**

1. La prenotazione arriva dall'app, dal link o da WhatsApp.
2. In **Prestazioni** si conferma, chiedendo il certificato se serve.
3. Il giorno stesso si segna «fatto».
4. A fine mese, in **Servizi**, si rendiconta alla Regione.

**Pazienti passati dalla ASL**

In **Pazienti**, con il filtro «Ex ASL», ogni paziente segue tre passi:
1. *Da contattare*: messaggio di benvenuto;
2. *Benvenuto inviato*: si aspetta il primo ritiro;
3. *Seguito ogni mese*: con i promemoria.

Chi non ritira da più di 40 giorni viene segnalato, con «Ricontattalo».

## Dall'interprete all'app

WhatsApp resterà a lungo il canale principale: per molti pazienti, gli anziani soprattutto, sarà l'unico. Il Banco digitale deve funzionare bene anche se nessuno installa l'app, e l'app arriva dopo, per chi la vuole. Quando il rapporto c'è, la farmacia propone l'app ai pazienti che tornano spesso: i cronici, chi ha un pacchetto mensile, chi assiste un genitore. Al paziente l'app dà:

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
