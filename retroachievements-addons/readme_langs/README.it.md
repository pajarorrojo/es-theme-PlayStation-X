# Avviso importante per la versione 44: nuovo addon RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La versione 44 include un addon opzionale che collega PlayStation-X a RetroAchievements per mostrare punti, posizione globale e numero di contatti. **L’addon deve essere installato separatamente su Batocera.** Non è stato testato su versioni di Batocera precedenti alla 43.

### Come installare

1. Prima dell’installazione, attiva RetroAchievements in Batocera e accedi al tuo account.
2. Modifica `retroachievements-addons/api-ra.json` del tema e inserisci la Web API Key dell’account RetroAchievements attivo in Batocera, disponibile nel [pannello di controllo RetroAchievements](https://retroachievements.org/settings?tab=applications). Inserisci la chiave tra le virgolette. Salva il file.
3. Connettiti a Batocera tramite SSH.
4. Esegui il comando seguente. Modifica il nome della cartella nel percorso se la cartella del tema ha un nome diverso. Il comando installa l’addon e importa i progressi dei giochi RetroAchievements a cui hai già giocato.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Se l’installazione riesce, la lista giochi si ricaricherà automaticamente e appariranno i tuoi punti RetroAchievements e le nuove opzioni.

### Come funziona

Per impostazione predefinita, All’uscita da un gioco, l’addon verifica le modifiche e aggiorna automaticamente il tema. Se il ricaricamento automatico non riesce, usa **Aggiorna liste giochi** per mostrare i dati salvati. L’ultimo aggiornamento automatico viene registrato in `share/system/playstation-x-ra-addon/last-refresh.log`. In alcuni casi i dati potrebbero non aggiornarsi immediatamente e richiedere alcuni minuti, a seconda della connessione di rete e del carico dell’API RetroAchievements.

Dopo un aggiornamento del tema che modifica i dati importati, l’addon importa i progressi una sola volta all’avvio. Non è necessario eseguire di nuovo comandi SSH; lo stato viene salvato per account e, in caso di errore, l’importazione viene riprovata all’avvio successivo. Se il ricaricamento automatico non riesce, usa **Aggiorna liste giochi**.

### Nuove opzioni del tema per RetroAchievements

Dopo l’installazione, queste opzioni sono disponibili nelle impostazioni del tema:

- **Mostra i punti RetroAchievements:** Scegli Hardcore (stella dorata), Casual / Softcore (stella argentata) o No. I punti appaiono accanto alla stella nelle aree superiori normale e pulita. Nel layout normale, i punti sostituiscono l’anno (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punti softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punti hardcore</td></tr></table>

- **Mostra la classifica RetroAchievements:** Scegli Sì o No. Se attivata e disponibile, la classifica si alterna con la stella e i punti tramite un’animazione nella stessa area.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Classifica</td></tr></table>

- **Mostra contatti RetroAchievements:** Scegli No, Seguiti, Follower o Reciproci (account che si seguono a vicenda). Nel layout normale il numero sostituisce la versione (v.44); in quello pulito appare sopra il punto blu accanto all’avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Vuoi un altro amico su RetroAchievements? Segui [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Aggiornamento RetroAchievements:** Scegli **Ricaricamento automatico** (predefinito) o **Solo avviso**. Con **Solo avviso**, l’addon salva le modifiche e ti avvisa così puoi ricaricare la lista una sola volta quando preferisci.

Quando i dati dell’addon sono disponibili, la schermata di caricamento mostra il logo RetroAchievements e **ready** accanto alla versione del tema.

### Obiettivi, trofei e corone (versione 44.1 del tema)

- **Contatore obiettivi:** La scheda attiva dei caroselli PS4 e PS5 Classic mostra obiettivi ottenuti/totale (`21/32` o `0/32`) dopo aver avviato il gioco con RetroAchievements almeno una volta. **Mostra trofei nel carosello PS4 / PS5** è attivo per impostazione predefinita e si può disattivare nelle opzioni.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Contatore obiettivi sulla scheda attiva PS4 e PS5" width="720">

- **Riga informazioni:** Mostra trofei ottenuti/totale, incluso `0/N`; selezionando l’icona si apre RetroAchievements. La schermata di caricamento mostra il conteggio e, se presente, la corona prima del trofeo.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Riga informazioni con corona e contatore trofei" width="324">

- **Stati della corona:** contorno grigio = completato in Softcore; piena grigia = completato in Hardcore; contorno dorato = tutti gli obiettivi in Softcore; piena dorata = tutti gli obiettivi in Hardcore.

  | Stato | Significato |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Completato (Softcore) | Gioco completato in modalità Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Completato (Hardcore) | Gioco completato in modalità Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Completo | Tutti gli obiettivi ottenuti in Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Maestria | Tutti gli obiettivi ottenuti in Hardcore. |

### Attività recente di RetroAchievements

Il ticker di sistemi e raccolte può mostrare l’ultimo obiettivo, l’ultima corona e i giochi vicini al completamento.

- **Ultimo obiettivo:** trofeo, progressi ottenuti/totale e gioco dell’obiettivo più recente.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker ultimo obiettivo" width="567">

- **Ultima corona:** ultimo gioco ad aver ottenuto una corona e relativo livello.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker ultima corona" width="510">

- **Vicino al completamento:** gioco installato a cui restano tre o meno obiettivi Hardcore.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker giochi vicini al completamento" width="567">


### Cambiare account RetroAchievements

Accedi al nuovo account RetroAchievements in Batocera. I dati dell’account precedente non saranno più visibili nel tema. Per visualizzare quelli del nuovo account, sostituisci la chiave Web API in `retroachievements-addons/api-ra.json` con quella del nuovo account ed esegui di nuovo il comando di installazione tramite SSH.

