# バージョン44の重要なお知らせ：新しいRetroAchievementsアドオン <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

バージョン44には、PlayStation-XをRetroAchievementsに接続し、ポイント、全体ランキング、連絡先の数を表示するオプションのアドオンが含まれます。**アドオンはBatoceraに別途インストールする必要があります。** Batocera 43より前のバージョンではテストしていません。

### インストール方法

1. インストールする前に、BatoceraでRetroAchievementsを有効にし、アカウントにログインしてください。
2. テーマの `retroachievements-addons/api-ra.json` を編集し、[RetroAchievementsのコントロールパネル](https://retroachievements.org/settings?tab=applications)にある、Batoceraで有効なRetroAchievementsアカウントのWeb API Keyを入力してください。 キーを引用符の間に入力してください。 ファイルを保存してください。
3. SSHでBatoceraに接続します。
4. 次のコマンドを実行します。 例ではGitHubのZIPのフォルダー名を使用しています。テーマのフォルダー名が異なる場合は変更してください。

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. インストールが成功すると、ゲームリストが自動的に再読み込みされ、RetroAchievementsのポイントと新しいオプションが表示されます。

### 仕組み

デフォルトでは、ゲームを終了すると、アドオンが変更を確認してテーマを自動的に更新します。自動再読み込みに失敗した場合は、**ゲームリストを更新**して保存済みのデータを表示してください。最後の自動更新は `share/system/playstation-x-ra-addon/last-refresh.log` に記録されます。 ネットワーク接続やRetroAchievements APIの負荷によっては、データがすぐに更新されず、数分かかる場合があります。

### RetroAchievementsの新しいテーマオプション

インストール後、テーマの設定で次のオプションを利用できます。

- **RetroAchievementsのポイントを表示:** Hardcore（金色の星）、Casual / Softcore（銀色の星）、またはNoを選択します。ポイントは通常・シンプル両方の上部情報エリアで星の横に表示されます。通常レイアウトでは、ポイントが年（2026）の代わりに表示されます。

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>ソフトコアポイント</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>ハードコアポイント</td></tr></table>

- **RetroAchievementsのランキングを表示:** YesまたはNoを選択します。有効でランキングが取得できる場合、同じ場所で星とポイントにアニメーションで切り替わります。

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>ランキング</td></tr></table>

- **RetroAchievementsのつながりを表示:** No、フォロー中、フォロワー、相互（互いにフォローしているアカウント）を選択します。通常レイアウトでは人数がバージョン（v.44）の代わりに表示され、シンプルレイアウトではアバター横の青い点の上に表示されます。

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   RetroAchievementsでフレンドを増やしませんか？ [pajarorrojo](https://retroachievements.org/user/pajarorrojo)をフォローしてください！

- **RetroAchievements の更新:** **自動再読み込み**（デフォルト）または**通知のみ**を選択します。通知のみの場合、新しいデータが保存され、ゲームリストを手動で更新するよう通知されます。2回の更新が必要になる場合があります。

アドオンのデータが利用できる場合、読み込み画面でテーマバージョンの横にRetroAchievementsのロゴと **ready** が表示されます。

### RetroAchievementsアカウントを切り替える

Batoceraで新しいRetroAchievementsアカウントにログインします。以前のアカウントのデータはテーマに表示されなくなります。新しいアカウントのデータを表示するには、`retroachievements-addons/api-ra.json` のWeb APIキーを新しいアカウントのキーに置き換え、SSHでインストールコマンドを再実行してください。

