# 44. bertsiorako ohar garrantzitsua: RetroAchievements gehigarri berria <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

44. bertsioak PlayStation-X RetroAchievements-ekin konektatzeko aukerako gehigarri bat du, puntuak, sailkapen globala eta kontaktu kopurua erakusteko. **Gehigarria bereiz instalatu behar da Batoceran.** Ez da probatu Batocera 43 baino lehenagoko bertsioetan.

### Nola instalatu

1. Instalatu aurretik, aktibatu RetroAchievements Batoceran eta hasi saioa zure kontuan.
2. Editatu temako `retroachievements-addons/api-ra.json` eta sartu Batoceran aktibo dagoen RetroAchievements kontuaren Web API Key, [RetroAchievements kontrol-panelean](https://retroachievements.org/settings?tab=applications) eskuragarri dagoena. Sartu gakoa komatxoen artean. Gorde fitxategia.
3. Konektatu Batocerara SSH bidez.
4. Exekutatu komando hau. Adibideak GitHubeko ZIP karpetaren izena darabil; aldatu zure temaren karpetak beste izen bat badu.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Instalazioa ondo amaitzen bada, joko-zerrenda automatikoki birkargatuko da eta zure RetroAchievements puntuak eta aukera berriak agertuko dira.

### Nola funtzionatzen du

Lehenespenez, Joko batetik irtetean, gehigarriak aldaketak egiaztatzen ditu eta tema automatikoki eguneratzen du. Birbirkarga automatikoak huts egiten badu, erabili **Eguneratu joko-zerrendak** gordetako datuak erakusteko. Azken eguneratze automatikoa `share/system/playstation-x-ra-addon/last-refresh.log` fitxategian erregistratzen da. Batzuetan, baliteke datuak berehala ez eguneratzea eta minutu batzuk behar izatea, sareko konexioaren eta RetroAchievements APIaren kargaren arabera.

### RetroAchievements-erako temaren aukera berriak

Instalatu ondoren, aukera hauek daude eskuragarri temaren ezarpenetan:

- **Erakutsi RetroAchievements puntuak:** Aukeratu Hardcore (izar urre kolorekoa), Casual / Softcore (zilar koloreko izarra) edo Ez. Puntuak izarraren ondoan agertzen dira goiko eremu normal eta garbian. Diseinu normalean, puntuek urtea (2026) ordezkatzen dute.

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Softcore puntuak</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Hardcore puntuak</td></tr></table>

- **Erakutsi RetroAchievements sailkapena:** Aukeratu Bai edo Ez. Aktibatuta eta sailkapena eskuragarri dagoenean, animazio batek izarra eta puntuak sailkapenarekin txandakatzen ditu eremu berean.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Sailkapena</td></tr></table>

- **Erakutsi RetroAchievements kontaktuak:** Aukeratu Ez, Jarraitzen, Jarraitzaileak edo Elkarrekikoak (elkar jarraitzen duten kontuak). Diseinu normalean kopuruak bertsioa (v.44) ordezkatzen du; garbian avatarraren ondoko puntu urdinaren gainean agertzen da.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   RetroAchievements-en beste lagun bat nahi? Jarraitu [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **RetroAchievements eguneratzea:** Aukeratu **Birkarga automatikoa** (lehenetsia) edo **Abisua bakarrik**. Abisua bakarrik aukeratuta, gehigarriak datu berriak gordetzen ditu eta joko-zerrenda eskuz eguneratzeko eskatzen du; baliteke bi aldiz egin behar izatea.

Gehigarriaren datuak eskuragarri daudenean, kargatzeko pantailak RetroAchievements logotipoa eta **ready** erakusten ditu temaren bertsioaren ondoan.

### RetroAchievements kontua aldatu

Hasi saioa RetroAchievements kontu berriarekin Batoceran. Aurreko kontuaren datuak ez dira gehiago agertuko gaian. Kontu berriaren datuak ikusteko, ordeztu `retroachievements-addons/api-ra.json` fitxategiko Web API gakoa kontu berriarenarekin, eta exekutatu berriro instalazio-komandoa SSH bidez.

