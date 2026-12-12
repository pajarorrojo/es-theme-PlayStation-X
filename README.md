# How to install
Playstation-X theme is integrated into the official download manager of Batocera-EmulationStation, and you can download it from your favorite frontend (Batocera, Retrobat, EmuElec, etc...). To do so, go to 
"MAIN MENU -> UPDATES & DOWNLOADS -> THEMES -> Playstation-X". 
It's that simple.

## Manual Installation
Download the Zip file from GitHub repository, unzip and copy its contents into the "/userdata/themes/" or "/share/themes/" folder. 

# PlayStation-X Retrogaming theme


![](https://es-theme-playstation-x.tocapixels.com/44/02.png)
![](https://es-theme-playstation-x.tocapixels.com/41/00.jpg)

A PlayStation-inspired theme that brings the look and feel of the PS3, PS4, and PS5 interfaces, with custom avatars, usernames, RetroAchievements support, and much more for Batocera, RetroBat, and EmuElec (Or any frontend using the Batocera EmulationStation fork)

We hope you enjoy it! Your feedback is always welcome, and if you like the theme, don’t forget to give it a ⭐ on GitHub to help others discover it!

|                                    |                                    |
| :---------------------------: | :--------------------------------: |
| ![](https://es-theme-playstation-x.tocapixels.com/42/05.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/42/04.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/01.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/41/04.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/42/01.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/42/02.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/44_1/07.png) | ![](https://es-theme-playstation-x.tocapixels.com/44_1/06.png) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/07.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/41/08.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/09.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/44_1/05.png) |
| ![](https://es-theme-playstation-x.tocapixels.com/43/05.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/43/03.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/44_1/08.png) | ![](https://es-theme-playstation-x.tocapixels.com/41/14.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/43/04.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/41/16.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/17.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/42/03.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/19.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/41/20.jpg) |
| ![](https://es-theme-playstation-x.tocapixels.com/41/21.jpg) | ![](https://es-theme-playstation-x.tocapixels.com/41/22.jpg) |


[![Playstation X Config guide](https://es-theme-playstation-x.tocapixels.com/thumbvideo/psx-video-guide.jpg)](https://www.youtube.com/watch?v=6xfdHXLDhWs)

## Theme configuration

Theme options are grouped under General, Customization, RetroAchievements addon, Appearance, System view, and Loading screen. Game list options are ordered by cards and carousel, featured image, videos, information, and background and effects. System video settings are included under System view, and the frontend logo selector is under General. Background intensity offers Original (the default), Dark, and Very dark. The additional darkening is 35% and 60% in the system view, and 20% and 40% in game lists to account for their darker base backgrounds. System view controls the system background, while game lists have an independent setting that can be overridden per system through Customize list. The setting darkens background images and videos while keeping foreground content and windowed videos at their existing brightness. Section headings are translated into the theme’s 15 supported languages, and options appear according to the selected view and available features.

## Important notice for theme version 44: New RetroAchievements addon <img src="retroachievements-addons/readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

[Español](retroachievements-addons/readme_langs/README.es.md) | [Català](retroachievements-addons/readme_langs/README.ca.md) | [Euskara](retroachievements-addons/readme_langs/README.eu.md) | [Galego](retroachievements-addons/readme_langs/README.gl.md) | [Français](retroachievements-addons/readme_langs/README.fr.md) | [Português](retroachievements-addons/readme_langs/README.pt.md) | [Italiano](retroachievements-addons/readme_langs/README.it.md) | [Deutsch](retroachievements-addons/readme_langs/README.de.md) | [Polski](retroachievements-addons/readme_langs/README.pl.md) | [Русский](retroachievements-addons/readme_langs/README.ru.md) | [العربية](retroachievements-addons/readme_langs/README.ar.md) | [עברית](retroachievements-addons/readme_langs/README.he.md) | [简体中文](retroachievements-addons/readme_langs/README.zh.md) | [日本語](retroachievements-addons/readme_langs/README.ja.md)

Version 44 includes an optional addon that connects PlayStation-X to RetroAchievements. It can show your points, global rank, contact counts, per-game trophy counters, completion crowns and recent achievement activity. **The addon must be installed separately on Batocera.** It has not been tested on Batocera versions earlier than 43.

### How to install

1. Before installing, enable RetroAchievements in Batocera and sign in to your account.
2. Edit the theme’s `retroachievements-addons/api-ra.json` file and enter the Web API Key belonging to the RetroAchievements account active in Batocera, available in the [RetroAchievements control panel](https://retroachievements.org/settings?tab=applications). Enter the key between the quotation marks. Save the file.
3. Connect to Batocera via SSH.
4. Run the following command. Change the folder name in the path if your theme folder has a different name. The command installs the addon and then imports progress for RetroAchievements games you have already played.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. If installation succeeds, the game list will reload automatically and your RetroAchievements points and the new options will appear.

### How it works

By default, after exiting a game, the addon checks for changes and automatically updates the theme with the latest data. After a theme update that adds or changes imported game progress, the addon performs a one-time progress import at startup; no additional SSH command is needed. The completed import is recorded per RetroAchievements account and is not repeated on every boot. If the import cannot reach the API, it will retry at the next startup. If an automatic reload fails, use **Update Gamelists** to display the saved data. The latest automatic update is logged in `share/system/playstation-x-ra-addon/last-refresh.log`. Data may not update immediately and can sometimes take a few minutes, depending on your network connection and the RetroAchievements API load.

### New theme options for RetroAchievements

Once installed, these options are available in the theme settings:

- **Show RetroAchievements points:** Choose Hardcore (gold star), Casual / Softcore (silver star), or No. Points appear beside the star in the normal and clean top info areas. In the normal layout, the points replace the placeholder year (2026).

   <table><tr><td align="center"><img src="retroachievements-addons/readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Softcore points</td><td align="center"><img src="retroachievements-addons/readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Hardcore points</td></tr></table>

- **Show RetroAchievements rank:** Choose Yes or No. When enabled and the rank is available, it alternates with the star and points using an animation in the same area.

   <table><tr><td align="center"><img src="retroachievements-addons/readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Ranking</td></tr></table>

- **Show RetroAchievements contacts:** Choose No, Following, Followers, or Mutual (accounts that follow each other). In the normal layout the count replaces the version (v.44); in the clean layout it appears above the blue dot by the avatar.

   <img src="retroachievements-addons/readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Want another RetroAchievements friend? Feel free to follow [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **RetroAchievements updates:** After a game, changes to your RA profile, trophy counters or crowns trigger one automatic game list reload (the default) or a prompt to reload if you selected **Notification only**. Playing a game without achievements or rotating the ticker alone won't trigger either.

When addon data is available, the loading screen shows the RetroAchievements logo and **ready** beside the theme version.

### Game achievements counter and completion crowns ("Theme version 44.1")

When RetroAchievements is enabled and addon data is ready, the theme can show the following game-specific progress:

- **Achievement counter:** The selected game card in the PS4 and PS5 Classic carousels can show earned achievements out of the game's total (for example, `21/32` or `0/32`). The counter appears after the game has been launched with RetroAchievements at least once. This is controlled by **Show trophies inside the PS4 / PS5 carousel** and is enabled by default. The counter can be disabled from the theme options.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="Achievement count on the selected PS4 and PS5 carousel card" width="720">

- **Trophy progress in the game information row:** The row beneath the game description can show the earned/total trophy count after the game has been launched with RetroAchievements at least once. The count can be `0/N` when no achievements have been earned yet. The trophy icon remains part of the row and opens the RetroAchievements screen when selected.

- **Loading screen progress:** The loading screen displays the earned/total count beside the trophy. If the game has a completion crown, the crown is placed before the trophy and count.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="Game information row with crown and trophy progress" width="324">
- **Crown status:** A crown marks the game's highest recorded RetroAchievements completion level. The four statuses are:

  | Crown | Status | Meaning |
  | --- | --- | --- |
  | <img src="_theme_inc/images/ra-crown-outline-gray.svg" alt="Gray outline crown" height="20"> Gray outline | Beaten (Softcore) | The game was beaten in Softcore mode. |
  | <img src="_theme_inc/images/ra-crown-filled-gray.svg" alt="Gray filled crown" height="20"> Gray filled | Completed | All achievements were earned in Softcore mode. |
  | <img src="_theme_inc/images/ra-crown-outline-gold.svg" alt="Gold outline crown" height="20"> Gold outline | Beaten (Hardcore) | The game was beaten in Hardcore mode. |
  | <img src="_theme_inc/images/ra-crown-filled-gold.svg" alt="Gold filled crown" height="20"> Gold filled | Mastered | All achievements were earned in Hardcore mode. |

Crowns may appear on game cards, the selected PS4/PS5 card, in the game information row, and on the loading screen when the corresponding game data is available.

### Recent achievement activity

The system and collection information ticker can surface recent RetroAchievements activity:

- **Latest achievement:** Shows the trophy icon, earned/total progress and the game where an achievement was most recently unlocked. The trophy is silver for a Softcore unlock and gold for a Hardcore unlock.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="Latest achievement ticker with trophy progress" width="567">

- **Latest crown:** Shows the most recent game to earn a completion crown and its award level.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="Latest crown ticker" width="510">

- **Close to mastered:** Highlights an installed game when it has three or fewer hardcore achievements remaining.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="Close to mastered ticker with hardcore progress" width="567">



### Switch RetroAchievements accounts

Sign in to the new RetroAchievements account in Batocera. The previous account’s data will disappear from the theme. To display the new account’s data, replace the Web API Key in `retroachievements-addons/api-ra.json` with the new account’s key and run the installation command again over SSH.



## An improved game lists enviroment!

The game list combines the following theme options: 8 view types (detailed list , grid, horizontal carousel, PS4 Style carousel, PS4 Style carousel, PS5 Style grid, full grid and game by game), all scraped image formats for both the main position and within the grid (image, thumbnail, marquee, fanart, boxart, boxback, cartridge, and titleshot, or none), 5 ways to display game videos (window, background video, within the grid, and overlay, or none), background fanart, and the ability to hide or show game descriptions and extra information. The featured image defaults to Image slideshow, which rotates through available artwork, excluding marquee, with a fade every three seconds. The previous static image default remains available. If artwork is missing, another available image is reused. And of course, all adapted to the screen aspect ratios already supported by the theme.

[![Playstation X 37 Re-viewed (All Views)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-01.jpg)](https://www.youtube.com/watch?v=cbo0sx8Mk3Eb)

One system, one layout!
The select button is your friend...

You can customize each system with a completely personalized view. Simply press the select button on your controller (or compatible key) while in a game list to access the specific gamelist settings. From here, you can change the list type (detailed, grid, carousel etc.) and configure it with many custom theme options, such as displaying any type of scraped image or simply hiding it. You can also hide game descriptions or extra information, enable video modes, grid animations, background fanart, etc. Let your imagination run wild, now you have dozens of combinations that will make your environment truly dynamic, fresh and different.

|                                    |                                    |                                    |
| :--------------------------------: | :--------------------------------: | :--------------------------------: |
| [![(ps4 Style Carousel Custom)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-03.jpg)](https://www.youtube.com/watch?v=gmeItHffFYA) | [![(Full Grid Custom)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-04.jpg)](https://www.youtube.com/watch?v=s2DZsqBRSVg) | [![(Horizontal Carousel Custom)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-05.jpg)](https://www.youtube.com/watch?v=ZiAk7QotviA) |

Alongside all this, a new utility has been added, a game list called "Game Media Tester." By activating this list, you can quickly check the Batocera-compatible media assigned to each game in a very clear way.


[![(Game Media Tester View)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-06.jpg)](https://www.youtube.com/watch?v=OxoLxIAK5hs) 

I hope you enjoy the theme! Hard work has been done to improve the user experience and offer more customization options for gamelist. I invite you to try all the possible combinations and discover how you can create a dynamic environment tailored to your preferences.

Have fun with retro gaming!



### COMPATIBLE WITH MULTIPLE SCREEN ASPECT RATIOS

Theme Compatible with common used aspect ratios including tiny screens, the theme automatically fits to the next compatible screen resolutions: 
- 4:3 
- 16:9 
- 16:10
- 21:9
- 3:2
- 5:3
- 5:4 

NOTE: The automatic fit is only compatible with batocera 35 or higher, if you use an older version of batocera, don't forget to manually select your correct aspect ratio in theme settings to avoid display issues.



### AVAILABLE IN 15 LANGUAGES

- English (EN) (default for not supported or untranslated languages)
- Español (ES)
- Català (CA)
- Euskara (EU)
- Galego (GL)
- Français (FR)
- Português (PT)
- Italiano (IT)
- Deutsch (DE)
- Polski (PL)
- Русский (RU)
- عربي (AR)
- עִברִית (HE)
- 简体中文 (ZH)
- 日本語 (JA)


Any collaboration for translation or new language supported is fully appreciated



### ADAPTED TO NETPLAY AND RETROACHIEVEMENTS
You can find at the top of the theme the icons that indicate the compatibility of systems or games at a glance:


[![Playstation X social icons](https://es-theme-playstation-x.tocapixels.com/img/netplay-ra-table-thumb.png)](https://es-theme-playstation-x.tocapixels.com/img/netplay-ra-table.png)



### HOW TO CHANGE AVATAR AND USERNAME

Playstation-x is ready to display your Netplay or Retroachievements username, you can select it in the theme options.


[![Playstation X (Change Username and Avatar)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-02.jpg)](https://www.youtube.com/watch?v=bUSrc7yhSGk)

You can also use a fully customized username and image, for this you will find two files in the theme root folder.

- To change the avatar image simply overwrite the PNG file named "custom-avatar.png" (work best with square format)

- To change the username string, open the file "custom-username.xml" with a text editor and change "username" for the desired nick

- To apply don't forget to set in theme options "Choose a nick -> custom" and/or "Choose your avatar -> custom"



### HOW TO CUSTOMIZE THE SYSTEMS VIEW

In System view, System overlay art size offers Normal (the default) and Compact. Game lists have a separate Overlay art size setting, also Normal by default, which can be overridden for each system in Customize list. Compact scales overlay art to 66.5% of its normal width and height, anchored to the bottom edge with a 7% margin on the right. In the system view, hiding both the console image and the logo moves the compact overlay 10% of the screen width to the right.

Multiple options for the system view are available, background random fanart, snap videos or advertising videos, carousel size, background video or windowed video, etc:

[![Playstation X (How to config system view)](https://es-theme-playstation-x.tocapixels.com/thumbvideo/thumb-07.jpg)](https://www.youtube.com/watch?v=Q4Qw6KCCcQk)



### USING ANOTHER BACKGROUND MUSIC

If the chill audio that comes with the theme doesn't suit you, you can place your favorite music files in /_theme_music/ folder. (.ogg and .mp3 are allowed). 

You can also activate the default music tracks from batocera turning off the "play system-specific music" option under the batocera "sound settings" menu ;)



### ENABLE NAVIGATION SOUNDS

Playstation-X has specific navigation sounds to enrich the user experience. Batocera and other frontends has this feature disabled by default. You can activate the navigation sounds in "Enable navigation sounds" option under the batocera sound menu.

--------------------------------

Thanks and credits:
-------
- Fabrice Caruso, for inspiring me with his awesome carbon theme for batocera, and for always updating and performing batocera-emulationstation. https://github.com/fabricecaruso
- Seis, for being the first person to recommend the theme for the batocera's official list https://github.com/seeiis
- Lio, for posting the theme on batocera's official list and making it known to the community : https://github.com/lbrpdx
- Snapouille and Soaresden, for helping with French translation https://github.com/Snapouille https://github.com/soaresden
- Janderson for helping with Portuguese translation https://github.com/JandersonJS
- TheDayG0ne and Vortex for helping with Russian translation https://github.com/TheDayG0ne
- CadmiumRED for helping with some test and medias https://github.com/CadmiumRED/
- renetrox87 for the Retropie port and for inspiration with the overlayed arts https://github.com/Renetrox/
- RobZombie for the ES-DE port https://github.com/RobZombie9043/playstation-x-es-de
- Manu for helping with some overlay arts https://github.com/manutortosa-collab/
- Nexusone and their indomitable ARRM scraping software, which I recommend to keep your media collections always up to date. (http://jujuvincebros.fr/telechargements2/file/10-arrm-another-recalbox-roms-manager)
- Zoidburg13 For its collection of icons, some of which are used in the PS3 carousel https://github.com/Zoidburg13
- To the entire batocera team, members and contributors, for making an incredible masterpiece of software and a truly open community.

Some media files like system backgrounds, consoles or logos have been selected from the default Carbon theme

Youtube Channel:
https://www.youtube.com/@pajarorrojo/featured

Batocera discord:
https://discord.gg/mYREusrT

Batocera reddit:
https://www.reddit.com/r/batocera/

Batocera wiki:
https://wiki.batocera.org/


Notice:
-------
- All system logos, game artwork, screenshots and trademarks are copyright of their respective owners. 


Licence
-------
**Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**
https://creativecommons.org/licenses/by-nc-sa/4.0/

![Creative Commons Licence](https://i.creativecommons.org/l/by-nc-sa/4.0/88x31.png "Creative Commons Licence")

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International Public License

You are free to:

- **Share:** copy and redistribute the material in any medium or format
- **Adapt:** remix, transform, and build upon the material

**Under the following terms:**

**Attribution:** You must give appropriate credit, provide a link to the license, and indicate if
changes were made. You may do so in any reasonable manner, but not in any way that suggests the
licensor endorses you or your use.

**NonCommercial:** You may not use the material for commercial purposes.

**ShareAlike:** If you remix, transform, or build upon the material, you must distribute your
contributions under the same license as the original.

No additional restrictions — You may not apply legal terms or technological measures that legally
restrict others from doing anything the license permits.
