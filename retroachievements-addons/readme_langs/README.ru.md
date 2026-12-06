# Важная информация о версии 44: новое дополнение RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

Версия 44 включает необязательное дополнение, которое подключает PlayStation-X к RetroAchievements и показывает очки, место в общем рейтинге и количество контактов. **Дополнение необходимо установить в Batocera отдельно.** Оно не проверялось в версиях Batocera до 43.

### Как установить

1. Перед установкой включите RetroAchievements в Batocera и войдите в свою учётную запись.
2. Отредактируйте файл темы `retroachievements-addons/api-ra.json` и введите Web API Key учётной записи RetroAchievements, активной в Batocera, из [панели управления RetroAchievements](https://retroachievements.org/settings?tab=applications). Введите ключ между кавычками. Сохраните файл.
3. Подключитесь к Batocera по SSH.
4. Выполните следующую команду. Измените имя папки в пути, если папка темы называется иначе. Команда установит дополнение и импортирует прогресс в играх RetroAchievements, в которые вы уже играли.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. После успешной установки список игр автоматически перезагрузится и появятся ваши очки RetroAchievements и новые параметры.

### Как это работает

По умолчанию: После выхода из игры дополнение проверяет изменения и автоматически обновляет тему. Если автоматическое обновление не удалось, выберите **Обновить списки игр**, чтобы показать сохранённые данные. Последнее автоматическое обновление записывается в `share/system/playstation-x-ra-addon/last-refresh.log`. Иногда данные обновляются не сразу, а через несколько минут — это зависит от сетевого соединения и нагрузки на API RetroAchievements.

После обновления темы, меняющего импортируемые данные, дополнение один раз импортирует прогресс при запуске. Повторно выполнять команды SSH не нужно; состояние сохраняется отдельно для каждой учётной записи, а при ошибке импорт повторяется при следующем запуске. Если автоматическая перезагрузка не сработала, выберите **Обновить списки игр**.

### Новые параметры темы для RetroAchievements

После установки в настройках темы доступны следующие параметры:

- **Показывать очки RetroAchievements:** Выберите Hardcore (золотая звезда), Casual / Softcore (серебряная звезда) или Нет. Очки отображаются рядом со звездой в обычной и минималистичной верхней панели. В обычной панели очки заменяют год (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Очки softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Очки hardcore</td></tr></table>

- **Показывать место в рейтинге RetroAchievements:** Выберите Да или Нет. Если рейтинг включён и доступен, он с анимацией чередуется со звездой и очками в той же области.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Рейтинг</td></tr></table>

- **Показывать контакты RetroAchievements:** Выберите Нет, Подписки, Подписчики или Взаимные (пользователи, подписанные друг на друга). В обычной панели число заменяет версию (v.44); в минималистичной оно появляется над синей точкой рядом с аватаром.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Хотите ещё одного друга в RetroAchievements? Подписывайтесь на [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Обновление RetroAchievements:** Выберите **Автоматическая перезагрузка** (по умолчанию) или **Только уведомление**. В режиме **Только уведомление** дополнение сохраняет изменения и предлагает один раз обновить список игр в удобное время.

Когда данные дополнения доступны, на экране загрузки рядом с версией темы отображаются логотип RetroAchievements и **ready**.

### Достижения, трофеи и короны (версия темы 44.1)

- **Счётчик достижений:** Активная карточка карусели PS4 и PS5 Classic показывает полученные/все достижения (`21/32` или `0/32`) после хотя бы одного запуска игры с RetroAchievements. Опция **Показывать трофеи в карусели PS4 / PS5** включена по умолчанию и отключается в настройках.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Счётчик достижений на активной карточке PS4 и PS5" width="720">

- **Строка информации:** Показывает полученные трофеи/все, включая `0/N`; значок открывает RetroAchievements. На экране загрузки также есть счётчик, а корона при наличии стоит перед трофеем.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Строка информации с короной и счётчиком трофеев" width="324">

- **Статусы короны:** серый контур — пройдена в Softcore; серая заливка — пройдена в Hardcore; золотой контур — все достижения Softcore; золотая заливка — все достижения Hardcore.

  | Статус | Значение |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Пройдена (Softcore) | Игра пройдена в Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Пройдена (Hardcore) | Игра пройдена в Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Завершена | Все достижения получены в Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Освоена | Все достижения получены в Hardcore. |

### Последняя активность RetroAchievements

Тикер систем и коллекций может показывать последнее достижение, корону и почти освоенные игры.

- **Последнее достижение:** значок трофея, прогресс получено/всего и игра последнего открытого достижения.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Тикер последнего достижения" width="567">

- **Последняя корона:** последнюю игру, получившую корону, и уровень награды.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Тикер последней короны" width="510">

- **Почти освоена:** установленная игра, где осталось не более трёх достижений Hardcore.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Тикер почти освоенных игр" width="567">


### Смена учётной записи RetroAchievements

Войдите в новую учётную запись RetroAchievements в Batocera. Данные прежней учётной записи больше не будут отображаться в теме. Чтобы отобразить данные новой учётной записи, замените ключ Web API в файле `retroachievements-addons/api-ra.json` ключом новой учётной записи и снова выполните команду установки по SSH.

