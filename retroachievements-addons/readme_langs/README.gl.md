# Aviso importante para a versión 44: novo complemento de RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

A versión 44 inclúe un complemento opcional que conecta PlayStation-X con RetroAchievements para mostrar os teus puntos, posición global e número de contactos. **O complemento debe instalarse por separado en Batocera.** Non se probou en versións de Batocera anteriores á 43.

### Como instalar

1. Antes de instalar, activa RetroAchievements en Batocera e inicia sesión na túa conta.
2. Edita `retroachievements-addons/api-ra.json` do tema e introduce a Web API Key da conta de RetroAchievements activa en Batocera, dispoñible no [panel de control de RetroAchievements](https://retroachievements.org/settings?tab=applications). Introduce a chave entre as comiñas. Garda o ficheiro.
3. Conecta por SSH a Batocera.
4. Executa o seguinte comando. O exemplo usa o nome do cartafol do ZIP de GitHub; cámbiao se o teu tema ten outro nome.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Se a instalación ten éxito, recargarase automaticamente a lista de xogos e aparecerán os teus puntos de RetroAchievements e as novas opcións.

### Como funciona

Por defecto, Ao saír dun xogo, o complemento comproba se hai cambios e actualiza o tema automaticamente. Se falla a recarga automática, usa **Actualizar listas de xogos** para mostrar os datos gardados. A última actualización automática rexístrase en `share/system/playstation-x-ra-addon/last-refresh.log`. Nalgunhas ocasións, os datos poden non actualizarse ao instante e tardar uns minutos, dependendo da conexión de rede e da carga da API de RetroAchievements.

### Novas opcións do tema para RetroAchievements

Unha vez instalado, estas opcións están dispoñibles na configuración do tema:

- **Amosar os puntos de RetroAchievements:** Permite escoller Hardcore (estrela dourada), Casual / Softcore (estrela prateada) ou Non. Os puntos aparecen xunto á estrela nas áreas superiores normal e limpa. No deseño normal, os puntos substitúen o ano (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Puntos softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Puntos hardcore</td></tr></table>

- **Amosar a clasificación de RetroAchievements:** Permite escoller Si ou Non. Ao activalo, se a clasificación está dispoñible, altérnase mediante unha animación coa estrela e os puntos na mesma zona.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Clasificación</td></tr></table>

- **Amosar contactos de RetroAchievements:** Permite escoller Non, Seguindo, Seguidores ou Mutuos (contas que se seguen entre si). No deseño normal a cifra substitúe a versión (v.44); no limpo aparece sobre o punto azul xunto ao avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Queres outro amigo en RetroAchievements? Podes seguir a [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Actualización de RetroAchievements:** Escolle **Recarga automática** (por defecto) ou **Só aviso**. Con só aviso, o complemento garda os novos datos e pide actualizar a lista de xogos manualmente; pode ser necesario facelo dúas veces.

Cando hai datos do complemento dispoñibles, a pantalla de carga mostra o logo de RetroAchievements e **ready** xunto á versión do tema.

### Cambiar de conta de RetroAchievements

Inicia sesión coa nova conta de RetroAchievements en Batocera. Os datos da conta anterior deixarán de amosarse no tema. Para ver os da nova conta, substitúe a clave Web API en `retroachievements-addons/api-ra.json` pola da nova conta e volve executar o comando de instalación por SSH.

