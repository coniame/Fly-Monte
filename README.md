# Monte Free Flight · 0.9.3

Simulatore di volo sul territorio di Monte di Procida, dal centro del paese al porto di Acquamorta e all’isolotto di San Martino.

[Apri il simulatore su GitHub Pages](https://coniame.github.io/Fly-Monte/)

## Primo volo

Apri la pagina del simulatore, lascia selezionata **Mappa base senza token** e premi **Carica**. Servono una connessione a Internet e un browser con WebGL.

Per gli scenari **Google 3D** e **Terreno + edifici OSM** serve un token personale Cesium ion. Inseriscilo solo nell’applicazione. Se usi un computer condiviso, disattiva il salvataggio delle preferenze.

## Versione locale

Quando il sito è attivo, apri il simulatore nel browser e premi **Ctrl + S**. Scegli **Pagina web, solo HTML** e salva il file sul computer. Anche in locale occorre una connessione a Internet per caricare le mappe e alcune librerie.

## Come viene generata la pagina

GitHub Pages usa Jekyll per unire il modello `index.html` e i dati in `_includes/`. Il browser riceve una pagina HTML unica. Per provare il progetto dopo aver scaricato il codice sorgente, esegui `python3 build.py` dalla cartella del progetto. Su Windows puoi usare `py build.py`. Apri poi `Monte_Free_Flight_v093.html`.

La pubblicazione usa il ramo `main`, cartella `/ (root)`. Mantieni abilitato Jekyll.
