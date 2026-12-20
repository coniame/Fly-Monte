# Registro delle modifiche · Super Josi · Fly Bacoli (versione di prova)

## 1.31.0-B · 20/12/2026 · Animazioni a sorpresa

Un doppio tocco (o un doppio clic) proprio su Josi fa partire un'animazione a sorpresa. Nel gioco non ci sono pulsanti né spiegazioni: i giocatori la devono scoprire da soli.

**Le 12 animazioni normali** escono a caso. Prima di ripeterne una, il gioco le mostra tutte.
- **A. Il saluto**: Josi si gira verso il giocatore, sorride e saluta con la mano.
- **B. La posa eroica**: braccia incrociate e mento alto, con il mantello al vento e l'inquadratura dal basso.
- **C. La posa cinematografica**: la telecamera fa un giro completo intorno a Josi e al panorama, con un breve tema epico.
- **D. Il volo acrobatico**: un avvitamento, una capriola e un giro della morte. Alla fine Josi torna alla quota di partenza.
- **E. Il ballo**: passi di danza a mezz'aria con una base ritmata e le note musicali.
- **F. I superpoteri**: l'energia cresce nelle mani e poi parte un'onda luminosa circolare. È solo un effetto e non fa danni.
- **G. Il sindaco spazientito**: mani sui fianchi, scuote la testa e dice «Ma non hai niente di meglio da fare?».
- **H. Il richiamo al senso civico**: indica il giocatore e dice «Ricordati, anche tu puoi essere un supereroe!».
- **I. Il volo tricolore**: Josi accelera e lascia nel cielo una scia verde, bianca e rossa, ripresa di lato.
- **J. Il sindaco impaziente**: guarda l'orologio, allarga le braccia, fa cenno di ripartire e dice «Forza, abbiamo ancora tanto da fare!».
- **K. Un passo alla volta!**: primo piano lento sul volto, sorriso e indice alzato.
- **L. La quarta parete**: Josi si avvicina alla telecamera, incuriosito, e dice «E tu? Che aspetti a darmi una mano?».

**L'animazione segreta (M)** esce nel 2% dei doppi tocchi e ha un conteggio a parte. Josi si mette in posa in primo piano, sorride e si sistema la fascia tricolore. Poi dice «Bacoli ci aspetta!» e riparte a velocità supersonica, con il bang, la fanfara e la scia.

**Voce e fumetto**
- Le battute sono file audio registrati nel gioco (`suoni/josi-*.mp3`). La voce è sintetica, maschile e italiana («Cosimo» di Windows): non è la voce del sindaco.
- Ogni battuta compare anche in un fumetto con la scritta «Battuta di fantasia».
- Le labbra non si muovono, perché il volto è ricavato da una foto vera. Con la voce si muovono la testa, le mani e l'espressione del viso.

**Sicurezza**
- Le animazioni funzionano solo nel volo libero in aria. Non partono durante le missioni, il tour, il pilota automatico, la pausa, la visuale dall'alto o la soggettiva.
- Due animazioni non partono mai insieme. Dopo ognuna c'è una pausa di sicurezza di 1,5 secondi.
- Se il giocatore usa i comandi di volo, l'animazione si interrompe con una sfumatura.
- Le acrobazie e i voli veloci partono solo se c'è abbastanza spazio sotto e davanti a Josi. Se c'è un ostacolo davanti, Josi sale. Il minimo di 70 metri dal suolo resta sempre valido.
- Il doppio tocco su Josi non fa mai partire il volo verso il punto della mappa. Il doppio tocco sul paesaggio funziona come prima.
- La musica e gli effetti sono creati nel gioco stesso, quindi sono originali. Rispettano i volumi scelti, l'audio spento e la riduzione dei movimenti.

**Collaudo**: aggiungendo `?collaudo` all'indirizzo compare un pannellino da cui si lancia ogni animazione, una alla volta.

## Versioni precedenti (in breve)
- **1.30.0-B**: niente atterraggio e quota minima di 70 m; la scheda del tour in basso; impostazioni divise in sezioni; il pulsante Pausa; le foto del Sindaco scelte a caso nel giornale.
- **1.29.x-B**: il Tour di Bacoli con Annarella la gabbianella (9 tappe, compresa la Chiesa di Sant'Anna), con il gabbiano 3D e la sua ombra.
