# Ważna informacja o wersji 44: nowy dodatek RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Wersja 44 zawiera opcjonalny dodatek łączący PlayStation-X z RetroAchievements, aby wyświetlać punkty, pozycję w rankingu i liczbę kontaktów. **Dodatek należy zainstalować osobno w Batocera.** Nie był testowany w wersjach Batocera wcześniejszych niż 43.

### Jak zainstalować

1. Przed instalacją włącz RetroAchievements w Batocera i zaloguj się na swoje konto.
2. Edytuj plik motywu `retroachievements-addons/api-ra.json` i wpisz Web API Key konta RetroAchievements aktywnego w Batocera, dostępny w [panelu kontrolnego RetroAchievements](https://retroachievements.org/settings?tab=applications). Wpisz klucz między cudzysłowami. Zapisz plik.
3. Połącz się z Batocera przez SSH.
4. Uruchom poniższe polecenie. Przykład używa nazwy folderu z ZIP-a GitHub; zmień ją, jeśli folder motywu ma inną nazwę.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Po udanej instalacji lista gier zostanie automatycznie przeładowana i pojawią się twoje punkty RetroAchievements oraz nowe opcje.

### Jak to działa

Domyślnie: Po wyjściu z gry dodatek sprawdza zmiany i automatycznie aktualizuje motyw. Jeśli automatyczne odświeżenie się nie powiedzie, użyj opcji **Aktualizuj listy gier**, aby wyświetlić zapisane dane. Ostatnia automatyczna aktualizacja jest zapisana w `share/system/playstation-x-ra-addon/last-refresh.log`. W niektórych przypadkach dane mogą nie zostać zaktualizowane od razu i może to potrwać kilka minut, zależnie od połączenia sieciowego i obciążenia API RetroAchievements.

### Nowe opcje motywu dla RetroAchievements

Po instalacji w ustawieniach motywu dostępne są następujące opcje:

- **Pokaż punkty RetroAchievements:** Wybierz Hardcore (złota gwiazda), Casual / Softcore (srebrna gwiazda) lub Nie. Punkty są wyświetlane obok gwiazdy w normalnym i uproszczonym górnym obszarze. W normalnym układzie punkty zastępują rok (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Punkty softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Punkty hardcore</td></tr></table>

- **Pokaż pozycję w rankingu RetroAchievements:** Wybierz Tak lub Nie. Gdy ranking jest włączony i dostępny, animacja wyświetla go na zmianę z gwiazdą i punktami w tym samym miejscu.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Ranking</td></tr></table>

- **Pokaż kontakty RetroAchievements:** Wybierz Nie, Obserwowani, Obserwujący lub Wzajemni (konta obserwujące się nawzajem). W normalnym układzie liczba zastępuje wersję (v.44); w uproszczonym pojawia się nad niebieską kropką obok awatara.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Chcesz mieć kolejnego znajomego na RetroAchievements? Zaobserwuj [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Aktualizacje RetroAchievements:** Wybierz **Automatyczne przeładowanie** (domyślne) lub **Tylko powiadomienie**. W trybie powiadomienia dodatek zapisuje nowe dane i prosi o ręczne odświeżenie listy gier; może być konieczne zrobienie tego dwa razy.

Gdy dane dodatku są dostępne, ekran ładowania pokazuje logo RetroAchievements i **ready** obok wersji motywu.

### Zmiana konta RetroAchievements

Zaloguj się na nowe konto RetroAchievements w Batocera. Dane poprzedniego konta przestaną być widoczne w motywie. Aby wyświetlić dane nowego konta, zastąp klucz Web API w pliku `retroachievements-addons/api-ra.json` kluczem nowego konta i ponownie uruchom polecenie instalacji przez SSH.

