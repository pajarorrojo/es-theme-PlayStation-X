# הודעה חשובה לגרסה 44: תוסף RetroAchievements חדש <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

גרסה 44 כוללת תוסף אופציונלי המחבר את PlayStation-X ל-RetroAchievements ומציג נקודות, דירוג עולמי ומספר אנשי קשר. **יש להתקין את התוסף בנפרד ב-Batocera.** הוא לא נבדק בגרסאות Batocera שקדמו לגרסה 43.

### איך להתקין

1. לפני ההתקנה, הפעילו את RetroAchievements ב-Batocera והתחברו לחשבון שלכם.
2. ערכו את `retroachievements-addons/api-ra.json` של ערכת הנושא והזינו את ה-Web API Key של חשבון RetroAchievements הפעיל ב-Batocera מתוך [לוח הבקרה של RetroAchievements](https://retroachievements.org/settings?tab=applications). הזינו את המפתח בין המרכאות. שמרו את הקובץ.
3. התחברו ל-Batocera באמצעות SSH.
4. הריצו את הפקודה הבאה. שנו את שם התיקייה בנתיב אם לתיקיית ערכת הנושא שם אחר. הפקודה מתקינה את התוסף ומייבאת התקדמות במשחקי RetroAchievements שכבר שיחקתם בהם.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. אם ההתקנה תצליח, רשימת המשחקים תיטען מחדש אוטומטית ונקודות RetroAchievements והאפשרויות החדשות יופיעו.

### איך זה עובד

כברירת מחדל, ביציאה ממשחק התוסף בודק שינויים ומעדכן את ערכת הנושא אוטומטית. אם הטעינה האוטומטית נכשלת, השתמשו ב**עדכון רשימות משחקים** כדי להציג את הנתונים השמורים. העדכון האוטומטי האחרון נרשם ב-`share/system/playstation-x-ra-addon/last-refresh.log`. לעיתים הנתונים אינם מתעדכנים מיד והתהליך עשוי להימשך כמה דקות, בהתאם לחיבור הרשת ולעומס על ה-API של RetroAchievements.

לאחר עדכון ערכת נושא שמשנה נתונים מיובאים, התוסף מייבא את ההתקדמות פעם אחת בעת ההפעלה; אין צורך להריץ שוב פקודות SSH. המצב נשמר לכל חשבון, ואם הייבוא נכשל הניסיון יחזור בהפעלה הבאה. אם הטעינה האוטומטית נכשלת, השתמשו ב־**עדכון רשימות משחקים**.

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

### הישגים, גביעים וכתרים (גרסת ערכת הנושא 44.1)

- **מונה הישגים:** הכרטיס הפעיל בקרוסלות PS4 ו־PS5 מציג הישגים שנצברו/סך הכול (`21/32` או `0/32`) לאחר הפעלת המשחק עם RetroAchievements לפחות פעם אחת. האפשרות **הצגת גביעים בתוך קרוסלת PS4 / PS5** מופעלת כברירת מחדל וניתן לכבותה בהגדרות.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="מונה הישגים בכרטיס הפעיל של PS4 ו־PS5" width="720">

- **שורת המידע:** מציגה גביעים שנצברו/סך הכול, כולל `0/N`; בחירת הסמל פותחת את RetroAchievements. מסך הטעינה מציג גם את המונה, ואם יש כתר הוא מופיע לפני הגביע.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="שורת מידע עם כתר ומונה גביעים" width="324">

- **מצבי הכתר:** קו מתאר אפור = הושלם ב־Softcore; מלא אפור = הושלם ב־Hardcore; קו מתאר זהב = כל ההישגים ב־Softcore; מלא זהב = כל ההישגים ב־Hardcore.

  | מצב | משמעות |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> הושלם (Softcore) | המשחק הושלם במצב Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> הושלם (Hardcore) | המשחק הושלם במצב Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> הושלם במלואו | כל ההישגים הושגו ב־Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> שליטה מלאה | כל ההישגים הושגו ב־Hardcore. |

### פעילות RetroAchievements אחרונה

הטיקר של מערכות ואוספים יכול להציג את ההישג האחרון, הכתר האחרון ומשחקים הקרובים להשלמה מלאה.

- **ההישג האחרון:** סמל גביע, התקדמות שהושגו/סך הכול והמשחק שבו נפתח ההישג האחרון.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="טיקר ההישג האחרון" width="567">

- **הכתר האחרון:** המשחק האחרון שזכה בכתר ורמת הפרס.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="טיקר הכתר האחרון" width="510">

- **קרוב להשלמה מלאה:** משחק מותקן שנותרו לו שלושה הישגי Hardcore או פחות.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="טיקר משחקים הקרובים להשלמה מלאה" width="567">


### מעבר לחשבון RetroAchievements אחר

התחברו לחשבון RetroAchievements החדש ב-Batocera. הנתונים של החשבון הקודם יפסיקו להופיע בערכת הנושא. כדי להציג את נתוני החשבון החדש, החליפו את מפתח ה-Web API בקובץ `retroachievements-addons/api-ra.json` במפתח של החשבון החדש והריצו שוב את פקודת ההתקנה דרך SSH.

