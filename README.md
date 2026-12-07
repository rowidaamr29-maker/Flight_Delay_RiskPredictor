# Flight Delay Risk Predictor ✈️
### رحلتك هتتأخر؟

[English](#english) · [العربية](#العربية)

---

## English

A CRISP-DM project that estimates the risk that a departing flight is delayed by more than 20 minutes, and a Streamlit app that lets a traveler check that risk before booking.

> **Important note about the data.** The model is trained on flights departing from **Dhaka (Hazrat Shahjalal International Airport, DAC), Bangladesh, in 2022**, because no public Egyptian flight data was available to us. The project is designed for Egypt and Egyptians, and the goal is to retrain it on Egyptian airports (Cairo, Hurghada, Sharm El Sheikh...) once a data source is found. The app is a working demo of the method, not a tool for Egyptian flights yet.

**Live app:** _[(https://flightdelayriskpredictor-n4p3cxkvysps8ex8eapd7e.streamlit.app/)]_

### What the app does
- **Predict my flight:** pick a destination, airline, date and departure hour and get a Low / Medium / High **risk level**, the real past delay rate of that level, a yes/no verdict, the best hours to fly, and a comparison of airlines.
- **Data dashboard:** delay rates by hour, day, month, airline and destination, with filters.
- **Model performance:** test metrics, ROC / PR curves, calibration, confusion matrix, cost by threshold, risk levels and feature importance.
- **About:** the CRISP-DM journey, limits and the plan for an Egyptian edition.
- English by default, with a switch to Arabic (العربية).

### Results (test set: November and December 2022)
| Model | Test ROC-AUC |
|---|---|
| Tuned Random Forest, all 55 features (operations use) | 0.666 (95% CI 0.653-0.679) |
| Traveler model: airline, destination, hour, day of week (used by the app) | 0.613 |

- The success criteria were fixed **before** looking at the test set: ROC-AUC ≥ 0.70 and a gain of at least 0.05 over the simple model (lower CI bound). Both were **not met**: 0.666, and a gain of +0.053 with a lower bound of 0.040.
- The model still carries real signal beyond the simple model, so it is presented as a **risk indicator, not a precise yes/no prediction**. Actual delay rates by risk level on the test set:
  - operations model: Low 43.5% → High 82.1%
  - traveler model: Low 52% → High 76%

### How the project is organised
| Notebook | CRISP-DM phase |
|---|---|
| `01_Business_Understanding.ipynb` | 1. Business understanding |
| `API.ipynb` | Weather data collection (Open-Meteo) |
| `Phase_2_Data_Understanding.ipynb` | 2. Data understanding |
| `phase_3_flight_delay.ipynb` | 3. Data preparation |
| `04_Modeling_v6.ipynb` | 4. Modeling |
| `05_Evaluation.ipynb` | 5. Evaluation |
| `06_Deployment_final_1.ipynb` | 6. Deployment: builds `deployment_bundle.joblib`, tests, monitoring, plan |

```
app.py             the Streamlit page (navigation and language switch)
flight_risk.py     the logic: risk levels, traveler model scoring, airline and airport names
dashboards.py      the dashboard, model performance and about pages
i18n.py            every sentence in English and Arabic
.streamlit/config.toml   dark theme
Data/model_outputs/deployment_bundle.joblib   model + everything the app needs
```

### Run it locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
The package versions in `requirements.txt` must match the ones used to build the bundle (the notebook `06_Deployment_final_1.ipynb` prints them).

To rebuild the bundle, run the notebooks in order. They expect the raw CSV files in `Data/` (not included in this repository).
`API.ipynb` still contains paths from the author's computer (`E:\Flight_Delay_Risk_Predictor\...`); change them before running it elsewhere.

### Limitations
- Data from one airport (Dhaka) and one year (2022). Training months are January-October, the test months are November-December, which behave differently (cross-validation gave about 0.76 against 0.666 on the test).
- The traveler model uses only four inputs. Weather, same-day delays and flight history are not included, and the travel date changes the prediction only through the day of the week.
- Not official information and not a guarantee. Always check your flight with the airline or the airport.

### Next step: an Egyptian edition 🇪🇬
Retrain on real flights from Cairo and other Egyptian airports, add local weather and peak seasons (summer, holidays, Eid), and use Egyptian airport and airline names, which are already in `flight_risk.py`.

### Team
_[Add the team members' names here]_

---

## العربية

مشروع على منهجية CRISP-DM بيقدّر احتمال إن رحلة مغادرة تتأخر أكتر من 20 دقيقة، وتطبيق Streamlit بيخلّي المسافر يعرف الخطورة دي قبل ما يحجز.

> **ملحوظة مهمة عن البيانات.** الموديل متدرب على رحلات مغادرة من **مطار دكا (حضرت شاه جلال الدولي، DAC) في بنجلاديش خلال 2022**، لأن مفيش بيانات رحلات مصرية متاحة للعامة. المشروع متصمّم لمصر والمصريين، وهدفنا نعيد تدريبه على المطارات المصرية (القاهرة، الغردقة، شرم الشيخ...) أول ما نلاقي مصدر بيانات. التطبيق دلوقتي نسخة تجريبية بتوضّح الطريقة، ومش لرحلات مصرية لسه.

**رابط التطبيق:**  https://flightdelayriskpredictor-n4p3cxkvysps8ex8eapd7e.streamlit.app/
### التطبيق بيعمل إيه
- **توقّع رحلتك:** تختاري الوجهة والشركة والتاريخ وساعة الإقلاع، وتاخدي **مستوى خطورة** (Low / Medium / High) ونسبة التأخير الفعلية لنفس المستوى وحكم بنعم/لا وأحسن ساعات للسفر ومقارنة بين الشركات.
- **لوحة البيانات:** نسب التأخير حسب الساعة واليوم والشهر والشركة والوجهة، مع فلاتر.
- **أداء الموديل:** مقاييس الاختبار ومنحنيات ROC وPR والمعايرة ومصفوفة الخطأ والتكلفة ومستويات الخطورة وأهمية الخصائص.
- **عن المشروع:** رحلة CRISP-DM والحدود وخطة النسخة المصرية.
- الإنجليزي هو الافتراضي، وفيه زرار تبديل للعربي.

### النتايج (مجموعة الاختبار: نوفمبر وديسمبر 2022)
| الموديل | ROC-AUC على الاختبار |
|---|---|
| Random Forest بكل الـ 55 خاصية (استخدام العمليات) | 0.666 (فترة الثقة 0.653-0.679) |
| موديل المسافر: الشركة والوجهة والساعة واليوم (اللي بيستخدمه التطبيق) | 0.613 |

- معايير النجاح اتحددت **قبل** ما نشوف الاختبار: ROC-AUC ≥ 0.70 وتحسّن 0.05 على الأقل عن الموديل البسيط (الحد الأدنى لفترة الثقة). الاتنين **ما اتحققوش**: 0.666، والتحسّن +0.053 بحد أدنى 0.040.
- الموديل لسه فيه إشارة حقيقية فوق الموديل البسيط، فبيتقدّم كـ **مؤشر خطورة مش تنبؤ دقيق بنعم/لا**. نسب التأخير الفعلية حسب مستوى الخطورة على الاختبار:
  - موديل العمليات: Low 43.5% ← High 82.1%
  - موديل المسافر: Low 52% ← High 76%

### تنظيم المشروع
| النوتبوك | مرحلة CRISP-DM |
|---|---|
| `01_Business_Understanding.ipynb` | 1. فهم الأعمال |
| `API.ipynb` | جمع بيانات الطقس (Open-Meteo) |
| `Phase_2_Data_Understanding.ipynb` | 2. فهم البيانات |
| `phase_3_flight_delay.ipynb` | 3. تجهيز البيانات |
| `04_Modeling_v6.ipynb` | 4. بناء الموديل |
| `05_Evaluation.ipynb` | 5. التقييم |
| `06_Deployment_final_1.ipynb` | 6. النشر: بيبني `deployment_bundle.joblib` وبيعمل اختبارات ومراقبة وخطة |

ملفات التطبيق: `app.py` (الصفحة وزرار اللغة)، `flight_risk.py` (المنطق وأسماء الشركات والمطارات)، `dashboards.py` (صفحات اللوحة والأداء وعن المشروع)، `i18n.py` (كل الجمل بالعربي والإنجليزي)، `.streamlit/config.toml` (الثيم الغامق)، و`Data/model_outputs/deployment_bundle.joblib` (الموديل وكل اللي التطبيق محتاجه).

### التشغيل على جهازك
```bash
pip install -r requirements.txt
streamlit run app.py
```
إصدارات المكتبات في `requirements.txt` لازم تطابق اللي اتبني بيها الـ bundle (النوتبوك `06_Deployment_final_1.ipynb` بيطبعها).

لإعادة بناء الـ bundle شغّلي النوتبوكس بالترتيب. هي محتاجة ملفات CSV الأصلية في فولدر `Data/` (مش موجودة في الريبو ده).
النوتبوك `API.ipynb` فيه مسارات من جهاز صاحبة المشروع (`E:\Flight_Delay_Risk_Predictor\...`)، غيّريها قبل ما تشغّليه على جهاز تاني.

### الحدود
- بيانات من مطار واحد (دكا) وسنة واحدة (2022). شهور التدريب من يناير لأكتوبر، وشهور الاختبار نوفمبر وديسمبر ومختلفة عنها (الـ cross-validation طلع حوالي 0.76 والاختبار 0.666).
- موديل المسافر بيستخدم 4 مدخلات بس. الطقس وتأخيرات اللحظة وتاريخ الرحلة مش داخلين، والتاريخ بيأثر على التوقّع من خلال اليوم في الأسبوع بس.
- ده تقدير إحصائي مش معلومة رسمية ومش ضمان. اتأكدي دايمًا من رحلتك من شركة الطيران أو المطار.

### الخطوة الجاية: نسخة مصرية 🇪🇬
إعادة التدريب على رحلات حقيقية من مطار القاهرة والمطارات المصرية، وإضافة الطقس المحلي ومواسم الذروة (الصيف والأعياد والإجازات)، واستخدام أسماء المطارات والشركات المصرية الموجودة أصلًا في `flight_risk.py`.

### الفريق
_[حطي أسماء أعضاء الفريق هنا]_
