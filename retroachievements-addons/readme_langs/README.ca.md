# Avís important per a la versió 44: nou addon de RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La versió 44 inclou un addon opcional que connecta PlayStation-X amb RetroAchievements per mostrar els punts, la posició global i el nombre de contactes. **Cal instal·lar l’addon per separat a Batocera.** No s’ha provat en versions de Batocera anteriors a la 43.

### Com instal·lar

1. Abans d’instal·lar, activa RetroAchievements a Batocera i inicia la sessió al teu compte.
2. Edita `retroachievements-addons/api-ra.json` del tema i introdueix la Web API Key del compte de RetroAchievements actiu a Batocera, disponible al [tauler de control de RetroAchievements](https://retroachievements.org/settings?tab=applications). Introdueix la clau entre les cometes. Desa el fitxer.
3. Connecta’t a Batocera per SSH.
4. Executa l’ordre següent. Canvia el nom de la carpeta de la ruta si el teu tema té un altre nom. L’ordre instal·la l’addon i importa el progrés dels jocs de RetroAchievements que ja hagis jugat.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Si la instal·lació té èxit, es recarregarà automàticament la llista de jocs i apareixeran els teus punts de RetroAchievements i les noves opcions.

### Com funciona

Per defecte, En sortir d’un joc, l’addon comprova si hi ha canvis i actualitza el tema automàticament. Si falla la recàrrega automàtica, utilitza **Actualitza les llistes de jocs** per mostrar les dades desades. L’última actualització automàtica es registra a `share/system/playstation-x-ra-addon/last-refresh.log`. En algunes ocasions, les dades poden no actualitzar-se a l’instant i trigar uns minuts, depenent de la connexió de xarxa i de la càrrega de l’API de RetroAchievements.

Després d’una actualització del tema que canviï les dades importades, l’addon importa el progrés una sola vegada en iniciar-se. No cal tornar a executar ordres SSH; l’estat es registra per compte i només es torna a provar al següent inici si falla. Si la recàrrega automàtica falla, fes servir **Actualitza les llistes de jocs**.

### Noves opcions del tema per a RetroAchievements

Un cop instal·lat, aquestes opcions estan disponibles a la configuració del tema:

- **Mostra els punts de RetroAchievements:** Permet triar Hardcore (estrella daurada), Casual / Softcore (estrella platejada) o No. Els punts apareixen al costat de l’estrella a les àrees superiors normal i neta. En el disseny normal, els punts substitueixen l’any (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punts softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punts hardcore</td></tr></table>

- **Mostra el rànquing de RetroAchievements:** Permet triar Sí o No. Quan està activat i la classificació està disponible, s’alterna amb l’estrella i els punts mitjançant una animació a la mateixa zona.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Rànquing</td></tr></table>

- **Mostra connexions de RetroAchievements:** Permet triar No, Seguint, Seguidors o Mutus (comptes que se segueixen mútuament). En el disseny normal la xifra substitueix la versió (v.44); en el net apareix sobre el punt blau al costat de l’avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Vols un altre amic a RetroAchievements? Pots seguir [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Actualització de RetroAchievements:** Tria **Recàrrega automàtica** (per defecte) o **Només avís**. Amb només avís, l’addon desa els canvis i t’avisa perquè recarreguis la llista una sola vegada quan vulguis.

Quan hi ha dades de l’addon disponibles, la pantalla de càrrega mostra el logotip de RetroAchievements i **ready** al costat de la versió del tema.

### Assoliments, trofeus i corones (versió 44.1 del tema)

- **Comptador d’assoliments:** La targeta activa dels carrusels PS4 i PS5 Classic mostra assoliments obtinguts/total (per exemple, `21/32` o `0/32`) després d’iniciar el joc amb RetroAchievements almenys una vegada. **Mostra trofeus dins del carrusel PS4 / PS5** està activat per defecte i es pot desactivar als ajustos.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Comptador d’assoliments a la targeta activa PS4 i PS5" width="720">

- **Línia d’informació:** Mostra trofeus obtinguts/total, inclòs `0/N`; en seleccionar la icona s’obre RetroAchievements. La pantalla de càrrega també mostra el comptador i, si n’hi ha, la corona abans del trofeu.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Línia d’informació amb corona i comptador de trofeus" width="324">

- **Estats de corona:** contorn gris = superat en Softcore; plena grisa = superat en Hardcore; contorn daurat = tots els assoliments en Softcore; plena daurada = tots els assoliments en Hardcore.

  | Estat | Significat |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Superat (Softcore) | Joc superat en mode Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Superat (Hardcore) | Joc superat en mode Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Completat | Tots els assoliments obtinguts en Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Mestratge | Tots els assoliments obtinguts en Hardcore. |

Les corones poden aparèixer a les targetes, a la línia d’informació i a la pantalla de càrrega quan hi ha dades disponibles.

### Activitat recent de RetroAchievements

El ticker de sistemes i col·leccions pot mostrar:

- **Últim assoliment:** trofeu, progrés obtingut/total i joc de l’assoliment més recent.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker de l’últim assoliment" width="567">

- **Última corona:** últim joc que ha obtingut una corona i el seu nivell.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker de l’última corona" width="510">

- **A prop de completar:** joc instal·lat al qual li quedin tres assoliments Hardcore o menys.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker A prop de completar" width="567">


### Canviar de compte de RetroAchievements

Inicia la sessió amb el compte nou de RetroAchievements a Batocera. Les dades del compte anterior deixaran de mostrar-se al tema. Per veure les del compte nou, substitueix la clau Web API a `retroachievements-addons/api-ra.json` per la del compte nou i torna a executar l’ordre d’instal·lació per SSH.

