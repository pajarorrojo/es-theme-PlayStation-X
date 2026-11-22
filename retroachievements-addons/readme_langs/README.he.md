# הודעה חשובה לגרסה 44: תוסף RetroAchievements חדש <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

גרסה 44 כוללת תוסף אופציונלי המחבר את PlayStation-X ל-RetroAchievements ומציג נקודות, דירוג עולמי ומספר אנשי קשר. **יש להתקין את התוסף בנפרד ב-Batocera.** הוא לא נבדק בגרסאות Batocera שקדמו לגרסה 43.

### איך להתקין

1. לפני ההתקנה, הפעילו את RetroAchievements ב-Batocera והתחברו לחשבון שלכם.
2. ערכו את `retroachievements-addons/api-ra.json` של ערכת הנושא והזינו את ה-Web API Key של חשבון RetroAchievements הפעיל ב-Batocera מתוך [לוח הבקרה של RetroAchievements](https://retroachievements.org/settings?tab=applications). הזינו את המפתח בין המרכאות. שמרו את הקובץ.
3. התחברו ל-Batocera באמצעות SSH.
4. הריצו את הפקודה הבאה. הדוגמה משתמשת בשם התיקייה של ZIP מ-GitHub; שנו אותו אם לתיקיית ערכת הנושא שם אחר.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. אם ההתקנה תצליח, רשימת המשחקים תיטען מחדש אוטומטית ונקודות RetroAchievements שלך והאפשרויות החדשות יופיעו.

### איך זה עובד

כברירת מחדל, ביציאה ממשחק התוסף בודק שינויים ומעדכן את ערכת הנושא אוטומטית. אם הטעינה האוטומטית נכשלת, השתמשו ב**עדכון רשימות משחקים** כדי להציג את הנתונים השמורים. העדכון האוטומטי האחרון נרשם ב-`share/system/playstation-x-ra-addon/last-refresh.log`. לעיתים הנתונים אינם מתעדכנים מיד והתהליך עשוי להימשך כמה דקות, בהתאם לחיבור הרשת ולעומס על ה-API של RetroAchievements.

### אפשרויות ערכת הנושא החדשות ל-RetroAchievements

לאחר ההתקנה, האפשרויות הבאות זמינות בהגדרות ערכת הנושא:

- **הצגת נקודות RetroAchievements:** בחרו Hardcore (כוכב מוזהב), Casual / Softcore (כוכב כסוף) או לא. הנקודות מופיעות לצד הכוכב באזור העליון הרגיל והנקי. בפריסה הרגילה, הנקודות מחליפות את השנה (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>נקודות Softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>נקודות Hardcore</td></tr></table>

- **הצגת הדירוג ב-RetroAchievements:** בחרו כן או לא. כשהדירוג מופעל וזמין, הוא מתחלף עם הכוכב והנקודות בהנפשה באותו אזור.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>דירוג</td></tr></table>

- **הצגת קשרי RetroAchievements:** בחרו לא, במעקב, עוקבים או הדדיים (חשבונות שעוקבים זה אחר זה). בפריסה הרגילה המספר מחליף את הגרסה (v.44); בנקייה הוא מופיע מעל הנקודה הכחולה ליד האווטאר.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   רוצים עוד חבר ב-RetroAchievements? אפשר לעקוב אחרי [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **עדכוני RetroAchievements:** בחרו **טעינה מחדש אוטומטית** (ברירת המחדל) או **הודעה בלבד**. במצב הודעה בלבד התוסף שומר את הנתונים החדשים ומבקש לרענן את רשימת המשחקים ידנית; ייתכן שיידרשו שני רענונים.

כאשר נתוני התוסף זמינים, מסך הטעינה מציג את סמל RetroAchievements ואת **ready** לצד גרסת ערכת הנושא.

### מעבר לחשבון RetroAchievements אחר

התחברו לחשבון RetroAchievements החדש ב-Batocera. הנתונים של החשבון הקודם יפסיקו להופיע בערכת הנושא. כדי להציג את נתוני החשבון החדש, החליפו את מפתח ה-Web API בקובץ `retroachievements-addons/api-ra.json` במפתח של החשבון החדש והריצו שוב את פקודת ההתקנה דרך SSH.

