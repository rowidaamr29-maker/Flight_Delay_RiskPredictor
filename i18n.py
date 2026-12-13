"""
i18n.py - every sentence the app shows, in Arabic ("ar") and English ("en").
To change a sentence or add a language, edit only this file.
"""

DAYS = {  # Monday = 0 (matches Python's date.weekday())
    "ar": ["الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة", "السبت", "الأحد"],
    "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
}
MONTHS = {
    "ar": ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"],
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
}
FEATURE_NAMES = {  # unknown features are shown with their raw column name
    "Airline IATA Code": ("شركة الطيران", "Airline"),
    "DestinationAirportIATACode": ("الوجهة", "Destination"),
    "hour": ("ساعة الإقلاع", "Departure hour"),
    "day_of_week": ("يوم الأسبوع", "Day of week"),
    "month": ("الشهر", "Month"),
}

TXT = {
    "ar": {
        # ---- shell ----
        "title": "✈️ رحلتك هتتأخر؟",
        "sub": "اعرف احتمال تأخير رحلتك قبل ما تخرج من البيت، وشوف إيه اللي بيأخّر الرحلات، من بيانات رحلات حقيقية.",
        "tab_predict": "🔮 توقّع رحلتك", "tab_dash": "📊 لوحة البيانات",
        "tab_model": "🧪 أداء الموديل", "tab_about": "ℹ️ عن المشروع",
        "hr": "{h:02d}:00",
        # ---- predict ----
        "dest": "رايح فين؟", "airline": "مع أنهي شركة طيران؟", "date": "يوم السفر", "hour": "ميعاد الإقلاع",
        "levels": {"Low": "منخفض", "Medium": "متوسط", "High": "مرتفع"},
        "risk": "مستوى خطورة التأخير",
        "past": "رحلات بنفس مستوى الخطورة اتأخرت فعلًا في حوالي {r}% من المرات.",
        "advice": {
            "Low": "الرحلة غالبًا في ميعادها، بس خليك متابع لحالة الرحلة قبل ما تتحرك.",
            "Medium": "فيه احتمال تأخير. اتأكد من حالة الرحلة من شركة الطيران قبل خروجك من البيت.",
            "High": "احتمال التأخير عالي. اتأكد من ميعاد الرحلة قبل ما تخرج، وخد معاك حاجة تشغلك وشاحن.",
        },
        "verdict_title": "توقّع الموديل (نعم / لا)",
        "verdict_yes": "غالبًا هتتأخر", "verdict_no": "غالبًا في ميعادها",
        "verdict_note": "لما الموديل بيقول \"هتتأخر\" بيطلع صح في حوالي {p}% من المرات، "
                        "وبيلاقط حوالي {r}% من التأخيرات الفعلية. عشان كده \"غالبًا في ميعادها\" مش ضمان.",
        "advanced": "⚙️ إعدادات متقدمة", "thr_label": "حساسية التوقع (نعم / لا)",
        "thr_help": "الافتراضي محسوب من التكلفة: الإنذار الغلط بيكلّف ضعف التأخير اللي فات. "
                    "تقليل الرقم يخلّي الموديل يقول \"هتتأخر\" أكتر.",
        "route": "الخط ده بالذات: {a} اتأخرت في {r}% من آخر {n} رحلة.",
        "newmonth": "⚠️ البيانات عن الشهر ده قليلة، فالتقدير أقل ثقة من المعتاد.",
        "best": "🕒 أنسب أوقات السفر", "best_ok": "ميعادك من أنسب المواعيد على الخط ده.",
        "best_better": "لو ينفع تغيّر الميعاد، الساعة {h} أقل خطورة.",
        "best_note": "الأعمدة الخضرا أقل خطورة، والأحمر أعلى. بنعرض المواعيد اللي الشركة بتطير فيها فعلًا.",
        "cmp": "🏆 قارن شركات الطيران على نفس الوجهة",
        "cmp_one": "مفيش شركة تانية بتطير للوجهة دي في مواعيد قريبة.",
        "cmp_note": "الأقل خطورة في الأول. المقارنة بنفس اليوم وأقرب ميعاد لكل شركة.",
        "tech": "تفاصيل تقنية (للمهتمين)",
        "disc": "ده تقدير إحصائي من بيانات رحلات سابقة، مش معلومة رسمية ومش ضمان. "
                "اتأكد دايمًا من حالة رحلتك من شركة الطيران أو المطار.",
        "limits": "التقدير بيعتمد على 4 حاجات بس: الشركة والوجهة والساعة واليوم. الطقس وتأخيرات اللحظة مش داخلة. "
                  "أضعف نتايج التوقع في الشركات الصغيرة وفي شهر نوفمبر.",
        # ---- dashboard ----
        "dash_title": "لوحة تحليل التأخير", "dash_sub": "كل الرسومات بتتحدّث حسب الفلاتر اللي تختارها.",
        "filters": "🔎 فلاتر", "f_airline": "شركة الطيران", "f_dest": "الوجهة", "f_month": "الشهر",
        "kpi_flights": "عدد الرحلات", "kpi_rate": "نسبة التأخير", "kpi_airlines": "شركات الطيران", "kpi_dests": "الوجهات",
        "empty": "مفيش رحلات بالفلاتر دي. جرّب تشيل فلتر.",
        "insights": "💡 أهم الملاحظات",
        "ins_hour_worst": "أكتر ساعة تأخيرًا: **{h}** ({r}% من الرحلات اتأخرت).",
        "ins_hour_best": "أقل ساعة تأخيرًا: **{h}** ({r}%).",
        "ins_day_worst": "أكتر يوم تأخيرًا: **{d}** ({r}%).", "ins_day_best": "أقل يوم تأخيرًا: **{d}** ({r}%).",
        "ins_air_worst": "أكتر شركة تأخيرًا: **{a}** ({r}%).", "ins_air_best": "أقل شركة تأخيرًا: **{a}** ({r}%).",
        "ch_hour": "نسبة التأخير حسب ساعة الإقلاع", "ch_dow": "حسب يوم الأسبوع", "ch_month": "حسب الشهر",
        "ch_air": "حسب شركة الطيران", "ch_dest": "حسب الوجهة", "ch_heat": "خريطة حرارية: اليوم × الساعة",
        "rate_axis": "نسبة التأخير %", "avg_line": "المتوسط", "flights_n": "الرحلات",
        "min_note": "بنخفي المجموعات الأقل من {n} رحلة عشان الأرقام الصغيرة مش مضللة.",
        # ---- model ----
        "model_title": "أداء الموديل على بيانات الاختبار",
        "model_sub": "الموديل اتقيّم مرة واحدة على بيانات ما شافهاش قبل كده.",
        "m_auc": "ROC-AUC", "m_ci": "فترة الثقة 95%: {lo} – {hi}", "m_pr": "PR-AUC",
        "m_prec": "الدقة (Precision)", "m_rec": "الاسترجاع (Recall)",
        "criteria": "معايير النجاح اللي اتحددت قبل الاختبار",
        "c_auc": "ROC-AUC على الاختبار ≥ {v}", "c_lift": "التحسّن عن الموديل البسيط ≥ {v} (الحد الأدنى للفترة: {lo})",
        "pass": "✅ متحقق", "fail": "❌ غير متحقق", "crit_col": "المعيار", "res_col": "النتيجة",
        "verdict_model": "الخلاصة: الموديل فيه إشارة حقيقية أحسن من الموديل البسيط، بس مش دقيق كفاية "
                         "كتوقع نعم/لا مؤكد. عشان كده بنقدّمه كمؤشر خطورة (منخفض / متوسط / مرتفع).",
        "tbl_models": "مقارنة كل الموديلات", "baseline_name": "موديل بسيط (شركة + وجهة + ساعة)",
        "roc": "منحنى ROC", "pr": "منحنى Precision-Recall", "chance": "عشوائي", "base_rate": "المعدل العام",
        "calib": "المعايرة: لما الموديل يقول X%، بيحصل فعلًا كام؟", "perfect": "معايرة مثالية",
        "calib_note": "النقط تحت الخط = الموديل بيبالغ في احتمال التأخير. ده متوقع لأنه متدرب بأوزان للفئات.",
        "cm": "مصفوفة الالتباس (الحد {thr})", "ontime": "في الميعاد", "delayed": "متأخرة",
        "predicted": "المتوقع", "actual": "الفعلي",
        "cm_note": "الحد {thr}. الدقة {p}% والاسترجاع {r}% والنوعية {s}%. النسب محسوبة لكل فئة فعلية.",
        "cm_pick": "الحد", "cm_std": "{thr} (قياسي)", "cm_cost": "{thr} (حسب التكلفة)",
        "cost": "التكلفة الكلية حسب الحد", "total_cost": "التكلفة الكلية", "thr_axis": "حد القرار",
        "naive_delayed": "افتراض إن كله متأخر", "naive_ontime": "افتراض إن كله في الميعاد", "model_cost": "الموديل",
        "cost_note": "الإنذار الغلط = {fa}، والتأخير اللي فات = {md}. الموديل يستاهل لو تكلفته أقل من أرخص خيار ساذج.",
        "risk_tbl": "هل مستويات الخطورة منطقية؟", "risk_note": "نسبة التأخير الفعلية لازم تزيد بوضوح من منخفض لمرتفع.",
        "slice_month": "ROC-AUC حسب الشهر", "slice_air": "ROC-AUC حسب شركة الطيران (200+ رحلة)",
        "importance": "إيه أهم العوامل؟", "imp_note": "كام نقطة ROC-AUC بتنزل لما نبعثر العامل ده (Permutation importance).",
        "auc_short": "ROC-AUC", "flights_col": "الرحلات", "rate_col": "نسبة التأخير الفعلية", "prob_col": "متوسط الاحتمال",
        # ---- about ----
        "about_title": "عن المشروع", "about_crisp": "رحلة المشروع (CRISP-DM)",
        "crisp": [
            ("1. فهم المشكلة", "تحديد الهدف: تقليل مفاجأة تأخير الرحلات للمسافر، وتحديد معايير النجاح قبل ما نشوف الاختبار."),
            ("2. فهم البيانات", "استكشاف بيانات الرحلات: التأخير، الشركات، الوجهات، الأوقات."),
            ("3. تجهيز البيانات", "تنضيف، وبناء الـ features (تاريخ الخط، تأخيرات حديثة، الطقس)، وتقسيم تدريب / اختبار."),
            ("4. بناء الموديلات", "Random Forest وXGBoost وLogistic Regression، مع ضبط الإعدادات بـ cross-validation."),
            ("5. التقييم", "اختبار واحد على بيانات جديدة، مقارنة بموديل بسيط، وفترات ثقة، وتحليل التكلفة والمعايرة."),
            ("6. النشر", "هذا التطبيق: توقّع نعم/لا ومستوى خطورة، ولوحة بيانات، وخطة متابعة وإعادة تدريب."),
        ],
        "about_limits": "حدود لازم تعرفها",
        "limits_list": [
            "التقدير في صفحة التوقّع بيعتمد على 4 مدخلات بس: الشركة والوجهة والساعة واليوم (الطقس وتأخيرات اللحظة مش داخلة).",
            "الأداء على الاختبار أقل من الأداء في الـ cross-validation، لأن شهور الاختبار فيها ضغط أعلى.",
            "الأضعف: الشركات الصغيرة وشهر نوفمبر.",
            "أحسن تحسين ممكن: تأخير الطائرة القادمة، وملاحظات المطار الحقيقية (ضباب، رؤية).",
        ],
        "versions": "إصدارات المكتبات",
    },
    "en": {
        "title": "✈️ Will my flight be delayed?",
        "sub": "Check the chance of a delay before you leave home, and explore what drives delays, based on real flight data.",
        "tab_predict": "🔮 Predict my flight", "tab_dash": "📊 Data dashboard",
        "tab_model": "🧪 Model performance", "tab_about": "ℹ️ About",
        "hr": "{h:02d}:00",
        "dest": "Where to?", "airline": "Which airline?", "date": "Travel date", "hour": "Departure time",
        "levels": {"Low": "Low", "Medium": "Medium", "High": "High"},
        "risk": "Delay risk level",
        "past": "Flights at this risk level were actually delayed about {r}% of the time.",
        "advice": {
            "Low": "The flight is most likely on time, but keep an eye on its status before you leave.",
            "Medium": "A delay is possible. Check the flight status with the airline before you leave home.",
            "High": "A delay is likely. Confirm the departure time before you leave, and bring a charger and something to do.",
        },
        "verdict_title": "Model prediction (yes / no)",
        "verdict_yes": "Likely delayed", "verdict_no": "Likely on time",
        "verdict_note": "When the model says \"delayed\" it is right about {p}% of the time, and it catches "
                        "about {r}% of the real delays. So \"likely on time\" is not a guarantee.",
        "advanced": "⚙️ Advanced settings", "thr_label": "Prediction sensitivity (yes / no)",
        "thr_help": "The default comes from the costs: a false alarm costs twice as much as a missed delay. "
                    "A lower value makes the model say \"delayed\" more often.",
        "route": "On this exact route: {a} was delayed on {r}% of its last {n} flights.",
        "newmonth": "⚠️ There is little data for this month, so the estimate is less reliable than usual.",
        "best": "🕒 Best times to fly", "best_ok": "Your time is one of the best on this route.",
        "best_better": "If you can change the time, {h} has a lower risk.",
        "best_note": "Green bars are lower risk, red are higher. Only departure times the airline really flies are shown.",
        "cmp": "🏆 Compare airlines to the same destination",
        "cmp_one": "No other airline flies there at a similar time.",
        "cmp_note": "Lowest risk first. Same day, using each airline's closest departure time.",
        "tech": "Technical details",
        "disc": "This is a statistical estimate from past flights, not official information and not a guarantee. "
                "Always check your flight status with the airline or the airport.",
        "limits": "The estimate uses only four things: airline, destination, hour and day of week. "
                  "Weather and same-day delays are not included. It is weakest for small airlines and in November.",
        "dash_title": "Delay analytics dashboard", "dash_sub": "All charts update with the filters you choose.",
        "filters": "🔎 Filters", "f_airline": "Airline", "f_dest": "Destination", "f_month": "Month",
        "kpi_flights": "Flights", "kpi_rate": "Delay rate", "kpi_airlines": "Airlines", "kpi_dests": "Destinations",
        "empty": "No flights match these filters. Try removing one.",
        "insights": "💡 Key insights",
        "ins_hour_worst": "Most delayed hour: **{h}** ({r}% of flights delayed).",
        "ins_hour_best": "Least delayed hour: **{h}** ({r}%).",
        "ins_day_worst": "Most delayed day: **{d}** ({r}%).", "ins_day_best": "Least delayed day: **{d}** ({r}%).",
        "ins_air_worst": "Most delayed airline: **{a}** ({r}%).", "ins_air_best": "Least delayed airline: **{a}** ({r}%).",
        "ch_hour": "Delay rate by departure hour", "ch_dow": "By day of week", "ch_month": "By month",
        "ch_air": "By airline", "ch_dest": "By destination", "ch_heat": "Heatmap: day × hour",
        "rate_axis": "Delay rate %", "avg_line": "Average", "flights_n": "Flights",
        "min_note": "Groups with fewer than {n} flights are hidden so small numbers do not mislead.",
        "model_title": "Model performance on the test set",
        "model_sub": "The model was scored once on data it had never seen.",
        "m_auc": "ROC-AUC", "m_ci": "95% CI: {lo} – {hi}", "m_pr": "PR-AUC",
        "m_prec": "Precision", "m_rec": "Recall",
        "criteria": "Success criteria fixed before testing",
        "c_auc": "Test ROC-AUC ≥ {v}", "c_lift": "Gain over the simple model ≥ {v} (lower CI bound: {lo})",
        "pass": "✅ Met", "fail": "❌ Not met", "crit_col": "Criterion", "res_col": "Result",
        "verdict_model": "Summary: the model carries real signal beyond the simple model, but it is not accurate enough "
                         "as a sure yes/no predictor. That is why it is presented as a risk indicator (Low / Medium / High).",
        "tbl_models": "All models compared", "baseline_name": "Simple model (airline + destination + hour)",
        "roc": "ROC curve", "pr": "Precision-Recall curve", "chance": "Chance", "base_rate": "Base rate",
        "calib": "Calibration: when the model says X%, how often is it true?", "perfect": "Perfect calibration",
        "calib_note": "Points below the line mean the model overstates delay risk. This is expected because it was trained with class weights.",
        "cm": "Confusion matrix (threshold {thr})", "ontime": "On time", "delayed": "Delayed",
        "predicted": "Predicted", "actual": "Actual",
        "cm_note": "Threshold {thr}. Precision {p}%, recall {r}%, specificity {s}%. Percentages are per actual class.",
        "cm_pick": "Threshold", "cm_std": "{thr} (standard)", "cm_cost": "{thr} (cost-based)",
        "cost": "Total cost by threshold", "total_cost": "Total cost", "thr_axis": "Decision threshold",
        "naive_delayed": "Always predict delayed", "naive_ontime": "Always predict on time", "model_cost": "Model",
        "cost_note": "False alarm = {fa}, missed delay = {md}. The model is worth using only if it costs less than the cheaper naive option.",
        "risk_tbl": "Do the risk levels make sense?", "risk_note": "The actual delay rate should rise clearly from Low to High.",
        "slice_month": "ROC-AUC by month", "slice_air": "ROC-AUC by airline (200+ flights)",
        "importance": "What matters most?", "imp_note": "How many ROC-AUC points are lost when this factor is shuffled (permutation importance).",
        "auc_short": "ROC-AUC", "flights_col": "Flights", "rate_col": "Actual delay rate", "prob_col": "Average probability",
        "about_title": "About the project", "about_crisp": "The project journey (CRISP-DM)",
        "crisp": [
            ("1. Business understanding", "Goal: reduce the surprise of flight delays for travelers, and fix success criteria before seeing the test set."),
            ("2. Data understanding", "Explore flight data: delays, airlines, destinations, times."),
            ("3. Data preparation", "Cleaning, feature building (route history, recent delays, weather) and the train / test split."),
            ("4. Modeling", "Random Forest, XGBoost and Logistic Regression, tuned with cross-validation."),
            ("5. Evaluation", "One test on new data, compared with a simple model, with confidence intervals, cost and calibration analysis."),
            ("6. Deployment", "This app: yes/no prediction and risk level, a data dashboard, and a monitoring and retraining plan."),
        ],
        "about_limits": "Limits you should know",
        "limits_list": [
            "The Predict page uses only four inputs: airline, destination, hour and day of week (weather and same-day delays are not included).",
            "Test performance is lower than cross-validation, because the test months are busier.",
            "Weakest: small airlines and November.",
            "The best possible improvement: the inbound aircraft's delay and real airport observations (fog, visibility).",
        ],
        "versions": "Library versions",
    },
}


# ----------------------------------------------------------------------------
# Added in the redesign: honesty note about the data + roadmap + new UI labels
# ----------------------------------------------------------------------------
TXT["ar"].update({
    "sub": "اعرف احتمال تأخير رحلتك قبل ما تخرج من البيت، وشوف إيه اللي بيأخّر الرحلات.",
    "chip_origin": "✈️ الإقلاع من دكا (DAC)",
    "chip_demo": "🧪 نسخة تجريبية",
    "chip_goal": "🇪🇬 الهدف: بيانات مصرية",
    "demo_title": "ملحوظة مهمة عن البيانات",
    "demo_body": "الموديل ده متدرب على بيانات رحلات مغادرة من مطار دكا (بنجلاديش)، لأن مفيش بيانات رحلات مصرية متاحة للعامة. "
                 "فكرة المشروع متصمّمة لمصر والمصريين، وإحنا حابين نعيد تدريبه على بيانات المطارات المصرية "
                 "(القاهرة، الغردقة، شرم الشيخ...) أول ما نلاقي مصدر بيانات. وقتها هتشوف مطاراتنا وشركاتنا في نفس التطبيق.",
    "risk_meter": "مؤشر الخطورة",
    "roadmap_title": "الخطوة الجاية: نسخة مصرية 🇪🇬",
    "roadmap": [
        ("بيانات مصرية", "إعادة تدريب الموديل على رحلات حقيقية من مطار القاهرة والمطارات المصرية، بمجرد توفر مصدر بيانات."),
        ("ظروف محلية", "إضافة الطقس والموجات الحارة والرمال، ومواسم الذروة زي الصيف والأعياد والإجازات."),
        ("تجربة مصرية", "أسماء المطارات والشركات المصرية، وتنبيهات بالعربي، وتقدير بيراعي مواعيد الإجازات الرسمية."),
    ],
})
TXT["en"].update({
    "sub": "Check the chance of a delay before you leave home, and explore what drives flight delays.",
    "chip_origin": "✈️ Departing from Dhaka (DAC)",
    "chip_demo": "🧪 Demo version",
    "chip_goal": "🇪🇬 Goal: Egyptian data",
    "demo_title": "Important note about the data",
    "demo_body": "This model is trained on flights departing from Dhaka (Bangladesh), because no public Egyptian flight data is available. "
                 "The project is designed for Egypt and Egyptians, and we want to retrain it on Egyptian airports "
                 "(Cairo, Hurghada, Sharm El Sheikh...) as soon as we find a data source. Then you will see our airports and airlines in this same app.",
    "risk_meter": "Risk meter",
    "roadmap_title": "Next step: an Egyptian edition 🇪🇬",
    "roadmap": [
        ("Egyptian data", "Retrain the model on real flights from Cairo and other Egyptian airports once a data source is available."),
        ("Local conditions", "Add weather, heat waves and sand, plus peak seasons such as summer, holidays and Eid."),
        ("Egyptian experience", "Egyptian airport and airline names, Arabic alerts, and estimates that respect public holidays."),
    ],
})

TXT["ar"].update({
    "eyebrow": "ذكاء توقّع تأخير الرحلات",
    "hero_sub": "اعرف احتمال تأخير رحلتك قبل ما تحجز، وقارن بين الشركات والمواعيد، وشوف أحسن وقت للسفر.",
    "hero_btn": "✦ توقّع رحلتك دلوقتي",
    "kpi_head": "نظرة سريعة على البيانات",
    "nav": "التنقل", "lang": "اللغة", "status": "حالة النظام",
    "status_ok": "الموديل جاهز · {m} · ROC-AUC {a:.2f}",
    "status_demo": "نسخة تجريبية على بيانات دكا — النسخة المصرية قيد التحضير",
})
TXT["en"].update({
    "eyebrow": "FLIGHT DELAY INTELLIGENCE",
    "hero_sub": "Know the chance your flight is delayed before you book, compare airlines and departure times, and find the best time to fly.",
    "hero_btn": "✦ PREDICT YOUR FLIGHT",
    "kpi_head": "DATA AT A GLANCE",
    "nav": "NAVIGATION", "lang": "LANGUAGE", "status": "SYSTEM STATUS",
    "status_ok": "Model ready · {m} · ROC-AUC {a:.2f}",
    "status_demo": "Demo on Dhaka data — the Egyptian edition is in preparation",
})

TXT["ar"]["model_scope"] = "الصفحة دي بتوصف موديل العمليات (كل الخصائص). صفحة التوقّع بتستخدم موديل المسافر (الشركة والوجهة والساعة واليوم)، وROC-AUC بتاعه {a:.3f}."
TXT["en"]["model_scope"] = "This page describes the operations model (all features). The Predict page uses the traveler model (airline, destination, hour, day of week), with test ROC-AUC {a:.3f}."

TXT["ar"].update({
    "extra_title": "تحليل إضافي (اتكتب بعد ظهور النتايج، مش معيار نجاح)",
    "extra_note": "الفرق بين نسبة التأخير الفعلية في مستوى High ومستوى Low. ده وصف للنتيجة، مش معيار اتحدد قبل الاختبار.",
    "extra_ops": "موديل العمليات", "extra_trav": "موديل المسافر", "pts": "نقطة مئوية",
    "extra_line": "Low: {lo}% تأخير فعلي ← High: {hi}%",
})
TXT["en"].update({
    "extra_title": "Additional analysis (written after the results were known; not a success criterion)",
    "extra_note": "The gap between the actual delay rate of the High and the Low risk level. This describes the result; it is not a criterion fixed before testing.",
    "extra_ops": "Operations model", "extra_trav": "Traveler model", "pts": "percentage points",
    "extra_line": "Low: {lo}% actually delayed → High: {hi}%",
})
