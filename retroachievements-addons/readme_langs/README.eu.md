# 44. bertsiorako ohar garrantzitsua: RetroAchievements gehigarri berria <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

44. bertsioak PlayStation-X RetroAchievements-ekin konektatzeko aukerako gehigarri bat du, puntuak, sailkapen globala eta kontaktu kopurua erakusteko. **Gehigarria bereiz instalatu behar da Batoceran.** Ez da probatu Batocera 43 baino lehenagoko bertsioetan.

### Nola instalatu

1. Instalatu aurretik, aktibatu RetroAchievements Batoceran eta hasi saioa zure kontuan.
2. Editatu temako `retroachievements-addons/api-ra.json` eta sartu Batoceran aktibo dagoen RetroAchievements kontuaren Web API Key, [RetroAchievements kontrol-panelean](https://retroachievements.org/settings?tab=applications) eskuragarri dagoena. Sartu gakoa komatxoen artean. Gorde fitxategia.
3. Konektatu Batocerara SSH bidez.
4. Exekutatu komando hau. Aldatu bideko karpetaren izena zure temaren karpetak beste izen bat badu. Komandoak gehigarria instalatu eta dagoeneko jokatu dituzun RetroAchievements jokoen aurrerapena inportatzen du.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Instalazioa ondo amaitzen bada, joko-zerrenda automatikoki birkargatuko da eta zure RetroAchievements puntuak eta aukera berriak agertuko dira.

### Nola funtzionatzen du

Lehenespenez, Joko batetik irtetean, gehigarriak aldaketak egiaztatzen ditu eta tema automatikoki eguneratzen du. Birbirkarga automatikoak huts egiten badu, erabili **Eguneratu joko-zerrendak** gordetako datuak erakusteko. Azken eguneratze automatikoa `share/system/playstation-x-ra-addon/last-refresh.log` fitxategian erregistratzen da. Batzuetan, baliteke datuak berehala ez eguneratzea eta minutu batzuk behar izatea, sareko konexioaren eta RetroAchievements APIaren kargaren arabera.

Inportatutako datuak aldatzen dituen tema-eguneratze baten ondoren, gehigarriak aurrerapena behin bakarrik inportatzen du abioan. Ez da SSH komandorik berriro exekutatu behar; egoera kontu bakoitzeko gordetzen da, eta huts egiten badu hurrengo abioan berriro saiatzen da. Birkarga automatikoak huts egiten badu, erabili **Eguneratu joko-zerrendak**.

### RetroAchievements-erako temaren aukera berriak

Instalatu ondoren, aukera hauek daude eskuragarri temaren ezarpenetan:

- **Erakutsi RetroAchievements puntuak:** Aukeratu Hardcore (izar urre kolorekoa), Casual / Softcore (zilar koloreko izarra) edo Ez. Puntuak izarraren ondoan agertzen dira goiko eremu normal eta garbian. Diseinu normalean, puntuek urtea (2026) ordezkatzen dute.

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Softcore puntuak</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Hardcore puntuak</td></tr></table>

- **Erakutsi RetroAchievements sailkapena:** Aukeratu Bai edo Ez. Aktibatuta eta sailkapena eskuragarri dagoenean, animazio batek izarra eta puntuak sailkapenarekin txandakatzen ditu eremu berean.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Sailkapena</td></tr></table>

- **Erakutsi RetroAchievements kontaktuak:** Aukeratu Ez, Jarraitzen, Jarraitzaileak edo Elkarrekikoak (elkar jarraitzen duten kontuak). Diseinu normalean kopuruak bertsioa (v.44) ordezkatzen du; garbian avatarraren ondoko puntu urdinaren gainean agertzen da.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   RetroAchievements-en beste lagun bat nahi? Jarraitu [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **RetroAchievements eguneratzea:** Aukeratu **Birkarga automatikoa** (lehenetsia) edo **Abisua bakarrik**. **Abisua bakarrik** aukeran, gehigarriak aldaketak gordetzen ditu eta zerrenda nahi duzunean behin birkargatzeko abisatzen dizu.

Gehigarriaren datuak eskuragarri daudenean, kargatzeko pantailak RetroAchievements logotipoa eta **ready** erakusten ditu temaren bertsioaren ondoan.

### Lorpenak, trofeoak eta koroak (temaren 44.1 bertsioa)

- **Lorpen-kontagailua:** PS4 eta PS5 Classic karruseletako txartel aktiboak lortutako lorpenak/totala erakusten ditu (`21/32` edo `0/32`), jokoa RetroAchievements-ekin behin gutxienez abiarazi ondoren. **Erakutsi trofeoak PS4 / PS5 karruselaren barruan** aukera lehenespenez aktibatuta dago eta ezarpenetan desaktiba daiteke.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Lorpen-kontagailua PS4 eta PS5 txartel aktiboan" width="720">

- **Informazio-lerroa:** lortutako trofeoak/totala erakusten ditu, `0/N` barne; ikonoa hautatzean RetroAchievements irekitzen da. Karga-pantailak ere kontagailua erakusten du, eta koroa badago trofeoaren aurretik jartzen du.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Informazio-lerroa koroarekin eta trofeo-kontagailuarekin" width="324">

- **Koroaren egoerak:** ingerada grisa = Softcore-n gainditua; betea grisa = Hardcore-n gainditua; ingerada urrea = Softcore-ko lorpen guztiak; betea urrea = Hardcore-ko lorpen guztiak.

  | Egoera | Esanahia |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Gainditua (Softcore) | Jokoa Softcore moduan gainditu da. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Gainditua (Hardcore) | Jokoa Hardcore moduan gainditu da. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Osatua | Lorpen guztiak Softcore-n lortu dira. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Menperatua | Lorpen guztiak Hardcore-n lortu dira. |

### RetroAchievements-eko azken jarduera

Sistema eta bildumen ticker-ak azken lorpena, azken koroa eta osatzear dauden jokoak erakuts ditzake.

- **Azken lorpena:** trofeo-ikonoa, lortutako/totala eta azken lorpena desblokeatu den jokoa.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Azken lorpenaren ticker-a" width="567">

- **Azken koroa:** koroa azkena lortu duen jokoa eta maila.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Azken koroaren ticker-a" width="510">

- **Osatzear:** instalatutako joko bat, hiru Hardcore lorpen edo gutxiago geratzen zaizkiona.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Osatzear dauden jokoen ticker-a" width="567">


### RetroAchievements kontua aldatu

Hasi saioa RetroAchievements kontu berriarekin Batoceran. Aurreko kontuaren datuak ez dira gehiago agertuko gaian. Kontu berriaren datuak ikusteko, ordeztu `retroachievements-addons/api-ra.json` fitxategiko Web API gakoa kontu berriarenarekin, eta exekutatu berriro instalazio-komandoa SSH bidez.

