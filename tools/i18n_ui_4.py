#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فاز ۴: فارسی‌سازی منطق نمایش درس‌ها و ابزارها (public/app.js)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from i18n_ui_1 import apply

PAIRS = [
 # --- کمک‌تابع‌ها --------------------------------------------------------
 ("const kindLabel=l=>l.kind==='concept'?'Concept':'Runnable implementation lab';",
  "const kindLabel=l=>l.kind==='concept'?'مفهومی':'آزمایشگاه پیاده‌سازی اجراشدنی';\nconst jobStateFa=s=>({queued:'در صف',running:'در حال اجرا',succeeded:'موفق',failed:'ناموفق',cancelled:'لغو شد',starting:'در حال شروع'})[s]||s;"),
 ("throw Error('The lab server did not respond. Check the window that launched the lab.');",
  "throw Error('سرور آزمایشگاه پاسخ نداد. پنجره‌ای را که آزمایشگاه را اجرا کرده است بررسی کنید.');"),
 ("throw Error(value.error||'Request failed');", "throw Error(value.error||'درخواست ناموفق بود');"),
 ("$('#runtimeBadge').textContent=ready?'● Python ready':'● Packages need setup';",
  "$('#runtimeBadge').textContent=ready?'● پایتون آماده است':'● بسته‌ها نیاز به نصب دارند';"),

 # --- نمای درس ----------------------------------------------------------
 ("'<div class=\"callout\"><strong>Using this website?</strong><p>Open the Practice tab and choose Install local packages. The manual terminal instructions below are an alternative. The browser runner already uses the correct project directory.</p></div>'",
  "'<div class=\"callout\"><strong>در حال استفاده از این وب‌سایت هستید؟</strong><p>به زبانهٔ «تمرین» بروید و «نصب بسته‌های محلی» را انتخاب کنید. دستورهای دستی ترمینال در پایین یک گزینهٔ جایگزین است. اجراکنندهٔ مرورگر از قبل از پوشهٔ درست پروژه استفاده می‌کند.</p></div>'"),
 ("<span class=\"kind-tag concept\">Concept</span><h2>Work through the design activity</h2><p>Follow the activity in Learn, sketch your data and decision flow, and record your answers in the Checkpoint evidence journal. This lesson does not have an automatic training run.</p><button class=\"button secondary\" data-action=\"tab\" data-tab=\"learn\">Read the activity</button>",
  "<span class=\"kind-tag concept\">مفهومی</span><h2>فعالیت طراحی را انجام دهید</h2><p>فعالیت را در بخش «آموزش» دنبال کنید، جریان داده و تصمیم خود را رسم کنید و پاسخ‌ها را در دفتر شواهد «ایستگاه بررسی» ثبت کنید. این درس آموزش خودکار ندارد.</p><button class=\"button secondary\" data-action=\"tab\" data-tab=\"learn\">خواندن فعالیت</button>"),

 # --- آزمایش‌های عملی ---------------------------------------------------
 ("<strong>Add the foundation tools</strong><p>Installs scikit-learn, SciPy, and Matplotlib in your current runtime.</p></div><button class=\"button secondary\" data-action=\"foundations-setup\">Add foundation packages</button>",
  "<strong>ابزارهای پایه را اضافه کنید</strong><p>scikit-learn، SciPy و Matplotlib را در محیط اجرای فعلی نصب می‌کند.</p></div><button class=\"button secondary\" data-action=\"foundations-setup\">افزودن بسته‌های پایه</button>"),
 ("<strong>Install your local learning tools</strong><p>One project environment, no cloud account.</p></div><button class=\"button secondary\" data-action=\"setup\">Install local packages</button>",
  "<strong>ابزارهای یادگیری محلی را نصب کنید</strong><p>یک محیط برای همین پروژه، بدون حساب ابری.</p></div><button class=\"button secondary\" data-action=\"setup\">نصب بسته‌های محلی</button>"),
 ("<strong>Real Python, inside your local workspace.</strong><p>Commands run in the included lab folder. Downloads happen on first use. Wait for each run to finish before starting the next.</p>",
  "<strong>پایتون واقعی، درون کارگاه محلی شما.</strong><p>دستورها در پوشهٔ lab که همراه پروژه است اجرا می‌شوند. دانلودها در نخستین استفاده انجام می‌شوند. پیش از شروع اجرای بعدی، پایان اجرای فعلی را صبر کنید.</p>"),
 ("<h3>Experiment ${i+1}</h3><span class=\"tag\">${i===0?'Start here':'Then try'}</span>",
  "<h3>آزمایش ${i+1}</h3><span class=\"tag\">${i===0?'از این‌جا شروع کنید':'سپس امتحان کنید'}</span>"),
 (">Run experiment <span>↗</span></button>", ">اجرای آزمایش <span>↗</span></button>"),
 ("<h3>Finish the build: reload and use your model</h3><p>A successful run saves its model and input contract. Load its example, change a value while preserving the shape, then make a prediction without retraining.</p><p class=\"lesson-note\">Model folder: ${esc(state.modelDirs[l.id]||'Complete an experiment above first.')}</p><button class=\"button secondary\" data-action=\"load-example\"",
  "<h3>ساخت را کامل کنید: مدل را بازخوانی و استفاده کنید</h3><p>یک اجرای موفق، مدل و قرارداد ورودی آن را ذخیره می‌کند. نمونهٔ آن را بارگذاری کنید، یک مقدار را با حفظ شکل تغییر دهید و بدون آموزش دوباره پیش‌بینی بگیرید.</p><p class=\"lesson-note\">پوشهٔ مدل: ${esc(state.modelDirs[l.id]||'نخست یکی از آزمایش‌های بالا را کامل کنید.')}</p><button class=\"button secondary\" data-action=\"load-example\""),
 (">Load saved example</button>", ">بارگذاری نمونهٔ ذخیره‌شده</button>"),
 ("aria-label=\"New model input\" placeholder=\"Load the example, then edit the values.\"", "aria-label=\"ورودی تازهٔ مدل\" placeholder=\"نمونه را بارگذاری کنید، سپس مقدارها را ویرایش کنید.\""),
 (">Predict new input ↗</button>", ">پیش‌بینی ورودی تازه ↗</button>"),
 ("<h3>Ask about your own image</h3><p>The model processes your image locally. Its weights download on first use.</p>",
  "<h3>دربارهٔ تصویر خودتان بپرسید</h3><p>مدل تصویر شما را به‌صورت محلی پردازش می‌کند. وزن‌ها در نخستین استفاده دانلود می‌شوند.</p>"),
 ("<label>Image under five megabytes<input id=\"visionImage\" type=\"file\" accept=\"image/png,image/jpeg\" required></label><label>Your question<input id=\"visionPrompt\" value=\"Describe the image briefly.\" maxlength=\"1000\" required></label><button class=\"button dark\">Run vision model ↗</button>",
  "<label>تصویری کمتر از پنج مگابایت<input id=\"visionImage\" type=\"file\" accept=\"image/png,image/jpeg\" required></label><label>پرسش شما<input id=\"visionPrompt\" value=\"این تصویر را کوتاه توصیف کن.\" maxlength=\"1000\" required></label><button class=\"button dark\">اجرای مدل بینایی ↗</button>"),
 ("${state.ran[l.id]?'✓ A Python job succeeded for this lesson.':'No successful run recorded for this lesson yet.'} Success means the program finished; inspect its output to assess quality.",
  "${state.ran[l.id]?'✓ یک اجرای پایتون برای این درس موفق بود.':'هنوز اجرای موفقی برای این درس ثبت نشده است.'} «موفق» یعنی برنامه تمام شده است؛ برای سنجش کیفیت، خروجی آن را بررسی کنید."),

 # --- ایستگاه بررسی ----------------------------------------------------
 ("<span class=\"eyebrow\">CHECK YOUR UNDERSTANDING</span>", "<span class=\"eyebrow\">فهم خود را بسنجید</span>"),
 ("<label for=\"evidenceNotes\"><strong>Your engineering evidence</strong></label>", "<label for=\"evidenceNotes\"><strong>شواهد مهندسی شما</strong></label>"),
 ("placeholder=\"Problem and data; prediction before running; baseline and changed result; model artifact; new-input prediction; deployment limits; monitoring plan.\"",
  "placeholder=\"مسئله و داده؛ پیش‌بینی پیش از اجرا؛ خط پایه و نتیجهٔ تغییر‌یافته؛ خروجی مدل؛ پیش‌بینی با ورودی تازه؛ محدودیت‌های استقرار؛ برنامهٔ پایش.\""),
 (">Export evidence notes</button>", ">خروجی گرفتن از یادداشت شواهد</button>"),
 ("<p class=\"lesson-note\">Notes save in this browser. Export them to keep a portable copy. Complete the exercises and save your evidence before marking the lesson complete. The question checks understanding; it does not certify engineering proficiency.</p><button id=\"completeLesson\" class=\"button primary\" data-action=\"complete\"",
  "<p class=\"lesson-note\">یادداشت‌ها در همین مرورگر ذخیره می‌شوند. برای نگه‌داشتن نسخهٔ قابل حمل، خروجی بگیرید. پیش از کامل‌کردن درس، تمرین‌ها را انجام دهید و شواهد را ذخیره کنید. این پرسش فهم شما را می‌سنجد؛ گواهی مهارت مهندسی نیست.</p><button id=\"completeLesson\" class=\"button primary\" data-action=\"complete\""),
 ("${state.done.includes(l.id)?'Completed ✓':'I finished the exercises — mark complete'}",
  "${state.done.includes(l.id)?'کامل شد ✓':'تمرین‌ها را انجام دادم — کامل علامت بزن'}"),

 # --- سربرگ درس، زبانه‌ها و ستون کنار -----------------------------------
 ("<span class=\"eyebrow\">LESSON ${String(l.number).padStart(2,'0')} / ${course.lessons.length}</span>",
  "<span class=\"eyebrow\">درس ${String(l.number).padStart(2,'0')} از ${course.lessons.length}</span>"),
 ("${['learn','practice','checkpoint'].map(t=>`<button class=\"tab ${tab===t?'active':''}\" role=\"tab\" aria-selected=\"${tab===t}\" data-action=\"tab\" data-tab=\"${t}\">${t[0].toUpperCase()+t.slice(1)}</button>`).join('')}",
  "${['learn','practice','checkpoint'].map(t=>`<button class=\"tab ${tab===t?'active':''}\" role=\"tab\" aria-selected=\"${tab===t}\" data-action=\"tab\" data-tab=\"${t}\">${{learn:'آموزش',practice:'تمرین',checkpoint:'ایستگاه بررسی'}[t]}</button>`).join('')}"),
 ("<a class=\"text-link\" href=\"#home\">← Learning path</a>${next?`<a class=\"button secondary\" href=\"#lesson/${next.id}\">Next: ${esc(next.title)} →</a>`:'<a class=\"button secondary\" href=\"#results\">Review your results →</a>'}",
  "<a class=\"text-link\" href=\"#home\">مسیر یادگیری →</a>${next?`<a class=\"button secondary\" href=\"#lesson/${next.id}\">بعدی: ${esc(next.title)} ←</a>`:'<a class=\"button secondary\" href=\"#results\">مرور نتایج شما ←</a>'}"),
 ("<h3>Make the idea yours.</h3><p>Before running code, predict the result. Afterward, explain what changed and why.</p><a href=\"#ref/foundations\" class=\"text-link\">Review the foundations →</a>",
  "<h3>ایده را از خودتان کنید.</h3><p>پیش از اجرای کد، نتیجه را پیش‌بینی کنید. پس از آن توضیح دهید چه چیزی و چرا تغییر کرد.</p><a href=\"#ref/foundations\" class=\"text-link\">مرور مبانی ←</a>"),
 ("<h3>Keep your evidence.</h3><p>Save terminal logs and experiment reports. A good explanation includes what failed, too.</p><button class=\"button secondary full\" data-action=\"terminal\">Open terminal</button>",
  "<h3>شواهد را نگه دارید.</h3><p>گزارش ترمینال و گزارش‌های آزمایش را ذخیره کنید. یک توضیح خوب، شکست‌ها را هم در بر می‌گیرد.</p><button class=\"button secondary full\" data-action=\"terminal\">بازکردن ترمینال</button>"),
 ("<a href=\"#ref/glossary\" class=\"text-link\">Look up an acronym →</a>", "<a href=\"#ref/glossary\" class=\"text-link\">جست‌وجوی یک سرنام ←</a>"),

 # --- صفحهٔ مراجع ------------------------------------------------------
 ("<span class=\"eyebrow\">THE EXPLANATION SHELF</span><h1 class=\"page-title\">${esc(r.title)}</h1><p class=\"page-desc\">Plain-language intuition first. Algorithms, numbers, and engineering details next.</p>",
  "<span class=\"eyebrow\">قفسهٔ توضیح‌ها</span><h1 class=\"page-title\">${esc(r.title)}</h1><p class=\"page-desc\">نخست شهود به زبان ساده. سپس الگوریتم‌ها، عددها و جزئیات مهندسی.</p>"),

 # --- میزکار پایتون ----------------------------------------------------
 ("$('#breadcrumb').textContent='Python workbench';", "$('#breadcrumb').textContent='میزکار پایتون';"),
 ("<span class=\"eyebrow\">LEARN BY CHANGING SOMETHING</span><div class=\"workbench-head\"><div><h1 class=\"page-title\">Your Python workbench.</h1><p class=\"page-desc\">Write, run, inspect, repeat. The first example works without any extra packages.</p></div><button class=\"button secondary small\" data-action=\"setup\">Package setup</button>",
  "<span class=\"eyebrow\">با تغییر دادن چیزی یاد بگیرید</span><div class=\"workbench-head\"><div><h1 class=\"page-title\">میزکار پایتون شما.</h1><p class=\"page-desc\">بنویسید، اجرا کنید، بررسی کنید، تکرار کنید. نمونهٔ نخست بدون هیچ بستهٔ اضافه‌ای کار می‌کند.</p></div><button class=\"button secondary small\" data-action=\"setup\">راه‌اندازی بسته‌ها</button>"),
 ("aria-label=\"Choose a code example\"><option value=\"\">Choose an example…</option><option value=\"hello\">A first learning loop · no packages</option><option value=\"tensor\">Tensors and gradients · PyTorch</option><option value=\"state\">Remembering with a state</option><option value=\"foundation\">Build a duration predictor · foundation tools</option><option value=\"routing\">Routing tokens to experts · PyTorch</option>",
  "aria-label=\"انتخاب یک نمونهٔ کد\"><option value=\"\">یک نمونه انتخاب کنید…</option><option value=\"hello\">نخستین حلقهٔ یادگیری · بدون بسته</option><option value=\"tensor\">تنسورها و گرادیان‌ها · PyTorch</option><option value=\"state\">به‌خاطرسپاری با یک state</option><option value=\"foundation\">ساخت پیش‌بینی‌کنندهٔ مدت زمان · ابزارهای پایه</option><option value=\"routing\">مسیریابی توکن‌ها به متخصص‌ها · PyTorch</option>"),
 ("aria-label=\"Python code\" spellcheck=\"false\"", "aria-label=\"کد پایتون\" spellcheck=\"false\" dir=\"ltr\""),
 ("<p>Runs real Python with your user permissions. This is a local execution workspace, not an isolated operating-system emulator. Run code you understand.</p><button class=\"button dark\" data-action=\"code\">Run Python ↗</button>",
  "<p>پایتون واقعی را با دسترسی‌های کاربری شما اجرا می‌کند. این یک کارگاه اجرای محلی است، نه شبیه‌ساز جدا‌شدهٔ سیستم‌عامل. کدی را اجرا کنید که آن را می‌فهمید.</p><button class=\"button dark\" data-action=\"code\">اجرای پایتون ↗</button>"),
 (">Save Python file</button>", ">ذخیرهٔ فایل پایتون</button>"),
 (">Open output</button>", ">نمایش خروجی</button>"),
 ("data-source=\"lab.py\">Language model source</button>", "data-source=\"lab.py\">کد مدل زبانی</button>"),
 ("data-source=\"foundations.py\">Foundation model source</button>", "data-source=\"foundations.py\">کد مدل پایه</button>"),
 ("data-source=\"modern_models.py\">Transformer components</button>", "data-source=\"modern_models.py\">اجزای ترنسفورمر</button>"),
 ("data-source=\"modern_lab.py\">Modern training builds</button>", "data-source=\"modern_lab.py\">ساخت‌های آموزش مدرن</button>"),
 ("<summary id=\"sourceName\">Read-only source</summary>", "<summary id=\"sourceName\">کد منبع فقط‌خواندنی</summary>"),

 # --- نمودارها ---------------------------------------------------------
 ("alt=\"${esc(r.data.experiment)}: ${esc(p)}\"", "alt=\"${esc(r.data.experiment)}: ${esc(p)}\""),
 ("<h3>Training loss · ${esc(report.path)}</h3><p>Training-objective values need task-specific evaluation. Adversarial loss alone does not measure sample quality.</p>",
  "<h3>زیان آموزش (training loss) · ${esc(report.path)}</h3><p>مقدارهای تابع هدف آموزش به ارزیابی مخصوص هر وظیفه نیاز دارند. زیان تقابلی (adversarial) به‌تنهایی کیفیت نمونه را اندازه نمی‌گیرد.</p>"),
 ("aria-label=\"Training loss over ${points.length} recorded steps\">", "aria-label=\"زیان آموزش در ${faNum(points.length)} گام ثبت‌شده\">"),
 ("font-size=\"10\">First recorded step</text><text x=\"680\" y=\"170\" fill=\"var(--muted)\" font-size=\"10\">Last recorded step</text>",
  "font-size=\"10\">نخستین گام ثبت‌شده</text><text x=\"680\" y=\"170\" fill=\"var(--muted)\" font-size=\"10\">آخرین گام ثبت‌شده</text>"),
 ("toast('Diagram could not render. Its source remains available below.');", "toast('نمودار ترسیم نشد. کد منبع آن در پایین در دسترس است.');"),

 # --- ترمینال و رویدادها ------------------------------------------------
 ("$('#jobState').textContent=j.status.toUpperCase();", "$('#jobState').textContent=jobStateFa(j.status);"),
 ("toast('Exercise completed. Inspect the output.');", "toast('تمرین کامل شد. خروجی را بررسی کنید.');"),
 ("toast(j.status==='cancelled'?'Exercise stopped.':'Exercise failed. The terminal has the error and details.');",
  "toast(j.status==='cancelled'?'تمرین متوقف شد.':'تمرین ناموفق بود. خطا و جزئیات در ترمینال است.');"),
 ("append('\\nConnection interrupted: '+e.message+'\\n');$('#jobState').textContent='CONNECTION LOST';",
  "append('\\nارتباط قطع شد: '+e.message+'\\n');$('#jobState').textContent='قطع ارتباط';"),
 ("if(activeJob)throw Error('An exercise is running. Wait for it or select Stop.');",
  "if(activeJob)throw Error('یک تمرین در حال اجراست. منتظر بمانید یا «توقف اجرا» را بزنید.');"),
 ("$('#jobState').textContent='STARTING';", "$('#jobState').textContent='در حال شروع';"),
 ("toast('First complete the 60-step adapter run in '+(prerequisite?'Lesson '+prerequisite.number+': '+prerequisite.title:'Teach with a small adapter')+'.');",
  "toast('نخست اجرای ۶۰ گامی آداپتر را کامل کنید در '+(prerequisite?'درس '+prerequisite.number+': '+prerequisite.title:'آموزش با یک آداپتر کوچک')+'.');"),
 ("$('#sourceName').textContent=src.name+' · read-only source';", "$('#sourceName').textContent=src.name+' · کد منبع فقط‌خواندنی';"),
 ("$('#quizFeedback').textContent=(right?'Correct. ':'Try again. ')+l.quiz.explanation;",
  "$('#quizFeedback').textContent=(right?'درست است. ':'دوباره تلاش کنید. ')+l.quiz.explanation;"),
 ("toast('Lesson complete. Keep your experiment evidence.');", "toast('درس کامل شد. شواهد آزمایش خود را نگه دارید.');"),
 ("toast('Choose an image under five megabytes.');", "toast('تصویری کمتر از پنج مگابایت انتخاب کنید.');"),
 ("download(l.id+'-evidence.md','# '+l.title+'\\n\\n'+(state.notes[l.id]||'No evidence notes yet.'));",
  "download(l.id+'-evidence.md','# '+l.title+'\\n\\n'+(state.notes[l.id]||'هنوز یادداشت شاهدی ثبت نشده است.'));"),
 ("append('\\nCourse commands:\\npython lab.py doctor\\npython lab.py lock\\npython lab.py infer --prompt \"Explain a token.\"\\npython mechanisms.py\\n\\nUse a lesson’s Practice tab for additional commands. This is a guided runner, not a system shell.\\n');",
  "append('\\nدستورهای دوره:\\npython lab.py doctor\\npython lab.py lock\\npython lab.py infer --prompt \"Explain a token.\"\\npython mechanisms.py\\n\\nبرای دستورهای بیشتر از زبانهٔ «تمرین» هر درس استفاده کنید. این یک اجراکنندهٔ هدایت‌شده است، نه پوستهٔ سیستم.\\n');"),
 ("$('#main').innerHTML=`<div class=\"empty-state\"><h1>Let’s reconnect your workspace.</h1><p>${esc(e.message)}</p><p>Keep the launcher window open, then refresh this page.</p></div>`;",
  "$('#main').innerHTML=`<div class=\"empty-state\"><h1>کارگاه را دوباره وصل کنیم.</h1><p>${esc(e.message)}</p><p>پنجرهٔ اجراکننده را باز نگه دارید و سپس این صفحه را تازه کنید.</p></div>`;"),
]

if __name__ == '__main__':
    sys.exit(0 if apply('public/app.js', PAIRS) else 1)
