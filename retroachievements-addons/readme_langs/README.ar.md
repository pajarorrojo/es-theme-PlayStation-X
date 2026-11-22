# إشعار مهم للإصدار 44: إضافة RetroAchievements الجديدة <img src="../readme_assets/ra-icon.webp" alt="RetroAchievements" width="40">

يتضمن الإصدار 44 إضافة اختيارية تربط PlayStation-X بـ RetroAchievements لعرض نقاطك وترتيبك العالمي وعدد جهات الاتصال. **يجب تثبيت الإضافة بشكل منفصل على Batocera.** لم تُختبر على إصدارات Batocera الأقدم من 43.

### طريقة التثبيت

1. قبل التثبيت، فعّل RetroAchievements في Batocera وسجّل الدخول إلى حسابك.
2. حرر ملف السمة `retroachievements-addons/api-ra.json` وأدخل Web API Key لحساب RetroAchievements النشط في Batocera من [لوحة تحكم RetroAchievements](https://retroachievements.org/settings?tab=applications). أدخل المفتاح بين علامتي الاقتباس. احفظ الملف.
3. اتصل بـ Batocera عبر SSH.
4. نفّذ الأمر التالي. يستخدم المثال اسم مجلد ZIP من GitHub؛ غيّره إذا كان لمجلد السمة اسم آخر.

   ```sh
   python3 /userdata/themes/es-theme-PlayStation-X-master/retroachievements-addons/ra-addon.py install
   ```

5. إذا نجح التثبيت، فستُعاد تحميل قائمة الألعاب تلقائيًا وستظهر نقاط RetroAchievements الخاصة بك والخيارات الجديدة.

### كيف يعمل

افتراضيًا، بعد الخروج من لعبة تتحقق الإضافة من التغييرات وتحدّث السمة تلقائيًا. إذا فشلت إعادة التحميل التلقائية، استخدم **تحديث قوائم الألعاب** لعرض البيانات المحفوظة. يُسجّل آخر تحديث تلقائي في `share/system/playstation-x-ra-addon/last-refresh.log`. في بعض الأحيان، قد لا تُحدَّث البيانات فورًا وقد يستغرق الأمر بضع دقائق، حسب اتصال الشبكة والضغط على واجهة API الخاصة بـ RetroAchievements.

### خيارات السمة الجديدة لـ RetroAchievements

بعد التثبيت، تتوفر الخيارات التالية في إعدادات السمة:

- **عرض نقاط RetroAchievements:** اختر Hardcore (نجمة ذهبية) أو Casual / Softcore (نجمة فضية) أو لا. تظهر النقاط بجانب النجمة في المنطقة العلوية العادية والبسيطة. في التصميم العادي تحل النقاط محل السنة (2026).

   <table><tr><td align="center"><img src="../readme_assets/softcore.jpg" alt="Softcore" height="60"><br>نقاط Softcore</td><td align="center"><img src="../readme_assets/hardcore.jpg" alt="Hardcore" height="60"><br>نقاط Hardcore</td></tr></table>

- **عرض ترتيب RetroAchievements:** اختر نعم أو لا. عند التفعيل وتوفر الترتيب، يتناوب ظهوره مع النجمة والنقاط بحركة في المنطقة نفسها.

   <table><tr><td align="center"><img src="../readme_assets/points-ranking.gif" alt="Ranking" width="111"><br>الترتيب</td></tr></table>

- **عرض اتصالات RetroAchievements:** اختر لا أو أتابعهم أو المتابعون أو المتبادلون (حسابات يتابع بعضها بعضًا). في التصميم العادي يحل العدد محل الإصدار (v.44)، وفي البسيط يظهر فوق النقطة الزرقاء بجانب الصورة الرمزية.

   <img src="../readme_assets/friends-avatar-username.jpg" alt="Following, avatar and username" width="220">

   هل تريد صديقًا آخر على RetroAchievements؟ تابع [pajarorrojo](https://retroachievements.org/user/pajarorrojo)!

- **تحديثات RetroAchievements:** اختر **إعادة تحميل تلقائية** (الافتراضي) أو **إشعار فقط**. في وضع الإشعار فقط، تحفظ الإضافة البيانات الجديدة وتطلب تحديث قائمة الألعاب يدويًا؛ قد تحتاج إلى تحديثها مرتين.

عند توفر بيانات الإضافة، تعرض شاشة التحميل شعار RetroAchievements وكلمة **ready** بجوار إصدار السمة.

### تبديل حساب RetroAchievements

سجّل الدخول إلى حساب RetroAchievements الجديد في Batocera. ستختفي بيانات الحساب السابق من السمة. لعرض بيانات الحساب الجديد، استبدل مفتاح Web API في ملف `retroachievements-addons/api-ra.json` بمفتاح الحساب الجديد، ثم شغّل أمر التثبيت مرة أخرى عبر SSH.

