# اعلان منبع و حق نشر — Attribution & Copyright Notice

## ۱) این پروژه چیست؟

این مخزن، **ترجمهٔ فارسی و رابط راست‌به‌چپ** پروژهٔ آموزشی
[`zelicerica/machine-learning-super-lab`](https://github.com/zelicerica/machine-learning-super-lab)
است. تمام محتوای آموزشی، درس‌ها، آزمایشگاه‌های پایتون، نمودارها و رسانه‌ها
**کار نویسندهٔ اصلی** است و اعتبار آن‌ها کامل به ایشان تعلق دارد.

**وضعیت اجازه:** درخواست رسمی اجازه در
[ایشوی ۱ مخزن اصلی](https://github.com/zelicerica/machine-learning-super-lab/issues/1)
ثبت شده و در انتظار پاسخ است؛ تا آن زمان این مخزن با ذکر کامل منبع و تعهد حذف فعال می‌ماند.

* نویسندهٔ اصلی: **zelicerica** — <https://github.com/zelicerica/machine-learning-super-lab>
* عنوان اصلی: *Machine Learning Super Lab — Understand it. Run it. Prove it.*
* متن اصلی انگلیسی پروژه، دست‌نخورده در همین مخزن نگه داشته شده است:
  `content/course.en.json` و `README.en.md`

## ۲) وضعیت مجوز پروژهٔ اصلی

مخزن اصلی در زمان انتشار این ترجمه **هیچ فایل مجوزی (LICENSE) ندارد**؛
یعنی «همهٔ حقوق محفوظ» است و اجازهٔ صریحی برای بازنشر یا ساخت اثر مشتق صادر نشده.
این مخزن به‌صورت **غیررسمی و با هدف آموزشی برای فارسی‌زبانان** منتشر می‌شود،
نه به‌عنوان نسخهٔ رسمی.

**تعهد ما:** اگر نویسندهٔ اصلی یا هر صاحب حقی به این انتشار اعتراض کند،
محتوای مربوطه **بدون بحث و در نخستین فرصت (حداکثر ۷۲ ساعت پس از اطلاع)** حذف یا
مخزن خصوصی می‌شود. برای این کار کافی است یک Issue در همین مخزن باز کنید یا از راه
صفحهٔ پروفایل گیت‌هاب با نگه‌دارنده تماس بگیرید.

## ۳) پوشش مجوز MIT

فایل [`LICENSE`](LICENSE) فقط بر **کارهای تازهٔ همین مخزن** اعمال می‌شود:

| مسیر | توضیح |
|---|---|
| `translations/**` | دادهٔ ترجمهٔ فارسی درس‌ها، مراجع و متن SVG |
| `tools/build_fa.py`, `tools/fa_fragments.py`, `tools/fa_svg.py`, `tools/fa_png.py`, `tools/i18n_ui_*.py` | ابزار ساخت، اعتبارسنجی و ترجمهٔ تصاویر |
| `public/persian.css` | لایهٔ ظاهری RTL و تایپوگرافی فارسی |
| `README.md`, `README-FA.md`, `NOTICE.md`, `docs/TRANSLATION-STATUS.md` | مستندات فارسی |

هیچ‌یک از این فایل‌ها مجوز MIT را به کد یا متن پروژهٔ اصلی تعمیم نمی‌دهد.

## ۴) دارایی‌های شخص ثالث

| دارایی | مجوز | فایل مجوز |
|---|---|---|
| قلم **وزیرمتن** (Vazirmatn) | SIL Open Font License 1.1 | `public/fonts/OFL.txt` |
| **Mermaid** | MIT | `public/vendor/mermaid.min.js` |
| ویدیوی پس‌زمینه و پوستر | بخشی از پروژهٔ اصلی | `public/media/` |
| کتابخانه‌های پایتون (scikit-learn، PyTorch، …) | مجوز خودشان | `lab/requirements*.txt` |

## ۵٫۵) پیگیری رسمی درخواست اجازه

درخواست اجازه به‌صورت **رسمی و عمومی** در مخزن اصلی ثبت شد و منتظر پاسخ نویسنده است:

* ایشو: <https://github.com/zelicerica/machine-learning-super-lab/issues/1>
* عنوان: *Permission request: unofficial Persian translation of this course*
* تاریخ ثبت: دسامبر ۲۰۲۶

متن درخواست شامل سه بخش است: تأیید دست‌نخورده‌بودن کد و متن اصلی، پرسش دربارهٔ
شیوهٔ مجوزدهی، و تعهد حذف/خصوصی‌سازی در ۷۲ ساعت در صورت مخالفت.

**راه تماس نگه‌دارندهٔ این ترجمه:** <bitengine305@gmail.com>

## ۵) آنچه تغییر نکرده

برای اینکه خروجی آزمایش‌ها و اعتبار آموزشی پروژه حفظ شود، این موارد دقیقاً همان
مقادیر پروژهٔ اصلی هستند و ترجمه نشده‌اند:

`id` درس‌ها، شماره‌ها، `kind`، `commands` (دستورهای ترمینال)، نشانی مراجع،
بلوک‌های کد، ساختار نمودارهای Mermaid و پاسخ درست آزمون‌ها.
`tools/build_fa.py` پیش از هر نوشتن، این هم‌خوانی را اعتبارسنجی می‌کند.

---

# English summary

This repository is an **unofficial Persian translation and RTL interface** for
[`zelicerica/machine-learning-super-lab`](https://github.com/zelicerica/machine-learning-super-lab).
All original course content, lessons, Python labs, diagrams and media are the
work of **zelicerica**; the unmodified English source is preserved in
`content/course.en.json` and `README.en.md`.

The upstream repository **publishes no license**, so all upstream rights are
reserved by its author. This translation is shared for educational use by
Persian speakers only, with full attribution. If the author or any rights
holder objects, the affected content will be removed or the repository made
private within **72 hours** of notice — open an issue in this repository.

The MIT license in [`LICENSE`](LICENSE) covers **only** the original
localization work listed in section 3. It does not extend to upstream code or
text. Third-party assets keep their own licenses: Vazirmatn (SIL OFL 1.1),
Mermaid (MIT), Python dependencies (theirs).
