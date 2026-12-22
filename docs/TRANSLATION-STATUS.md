# وضعیت ترجمهٔ فارسی — یادداشت کاری

به‌روزرسانی: پایان کار (رابط، درس‌ها، مراجع، تصویرها، آزمون‌ها).

- درس‌ها: ۵۹ از ۵۹ ✅ (`translations/fa/lessons/*.json`)
- مراجع: ۱۷ از ۱۷ ✅ (`translations/fa/references/*.json`)
- مقدمه (welcome): فارسی ✅
- متن داخل SVG: ۲۸ از ۲۸ ✅ (`tools/fa_svg.py` با `problems: 0`)
- تصویرهای PNG هم‌نام (۳ مورد): از SVG فارسی بازتولید شد ✅ (`tools/fa_png.py`)
- اعداد رابط کاربری: همه فارسی (۰–۹)؛ عدد و فرمول داخل کد و نمودار لاتین
- ترتیب عبارت‌های ریاضی در متن راست‌به‌چپ: اصلاح شد (`isolate_math()` در `tools/fa_fragments.py`)

## آزمون‌ها

| آزمون | نتیجه |
|---|---|
| `python3 -m pytest tests/test_server.py` | ۲۰ آزمون موفق (۳۰ زیرآزمون) |
| `node tests/check_course_dom.cjs` | ۷۶ مسیر، ۶۹ نمودار — موفق |
| `node tests/check_transformer.cjs` | موفق |
| `node --check public/*.js` | بدون خطا |
| `python3 tools/build_fa.py` | ۵۹ از ۵۹ درس، ۱۷ از ۱۷ مرجع، مقدمه فارسی |

آزمون‌های وابسته به `torch` (`test_content_audit`, `test_learning_tracks`, `test_modern`,
`test_foundations`, `test_synthetic_data`) در این محیط بدون پردازندهٔ گرافیکی جمع‌آوری/اجرا نمی‌شوند؛
خودِ محتوا و کد آزمایشگاه دست‌نخورده است.

## کارهای باقی‌مانده (اختیاری، نه مسدودکننده)

- نمونه‌خوانی نهایی چند درس از مسیر مدرن (متن ترجمه‌شده سال ۲۰۲۶ از نظر لحن یکدست است).
- اگر روزی نمودار تازه‌ای به `public/images/` افزوده شد: نقشهٔ رشته‌ها را در
  `translations/fa/svg/partN-*.json` اضافه کنید و `tools/fa_svg.py` را اجرا کنید.

## بستهٔ نهایی

`machine-learning-super-lab-fa.zip` — شامل کل پروژه با رابط و محتوای فارسی
(بدون `node_modules`، `runs`، `__pycache__` و `.git`).
