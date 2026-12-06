# Ważna informacja o wersji 44: nowy dodatek RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Wersja 44 zawiera opcjonalny dodatek łączący PlayStation-X z RetroAchievements, aby wyświetlać punkty, pozycję w rankingu i liczbę kontaktów. **Dodatek należy zainstalować osobno w Batocera.** Nie był testowany w wersjach Batocera wcześniejszych niż 43.

### Jak zainstalować

1. Przed instalacją włącz RetroAchievements w Batocera i zaloguj się na swoje konto.
2. Edytuj plik motywu `retroachievements-addons/api-ra.json` i wpisz Web API Key konta RetroAchievements aktywnego w Batocera, dostępny w [panelu kontrolnego RetroAchievements](https://retroachievements.org/settings?tab=applications). Wpisz klucz między cudzysłowami. Zapisz plik.
3. Połącz się z Batocera przez SSH.
4. Uruchom poniższe polecenie. Zmień nazwę folderu w ścieżce, jeśli folder motywu ma inną nazwę. Polecenie instaluje dodatek i importuje postępy w grach RetroAchievements, w które już grano.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Po udanej instalacji lista gier zostanie automatycznie przeładowana i pojawią się twoje punkty RetroAchievements oraz nowe opcje.

### Jak to działa

Domyślnie: Po wyjściu z gry dodatek sprawdza zmiany i automatycznie aktualizuje motyw. Jeśli automatyczne odświeżenie się nie powiedzie, użyj opcji **Aktualizuj listy gier**, aby wyświetlić zapisane dane. Ostatnia automatyczna aktualizacja jest zapisana w `share/system/playstation-x-ra-addon/last-refresh.log`. W niektórych przypadkach dane mogą nie zostać zaktualizowane od razu i może to potrwać kilka minut, zależnie od połączenia sieciowego i obciążenia API RetroAchievements.

Po aktualizacji motywu zmieniającej importowane dane dodatek importuje postępy jeden raz przy uruchomieniu. Nie trzeba ponownie wykonywać poleceń SSH; stan jest zapamiętywany dla konta, a po niepowodzeniu import zostanie ponowiony przy następnym uruchomieniu. Jeśli automatyczne odświeżenie nie zadziała, wybierz **Aktualizuj listy gier**.

### Nowe opcje motywu dla RetroAchievements

Po instalacji w ustawieniach motywu dostępne są następujące opcje:

- **Pokaż punkty RetroAchievements:** Wybierz Hardcore (złota gwiazda), Casual / Softcore (srebrna gwiazda) lub Nie. Punkty są wyświetlane obok gwiazdy w normalnym i uproszczonym górnym obszarze. W normalnym układzie punkty zastępują rok (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punkty softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punkty hardcore</td></tr></table>

- **Pokaż pozycję w rankingu RetroAchievements:** Wybierz Tak lub Nie. Gdy ranking jest włączony i dostępny, animacja wyświetla go na zmianę z gwiazdą i punktami w tym samym miejscu.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Ranking</td></tr></table>

- **Pokaż kontakty RetroAchievements:** Wybierz Nie, Obserwowani, Obserwujący lub Wzajemni (konta obserwujące się nawzajem). W normalnym układzie liczba zastępuje wersję (v.44); w uproszczonym pojawia się nad niebieską kropką obok awatara.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Chcesz mieć kolejnego znajomego na RetroAchievements? Zaobserwuj [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Aktualizacje RetroAchievements:** Wybierz **Automatyczne przeładowanie** (domyślne) lub **Tylko powiadomienie**. W trybie **Tylko powiadomienie** dodatek zapisuje zmiany i prosi o jednokrotne odświeżenie listy w dogodnym momencie.

Gdy dane dodatku są dostępne, ekran ładowania pokazuje logo RetroAchievements i **ready** obok wersji motywu.

### Osiągnięcia, trofea i korony (wersja motywu 44.1)

- **Licznik osiągnięć:** Aktywna karta karuzeli PS4 i PS5 Classic pokazuje zdobyte osiągnięcia/łączną liczbę (`21/32` lub `0/32`) po uruchomieniu gry z RetroAchievements co najmniej raz. **Pokaż trofea w karuzeli PS4 / PS5** jest domyślnie włączone i można je wyłączyć w ustawieniach.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Licznik osiągnięć na aktywnej karcie PS4 i PS5" width="720">

- **Wiersz informacji:** Pokazuje zdobyte trofea/łączną liczbę, także `0/N`; wybór ikony otwiera RetroAchievements. Ekran ładowania pokazuje licznik, a koronę umieszcza przed trofeum.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Wiersz informacji z koroną i licznikiem trofeów" width="324">

- **Statusy korony:** szary kontur = ukończono w Softcore; szara pełna = ukończono w Hardcore; złoty kontur = wszystkie osiągnięcia w Softcore; złota pełna = wszystkie osiągnięcia w Hardcore.

  | Status | Znaczenie |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Ukończono (Softcore) | Grę ukończono w trybie Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Ukończono (Hardcore) | Grę ukończono w trybie Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Komplet | Zdobyto wszystkie osiągnięcia w Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Mistrzostwo | Zdobyto wszystkie osiągnięcia w Hardcore. |

### Ostatnia aktywność RetroAchievements

Ticker systemów i kolekcji może pokazywać ostatnie osiągnięcie, koronę oraz gry bliskie mistrzostwa.

- **Ostatnie osiągnięcie:** trofeum, postęp zdobyte/łącznie i gra, w której ostatnio odblokowano osiągnięcie.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker ostatniego osiągnięcia" width="567">

- **Ostatnia korona:** ostatnia gra, która zdobyła koronę, i poziom nagrody.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker ostatniej korony" width="510">

- **Blisko mistrzostwa:** zainstalowana gra, której pozostały najwyżej trzy osiągnięcia Hardcore.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker gier bliskich mistrzostwa" width="567">


### Zmiana konta RetroAchievements

Zaloguj się na nowe konto RetroAchievements w Batocera. Dane poprzedniego konta przestaną być widoczne w motywie. Aby wyświetlić dane nowego konta, zastąp klucz Web API w pliku `retroachievements-addons/api-ra.json` kluczem nowego konta i ponownie uruchom polecenie instalacji przez SSH.

