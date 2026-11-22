# Avis important pour la version 44 : nouvelle extension RetroAchievements <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

La version 44 comprend une extension facultative reliant PlayStation-X à RetroAchievements pour afficher vos points, votre classement mondial et votre nombre de contacts. **L’extension doit être installée séparément sur Batocera.** Elle n’a pas été testée sur les versions de Batocera antérieures à la 43.

### Installation

1. Avant l’installation, activez RetroAchievements dans Batocera et connectez-vous à votre compte.
2. Modifiez `retroachievements-addons/api-ra.json` du thème et saisissez la Web API Key du compte RetroAchievements actif dans Batocera, disponible dans le [panneau de contrôle RetroAchievements](https://retroachievements.org/settings?tab=applications). Saisissez la clé entre les guillemets. Enregistrez le fichier.
3. Connectez-vous à Batocera par SSH.
4. Exécutez la commande suivante. L’exemple utilise le nom du dossier du ZIP GitHub ; adaptez-le si votre dossier porte un autre nom.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. Si l’installation réussit, la liste des jeux se rechargera automatiquement et vos points RetroAchievements ainsi que les nouvelles options apparaîtront.

### Fonctionnement

Par défaut, À la sortie d’un jeu, l’extension vérifie les changements et met automatiquement le thème à jour. Si le rechargement automatique échoue, utilisez **Mettre à jour les listes de jeux** pour afficher les données enregistrées. La dernière mise à jour automatique est enregistrée dans `share/system/playstation-x-ra-addon/last-refresh.log`. Dans certains cas, les données peuvent ne pas être mises à jour immédiatement et prendre quelques minutes, selon la connexion réseau et la charge de l’API RetroAchievements.

### Nouvelles options du thème pour RetroAchievements

Après l’installation, ces options sont disponibles dans les paramètres du thème :

- **Afficher les points RetroAchievements:** Choisissez Hardcore (étoile dorée), Casual / Softcore (étoile argentée) ou Non. Les points apparaissent à côté de l’étoile dans les zones supérieures normale et épurée. Dans la disposition normale, les points remplacent l’année (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>Points softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>Points hardcore</td></tr></table>

- **Afficher le classement RetroAchievements:** Choisissez Oui ou Non. Lorsqu’il est activé et disponible, le classement alterne avec l’étoile et les points par une animation au même endroit.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>Classement</td></tr></table>

- **Afficher les contacts RetroAchievements:** Choisissez Non, Abonnements, Abonnés ou Mutuels (comptes qui se suivent). Dans la disposition normale, le nombre remplace la version (v.44) ; dans la disposition épurée, il apparaît au-dessus du point bleu près de l’avatar.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   Envie d’un ami de plus sur RetroAchievements ? Suivez [pajarorrojo](https://retroachievements.org/user/pajarorrojo) !

- **Actualisation RetroAchievements :** Choisissez **Rechargement automatique** (par défaut) ou **Notification uniquement**. Avec la notification seule, l’extension enregistre les nouvelles données et vous invite à actualiser manuellement la liste des jeux ; deux actualisations peuvent être nécessaires.

Lorsque les données de l’extension sont disponibles, l’écran de chargement affiche le logo RetroAchievements et **ready** à côté de la version du thème.

### Changer de compte RetroAchievements

Connectez-vous au nouveau compte RetroAchievements dans Batocera. Les données de l’ancien compte ne seront plus affichées dans le thème. Pour afficher celles du nouveau compte, remplacez la clé Web API dans `retroachievements-addons/api-ra.json` par celle de ce compte, puis relancez la commande d’installation via SSH.

