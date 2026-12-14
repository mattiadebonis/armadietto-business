# Strategia di design del Banco digitale

4 dicembre 2026 · bozza da discutere

Questa strategia parte dalle valutazioni su opportunità e funzionalità (ordini e cronici, servizi e rendicontazione, recupero del margine) e le confronta con il prototipo della dashboard.

## 1. La tesi in una frase

Il Banco digitale non vende consegne: tiene il paziente cronico legato alla sua farmacia e fa sì che ogni contatto digitale porti anche una vendita commerciale, come succede al banco.

Da qui vengono due conseguenze per il design.

- **La consegna è un mezzo, non il prodotto.** Ogni flusso con la consegna deve recuperare quello che il paziente avrebbe comprato passando in farmacia.
- **Il cronico vale più dell'ordine.** Le funzioni che lo trattengono (promemoria, pacchetto, marchio della farmacia) vanno prima delle funzioni che rendono più veloce il singolo ordine.

## 2. Obiettivi e metriche

**Risultato per la farmacia:** più fatturato commerciale ricorrente dai pazienti cronici, senza aumentare il tempo del personale.

**Metrica guida (North Star): cronici attivi.** Sono i pazienti cronici che nel mese hanno ricevuto la terapia dalla farmacia attraverso il Banco digitale, da WhatsApp o dall'app. Misura quello che conta (il paziente resta), anticipa il fatturato e il design la può spostare.

**Metriche che la spingono**

| Metrica | Cosa misura | Dove nasce nel prodotto |
| --- | --- | --- |
| Cronici che rispondono al promemoria | Trattenimento | Pazienti, promemoria «sta per finire» |
| Rinnovi arrivati prima che il farmaco finisca | Trattenimento | Pazienti, pacchetti |
| Ordini con un consiglio accettato | Margine | Ordini, consiglio del farmacista |
| Scontrino medio dei clienti digitali rispetto al banco | Margine, ed è il motivo del canone | Non più nel prototipo |
| Minuti di personale per ordine, DPC e pacchetto | Efficienza | Ordini, Da chiarire |

**Metrica da mostrare al farmacista:** lo scontrino medio di chi ordina in digitale, messo accanto a quello di chi viene al banco. È lei che giustifica il canone, ma richiede un dato che oggi il prodotto non ha: le vendite di cassa (vedi §6).

**Avviso.** Tutte queste metriche contano le persone, non le azioni. «120 cronici attivi» dice più di «900 messaggi gestiti».

## 3. Mappa delle opportunità

Le opportunità sono scritte come le direbbe il farmacista o il paziente, non come funzioni. Ogni ramo è un momento del rapporto.

```
Più fatturato ricorrente dai cronici, a parità di tempo
│
├─ A. «Quando il farmaco sta per finire, il paziente va dove gli è più comodo»
│     ├─ promemoria di rinnovo con il nome della farmacia            [nel prototipo]
│     ├─ offerta del mese nel promemoria, solo con il consenso       [nel prototipo]
│     ├─ piano terapeutico in scadenza                               [nel prototipo]
│     └─ pacchetto cronico, con i prodotti ricorrenti                [nel prototipo]
│
├─ B. «Se il farmaco arriva a casa, perdo la crema e l'integratore che avrebbe comprato»
│     ├─ consiglio del farmacista nella validazione dell'ordine      [nel prototipo: 2–3 prodotti]
│     ├─ ritiro come scelta predefinita, consegna a pagamento        [nel prototipo, gratis sopra € 30]
│     └─ consegna gratuita per fragili e rurali                       [nel prototipo]
│
├─ C. «Le richieste arrivano da tutte le parti e perdo tempo a ricopiarle»
│     ├─ smistamento automatico da WhatsApp, app e link              [nel prototipo]
│     ├─ «Da chiarire» per i messaggi non capiti e le domande generiche [nel prototipo]
│     ├─ dati letti da Claude (CF, NRE, tessera)                     [nel prototipo]
│     ├─ catalogo del gestionale nella verifica (AIC, magazzino)     [nel prototipo]
│     ├─ ordini dell'e-commerce nella stessa board                   [rimandato]
│     └─ consegna tracciata, frigo, prova di consegna                [nel prototipo]
│
├─ D. «I servizi rendono se li riempio e li rendiconto»
│     ├─ agenda e stati della prestazione                             [nel prototipo]
│     ├─ registro dei dispositivi in Gestione · Offerta                [nel prototipo]
│     └─ widget di prenotazione per il sito della farmacia            [da progettare]
│
└─ E. «Non so se il digitale mi conviene»
      ├─ scontrino medio digitale rispetto al banco                   [nel prototipo; dati di cassa da collegare]
      └─ «Home»: ritorno sul canone, cronici attivi, cose da fare di tutte le sezioni [nel prototipo]
```

### Su quale ramo lavorare per primo

| Ramo | Quanti casi | Quanto fa male oggi | Allineato alla tesi | Pronto nel prototipo |
| --- | --- | --- | --- | --- |
| A. Rinnovo del cronico | Alto: ogni mese, per anni | Alto: se va altrove, il paziente è perso | Sì, è il centro | In buona parte |
| B. Margine nella consegna | Medio: solo gli ordini con consegna | Alto per il margine | Sì | Poco |
| C. Coda unica | Alto | Medio: oggi c'è il telefono al banco | È la porta d'ingresso | Quasi tutto |
| D. Servizi | Medio, stagionale | Medio | Crescita, non trattenimento | Una parte |
| E. Prova del valore | Una volta al mese, ma decide il rinnovo del canone | Alto per la vendita del software | Sì | No |

**Raccomandazione:** il prossimo lavoro di design è **A + B insieme**, cioè il pacchetto cronico in abbonamento con i prodotti ricorrenti e il consiglio nella consegna. È il punto dove trattenere il paziente e recuperare il margine si toccano. **E** va impostato subito come domanda di dati, perché senza quella metrica il canone si vende male.

## 4. Cosa cambia nel prodotto

### Già coerente con le valutazioni (da tenere)

- **Smistamento automatico** (Claude manda ogni messaggio nella sua sezione; in Da chiarire restano solo i casi dubbi) la board di Ordini e i messaggi al paziente sempre validati e firmati.
- **Promemoria «sta per finire» e piano terapeutico in scadenza**, con il testo neutro.
- **Suggerimenti negli ordini**: il farmacista propone, non parte niente da solo. È il «consiglio firmato dal farmacista, non dall'app».
- **Ex ASL, pacchetti, DPC, vaccini, screening, rendicontazione**.
- **Giro dei cronici del giovedì**: le consegne raggruppate costano meno.

### Da cambiare

1. **Consiglio del farmacista, da 1 a 2–3 prodotti.**
   - Nella validazione dell'ordine il farmacista vede 2–3 prodotti abbinabili e ne sceglie quanti vuole.
   - Nel messaggio al paziente il consiglio è firmato con il suo nome e ha un solo tasto di risposta, «Aggiungilo».
   - Negli ordini con consegna il consiglio è sempre presente, perché è lì che il margine si perde.
2. **Consegna con regole economiche.** Il ritiro è la scelta predefinita; la consegna è a pagamento o gratuita sopra una soglia di spesa. Nel dettaglio paziente, «Consegna gratuita» si attiva per gli anziani soli, i non autosufficienti e i rurali, con il motivo scritto. Nella board, accanto al costo della consegna, si vede quanto manca alla soglia: diventa il motivo per proporre il consiglio.
3. **Pacchetto cronico in abbonamento.** Oggi nel prototipo il «pacchetto mensile» è la fornitura di dispositivi che un paziente cronico ritira ogni mese (strisce e lancette per il diabete, ausili per l'incontinenza, sacche per la stomia), pagata dalla Regione in DPC o con il rimborso. Il pacchetto cronico lo allarga: diventa «terapia del mese + prodotti che il paziente compra comunque ogni mese».
   - Al rinnovo la farmacia prepara la terapia con i prodotti che il paziente ha scelto: strisce, crema, integratore.
   - Il paziente li conferma o li toglie rispondendo al promemoria.
   - La scheda mostra il valore commerciale ricorrente del paziente, accanto al compenso DPC o al rimborso.
4. **Promozioni insieme al promemoria, con un limite.**
   - Il promemoria di rinnovo può portare un'offerta su un prodotto ricorrente, ma solo con il consenso alle comunicazioni commerciali, che è separato da quello per le terapie.
   - Il testo non deve mai collegare l'offerta al farmaco del paziente: il consenso e la deontologia lo vietano.
5. **Prova di consegna.** Firma o foto del fattorino, conservata nell'ordine. Il prototipo oggi la nomina soltanto.
6. **Widget di prenotazione** per il sito della farmacia: le prenotazioni arrivano in Agenda come quelle dall'app.
7. **Telemedicina come servizi privati del banco.** Holter pressorio, Holter cardiaco ed ECG con il referto del cardiologo a distanza, a prezzo della farmacia. Stanno dentro Prestazioni e Servizi, non in una fase a parte.
   - Ogni prestazione segue gli stati: prenotato, dispositivo applicato, da riconsegnare, in refertazione, referto arrivato, consegnato al paziente. A ogni passo Claude prepara il messaggio da validare.
   - L'inventario dei dispositivi decide gli orari: si propongono solo quelli in cui un holter è libero.
   - Al paziente va un link protetto al referto, non il PDF su WhatsApp.
   - Se il cardiologo segnala un'anomalia, la prestazione va in cima come «Da richiamare» con un messaggio che invita a sentire il medico. Claude non interpreta il referto.

### Da non fare adesso

- **E-commerce di prodotti senza ricetta.** Ha senso solo collegato al ritiro e agli ordini con ricetta, e il click & collect del prototipo copre già il caso. Un catalogo completo è un altro prodotto: concorre con Farmakom e simili, e porta lontano dal WhatsApp-first.

## 5. Tensioni da tenere d'occhio

| Tensione | Rischio | Come il design la gestisce |
| --- | --- | --- |
| Vendere di più contro non essere invadenti | Il paziente vive WhatsApp come spam e blocca la farmacia | Al massimo un consiglio per ordine. Sempre firmato. Mai collegato al farmaco nel testo. Un «non ora» viene ricordato. Si misurano i blocchi |
| Margine contro cura | Consigliare prodotti a un anziano fragile per alzare lo scontrino | Per i pazienti marcati come fragili il consiglio commerciale è spento di default. Lo decide il farmacista, non l'algoritmo |
| WhatsApp contro app | Le funzioni di margine (vetrina, abbonamento) rendono meglio in app, ma i pazienti stanno su WhatsApp | Ogni funzione deve avere una versione «a messaggio»: un'offerta e una risposta. L'app aggiunge comodità, non è obbligatoria |
| Dati di cassa | La metrica dello scontrino medio richiede le vendite dal gestionale o dalla cassa | Va deciso se leggere le vendite (integrazione in lettura) o stimarle. È diverso dall'«esporta nel gestionale», che abbiamo tolto |
| Consigli e farmaci | Un consiglio in chat su un farmaco SOP sarebbe pubblicità vietata, e su un farmaco da banco può essere rischioso senza vedere il paziente | Nei messaggi si propongono solo integratori, cosmetici e dispositivi del listino. I farmaci sono «solo al banco». Da verificare con un consulente prima del pilota |
| Consegna gratuita mirata | Decidere chi è fragile può sembrare una schedatura | È il farmacista a segnarlo, con il motivo e il consenso del paziente; non è un'inferenza automatica |

## 6. Ipotesi da verificare (prima le più rischiose)

Formato: *crediamo che… per… porterà a… Lo sapremo quando…*

1. **Pacchetto in abbonamento** *(desiderabilità, prova scarsa, importanza alta)*. Crediamo che proporre ai cronici un pacchetto mensile con terapia e prodotti ricorrenti aumenti lo scontrino ricorrente. Lo sapremo quando almeno 4 cronici su 10, a cui viene proposto, aggiungono almeno un prodotto per due mesi di fila.
   - **Test:** concierge con 2 farmacie e 10 cronici ciascuna. Il farmacista propone il pacchetto a mano su WhatsApp e lo prepara, senza software nuovo.
2. **Consiglio nella consegna** *(desiderabilità e rischio etico)*. Crediamo che un consiglio firmato dal farmacista negli ordini con consegna recuperi parte della vendita persa al banco, senza irritare. Lo sapremo quando almeno 1 ordine su 5 con consegna accetta un consiglio e i blocchi o le lamentele restano sotto 1 paziente su 100.
   - **Test:** Wizard of Oz su WhatsApp per 4 settimane.
3. **Consegna a pagamento** *(sostenibilità)*. Crediamo che le farmacie accettino di far pagare la consegna, o di darla gratis sopra una soglia, senza perdere i pazienti. Lo sapremo quando almeno 3 farmacie su 5 intervistate la applicherebbero e i pazienti di prova non cambiano canale.
   - **Test:** 5 interviste a farmacisti titolari basate su casi reali («l'ultima volta che avete portato un farmaco a casa…»).
4. **Scontrino medio come motivo del canone** *(sostenibilità e fattibilità)*. Crediamo che mostrare lo scontrino medio digitale accanto a quello del banco convinca il titolare a rinnovare. Lo sapremo quando 4 titolari su 5, davanti al dato, dicono che il canone è giustificato.
   - **Test:** prima di scrivere codice, estrazione manuale dalla cassa di una farmacia pilota per un mese.
5. **Il farmacista ha tempo di firmare i consigli** *(usabilità)*. Crediamo che scegliere 2–3 prodotti nella validazione aggiunga meno di 15 secondi per ordine. Lo sapremo misurando 20 validazioni nel prototipo con 3 farmacisti.

## 7. Piano in tre tempi

| Quando | Cosa | Uscita |
| --- | --- | --- |
| **Ora (2–4 settimane)** | Interviste ai titolari (ipotesi 3 e 4) e concierge del pacchetto (ipotesi 1) in 2 farmacie | Decidere se l'abbonamento entra nell'MVP |
| **MVP** | Smistamento automatico, catalogo con AIC, magazzino ed equivalenti nella verifica, listino dei consigli, promemoria, pacchetto con prodotti ricorrenti, consiglio di 2–3 prodotti, consegna con regole, prova di consegna, riepilogo «cronici attivi» | Prima farmacia pilota in uso reale |
| **Dopo l'MVP** | Widget agenda per il sito, lettura dei dati di cassa per lo scontrino medio, collegamento all'e-commerce della farmacia dove c'è (ordini come canale «Sito», catalogo da banco, carrello nei consigli) | Prova del valore per vendere il canone |

## 8. Controllo di responsabilità

- **Danno:** il rischio principale è spingere vendite non necessarie a pazienti fragili. Il consiglio è spento per chi è segnato come fragile, ed è sempre una scelta del farmacista.
- **Accesso:** il prodotto funziona su WhatsApp, senza app e senza saper usare uno strumento nuovo. La consegna gratuita va proprio a chi non può muoversi.
- **Incentivi a 5 anni:** se il successo si misura sullo scontrino, il sistema tende a vendere di più. Per questo la metrica guida sono i *cronici attivi*, cioè i pazienti curati con continuità, e non il fatturato.
