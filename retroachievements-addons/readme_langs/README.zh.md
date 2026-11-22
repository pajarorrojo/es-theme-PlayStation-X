# 版本 44 重要提示：全新的 RetroAchievements 插件 <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

版本 44 包含一个可选插件，可将 PlayStation-X 连接到 RetroAchievements，显示积分、全球排名和联系人数量。**必须在 Batocera 上单独安装此插件。** 此插件未在低于 43 的 Batocera 版本上测试。

### 安装方法

1. 安装前，请在 Batocera 中启用 RetroAchievements 并登录账户。
2. 编辑主题中的 `retroachievements-addons/api-ra.json`，输入 Batocera 中当前使用的 RetroAchievements 账户的 API 密钥，可在 [RetroAchievements 控制面板](https://retroachievements.org/settings?tab=applications)中找到 Web API Key。 请将密钥填入引号之间。 保存文件。
3. 通过 SSH 连接到 Batocera。
4. 运行以下命令。 示例使用 GitHub ZIP 的文件夹名称；如果主题文件夹名称不同，请修改该名称。

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. 安装成功后，游戏列表会自动重新加载，并显示你的 RetroAchievements 积分和新选项。

### 工作原理

默认情况下，退出游戏后，插件会检查变更并自动使用最新数据更新主题。如果自动重新加载失败，请使用**更新游戏列表**显示保存的数据。最近一次自动更新记录在 `share/system/playstation-x-ra-addon/last-refresh.log` 中。 有时数据不会立即更新，可能需要几分钟，具体取决于网络连接和 RetroAchievements API 的负载。

### RetroAchievements 的新主题选项

安装后，可在主题设置中使用以下选项：

- **显示 RetroAchievements 积分:** 可选择 Hardcore（金色星星）、Casual / Softcore（银色星星）或 No。积分显示在普通和简洁顶部信息区域的星星旁；在普通布局中，积分会替代年份（2026）。

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>软核积分</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>硬核积分</td></tr></table>

- **显示 RetroAchievements 排名:** 可选择是或否。启用且排名可用时，排名会通过动画与星星和积分在同一区域交替显示。

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>排名</td></tr></table>

- **显示 RetroAchievements 关注关系:** 可选择 No、正在关注、关注者或互相关注。普通布局中数量会替代版本号（v.44）；简洁布局中数量显示在头像旁蓝点的上方。

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   想在 RetroAchievements 多交一个朋友吗？欢迎关注 [pajarorrojo](https://retroachievements.org/user/pajarorrojo)！

- **RetroAchievements 更新：**选择**自动重新加载**（默认）或**仅通知**。选择仅通知时，插件会保存新数据并提示手动更新游戏列表；可能需要更新两次。

插件数据可用时，加载画面会在主题版本旁显示 RetroAchievements 标志和 **ready**。

### 切换 RetroAchievements 账号

在 Batocera 中登录新的 RetroAchievements 账号。主题将不再显示旧账号的数据。要显示新账号的数据，请将 `retroachievements-addons/api-ra.json` 中的 Web API 密钥替换为新账号的密钥，然后通过 SSH 重新运行安装命令。

