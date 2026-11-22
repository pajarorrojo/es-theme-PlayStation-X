# Wichtiger Hinweis zu Version 44: Neues RetroAchievements-Addon <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Version 44 enthält ein optionales Addon, das PlayStation-X mit RetroAchievements verbindet und Punkte, globale Platzierung und Kontaktzahlen anzeigt. **Das Addon muss in Batocera separat installiert werden.** Es wurde nicht mit Batocera-Versionen vor 43 getestet.

### Installation

1. Aktiviere vor der Installation RetroAchievements in Batocera und melde dich bei deinem Konto an.
2. Bearbeite `retroachievements-addons/api-ra.json` im Theme und trage den Web API Key des in Batocera aktiven RetroAchievements-Kontos aus dem [RetroAchievements-Kontrollzentrum](https://retroachievements.org/settings?tab=applications) ein. Trage den Schlüssel zwischen den Anführungszeichen ein. Speichere die Datei.
3. Verbinde dich per SSH mit Batocera.
4. Führe den folgenden Befehl aus. Das Beispiel verwendet den Ordnernamen des GitHub-ZIPs; ändere ihn, falls dein Theme-Ordner anders heißt.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Bei erfolgreicher Installation wird die Spieleliste automatisch neu geladen und deine RetroAchievements-Punkte sowie die neuen Optionen erscheinen.

### So funktioniert es

Standardmäßig gilt: Nach dem Beenden eines Spiels prüft das Addon auf Änderungen und aktualisiert das Theme automatisch. Falls das automatische Neuladen fehlschlägt, verwende **Spielelisten aktualisieren**, um die gespeicherten Daten anzuzeigen. Die letzte automatische Aktualisierung wird in `share/system/playstation-x-ra-addon/last-refresh.log` protokolliert. In manchen Fällen werden die Daten nicht sofort aktualisiert und es kann einige Minuten dauern, abhängig von der Netzwerkverbindung und der Auslastung der RetroAchievements-API.

### Neue Theme-Optionen für RetroAchievements

Nach der Installation sind diese Optionen in den Theme-Einstellungen verfügbar:

- **RetroAchievements-Punkte anzeigen:** Wähle Hardcore (goldener Stern), Casual / Softcore (silberner Stern) oder Nein. Die Punkte erscheinen neben dem Stern im normalen und im minimalistischen oberen Bereich. Im normalen Layout ersetzen die Punkte die Jahreszahl (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Softcore-Punkte</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Hardcore-Punkte</td></tr></table>

- **RetroAchievements-Rang anzeigen:** Wähle Ja oder Nein. Wenn aktiviert und verfügbar, wechselt die Platzierung per Animation mit Stern und Punkten im selben Bereich.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Rangliste</td></tr></table>

- **RetroAchievements-Kontakte anzeigen:** Wähle Nein, Gefolgt, Follower oder Gegenseitig (Konten, die einander folgen). Im normalen Layout ersetzt die Zahl die Version (v.44); im minimalistischen Layout erscheint sie über dem blauen Punkt neben dem Avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Lust auf einen weiteren RetroAchievements-Freund? Folge [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **RetroAchievements-Aktualisierung:** Wähle **Automatisch neu laden** (Standard) oder **Nur Benachrichtigung**. Bei „Nur Benachrichtigung“ speichert das Addon die neuen Daten und fordert dich auf, die Spieleliste manuell zu aktualisieren; dies kann zweimal nötig sein.

Wenn Addon-Daten verfügbar sind, zeigt der Ladebildschirm das RetroAchievements-Logo und **ready** neben der Theme-Version.

### RetroAchievements-Konto wechseln

Melde dich in Batocera mit dem neuen RetroAchievements-Konto an. Die Daten des bisherigen Kontos werden im Theme nicht mehr angezeigt. Um die Daten des neuen Kontos anzuzeigen, ersetze den Web-API-Schlüssel in `retroachievements-addons/api-ra.json` durch den Schlüssel des neuen Kontos und führe den Installationsbefehl erneut per SSH aus.

