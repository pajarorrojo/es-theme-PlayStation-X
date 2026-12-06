# 版本 44 重要提示：全新的 RetroAchievements 插件 <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

版本 44 包含一个可选插件，可将 PlayStation-X 连接到 RetroAchievements，显示积分、全球排名和联系人数量。**必须在 Batocera 上单独安装此插件。** 此插件未在低于 43 的 Batocera 版本上测试。

### 安装方法

1. 安装前，请在 Batocera 中启用 RetroAchievements 并登录账户。
2. 编辑主题中的 `retroachievements-addons/api-ra.json`，输入 Batocera 中当前使用的 RetroAchievements 账户的 API 密钥，可在 [RetroAchievements 控制面板](https://retroachievements.org/settings?tab=applications)中找到 Web API Key。 请将密钥填入引号之间。 保存文件。
3. 通过 SSH 连接到 Batocera。
4. 运行以下命令。如果主题文件夹名称不同，请修改路径中的文件夹名。该命令会安装插件，并导入你已玩过的 RetroAchievements 游戏进度。

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. 安装成功后，游戏列表会自动重新加载，并显示你的 RetroAchievements 积分和新选项。

### 工作原理

默认情况下，退出游戏后，插件会检查变更并自动使用最新数据更新主题。如果自动重新加载失败，请使用**更新游戏列表**显示保存的数据。最近一次自动更新记录在 `share/system/playstation-x-ra-addon/last-refresh.log` 中。 有时数据不会立即更新，可能需要几分钟，具体取决于网络连接和 RetroAchievements API 的负载。

主题更新包含导入数据变更后，插件会在启动时自动导入一次进度，无需再次运行 SSH 命令。导入状态按账号记录；如果失败，会在下次启动时重试。自动重新加载失败时，请使用**更新游戏列表**。

### RetroAchievements 的新主题选项

安装后，可在主题设置中使用以下选项：

- **显示 RetroAchievements 积分:** 可选择 Hardcore（金色星星）、Casual / Softcore（银色星星）或 No。积分显示在普通和简洁顶部信息区域的星星旁；在普通布局中，积分会替代年份（2026）。

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>软核积分</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>硬核积分</td></tr></table>

- **显示 RetroAchievements 排名:** 可选择是或否。启用且排名可用时，排名会通过动画与星星和积分在同一区域交替显示。

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>排名</td></tr></table>

- **显示 RetroAchievements 关注关系:** 可选择 No、正在关注、关注者或互相关注。普通布局中数量会替代版本号（v.44）；简洁布局中数量显示在头像旁蓝点的上方。

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   想在 RetroAchievements 多交一个朋友吗？欢迎关注 [pajarorrojo](https://retroachievements.org/user/pajarorrojo)！

- **RetroAchievements 更新：**选择**自动重新加载**（默认）或**仅通知**。选择**仅通知**时，插件会保存更改，并提示你在方便时重新加载一次游戏列表。

插件数据可用时，加载画面会在主题版本旁显示 RetroAchievements 标志和 **ready**。

### 成就、奖杯与皇冠（主题版本 44.1）

- **成就计数：** PS4 / PS5 Classic 轮播的选中卡片显示已获得成就/总数（如 `21/32` 或 `0/32`）。使用 RetroAchievements 启动游戏至少一次后显示。**在 PS4 / PS5 轮播中显示奖杯**默认开启，可在主题设置中关闭。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="PS4 和 PS5 选中卡片的成就计数" width="720">

- **游戏信息行：** 描述下方显示已获得奖杯/总数；尚无奖杯时显示 `0/N`，选择图标可打开 RetroAchievements。加载画面也显示计数，如有皇冠则排在奖杯之前。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="带皇冠和奖杯计数的信息行" width="324">

- **皇冠状态：** 灰色轮廓=Softcore 通关；灰色填充=Hardcore 通关；金色轮廓=Softcore 全成就；金色填充=Hardcore 全成就。

  | 状态 | 含义 |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> 已通关（Softcore） | 在 Softcore 模式通关。 |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> 已通关（Hardcore） | 在 Hardcore 模式通关。 |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> 已完成 | 在 Softcore 获得全部成就。 |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> 已精通 | 在 Hardcore 获得全部成就。 |

### 最近的 RetroAchievements 动态

系统或合集 ticker 可显示最近成就、皇冠以及接近精通的游戏。

- **最近成就：** 奖杯图标、已获得/总数进度，以及最近解锁成就的游戏。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="最近成就 ticker" width="567">

- **最近皇冠：** 最近获得完成皇冠的游戏及其等级。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="最近皇冠 ticker" width="510">

- **接近精通：** 突出显示已安装且剩余三个或更少 Hardcore 成就的游戏。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="接近精通 ticker" width="567">


### 切换 RetroAchievements 账号

在 Batocera 中登录新的 RetroAchievements 账号。主题将不再显示旧账号的数据。要显示新账号的数据，请将 `retroachievements-addons/api-ra.json` 中的 Web API 密钥替换为新账号的密钥，然后通过 SSH 重新运行安装命令。

