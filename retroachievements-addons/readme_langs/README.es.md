# Aviso importante para la versión 44 del tema: nuevo addon de RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La versión 44 incluye un addon opcional que conecta PlayStation-X con RetroAchievements para mostrar tus puntos, posición global y número de contactos. **El addon debe instalarse por separado en Batocera.** No se ha probado en versiones de Batocera anteriores a la 43.

### Cómo instalar

1. Antes de instalar, activa RetroAchievements en Batocera e inicia sesión en tu cuenta.
2. Edita el archivo `api-ra.json` situado en la carpeta `retroachievements-addons` del tema e introduce la Web API Key del usuario de RetroAchievements activo en Batocera, disponible en el [panel de control de RetroAchievements](https://retroachievements.org/settings?tab=applications). Introduce la clave entre las comillas. Guarda el archivo.
3. Conecta por SSH a Batocera.
4. Ejecuta el siguiente comando. Cambia el nombre de la carpeta de la ruta si la carpeta de tu tema tiene otro nombre. El comando instala el addon e importa el progreso de los juegos de RetroAchievements que ya hayas jugado.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. Si la instalación tiene éxito, se recargará automáticamente la lista de juegos y aparecerán tus puntos de RetroAchievements y las nuevas opciones.

### Cómo funciona

Por defecto, Al salir de un juego, el addon comprueba si hay cambios y actualiza el tema automáticamente con los nuevos datos. Si falla la recarga automática, utiliza **Actualizar listas de juegos** para mostrar los datos guardados. La última actualización automática queda registrada en `share/system/playstation-x-ra-addon/last-refresh.log`. En algunas ocasiones, los datos pueden no actualizarse al instante y tardar unos minutos, dependiendo de la conexión de red y de la carga de la API de RetroAchievements.

Tras una actualización del tema que cambie los datos importados, el addon importa el progreso una sola vez al inicio. No hace falta volver a ejecutar comandos SSH; el estado se registra por cuenta y solo se reintenta en el siguiente inicio si falla. Si la recarga automática falla, utiliza **Actualizar listas de juegos**.

### Nuevas opciones del theme para RetroAchievements

Una vez instalado, estas opciones están disponibles en la configuración del tema:

- **Mostrar puntos RetroAchievements:** Permite elegir Hardcore (estrella dorada), Casual / Softcore (estrella plateada) o No. Los puntos aparecen junto a la estrella en las áreas superiores normal y limpia. En el diseño normal, los puntos sustituyen al año (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Puntos softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Puntos hardcore</td></tr></table>

- **Mostrar ranking RetroAchievements:** Permite elegir Sí o No. Al activarlo, si el ranking está disponible, se alterna mediante una animación con la estrella y los puntos en la misma zona.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Ranking</td></tr></table>

- **Mostrar contactos RetroAchievements:** Permite elegir No, Siguiendo, Seguidores o Mutuos (cuentas que se siguen entre sí). En el diseño normal, la cifra sustituye a la versión (v.44); en el limpio aparece sobre el punto azul junto al avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   ¿Quieres otro amigo en RetroAchievements? ¡Puedes seguir a [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **Actualización de RetroAchievements:** Elige **Recarga automática** (opción predeterminada) o **Solo aviso**. Con solo aviso, el addon guarda los datos nuevos y te pide actualizar la lista de juegos manualmente; puede ser necesario hacerlo dos veces.

Cuando hay datos del addon disponibles, la pantalla de carga muestra el logo de RetroAchievements y **ready** junto a la versión del tema.

### Logros, trofeos y coronas (versión 44.1 del tema)

- **Contador de logros:** La tarjeta activa de los carruseles PS4 y PS5 Classic muestra logros obtenidos/total (por ejemplo, `21/32` o `0/32`) tras iniciar el juego con RetroAchievements al menos una vez. **Mostrar trofeos dentro del carrusel PS4 / PS5** está activado de forma predeterminada y puede desactivarse en los ajustes.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Contador de logros en la tarjeta activa PS4 y PS5" width="720">

- **Línea de información:** Muestra trofeos obtenidos/total, incluido `0/N`; al seleccionar el icono se abre RetroAchievements. La pantalla de carga también muestra el contador y, si existe, la corona delante del trofeo.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Línea de información con corona y contador de trofeos" width="324">

- **Estados de corona:** contorno gris = superado en Softcore; rellena gris = superado en Hardcore; contorno dorado = todos los logros en Softcore; rellena dorada = todos los logros en Hardcore.

  | Estado | Significado |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> Superado (Softcore) | Juego superado en modo Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> Superado (Hardcore) | Juego superado en modo Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Completado | Todos los logros obtenidos en Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> Maestría | Todos los logros obtenidos en Hardcore. |

Las coronas pueden aparecer en tarjetas, en la línea de información y en la pantalla de carga cuando hay datos disponibles.

### Actividad reciente de RetroAchievements

El ticker de sistemas y colecciones puede mostrar:

- **Último logro:** trofeo, progreso obtenido/total y juego del logro más reciente.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Ticker del último logro" width="567">

- **Última corona:** último juego que obtuvo una corona y su nivel.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Ticker de la última corona" width="510">

- **Cerca de completar:** juego instalado con tres logros Hardcore restantes o menos.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Ticker Cerca de completar" width="567">


### Cambiar de cuenta de RetroAchievements

Inicia sesión con la nueva cuenta de RetroAchievements en Batocera. Los datos de la cuenta anterior dejarán de mostrarse en el tema. Para ver los de la nueva cuenta, sustituye la clave Web API en `retroachievements-addons/api-ra.json` por la de esa cuenta y vuelve a ejecutar el comando de instalación por SSH.

