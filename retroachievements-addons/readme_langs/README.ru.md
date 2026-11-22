# Важная информация о версии 44: новое дополнение RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Версия 44 включает необязательное дополнение, которое подключает PlayStation-X к RetroAchievements и показывает очки, место в общем рейтинге и количество контактов. **Дополнение необходимо установить в Batocera отдельно.** Оно не проверялось в версиях Batocera до 43.

### Как установить

1. Перед установкой включите RetroAchievements в Batocera и войдите в свою учётную запись.
2. Отредактируйте файл темы `retroachievements-addons/api-ra.json` и введите Web API Key учётной записи RetroAchievements, активной в Batocera, из [панели управления RetroAchievements](https://retroachievements.org/settings?tab=applications). Введите ключ между кавычками. Сохраните файл.
3. Подключитесь к Batocera по SSH.
4. Выполните следующую команду. В примере указано имя папки из ZIP-архива GitHub; измените его, если папка темы называется иначе.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. После успешной установки список игр автоматически перезагрузится и появятся ваши очки RetroAchievements и новые параметры.

### Как это работает

По умолчанию: После выхода из игры дополнение проверяет изменения и автоматически обновляет тему. Если автоматическое обновление не удалось, выберите **Обновить списки игр**, чтобы показать сохранённые данные. Последнее автоматическое обновление записывается в `share/system/playstation-x-ra-addon/last-refresh.log`. Иногда данные обновляются не сразу, а через несколько минут — это зависит от сетевого соединения и нагрузки на API RetroAchievements.

### Новые параметры темы для RetroAchievements

После установки в настройках темы доступны следующие параметры:

- **Показывать очки RetroAchievements:** Выберите Hardcore (золотая звезда), Casual / Softcore (серебряная звезда) или Нет. Очки отображаются рядом со звездой в обычной и минималистичной верхней панели. В обычной панели очки заменяют год (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Очки softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Очки hardcore</td></tr></table>

- **Показывать место в рейтинге RetroAchievements:** Выберите Да или Нет. Если рейтинг включён и доступен, он с анимацией чередуется со звездой и очками в той же области.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Рейтинг</td></tr></table>

- **Показывать контакты RetroAchievements:** Выберите Нет, Подписки, Подписчики или Взаимные (пользователи, подписанные друг на друга). В обычной панели число заменяет версию (v.44); в минималистичной оно появляется над синей точкой рядом с аватаром.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Хотите ещё одного друга в RetroAchievements? Подписывайтесь на [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Обновление RetroAchievements:** Выберите **Автоматическая перезагрузка** (по умолчанию) или **Только уведомление**. Во втором режиме дополнение сохраняет новые данные и предлагает обновить список игр вручную; возможно, это потребуется сделать дважды.

Когда данные дополнения доступны, на экране загрузки рядом с версией темы отображаются логотип RetroAchievements и **ready**.

### Смена учётной записи RetroAchievements

Войдите в новую учётную запись RetroAchievements в Batocera. Данные прежней учётной записи больше не будут отображаться в теме. Чтобы отобразить данные новой учётной записи, замените ключ Web API в файле `retroachievements-addons/api-ra.json` ключом новой учётной записи и снова выполните команду установки по SSH.

