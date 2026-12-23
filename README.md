# Monte Free Flight · 0.9.4

[Apri il simulatore](https://coniame.github.io/Fly-Monte/)

Sorvola Monte di Procida dal centro del paese al porto di Acquamorta e all’isolotto di San Martino. Servono Internet e un browser con WebGL.

## Primo volo

La versione web prova ad avviare Google 3D automaticamente, senza chiedere credenziali ai visitatori. Se il paesaggio non arriva, parte la mappa base. Da **Impostazioni** puoi riprovare il caricamento del 3D, regolare il dettaglio e consultare i comandi.

Usa **W/S** per avanzare o arretrare, **A/D** per spostarti di lato, **Q/E** per virare e **Spazio/Ctrl** per cambiare quota. **F** frena, **C** cambia la visuale e **M** mostra lo stradario.

## Versione locale

Esegui `python3 build.py` dalla cartella del progetto oppure `py build.py` su Windows. Apri `Monte_Free_Flight_v094.html` nel browser. Per mantenere l’accesso 3D riservato al sito, la copia aperta da disco usa la mappa base. La versione 0.9.3 resta disponibile nella cronologia del progetto.

## Pubblicazione e configurazione

GitHub Pages usa Jekyll con il ramo main e la cartella principale. Il contenuto di `_includes/` viene inserito nel modello `index.html`.

Il Worker in `_worker/` accetta dal sito la richiesta di avvio del solo asset Google 3D 2275207. Il segreto `CESIUM_ION_TOKEN` va impostato su Cloudflare, mai nel repository. Usare un token Cesium ion dedicato alla sola lettura di questo asset. Il browser riceve le credenziali necessarie per le tessere cartografiche. I consumi rientrano nella quota del titolare del progetto.

Il controllo dell’origine e il limite locale di otto avvii per minuto e IP riducono le richieste ripetute. Non garantiscono un tetto globale. La configurazione Wrangler consente di aggiungere il limite Cloudflare per punto di presenza.

## Copyright

© 2026 Pasqualino Barone. Tutti i diritti riservati. Il progetto non è open source: per usarlo, copiarlo o modificarlo serve un permesso scritto. Mappe, librerie e contenuti di terzi restano dei rispettivi titolari. Vedi [LICENSE](LICENSE).
