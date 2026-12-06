# Wichtiger Hinweis zu Version 44: Neues RetroAchievements-Addon <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Version 44 enthält ein optionales Addon, das PlayStation-X mit RetroAchievements verbindet und Punkte, globale Platzierung und Kontaktzahlen anzeigt. **Das Addon muss in Batocera separat installiert werden.** Es wurde nicht mit Batocera-Versionen vor 43 getestet.

### Installation

1. Aktiviere vor der Installation RetroAchievements in Batocera und melde dich bei deinem Konto an.
2. Bearbeite `retroachievements-addons/api-ra.json` im Theme und trage den Web API Key des in Batocera aktiven RetroAchievements-Kontos aus dem [RetroAchievements-Kontrollzentrum](https://retroachievements.org/settings?tab=applications) ein. Trage den Schlüssel zwischen den Anführungszeichen ein. Speichere die Datei.
3. Verbinde dich per SSH mit Batocera.
4. Führe den folgenden Befehl aus. Ändere den Ordnernamen im Pfad, falls dein Theme-Ordner anders heißt. Der Befehl installiert das Addon und importiert den Fortschritt von RetroAchievements-Spielen, die du bereits gespielt hast.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Bei erfolgreicher Installation wird die Spieleliste automatisch neu geladen und deine RetroAchievements-Punkte sowie die neuen Optionen erscheinen.

### So funktioniert es

Standardmäßig gilt: Nach dem Beenden eines Spiels prüft das Addon auf Änderungen und aktualisiert das Theme automatisch. Falls das automatische Neuladen fehlschlägt, verwende **Spielelisten aktualisieren**, um die gespeicherten Daten anzuzeigen. Die letzte automatische Aktualisierung wird in `share/system/playstation-x-ra-addon/last-refresh.log` protokolliert. In manchen Fällen werden die Daten nicht sofort aktualisiert und es kann einige Minuten dauern, abhängig von der Netzwerkverbindung und der Auslastung der RetroAchievements-API.

Nach einem Theme-Update mit Änderungen an importierten Daten importiert das Addon den Fortschritt beim Start einmalig. Ein erneuter SSH-Befehl ist nicht nötig; der Status wird pro Konto gespeichert und bei einem Fehler erst beim nächsten Start erneut versucht. Falls das automatische Neuladen fehlschlägt, verwende **Spielelisten aktualisieren**.

### Neue Theme-Optionen für RetroAchievements

Nach der Installation sind diese Optionen in den Theme-Einstellungen verfügbar:

- **RetroAchievements-Punkte anzeigen:** Wähle Hardcore (goldener Stern), Casual / Softcore (silberner Stern) oder Nein. Die Punkte erscheinen neben dem Stern im normalen und im minimalistischen oberen Bereich. Im normalen Layout ersetzen die Punkte die Jahreszahl (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Softcore-Punkte</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Hardcore-Punkte</td></tr></table>

- **RetroAchievements-Rang anzeigen:** Wähle Ja oder Nein. Wenn aktiviert und verfügbar, wechselt die Platzierung per Animation mit Stern und Punkten im selben Bereich.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Rangliste</td></tr></table>

- **RetroAchievements-Kontakte anzeigen:** Wähle Nein, Gefolgt, Follower oder Gegenseitig (Konten, die einander folgen). Im normalen Layout ersetzt die Zahl die Version (v.44); im minimalistischen Layout erscheint sie über dem blauen Punkt neben dem Avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Lust auf einen weiteren RetroAchievements-Freund? Folge [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **RetroAchievements-Aktualisierung:** Wähle **Automatisch neu laden** (Standard) oder **Nur Benachrichtigung**. Bei **Nur Benachrichtigung** speichert das Addon die Änderungen und fordert dich auf, die Liste einmal zu einem passenden Zeitpunkt neu zu laden.

Wenn Addon-Daten verfügbar sind, zeigt der Ladebildschirm das RetroAchievements-Logo und **ready** neben der Theme-Version.

### Erfolge, Trophäen und Kronen (Theme-Version 44.1)

- **Erfolgszähler:** Die aktive Karte der PS4- und PS5-Classic-Karussells zeigt erzielte Erfolge/Gesamtzahl (`21/32` oder `0/32`), sobald das Spiel mindestens einmal mit RetroAchievements gestartet wurde. **Trophäen im PS4- / PS5-Karussell anzeigen** ist standardmäßig aktiviert und kann in den Einstellungen ausgeschaltet werden.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Erfolgszähler auf der aktiven PS4- und PS5-Karte" width="720">

- **Informationszeile:** Zeigt erzielte Trophäen/Gesamtzahl, einschließlich `0/N`; die Auswahl des Symbols öffnet RetroAchievements. Der Ladebildschirm zeigt ebenfalls den Zähler und bei vorhandener Krone diese vor der Trophäe.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Informationszeile mit Krone und Trophäenzähler" width="324">

- **Kronenstatus:** graue Umrisskrone = in Softcore besiegt; graue volle Krone = in Hardcore besiegt; goldene Umrisskrone = alle Erfolge in Softcore; goldene volle Krone = alle Erfolge in Hardcore.

  | Status | Bedeutung |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Besiegt (Softcore) | Spiel im Softcore-Modus besiegt. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Besiegt (Hardcore) | Spiel im Hardcore-Modus besiegt. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Abgeschlossen | Alle Erfolge in Softcore erzielt. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Gemeistert | Alle Erfolge in Hardcore erzielt. |

### Aktuelle RetroAchievements-Aktivität

Der System- und Sammlungsticker kann den letzten Erfolg, die letzte Krone und fast gemeisterte Spiele anzeigen.

- **Letzter Erfolg:** Trophäensymbol, erzielte/Gesamtfortschritt und Spiel.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker für den letzten Erfolg" width="567">

- **Letzte Krone:** zuletzt ausgezeichnetes Spiel und Kronenstufe.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker für die letzte Krone" width="510">

- **Kurz vor gemeistert:** installiertes Spiel mit höchstens drei fehlenden Hardcore-Erfolgen.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker für fast gemeisterte Spiele" width="567">


### RetroAchievements-Konto wechseln

Melde dich in Batocera mit dem neuen RetroAchievements-Konto an. Die Daten des bisherigen Kontos werden im Theme nicht mehr angezeigt. Um die Daten des neuen Kontos anzuzeigen, ersetze den Web-API-Schlüssel in `retroachievements-addons/api-ra.json` durch den Schlüssel des neuen Kontos und führe den Installationsbefehl erneut per SSH aus.

