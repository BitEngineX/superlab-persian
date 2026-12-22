#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""قطعه‌های تکرارشوندهٔ محتوا: ترجمهٔ یک‌بارهٔ قالب‌های ثابت همهٔ درس‌ها.

این ماژول پس از ترجمهٔ دستی هر درس اجرا می‌شود و هر قطعهٔ انگلیسیِ باقی‌ماندهٔ
قالب‌های تکراری را با معادل فارسی جانشین می‌کند. اگر رشته‌ای از پیش فارسی
شده باشد، تغییری نمی‌کند (idempotent).
"""
import re

FRAGMENTS = [
 # سربرگ نوع درس
 ("<p><strong>Tag: Runnable implementation lab.</strong> Scope: an inspectable teaching implementation with real fitting, evaluation, and generated artifacts. This is not a production deployment certification.</p>",
  "<p><strong>برچسب: آزمایشگاه پیاده‌سازی اجراشدنی.</strong> دامنه: یک پیاده‌سازی آموزشی قابل بررسی با برازش، ارزیابی و خروجی‌های واقعی. این یک گواهی استقرار در محیط واقعی نیست.</p>"),

 # عنوان‌های تکرارشونده
 ("<h3>Where this appears in the real world</h3>", "<h3>این موضوع در دنیای واقعی کجا دیده می‌شود</h3>"),
 ("<h3>Build the mental model</h3>", "<h3>مدل ذهنی را بسازید</h3>"),
 ("<h4>Work through a concrete example</h4>", "<h4>یک مثال مشخص را گام‌به‌گام حل کنید</h4>"),
 ("<h4>Concept and algorithm</h4>", "<h4>مفهوم و الگوریتم</h4>"),
 ("<h3>Follow the algorithm</h3>", "<h3>الگوریتم را دنبال کنید</h3>"),
 ("<h3>Go one level deeper</h3>", "<h3>یک لایه عمیق‌تر</h3>"),
 ("<h3>Run the implementation</h3>", "<h3>پیاده‌سازی را اجرا کنید</h3>"),
 ("<h3>Inspect the evidence</h3>", "<h3>شواهد را بررسی کنید</h3>"),
 ("<h3>Change one thing and prove what happened</h3>", "<h3>یک چیز را تغییر دهید و ثابت کنید چه رخ داد</h3>"),
 ("<h3>Debugging checkpoint</h3>", "<h3>ایستگاه اشکال‌زدایی</h3>"),
 ("<h3>Compute plan</h3>", "<h3>برنامهٔ محاسباتی</h3>"),
 ("<h3>Build from start to finish</h3>", "<h3>ساخت از آغاز تا پایان</h3>"),
 ("<h4>Build from start to finish</h4>", "<h4>ساخت از آغاز تا پایان</h4>"),
 ("<h4>Evidence for this build</h4>", "<h4>شواهد این ساخت</h4>"),
 ("<summary>Read the diagram algorithm</summary>", "<summary>خواندن الگوریتم نمودار</summary>"),
 ("<div class=\"code-label\">text</div>", "<div class=\"code-label\">ترمینال</div>"),

 # پاراگراف‌های تکراری
 ("<p>Use this lesson’s Practice buttons. For interpreter setup, external Windows commands, and fresh output folders, read the <a href=\"#ref/lab-workflow\">shared experiment workflow</a>.</p>",
  "<p>از دکمه‌های زبانهٔ «تمرین» همین درس استفاده کنید. برای راه‌اندازی مفسر، دستورهای ویندوز و پوشه‌های خروجی تازه، <a href=\"#ref/lab-workflow\">گردش کار مشترک آزمایش</a> را بخوانید.</p>"),
 ("<p>Use the <a href=\"#ref/lab-workflow\">shared experiment workflow</a> for environment, artifact, and serving conventions. The <a href=\"#lesson/capstone\">capstone</a> assembles a complete engineering decision from the applicable evidence.</p>",
  "<p>برای محیط، خروجی‌ها و قراردادهای سرو کردن مدل از <a href=\"#ref/lab-workflow\">گردش کار مشترک آزمایش</a> استفاده کنید. <a href=\"#lesson/capstone\">پروژهٔ پایانی</a> یک تصمیم مهندسی کامل را از شواهد مرتبط می‌سازد.</p>"),
 ("<p>The bundled exercise runs on a local central processing unit. This scikit-learn or small-table implementation does not gain automatic graphics-processor acceleration.</p>",
  "<p>تمرین همراه پروژه روی پردازندهٔ مرکزی (CPU) محلی اجرا می‌شود. این پیاده‌سازی با scikit-learn یا جدول‌های کوچک، به‌طور خودکار از پردازندهٔ گرافیکی (GPU) سود نمی‌برد.</p>"),
 ("<p>The bundled exercise runs on a local central processing unit. For a larger version, measure runtime and memory before considering the optional graphics-processor path.</p>",
  "<p>تمرین همراه پروژه روی پردازندهٔ مرکزی (CPU) محلی اجرا می‌شود. برای نسخهٔ بزرگ‌تر، پیش از انتخاب مسیر اختیاری پردازندهٔ گرافیکی، زمان اجرا و حافظه را اندازه بگیرید.</p>"),
 ("<li><strong>Local deployment and production gap.</strong> The local saved-input interface is the serving prototype. Before external use, validate representative inputs, enforce request/access limits, and keep a versioned rollback artifact. The teaching score alone is not a deployment approval.</li>",
  "<li><strong>استقرار محلی و فاصلهٔ آن با محیط واقعی.</strong> رابط محلی «ورودی ذخیره‌شده» نقش نمونهٔ اولیهٔ سرو کردن را دارد. پیش از استفادهٔ بیرونی، ورودی‌های نمونه را اعتبارسنجی کنید، محدودیت درخواست و دسترسی بگذارید و یک نسخهٔ قابل بازگشت (rollback) نگه دارید. امتیاز آموزشی به‌تنهایی مجوز استقرار نیست.</li>"),

 # --- جمله‌های تکرارشوندهٔ ریزتر (برای همهٔ آزمایشگاه‌های پیاده‌سازی) ---------
 ("<p><strong>Learning outcome:</strong>", "<p><strong>دستاورد یادگیری:</strong>"),
 ("Build from start to finish: ", "ساخت از آغاز تا پایان: "),
 ("<strong>Decision and data contract.</strong>", "<strong>تصمیم و قرارداد داده.</strong>"),
 ("<strong>Architecture and training.</strong>", "<strong>معماری و آموزش.</strong>"),
 ("<strong>Independent evidence and comparison.</strong>", "<strong>شواهد مستقل و مقایسه.</strong>"),
 ("<strong>Save, reload, and use a new input.</strong>", "<strong>ذخیره، بازخوانی و استفاده از ورودی تازه.</strong>"),
 ("<strong>Monitor.</strong>", "<strong>پایش.</strong>"),
 ("The Practice commands and algorithm above are the runnable implementation for this prototype.",
  "دستورهای زبانهٔ تمرین و الگوریتم بالا، پیاده‌سازی اجراشدنی این نمونهٔ اولیه‌اند."),
 ("Define the acceptable error or failure rate before selecting a model.",
  "خطای پذیرفتنی یا نرخ شکست را پیش از انتخاب مدل تعریف کنید."),
 ("Retain the generated manifest, learned state, and input example. Use <strong>Load saved example</strong> and <strong>Predict new input</strong>.",
  "فایل manifest تولیدشده، وضعیت یادگرفته‌شده و نمونهٔ ورودی را نگه دارید. از دکمه‌های <strong>بارگذاری نمونهٔ ذخیره‌شده</strong> و <strong>پیش‌بینی ورودی تازه</strong> استفاده کنید."),
 ("Name a response owner and a condition that would trigger review or rollback.",
  "مالک پاسخ و شرطی را که بازنگری یا بازگشت را فعال می‌کند نام ببرید."),
 ("Include the measured reports and one limitation. For interpreter setup, command-line prediction, artifact handling, and a common submission checklist, use <a href=\"#ref/lab-workflow\">Run, compare, save, and explain</a>.",
  "گزارش‌های اندازه‌گیری‌شده و یک محدودیت را ضمیمه کنید. برای راه‌اندازی مفسر، پیش‌بینی از خط فرمان، مدیریت خروجی‌ها و چک‌لیست رایج تحویل، <a href=\"#ref/lab-workflow\">اجرا، مقایسه، ذخیره و توضیح</a> را ببینید."),
 ("Select the image to enlarge it.", "برای بزرگ‌کردن روی تصویر بزنید."),

 # جملهٔ مراجع (بخش مراجع در build_fa بازسازی می‌شود)
 ("<h3>References for this lesson</h3>", "<h3>مراجع این درس</h3>"),
 ("<p>Use these sources to check the mechanism and extend the exercise. Research results are not results measured by this lab.</p>",
  "<p>از این منابع برای بررسی سازوکار و گسترش تمرین استفاده کنید. نتایج پژوهشی، همان نتایج اندازه‌گیری‌شده در این آزمایشگاه نیستند.</p>"),
]

REF_SECTION_RE = re.compile(r'<section class="lesson-references">.*?</section>\s*', re.S)


def apply_fragments(html):
    for en, fa in FRAGMENTS:
        if en in html:
            html = html.replace(en, fa)
    return html


def build_reference_section(references):
    """بخش مراجع هر درس را از دادهٔ ساختاریافته می‌سازد تا همیشه هم‌خوان باشد."""
    if not references:
        return ''
    items = '\n'.join(
        '<li><a href="%s" target="_blank" rel="noreferrer">%s</a> — %s</li>'
        % (r['url'], r['title'], r['why'])
        for r in references
    )
    return ('<section class="lesson-references"><h3>مراجع این درس</h3>\n'
            '<p>از این منابع برای بررسی سازوکار و گسترش تمرین استفاده کنید. '
            'نتایج پژوهشی، همان نتایج اندازه‌گیری‌شده در این آزمایشگاه نیستند.</p>\n'
            '<ul>\n%s\n</ul></section>\n' % items)


# --- جداکردن عبارت‌های ریاضی در متن راست‌به‌چپ -------------------------------
# مرورگر در یک بند فارسی، عملگرهای ریاضی را نشانهٔ جهت‌اند و ترتیب «5 + 20 = 25»
# را آینه می‌کند. هر عبارت ریاضی داخل U+2066 (ISOLATE START) و U+2069 (POP)
# گذاشته می‌شود تا مستقل و چپ‌به‌راست خوانده شود. تابع idempotent است.
LRI, PDI = '\u2066', '\u2069'
NUM = r'[\u06F0-\u06F90-9]+(?:[.,][\u06F0-\u06F90-9]+)*'
MATH_RUN = re.compile(
    r'(?<![\w\u0600-\u06FF])'
    r'(?:' + NUM + r'\s*[+\-\u2212\u00d7\u00f7=\u00b1/\u2248<>\u2192]\s*)+'
    + NUM +
    r'(?![\w\u0600-\u06FF])')
SKIP_TAG = re.compile(r'<(pre|code|script|style)\b', re.I)
TAG_RE = re.compile(r'(<[^>]+>)')


def isolate_math(html: str) -> str:
    """Wrap arithmetic expressions in LTR isolate marks (text nodes only)."""
    html = html.replace(LRI, '').replace(PDI, '')
    out, depth, skip = [], 0, 0
    for chunk in TAG_RE.split(html):
        if chunk.startswith('<'):
            out.append(chunk)
            m = SKIP_TAG.match(chunk)
            if m and not chunk.endswith('/>'):
                skip += 1
            elif chunk.lower().startswith('</' + (SKIP_TAG.match(chunk.replace('</', '<')) or [None, ''])[1] if False else '</pre'):
                skip = max(0, skip - 1)
            elif chunk.lower().startswith('</code'):
                skip = max(0, skip - 1)
            elif chunk.lower().startswith('</script'):
                skip = max(0, skip - 1)
            elif chunk.lower().startswith('</style'):
                skip = max(0, skip - 1)
            continue
        if skip:
            out.append(chunk)
        else:
            out.append(MATH_RUN.sub(lambda m: LRI + m.group(0) + PDI, chunk))
    return ''.join(out)


def finalize_html(html, references):
    html = REF_SECTION_RE.sub('', html)
    html = apply_fragments(html)
    html = isolate_math(html)
    return html.rstrip() + '\n' + build_reference_section(references)
