# バージョン44の重要なお知らせ：新しいRetroAchievementsアドオン <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

バージョン44には、PlayStation-XをRetroAchievementsに接続し、ポイント、全体ランキング、連絡先の数を表示するオプションのアドオンが含まれます。**アドオンはBatoceraに別途インストールする必要があります。** Batocera 43より前のバージョンではテストしていません。

### インストール方法

1. インストールする前に、BatoceraでRetroAchievementsを有効にし、アカウントにログインしてください。
2. テーマの `retroachievements-addons/api-ra.json` を編集し、[RetroAchievementsのコントロールパネル](https://retroachievements.org/settings?tab=applications)にある、Batoceraで有効なRetroAchievementsアカウントのWeb API Keyを入力してください。 キーを引用符の間に入力してください。 ファイルを保存してください。
3. SSHでBatoceraに接続します。
4. 次のコマンドを実行します。テーマフォルダー名が異なる場合は、パス内のフォルダー名を変更してください。このコマンドはアドオンをインストールし、すでにプレイしたRetroAchievements対応ゲームの進捗をインポートします。

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. インストールが成功すると、ゲームリストが自動的に再読み込みされ、RetroAchievementsのポイントと新しいオプションが表示されます。

### 仕組み

デフォルトでは、ゲームを終了すると、アドオンが変更を確認してテーマを自動的に更新します。自動再読み込みに失敗した場合は、**ゲームリストを更新**して保存済みのデータを表示してください。最後の自動更新は `share/system/playstation-x-ra-addon/last-refresh.log` に記録されます。 ネットワーク接続やRetroAchievements APIの負荷によっては、データがすぐに更新されず、数分かかる場合があります。

インポート対象データに変更を含むテーマ更新後、アドオンは起動時に一度だけ進捗をインポートします。SSHコマンドを再実行する必要はありません。状態はアカウントごとに記録され、失敗した場合は次回起動時に再試行します。自動再読み込みに失敗した場合は、**ゲームリストを更新**してください。

### RetroAchievementsの新しいテーマオプション

インストール後、テーマの設定で次のオプションを利用できます。

- **RetroAchievementsのポイントを表示:** Hardcore（金色の星）、Casual / Softcore（銀色の星）、またはNoを選択します。ポイントは通常・シンプル両方の上部情報エリアで星の横に表示されます。通常レイアウトでは、ポイントが年（2026）の代わりに表示されます。

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>ソフトコアポイント</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>ハードコアポイント</td></tr></table>

- **RetroAchievementsのランキングを表示:** YesまたはNoを選択します。有効でランキングが取得できる場合、同じ場所で星とポイントにアニメーションで切り替わります。

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>ランキング</td></tr></table>

- **RetroAchievementsのつながりを表示:** No、フォロー中、フォロワー、相互（互いにフォローしているアカウント）を選択します。通常レイアウトでは人数がバージョン（v.44）の代わりに表示され、シンプルレイアウトではアバター横の青い点の上に表示されます。

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   RetroAchievementsでフレンドを増やしませんか？ [pajarorrojo](https://retroachievements.org/user/pajarorrojo)をフォローしてください！

- **RetroAchievements の更新:** **自動再読み込み**（デフォルト）または**通知のみ**を選択します。**通知のみ**では変更を保存し、好きなタイミングで一度だけゲームリストを再読み込みするよう通知します。

アドオンのデータが利用できる場合、読み込み画面でテーマバージョンの横にRetroAchievementsのロゴと **ready** が表示されます。

### 実績、トロフィー、クラウン（テーマ バージョン44.1）

- **実績カウンター：** PS4 / PS5 Classicカルーセルの選択中カードに獲得数/総数（例：`21/32`、`0/32`）を表示します。RetroAchievementsでゲームを一度以上起動すると表示されます。**PS4 / PS5カルーセル内にトロフィーを表示**は初期設定で有効で、テーマ設定から無効にできます。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="PS4およびPS5の選択カードの実績数" width="720">

- **ゲーム情報行：** 説明の下に獲得トロフィー数/総数を表示します。未獲得なら`0/N`、アイコンを選ぶとRetroAchievementsを開きます。ロード画面にも表示し、クラウンがある場合はトロフィーの前に置きます。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="クラウンとトロフィー数を含む情報行" width="324">

- **クラウンの状態：** 灰色の輪郭＝Softcoreクリア、灰色の塗りつぶし＝Hardcoreクリア、金色の輪郭＝Softcore全実績、金色の塗りつぶし＝Hardcore全実績。

  | 状態 | 意味 |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> クリア（Softcore） | Softcoreでクリア。 |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> クリア（Hardcore） | Hardcoreでクリア。 |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> コンプリート | Softcoreですべての実績を獲得。 |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> マスター | Hardcoreですべての実績を獲得。 |

### 最近のRetroAchievementsアクティビティ

システムやコレクションのティッカーに最近の実績、クラウン、マスター間近のゲームを表示します。

- **最新の実績：** トロフィー、獲得数/総数、最後に実績を解除したゲーム。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="最新実績ティッカー" width="567">

- **最新のクラウン：** 最後にクラウンを獲得したゲームとレベル。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="最新クラウンのティッカー" width="510">

- **マスター間近：** Hardcore実績が残り3個以下のインストール済みゲーム。

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="マスター間近のゲームのティッカー" width="567">


### RetroAchievementsアカウントを切り替える

Batoceraで新しいRetroAchievementsアカウントにログインします。以前のアカウントのデータはテーマに表示されなくなります。新しいアカウントのデータを表示するには、`retroachievements-addons/api-ra.json` のWeb APIキーを新しいアカウントのキーに置き換え、SSHでインストールコマンドを再実行してください。

