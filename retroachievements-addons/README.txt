PlayStation-X RetroAchievements Addon
====================================

The addon displays RetroAchievements points, rank and contacts in the theme.
It must be installed separately on Batocera and has not been tested on versions
before Batocera 43.

Installation
------------
1. Enable RetroAchievements in Batocera and sign in.
2. Edit api-ra.json in this folder. Replace PASTE_YOUR_API_KEY_HERE with the
   Web API Key of the account active in Batocera, keeping the quotation marks,
   and save the file. Find your key at:
   https://retroachievements.org/settings?tab=applications
3. Connect to Batocera over SSH.
4. Run the following command, changing the folder name if yours is different:

   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install

After installation, choose what to display in the theme settings. The addon
checks for changes after you exit a game and updates the theme automatically by
default. In the theme options, select Notification only to reload the game list
when you choose. You may need to update the list twice to display new data.

When addon data is available, the loading screen shows the RetroAchievements
logo and ready beside the theme version.

Sign in to the new RetroAchievements account in Batocera. The previous
account's data will disappear from the theme. To display the new account's
data, replace the Web API Key in retroachievements-addons/api-ra.json with
the new account's key and run the installation command again over SSH.

For full instructions, see the main theme README. Translations are available
in the readme_langs folder.
