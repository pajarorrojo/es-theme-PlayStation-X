# Avís important per a la versió 44: nou addon de RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La versió 44 inclou un addon opcional que connecta PlayStation-X amb RetroAchievements per mostrar els punts, la posició global i el nombre de contactes. **Cal instal·lar l’addon per separat a Batocera.** No s’ha provat en versions de Batocera anteriors a la 43.

### Com instal·lar

1. Abans d’instal·lar, activa RetroAchievements a Batocera i inicia la sessió al teu compte.
2. Edita `retroachievements-addons/api-ra.json` del tema i introdueix la Web API Key del compte de RetroAchievements actiu a Batocera, disponible al [tauler de control de RetroAchievements](https://retroachievements.org/settings?tab=applications). Introdueix la clau entre les cometes. Desa el fitxer.
3. Connecta’t a Batocera per SSH.
4. Executa l’ordre següent. L’exemple usa el nom de la carpeta del ZIP de GitHub; canvia’l si el teu tema té un altre nom.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Si la instal·lació té èxit, es recarregarà automàticament la llista de jocs i apareixeran els teus punts de RetroAchievements i les noves opcions.

### Com funciona

Per defecte, En sortir d’un joc, l’addon comprova si hi ha canvis i actualitza el tema automàticament. Si falla la recàrrega automàtica, utilitza **Actualitza les llistes de jocs** per mostrar les dades desades. L’última actualització automàtica es registra a `share/system/playstation-x-ra-addon/last-refresh.log`. En algunes ocasions, les dades poden no actualitzar-se a l’instant i trigar uns minuts, depenent de la connexió de xarxa i de la càrrega de l’API de RetroAchievements.

### Noves opcions del tema per a RetroAchievements

Un cop instal·lat, aquestes opcions estan disponibles a la configuració del tema:

- **Mostra els punts de RetroAchievements:** Permet triar Hardcore (estrella daurada), Casual / Softcore (estrella platejada) o No. Els punts apareixen al costat de l’estrella a les àrees superiors normal i neta. En el disseny normal, els punts substitueixen l’any (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punts softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punts hardcore</td></tr></table>

- **Mostra el rànquing de RetroAchievements:** Permet triar Sí o No. Quan està activat i la classificació està disponible, s’alterna amb l’estrella i els punts mitjançant una animació a la mateixa zona.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Rànquing</td></tr></table>

- **Mostra connexions de RetroAchievements:** Permet triar No, Seguint, Seguidors o Mutus (comptes que se segueixen mútuament). En el disseny normal la xifra substitueix la versió (v.44); en el net apareix sobre el punt blau al costat de l’avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Vols un altre amic a RetroAchievements? Pots seguir [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Actualització de RetroAchievements:** Tria **Recàrrega automàtica** (per defecte) o **Només avís**. Amb només avís, l’addon desa les dades noves i et demana que actualitzis la llista de jocs manualment; pot ser necessari fer-ho dues vegades.

Quan hi ha dades de l’addon disponibles, la pantalla de càrrega mostra el logotip de RetroAchievements i **ready** al costat de la versió del tema.

### Canviar de compte de RetroAchievements

Inicia la sessió amb el compte nou de RetroAchievements a Batocera. Les dades del compte anterior deixaran de mostrar-se al tema. Per veure les del compte nou, substitueix la clau Web API a `retroachievements-addons/api-ra.json` per la del compte nou i torna a executar l’ordre d’instal·lació per SSH.

