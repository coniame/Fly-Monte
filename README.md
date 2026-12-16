# Fly Bacoli · Super Josi

Variante di Monte Free Flight 0.9.4. La schermata del pilota permette di ruotare il pilota, cambiare costume e osservare il movimento dei capelli in sospensione, in volo e in modalità Turbo. Il volto usa una fotografia frontale applicata alla geometria 3D.

## Avvio

Dalla cartella del progetto esegui `python3 build.py` (su Windows `py build.py`). Apri **Bacoli_Cesium.html** in un browser con WebGL 2 e accelerazione grafica. Il file index.html è il sorgente per Jekyll.

Per tornare alla Casa comunale usa il pilota automatico. In Destinazione scegli **Rientra al Municipio** per avviare il pilota automatico. Con **P** puoi tornare al pilota. La mappa richiede Internet. Il file locale apre la cartografia di base. La modalità Google 3D è configurata per il dominio coniame.github.io tramite il Worker esistente. Nessun token personale è incorporato.

Le posizioni dei 13 luoghi sono indicative. Il branch è indipendente dalla versione pubblicata di Monte. La demo del personaggio è una simulazione grafica.

Sede del Municipio in via Roma 188, piazza Marconi. Coordinate da OpenStreetMap (© OpenStreetMap contributors, ODbL) https://www.openstreetmap.org/way/736683985

## Cesium 0.9.6-B
Sul sito https://coniame.github.io/Fly-Monte/bacoli/ il volo parte a 600 m su Bacoli (14.08, 40.80). Su file locale è disponibile la sola mappa base. La cartografia Google viene richiesta a runtime tramite Cesium ion, senza filesystem o archivi di tile. Il Worker esistente conserva la credenziale ion principale. Le attribuzioni sono gestite da Cesium in un contenitore a parte.

In Destinazione / pilota automatico scegli Baia, Miseno, Fusaro, Cappella o Torregaveta. F interrompe il sorvolo. Con P accedi al personaggio. ?debug mostra FPS di scena (ridotti a riposo), coda, elaborazione, tile visibili e memoria stimata del tileset. Le durate sono in secondi dalla navigazione. “3D” indica il primo postRender con geometria, non il completamento del dettaglio. Il progresso è una stima, i conteggi sono reali.

## 0.9.7-B · Costumi
Apri /bacoli/?studio per entrare nel guardaroba, oppure premi P in volo. Vesuvio, Maestrale, Aurora ed Eclisse sono costumi in tessuto con mantello dinamico, J e fascia tricolore. Eroe e Slancio mostrano le pose. Il tasto di volo dal guardaroba avvia il caricamento della città.
