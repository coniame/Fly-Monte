# Bacoli 3D · Super Josi
Prototipo autonomo del centro di Bacoli. Usa Python 3 dalla cartella del progetto con `python3 build.py` (Windows `py build.py`). Apri Bacoli_3D.html con un browser WebGL 2. Non serve un server. Il sorgente index.html richiede la compilazione degli include.

La partenza è sopra la Casa comunale. Seleziona un luogo per il volo automatico e premi Spazio per interromperlo. W/S avanti e indietro, A/D traslazione, frecce orizzontali per girare, verticali per la quota, Maiusc per il turbo, C per la soggettiva e R per ripartire. Trascina lo sfondo per guardarti attorno, doppio clic per riallineare la visuale.

Le strade e le superfici d'acqua provengono dai dati già inclusi in Fly-Monte, © OpenStreetMap contributors via OpenFreeMap, ODbL 1.0. Dati in _includes/strade-*.txt da concatenare in ordine numerico. https://www.openstreetmap.org/copyright e https://opendatacommons.org/licenses/odbl/1-0/
Coordinate di riferimento https://www.openstreetmap.org/way/736683985 e https://www.openstreetmap.org/way/240134473. Le altre tappe sono indicative. Le facciate sono ricostruzioni indicative. L'area di volo è limitata. Non sono incluse missioni. Il personaggio è una rielaborazione ludica. Progetto indipendente dal Comune.
Three.js è distribuito con la licenza MIT inclusa. Nessun servizio cartografico remoto.

## 02 · Cartografia locale
Questa versione sostituisce il terreno sintetico e le case di fantasia della prima prova. Premi M per passare alla vista verticale orientata a nord. Vicino alle strade dotate di nome compare la più vicina in pianta. Nessun geocodificatore remoto.

Sagome in _includes/case-*.txt (concatenare in ordine numerico), © OpenStreetMap contributors, ODbL 1.0, via OpenFreeMap, estratto da tiles.openfreemap.org/planet/20261214_190122_pt/14/ (x 8831–8833, y 6154–6155). Dati derivati distribuiti sotto ODbL 1.0. Ogni elemento JSON contiene l'altezza di rendering della sorgente, anelli di coordinate locali a passi di 0,5 m (est, sud, origine 40.80114 N 14.07918 E), indici della triangolazione dei tetti. Geometrie generalizzate, possibili aggregazioni e tagli al bordo delle tessere. Materiali, piani, finestre e vegetazione sono simulati.

Quote in _includes/quote.txt (Base64, griglia 141 × 141, passo locale 24 m, origine -1960 m est, -1200 m sud). Fonte Copernicus DEM GLO-30, N40 E014 via AWS Open Data, risoluzione nativa circa 30 m. Modello di superficie, non di suolo nudo. Campionamento, filtro gaussiano e raccordo alle acque. https://registry.opendata.aws/copernicus-dem/
produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
