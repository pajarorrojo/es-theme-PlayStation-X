# Avviso importante per la versione 44: nuovo addon RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La versione 44 include un addon opzionale che collega PlayStation-X a RetroAchievements per mostrare punti, posizione globale e numero di contatti. **L’addon deve essere installato separatamente su Batocera.** Non è stato testato su versioni di Batocera precedenti alla 43.

### Come installare

1. Prima dell’installazione, attiva RetroAchievements in Batocera e accedi al tuo account.
2. Modifica `retroachievements-addons/api-ra.json` del tema e inserisci la Web API Key dell’account RetroAchievements attivo in Batocera, disponibile nel [pannello di controllo RetroAchievements](https://retroachievements.org/settings?tab=applications). Inserisci la chiave tra le virgolette. Salva il file.
3. Connettiti a Batocera tramite SSH.
4. Esegui il seguente comando. L’esempio usa il nome della cartella dello ZIP GitHub; modificalo se la cartella del tema ha un nome diverso.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Se l’installazione riesce, la lista giochi si ricaricherà automaticamente e appariranno i tuoi punti RetroAchievements e le nuove opzioni.

### Come funziona

Per impostazione predefinita, All’uscita da un gioco, l’addon verifica le modifiche e aggiorna automaticamente il tema. Se il ricaricamento automatico non riesce, usa **Aggiorna liste giochi** per mostrare i dati salvati. L’ultimo aggiornamento automatico viene registrato in `share/system/playstation-x-ra-addon/last-refresh.log`. In alcuni casi i dati potrebbero non aggiornarsi immediatamente e richiedere alcuni minuti, a seconda della connessione di rete e del carico dell’API RetroAchievements.

### Nuove opzioni del tema per RetroAchievements

Dopo l’installazione, queste opzioni sono disponibili nelle impostazioni del tema:

- **Mostra i punti RetroAchievements:** Scegli Hardcore (stella dorata), Casual / Softcore (stella argentata) o No. I punti appaiono accanto alla stella nelle aree superiori normale e pulita. Nel layout normale, i punti sostituiscono l’anno (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punti softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punti hardcore</td></tr></table>

- **Mostra la classifica RetroAchievements:** Scegli Sì o No. Se attivata e disponibile, la classifica si alterna con la stella e i punti tramite un’animazione nella stessa area.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Classifica</td></tr></table>

- **Mostra contatti RetroAchievements:** Scegli No, Seguiti, Follower o Reciproci (account che si seguono a vicenda). Nel layout normale il numero sostituisce la versione (v.44); in quello pulito appare sopra il punto blu accanto all’avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Vuoi un altro amico su RetroAchievements? Segui [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Aggiornamento RetroAchievements:** Scegli **Ricaricamento automatico** (predefinito) o **Solo avviso**. Con il solo avviso, l’addon salva i nuovi dati e richiede di aggiornare manualmente la lista giochi; potrebbe essere necessario farlo due volte.

Quando i dati dell’addon sono disponibili, la schermata di caricamento mostra il logo RetroAchievements e **ready** accanto alla versione del tema.

### Cambiare account RetroAchievements

Accedi al nuovo account RetroAchievements in Batocera. I dati dell’account precedente non saranno più visibili nel tema. Per visualizzare quelli del nuovo account, sostituisci la chiave Web API in `retroachievements-addons/api-ra.json` con quella del nuovo account ed esegui di nuovo il comando di installazione tramite SSH.

