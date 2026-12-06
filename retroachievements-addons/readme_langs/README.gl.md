# Aviso importante para a versión 44: novo complemento de RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

A versión 44 inclúe un complemento opcional que conecta PlayStation-X con RetroAchievements para mostrar os teus puntos, posición global e número de contactos. **O complemento debe instalarse por separado en Batocera.** Non se probou en versións de Batocera anteriores á 43.

### Como instalar

1. Antes de instalar, activa RetroAchievements en Batocera e inicia sesión na túa conta.
2. Edita `retroachievements-addons/api-ra.json` do tema e introduce a Web API Key da conta de RetroAchievements activa en Batocera, dispoñible no [panel de control de RetroAchievements](https://retroachievements.org/settings?tab=applications). Introduce a chave entre as comiñas. Garda o ficheiro.
3. Conecta por SSH a Batocera.
4. Executa o seguinte comando. Cambia o nome do cartafol da ruta se o cartafol do tema ten outro nome. O comando instala o complemento e importa o progreso dos xogos de RetroAchievements aos que xa xogaches.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Se a instalación ten éxito, recargarase automaticamente a lista de xogos e aparecerán os teus puntos de RetroAchievements e as novas opcións.

### Como funciona

Por defecto, Ao saír dun xogo, o complemento comproba se hai cambios e actualiza o tema automaticamente. Se falla a recarga automática, usa **Actualizar listas de xogos** para mostrar os datos gardados. A última actualización automática rexístrase en `share/system/playstation-x-ra-addon/last-refresh.log`. Nalgunhas ocasións, os datos poden non actualizarse ao instante e tardar uns minutos, dependendo da conexión de rede e da carga da API de RetroAchievements.

Despois dunha actualización do tema que cambie os datos importados, o complemento importa o progreso unha única vez ao iniciar. Non cómpre volver executar comandos SSH; o estado rexístrase por conta e só se volve tentar no seguinte inicio se falla. Se falla a recarga automática, usa **Actualizar listas de xogos**.

### Novas opcións do tema para RetroAchievements

Unha vez instalado, estas opcións están dispoñibles na configuración do tema:

- **Amosar os puntos de RetroAchievements:** Permite escoller Hardcore (estrela dourada), Casual / Softcore (estrela prateada) ou Non. Os puntos aparecen xunto á estrela nas áreas superiores normal e limpa. No deseño normal, os puntos substitúen o ano (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Puntos softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Puntos hardcore</td></tr></table>

- **Amosar a clasificación de RetroAchievements:** Permite escoller Si ou Non. Ao activalo, se a clasificación está dispoñible, altérnase mediante unha animación coa estrela e os puntos na mesma zona.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Clasificación</td></tr></table>

- **Amosar contactos de RetroAchievements:** Permite escoller Non, Seguindo, Seguidores ou Mutuos (contas que se seguen entre si). No deseño normal a cifra substitúe a versión (v.44); no limpo aparece sobre o punto azul xunto ao avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Queres outro amigo en RetroAchievements? Podes seguir a [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Actualización de RetroAchievements:** Escolle **Recarga automática** (por defecto) ou **Só aviso**. Con só aviso, o complemento garda os cambios e avisa para que recargues a lista unha única vez cando queiras.

Cando hai datos do complemento dispoñibles, a pantalla de carga mostra o logo de RetroAchievements e **ready** xunto á versión do tema.

### Logros, trofeos e coroas (versión 44.1 do tema)

- **Contador de logros:** A tarxeta activa dos carruseis PS4 e PS5 Classic mostra logros obtidos/total (por exemplo, `21/32` ou `0/32`) despois de iniciar o xogo con RetroAchievements polo menos unha vez. **Mostrar trofeos dentro do carrusel PS4 / PS5** está activado de xeito predeterminado e pódese desactivar nos axustes.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Contador de logros na tarxeta activa PS4 e PS5" width="720">

- **Liña de información:** Mostra trofeos obtidos/total, incluído `0/N`; ao seleccionar a icona ábrese RetroAchievements. A pantalla de carga tamén mostra o contador e, se existe, a coroa antes do trofeo.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Liña de información con coroa e contador de trofeos" width="324">

- **Estados da coroa:** contorno gris = superado en Softcore; chea gris = superado en Hardcore; contorno dourado = todos os logros en Softcore; chea dourada = todos os logros en Hardcore.

  | Estado | Significado |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Superado (Softcore) | Xogo superado en modo Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Superado (Hardcore) | Xogo superado en modo Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Completado | Todos os logros obtidos en Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Dominado | Todos os logros obtidos en Hardcore. |

As coroas poden aparecer nas tarxetas, na liña de información e na pantalla de carga cando hai datos dispoñibles.

### Actividade recente de RetroAchievements

O ticker de sistemas e coleccións pode mostrar:

- **Último logro:** trofeo, progreso obtido/total e xogo do logro máis recente.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker do último logro" width="567">

- **Última coroa:** último xogo que obtivo unha coroa e o seu nivel.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker da última coroa" width="510">

- **Preto de completar:** xogo instalado ao que lle queden tres logros Hardcore ou menos.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker Preto de completar" width="567">


### Cambiar de conta de RetroAchievements

Inicia sesión coa nova conta de RetroAchievements en Batocera. Os datos da conta anterior deixarán de amosarse no tema. Para ver os da nova conta, substitúe a clave Web API en `retroachievements-addons/api-ra.json` pola da nova conta e volve executar o comando de instalación por SSH.

