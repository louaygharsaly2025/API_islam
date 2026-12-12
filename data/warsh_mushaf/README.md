# Al-Shazly Warsh Mushaf Dataset — v2.0.0 Release

> [!IMPORTANT]
> **تنبيه الأمانة العلمية وحقوق الملكية الفكرية (Scientific Integrity & Attribution Notice)**
>
> حفظاً للأمانة العلمية وتوثيقاً للمصادر الأصلية، فإن جميع ملفات هذا المجلد مأخوذة كما هي من حزمة البيانات:
> - **اسم الحزمة (Dataset Name)**: `Al-Shazly Warsh Mushaf Dataset — v2.0.0 Release`
> - **الإصدار / الطبعة (Edition)**: `Al-Shazly Warsh (Algeria) - High-Res Edition` (مصحف الشاذلي برواية ورش عن نافع — الطبعة الجزائرية عالية الدقة)
> - **إصدار الأقنعة (Masks Version)**: `2.0.0`
> - **إصدار فهرس السور والآيات (Surah-Ayah Mapping Version)**: `1.6.0`
>
> **لا يجوز نسب هذا العمل أو بيانات الإحداثيات والأقنعة لغير أصحابها الأصليين.** يتم تضمين هذه البيانات في مشروع `API_ISLAM` في مجلدها المستقل (`data/warsh_mushaf/`) مع توثيقها الكامل في [`docs/SOURCES_AND_ATTRIBUTIONS.md`](../../docs/SOURCES_AND_ATTRIBUTIONS.md).

---

## 📦 محتويات المجلد (Directory Contents)

| المسار / الملف | الوصف | الحجم / العدد |
| :--- | :--- | :--- |
| `pages/000.json` – `pages/605.json` | بيانات التخطيط والأقنعة لكل صفحة من صفحات مصحف الشاذلي (إحداثيات الأسطر، عناوين السور، البسملات، علامات الثمن، ومضلعات ومسارات SVG لكل آية). | **606 ملفات** (صفحة 0 إلى 605) |
| `mushaf_ayah_masks.json` | الملف الموحد الشامل لأقنعة الآيات وإحصائيات المعالجة لجميع الصفحات الـ 606 (6,236 آية، 114 عنوان سورة، 112 بسملة، 6,249 علامة، 13 علامة ثمن). | ~17.1 MB |
| `surah_ayah_mapping.json` | الفهرس الكامل للسور الـ 114 والآيات الـ 6,236 مع ربط كل آية برقم صفحتها في مصحف الشاذلي وإحداثياتها ومسارات SVG. | ~16.8 MB |

---

## 🌐 نقاط الاتصال البرمجية المخصصة في API_ISLAM (`/api/v1/warsh-mushaf`)

تم تخصيص وحدة مستقلة بالكامل لهذا المصحف في [`app/routers/warsh_mushaf.py`](../../app/routers/warsh_mushaf.py):

| الطريقة | Endpoint | الوصف |
| :--- | :--- | :--- |
| `GET` | `/api/v1/warsh-mushaf/info` | معلومات الحزمة، الإحصائيات العامة، وبيانات الأمانة العلمية |
| `GET` | `/api/v1/warsh-mushaf/pages?offset=0&limit=20` | ملخص الصفحات (0–605) مع الترقيم (Pagination) |
| `GET` | `/api/v1/warsh-mushaf/page/{page_number}` | البيانات الكاملة للصفحة (الأبعاد، الحدود، العناوين، البسملات، علامات الثمن، والآيات) |
| `GET` | `/api/v1/warsh-mushaf/page/{page_number}/ayahs` | أقنعة وإحداثيات الآيات فقط في صفحة محددة |
| `GET` | `/api/v1/warsh-mushaf/surahs` | قائمة السور الـ 114 مع نطاق الصفحات لكل سورة |
| `GET` | `/api/v1/warsh-mushaf/surah/{surah_number}` | خريطة السورة الكاملة مع إحداثيات آياتها |
| `GET` | `/api/v1/warsh-mushaf/ayah/{surah_number}/{ayah_number}` | إحداثيات ومضلعات ومسار SVG لآية محددة في مصحف الشاذلي |
| `GET` | `/api/v1/warsh-mushaf/thumun` | جميع علامات الثمن (أثمان الحزب) المكتشفة في المصحف أو لصفحة محددة |
