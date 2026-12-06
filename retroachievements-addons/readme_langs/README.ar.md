# إشعار مهم للإصدار 44: إضافة RetroAchievements الجديدة <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

يتضمن الإصدار 44 إضافة اختيارية تربط PlayStation-X بـ RetroAchievements لعرض نقاطك وترتيبك العالمي وعدد جهات الاتصال. **يجب تثبيت الإضافة بشكل منفصل على Batocera.** لم تُختبر على إصدارات Batocera الأقدم من 43.

### طريقة التثبيت

1. قبل التثبيت، فعّل RetroAchievements في Batocera وسجّل الدخول إلى حسابك.
2. حرر ملف السمة `retroachievements-addons/api-ra.json` وأدخل Web API Key لحساب RetroAchievements النشط في Batocera من [لوحة تحكم RetroAchievements](https://retroachievements.org/settings?tab=applications). أدخل المفتاح بين علامتي الاقتباس. احفظ الملف.
3. اتصل بـ Batocera عبر SSH.
4. نفّذ الأمر التالي. غيّر اسم المجلد في المسار إذا كان لمجلد السمة اسم آخر. يثبّت الأمر الإضافة ويستورد التقدّم في ألعاب RetroAchievements التي سبق أن لعبتها.

   ```sh
   ra_addon="/userdata/themes/es-theme-PlayStation-X/retroachievements-addons/ra-addon.py"
   python3 "$ra_addon" install && python3 "$ra_addon" import-progress
   ```

5. إذا نجح التثبيت، فستُعاد تحميل قائمة الألعاب تلقائيًا وستظهر نقاط RetroAchievements الخاصة بك والخيارات الجديدة.

### كيف يعمل

افتراضيًا، بعد الخروج من لعبة تتحقق الإضافة من التغييرات وتحدّث السمة تلقائيًا. إذا فشلت إعادة التحميل التلقائية، استخدم **تحديث قوائم الألعاب** لعرض البيانات المحفوظة. يُسجّل آخر تحديث تلقائي في `share/system/playstation-x-ra-addon/last-refresh.log`. في بعض الأحيان، قد لا تُحدَّث البيانات فورًا وقد يستغرق الأمر بضع دقائق، حسب اتصال الشبكة والضغط على واجهة API الخاصة بـ RetroAchievements.

بعد تحديث السمة الذي يغيّر البيانات المستوردة، تستورد الإضافة التقدّم مرة واحدة عند بدء التشغيل؛ لا حاجة لإعادة تنفيذ أوامر SSH. تُسجّل الحالة لكل حساب، وتُعاد المحاولة عند التشغيل التالي إذا فشلت. إذا فشلت إعادة التحميل التلقائية، استخدم **تحديث قوائم الألعاب**.

### خيارات السمة الجديدة لـ RetroAchievements

بعد التثبيت، تتوفر الخيارات التالية في إعدادات السمة:

- **عرض نقاط RetroAchievements:** اختر Hardcore (نجمة ذهبية) أو Casual / Softcore (نجمة فضية) أو لا. تظهر النقاط بجانب النجمة في المنطقة العلوية العادية والبسيطة. في التصميم العادي تحل النقاط محل السنة (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>نقاط Softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>نقاط Hardcore</td></tr></table>

- **عرض ترتيب RetroAchievements:** اختر نعم أو لا. عند التفعيل وتوفر الترتيب، يتناوب ظهوره مع النجمة والنقاط بحركة في المنطقة نفسها.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>الترتيب</td></tr></table>

- **عرض اتصالات RetroAchievements:** اختر لا أو أتابعهم أو المتابعون أو المتبادلون (حسابات يتابع بعضها بعضًا). في التصميم العادي يحل العدد محل الإصدار (v.44)، وفي البسيط يظهر فوق النقطة الزرقاء بجانب الصورة الرمزية.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   هل تريد صديقًا آخر على RetroAchievements؟ تابع [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **تحديثات RetroAchievements:** اختر **إعادة تحميل تلقائية** (الافتراضي) أو **إشعار فقط**. في وضع **الإشعار فقط**، تحفظ الإضافة التغييرات وتنبّهك لإعادة تحميل القائمة مرة واحدة في الوقت الذي تختاره.

عند توفر بيانات الإضافة، تعرض شاشة التحميل شعار RetroAchievements وكلمة **ready** بجوار إصدار السمة.

### الإنجازات والكؤوس والتيجان (إصدار السمة 44.1)

- **عدّاد الإنجازات:** تعرض البطاقة المحددة في شريطي PS4 وPS5 الإنجازات المكتسبة/الإجمالي (`21/32` أو `0/32`) بعد تشغيل اللعبة مع RetroAchievements مرة واحدة على الأقل. خيار **إظهار الكؤوس داخل شريط PS4 / PS5** مفعّل افتراضيًا ويمكن تعطيله من الإعدادات.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/03.jpg" alt="عدّاد الإنجازات على البطاقة المحددة في PS4 وPS5" width="720">

- **سطر المعلومات:** يعرض الكؤوس المكتسبة/الإجمالي، بما في ذلك `0/N`؛ تحديد الأيقونة يفتح RetroAchievements. تعرض شاشة التحميل العدّاد أيضًا، ويظهر التاج قبل الكأس إن وُجد.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/04.jpg" alt="سطر المعلومات مع التاج وعدّاد الكؤوس" width="324">

- **حالات التاج:** مخطط رمادي = اجتياز Softcore؛ ممتلئ رمادي = اجتياز Hardcore؛ مخطط ذهبي = جميع إنجازات Softcore؛ ممتلئ ذهبي = جميع إنجازات Hardcore.

  | الحالة | المعنى |
  | --- | --- |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18"> اجتياز (Softcore) | اجتياز اللعبة في وضع Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18"> اجتياز (Hardcore) | اجتياز اللعبة في وضع Hardcore. |
  | <img src="../../_theme_inc/images/ra-crown-outline.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> إكمال | اكتساب كل إنجازات Softcore. |
  | <img src="../../_theme_inc/images/ra-crown-filled.svg" height="18" style="filter: brightness(0) saturate(100%) invert(68%) sepia(97%) saturate(1422%) hue-rotate(2deg) brightness(105%) contrast(103%);"> إتقان | اكتساب كل إنجازات Hardcore. |

### نشاط RetroAchievements الأخير

يمكن لشريط الأنظمة والمجموعات عرض آخر إنجاز وآخر تاج والألعاب القريبة من الإتقان.

- **آخر إنجاز:** أيقونة الكأس والتقدّم المكتسب/الإجمالي واللعبة التي فُتح فيها أحدث إنجاز.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/01.jpg" alt="شريط آخر إنجاز" width="567">

- **آخر تاج:** أحدث لعبة حصلت على تاج ومستوى الجائزة.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/02.jpg" alt="شريط آخر تاج" width="510">

- **قريب من الإتقان:** لعبة مثبّتة بقي لها ثلاثة إنجازات Hardcore أو أقل.

  <img src="https://es-theme-playstation-x.tocapixels.com/44_1/09.jpg" alt="شريط الألعاب القريبة من الإتقان" width="567">


### تبديل حساب RetroAchievements

سجّل الدخول إلى حساب RetroAchievements الجديد في Batocera. ستختفي بيانات الحساب السابق من السمة. لعرض بيانات الحساب الجديد، استبدل مفتاح Web API في ملف `retroachievements-addons/api-ra.json` بمفتاح الحساب الجديد، ثم شغّل أمر التثبيت مرة أخرى عبر SSH.

