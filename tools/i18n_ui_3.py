#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فاز ۳: فارسی‌سازی رابط اصلی (public/interface.js)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from i18n_ui_1 import apply

PAIRS = [
 # --- مسیرهای یادگیری ---------------------------------------------------
 ("""const TRACKS = {
  'Foundations': {icon:'01', text:'Build intuition, choose a baseline, and learn the model families.', tone:'violet'},
  'Language models': {icon:'02', text:'Run a small model. Train, adapt, and inspect its predictions.', tone:'cyan'},
  'Build and retrieve': {icon:'03', text:'Build neural systems and connect them to useful evidence.', tone:'mint'},
  'Modern language engineering': {icon:'04', text:'Attention, post-training, evaluation, and model serving.', tone:'amber'}
};""",
  """const TRACKS = {
  'Foundations': {icon:'۰۱', text:'شهود بسازید، یک خط پایه انتخاب کنید و خانواده‌های مدل را بشناسید.', tone:'violet'},
  'Language models': {icon:'۰۲', text:'یک مدل کوچک را اجرا کنید. آموزش دهید، سازگار کنید و پیش‌بینی‌هایش را بررسی کنید.', tone:'cyan'},
  'Build and retrieve': {icon:'۰۳', text:'سامانه‌های عصبی بسازید و آن‌ها را به شواهد کاربردی وصل کنید.', tone:'mint'},
  'Modern language engineering': {icon:'۰۴', text:'توجه (attention)، آموزش پسین، ارزیابی و سرو کردن مدل.', tone:'amber'}
};
/* نام نمایشی مسیرها؛ کلیدهای اصلی انگلیسی می‌مانند تا منطق برنامه و
   ذخیرهٔ وضعیت در مرورگر دست‌نخورده بماند. */
const TRACK_FA = {'Foundations':'پایه‌ها','Language models':'مدل‌های زبانی','Build and retrieve':'ساخت و بازیابی','Modern language engineering':'مهندسی مدرن زبان'};
const trackName = t => TRACK_FA[t] || t;"""),

 ("(l.kind==='concept'?'Concept':'Runnable lab')", "(l.kind==='concept'?'مفهومی':'آزمایشگاه اجراشدنی')"),
 ("'<p class=\"search-empty\" role=\"status\">No matching lessons.</p>'", "'<p class=\"search-empty\" role=\"status\">درسی با این جست‌وجو پیدا نشد.</p>'"),
 ("$('#releaseLabel').textContent=(session.workspace?.name||'Midnight')+' · '+course.lessons.length+' lessons';",
  "$('#releaseLabel').textContent=(session.workspace?.name||'Midnight')+' · '+course.lessons.length+' درس';"),
 ("$('#releaseBadge').textContent=course.lessons.length+' lessons · '+(session.workspace?.name||'Midnight');",
  "$('#releaseBadge').textContent=course.lessons.length+' درس · '+(session.workspace?.name||'Midnight');"),
 ("'<details class=\"nav-group\" data-group=\"'+esc(t)+'\" '+(open?'open':'')+'><summary><span>'+esc(t)+'</span>",
  "'<details class=\"nav-group\" data-group=\"'+esc(t)+'\" '+(open?'open':'')+'><summary><span>'+esc(trackName(t))+'</span>"),

 # --- صفحهٔ اصلی --------------------------------------------------------
 ("$('#breadcrumb').textContent='Learning workspace';", "$('#breadcrumb').textContent='کارگاه یادگیری';"),
 ("/ LEARNING TRACK</span><h3>'+esc(t)+'</h3><p>'+info.text", "/ مسیر یادگیری</span><h3>'+esc(trackName(t))+'</h3><p>'+info.text"),
 ("<div class=\"track-bottom\"><span>'+n+' of '+items.length+' complete</span>",
  "<div class=\"track-bottom\"><span>'+n+' از '+items.length+' کامل شده</span>"),
 ("aria-label=\"'+esc(t)+' completion\"></progress>", "aria-label=\"پیشرفت مسیر \"+esc(trackName(t))+\"\"></progress>"),
 ("<span class=\"eyebrow\">YOUR MACHINE LEARNING WORKSPACE</span><h1>Build models.<br><em>Understand every step.</em></h1><p class=\"page-desc\">From your first gradient to modern language engineering. Read the idea, run the experiment, and keep the evidence.</p>",
  "<span class=\"eyebrow\">کارگاه یادگیری ماشین شما</span><h1>مدل بسازید.<br><em>هر گام را بفهمید.</em></h1><p class=\"page-desc\">از نخستین گرادیان تا مهندسی مدرن زبان. ایده را بخوانید، آزمایش را اجرا کنید و شواهد را نگه دارید.</p>"),
 ("(done||state.last?'Continue learning':'Start your first lab')", "(done||state.last?'ادامهٔ یادگیری':'شروع نخستین آزمایش')"),
 (">Explore the research</a>", ">پژوهش‌ها را ببینید</a>"),
 ("LOCAL PYTHON <span>·</span> '+total+' LESSONS <span>·</span> YOUR OWN EXPERIMENTS</div>",
  "پایتون محلی <span>·</span> '+total+' درس <span>·</span> آزمایش‌های خودتان</div>"),
 ("<span class=\"eyebrow\">UP NEXT</span><span class=\"tag\">Lesson '+String(next.number).padStart(2,'0')+'</span>",
  "<span class=\"eyebrow\">گام بعدی</span><span class=\"tag\">درس '+String(next.number).padStart(2,'0')+'</span>"),
 (">Open lesson →</a></section>",
  "\" class=\"button secondary\" href=\"#lesson/'+next.id+'\">بازکردن درس ←</a></section>"),
 ("<span class=\"stat-label\">YOUR PROGRESS</span><div class=\"stat-value\">'+done+' <small>/ '+total+' complete</small>",
  "<span class=\"stat-label\">پیشرفت شما</span><div class=\"stat-value\">'+done+' <small>از '+total+' کامل</small>"),
 ("<span class=\"stat-label\">RESEARCH & REFERENCE</span><div class=\"stat-value\">'+Object.keys(course.references).length+' <small>connected guides</small></div><a class=\"text-link\" href=\"#ref/research-landmarks\">Trace the ideas →</a>",
  "<span class=\"stat-label\">پژوهش و مرجع</span><div class=\"stat-value\">'+faNum(Object.keys(course.references).length)+' <small>راهنمای پیوسته</small></div><a class=\"text-link\" href=\"#ref/research-landmarks\">ایده‌ها را دنبال کنید ←</a>"),
 ("<span class=\"stat-label\">LOCAL RUNTIME</span><div class=\"stat-value\">'+(session.runtime.ready?'Ready to run':'Setup needed')+'</div><p class=\"stat-note\">Python '+esc(session.runtime.python||'')+' · CPU by default</p>",
  "<span class=\"stat-label\">محیط اجرای محلی</span><div class=\"stat-value\">'+(session.runtime.ready?'آمادهٔ اجرا':'نیازمند راه‌اندازی')+'</div><p class=\"stat-note\">پایتون '+esc(faNum(session.runtime.python||''))+' · به‌طور پیش‌فرض پردازنده (CPU)</p>"),
 ("<span class=\"eyebrow\">CHOOSE YOUR NEXT SKILL</span><h2>Four paths. One connected lab.</h2></div><a class=\"text-link\" href=\"#ref/ml-atlas\">View the model atlas →</a>",
  "<span class=\"eyebrow\">مهارت بعدی خود را انتخاب کنید</span><h2>چهار مسیر. یک آزمایشگاه به‌هم‌پیوسته.</h2></div><a class=\"text-link\" href=\"#ref/ml-atlas\">دیدن اطلس مدل‌ها ←</a>"),
 ("<summary><span>Browse the lesson catalog</span><small>'+total+' lessons</small></summary>",
  "<summary><span>مرور فهرست درس‌ها</span><small>'+total+' درس</small></summary>"),
 ("['All',...trackList()].map(t=>'<button class=\"button secondary small '+(t===trackFilter?'selected':'')+'\" data-action=\"track\" data-track=\"'+esc(t)+'\">'+esc(t)+'</button>')",
  "['All',...trackList()].map(t=>'<button class=\"button secondary small '+(t===trackFilter?'selected':'')+'\" data-action=\"track\" data-track=\"'+esc(t)+'\">'+(t==='All'?'همه':esc(trackName(t)))+'</button>')"),
 ("<a class=\"resource-card\" href=\"#workbench\"><span class=\"resource-icon cyan\">&gt;_</span><div><h3>Your Python workbench</h3><p>Write, run, inspect, repeat.</p></div><span>↗</span></a><a class=\"resource-card\" href=\"#ref/research-landmarks\"><span class=\"resource-icon violet\">⌕</span><div><h3>The ideas behind the models</h3><p>Landmark papers, connected to your lessons.</p></div><span>↗</span></a><a class=\"resource-card\" href=\"#workspace\"><span class=\"resource-icon mint\">◇</span><div><h3>Know your workspace</h3><p>Release, source folder, and upgrade guidance.</p></div><span>↗</span></a>",
  "<a class=\"resource-card\" href=\"#workbench\"><span class=\"resource-icon cyan\">&gt;_</span><div><h3>میزکار پایتون شما</h3><p>بنویسید، اجرا کنید، بررسی کنید، تکرار کنید.</p></div><span>↗</span></a><a class=\"resource-card\" href=\"#ref/research-landmarks\"><span class=\"resource-icon violet\">⌕</span><div><h3>ایده‌های پشت مدل‌ها</h3><p>مقاله‌های ماندگار، پیوسته به درس‌های شما.</p></div><span>↗</span></a><a class=\"resource-card\" href=\"#workspace\"><span class=\"resource-icon mint\">◇</span><div><h3>کارگاه خود را بشناسید</h3><p>نسخه، پوشهٔ منبع و راهنمای به‌روزرسانی.</p></div><span>↗</span></a>"),

 # --- صفحهٔ «دربارهٔ این کارگاه» ----------------------------------------
 ("$('#breadcrumb').textContent='About this workspace';", "$('#breadcrumb').textContent='دربارهٔ این کارگاه';"),
 ("<article class=\"reading\"><h1>Restart the updated server</h1><p>This frontend is connected to an older server. Stop the launcher with Ctrl+C and run start-lab.cmd from the newly extracted folder.</p></article>",
  "<article class=\"reading\"><h1>سرور به‌روزشده را دوباره اجرا کنید</h1><p>این رابط به یک سرور قدیمی وصل است. اجراکننده را با Ctrl+C متوقف کنید و start-lab.cmd را از پوشهٔ تازه استخراج‌شده اجرا کنید.</p></article>"),
 ("<span class=\"eyebrow\">KNOW WHAT IS RUNNING</span><h1 class=\"page-title\">About this workspace.</h1><p class=\"page-desc\">This information comes from the Python process serving this page.</p>",
  "<span class=\"eyebrow\">بدانید چه چیزی در حال اجراست</span><h1 class=\"page-title\">دربارهٔ این کارگاه.</h1><p class=\"page-desc\">این اطلاعات از فرایند پایتونی می‌آید که همین صفحه را سرو می‌کند.</p>"),
 ("[['Release',w.release],['Course',w.lessons+' lessons · '+w.references+' reference guides'],['Serving folder',w.project_folder],['Catalog file',w.catalog_file],['Python executable',w.python]]",
  "[['نسخه',w.release],['دوره',w.lessons+' درس · '+w.references+' راهنمای مرجع'],['پوشهٔ سروکننده',w.project_folder],['فایل فهرست',w.catalog_file],['برنامهٔ اجرایی پایتون',w.python]]"),
 ("<div class=\"callout warning\"><strong>Catalog and release differ.</strong><p>This release expects '+w.expected_lessons+' lessons. Run <code>python build_course.py</code> in the serving folder, then restart.</p></div>",
  "<div class=\"callout warning\"><strong>فهرست درس‌ها با نسخه هم‌خوان نیست.</strong><p>این نسخه '+w.expected_lessons+' درس انتظار دارد. دستور <code>python build_course.py</code> را در پوشهٔ سروکننده اجرا کنید و سپس دوباره راه بیندازید.</p></div>"),
 ("'<div class=\"callout success\"><strong>✓ The catalog matches this release.</strong></div>'",
  "'<div class=\"callout success\"><strong>✓ فهرست درس‌ها با این نسخه هم‌خوان است.</strong></div>'"),
 ("<h2>Why would another copy show 34 lessons?</h2><p>Each extracted folder is a separate copy. GitHub updates and new ZIP downloads do not change an already-running Python server. A server still listening on port 8765 can continue to serve the old folder.</p><ol><li>Stop your old launcher window with <strong>Ctrl+C</strong>.</li><li>Extract the entire updated archive to a separate folder. Keep the old folder as your backup.</li><li>Open the new folder containing <code>server.py</code> and <code>start-lab.cmd</code>, then launch it. Reuse an existing environment with <code>SML_LAB_PYTHON</code> if needed.</li><li>Open the address printed by the launcher. Check the release and serving folder here.</li></ol><p>Your browser progress stays associated with the exact address and browser profile. Keep using <code>http://localhost:8765</code> for the same progress. Copy your existing <code>lab/outputs</code>, <code>lab/inputs</code>, and <code>runs</code> into a fresh folder only when the destination is empty; retain your original backup. Do not move a virtual environment: point to its existing interpreter instead.</p><p><a href=\"#ref/windows\">Read the full Windows setup guide →</a></p>",
  "<h2>چرا یک نسخهٔ دیگر ۳۴ درس نشان می‌دهد؟</h2><p>هر پوشهٔ استخراج‌شده یک نسخهٔ جداست. به‌روزرسانی‌های GitHub و ZIPهای تازه، سرور پایتونیِ در حال اجرا را تغییر نمی‌دهند. سروری که هنوز به پورت 8765 گوش می‌دهد می‌تواند همان پوشهٔ قدیمی را سرو کند.</p><ol><li>پنجرهٔ اجراکنندهٔ قدیمی را با <strong>Ctrl+C</strong> ببندید.</li><li>کل بستهٔ به‌روزشده را در پوشه‌ای جدا استخراج کنید. پوشهٔ قدیمی را به‌عنوان نسخهٔ پشتیبان نگه دارید.</li><li>پوشهٔ تازه را که شامل <code>server.py</code> و <code>start-lab.cmd</code> است باز کنید و اجرا کنید. در صورت نیاز با <code>SML_LAB_PYTHON</code> از محیط موجود استفاده کنید.</li><li>نشانی‌ای را که اجراکننده چاپ می‌کند باز کنید. نسخه و پوشهٔ سروکننده را همین‌جا بررسی کنید.</li></ol><p>پیشرفت مرورگر شما به همان نشانی و همان نمایهٔ مرورگر گره خورده است. برای حفظ پیشرفت، از <code>http://localhost:8765</code> استفاده کنید. پوشه‌های <code>lab/outputs</code>، <code>lab/inputs</code> و <code>runs</code> را فقط زمانی به پوشهٔ تازه کپی کنید که مقصد خالی باشد و نسخهٔ پشتیبان اصلی را نگه دارید. محیط مجازی را جابه‌جا نکنید؛ به مفسر موجود آن اشاره کنید.</p><p><a href=\"#ref/windows\">راهنمای کامل راه‌اندازی ویندوز را بخوانید ←</a></p>"),

 # --- میزکار ------------------------------------------------------------
 ("guide.innerHTML='<span class=\"eyebrow\">YOUR EXPERIMENT LOOP</span><h2>One change at a time.</h2><ol class=\"build-steps\"><li><strong>Predict</strong><p>Write down what you expect to change.</p></li><li><strong>Run</strong><p>Choose an example, edit the code, and run Python.</p></li><li><strong>Inspect</strong><p>Read the actual process output in the console below.</p></li><li><strong>Keep evidence</strong><p>Save the script and log. Compare model reports in Results.</p></li></ol><a class=\"button secondary full\" href=\"#results\">View experiment results →</a>'",
  "guide.innerHTML='<span class=\"eyebrow\">چرخهٔ آزمایش شما</span><h2>هر بار یک تغییر.</h2><ol class=\"build-steps\"><li><strong>پیش‌بینی</strong><p>بنویسید فکر می‌کنید چه چیزی تغییر می‌کند.</p></li><li><strong>اجرا</strong><p>یک نمونه انتخاب کنید، کد را ویرایش کنید و پایتون را اجرا کنید.</p></li><li><strong>بررسی</strong><p>خروجی واقعی فرایند را در کنسول پایین بخوانید.</p></li><li><strong>نگه‌داشتن شواهد</strong><p>اسکریپت و گزارش را ذخیره کنید. گزارش‌های مدل را در «نتایج» مقایسه کنید.</p></li></ol><a class=\"button secondary full\" href=\"#results\">دیدن نتایج آزمایش‌ها ←</a>'"),
 ("copy.textContent='Copy code';", "copy.textContent='کپی کد';"),
 ("data-target=\"'+block.id+'\">Copy</button>", "data-target=\"'+block.id+'\">کپی</button>"),
 ("outline.setAttribute('aria-label','On this page');outline.innerHTML='<span class=\"eyebrow\">ON THIS PAGE</span>'",
  "outline.setAttribute('aria-label','در این صفحه');outline.innerHTML='<span class=\"eyebrow\">در این صفحه</span>'"),

 # --- تشخیص نوع بلوک‌های آموزشی: کلیدواژه‌های فارسی هم اضافه شد ---------
 ("if(/worked|numerical|example/.test(text))", "if(/worked|numerical|example|نمونهٔ حل‌شده|حل‌شده|مثال عددی|نمونهٔ عددی|برای نمونه/.test(text))"),
 ("else if(/assessment|checkpoint|explain/.test(text))", "else if(/assessment|checkpoint|explain|ارزیابی|ایستگاه بررسی|توضیح دهید|شرح دهید/.test(text))"),
 ("else if(/limitation|warning|scope|production/.test(text))", "else if(/limitation|warning|scope|production|محدودیت|هشدار|دامنهٔ کاربرد|محیط واقعی|تولیدی/.test(text))"),
 ("else if(/algorithm|build from|change one|inspect/.test(text))", "else if(/algorithm|build from|change one|inspect|الگوریتم|بسازید|یک تغییر|بررسی کنید/.test(text))"),
 ("<span>INTERACTIVE DIAGRAM</span>", "<span>نمودار تعاملی</span>"),
 ("data-target=\"'+box.id+'\">Expand ↗</button>", "data-target=\"'+box.id+'\">بزرگ‌نمایی ↗</button>"),
 ("if(/\\b(input|data|tokens|queries|keys|values)\\b/.test(t))role='input';", "if(/\\b(input|data|tokens|queries|keys|values)\\b|ورودی|داده|توکن|پرسش|کلید|مقدار/.test(t))role='input';"),
 ("else if(/\\b(loss|gradient|reward|objective)\\b/.test(t))role='signal';", "else if(/\\b(loss|gradient|reward|objective)\\b|زیان|گرادیان|پاداش|هدف/.test(t))role='signal';"),
 ("else if(/\\b(output|prediction|answer|completion)\\b/.test(t))role='output';", "else if(/\\b(output|prediction|answer|completion)\\b|خروجی|پیش‌بینی|پاسخ|تکمیل/.test(t))role='output';"),

 # --- پژوهش‌های ماندگار -------------------------------------------------
 ("$('#breadcrumb').textContent='Landmark research';", "$('#breadcrumb').textContent='پژوهش‌های ماندگار';"),
 ("const topic=h.previousElementSibling?.textContent||'Research';", "const topic=h.previousElementSibling?.textContent||'پژوهش';"),
 ("<span class=\"eyebrow\">THE IDEAS BEHIND THE MODELS</span><h1 class=\"page-title\">Landmark research.</h1><p class=\"page-desc\">Follow the questions that shaped machine learning. Each paper connects an idea to something you can study or build in the lab. This is a curated reading path; the small teaching exercises are not reproductions of full research results.</p>",
  "<span class=\"eyebrow\">ایده‌های پشت مدل‌ها</span><h1 class=\"page-title\">پژوهش‌های ماندگار.</h1><p class=\"page-desc\">پرسش‌هایی را دنبال کنید که یادگیری ماشین را شکل دادند. هر مقاله یک ایده را به چیزی وصل می‌کند که می‌توانید در آزمایشگاه بخوانید یا بسازید. این یک مسیر مطالعهٔ گزیده است؛ تمرین‌های کوچک آموزشی بازتولید نتایج کامل پژوهش نیستند.</p>"),
 ("<label>Find a paper<input id=\"researchSearch\" type=\"search\" value=\"'+esc(researchQuery)+'\" placeholder=\"Attention, LoRA, reinforcement…\"></label><label>Research area<select id=\"researchTopic\"><option>All</option>",
  "<label>یافتن یک مقاله<input id=\"researchSearch\" type=\"search\" value=\"'+esc(researchQuery)+'\" placeholder=\"توجه، LoRA، یادگیری تقویتی…\"></label><label>حوزهٔ پژوهش<select id=\"researchTopic\"><option>همه</option>"),
 ("<div class=\"paper-connection\"><span>IN YOUR LAB</span><p>'+r.connection+'</p></div>",
  "<div class=\"paper-connection\"><span>در آزمایشگاه شما</span><p>'+r.connection+'</p></div>"),
 ("<p class=\"lesson-note\"><a href=\"/download/research.md\">Download the complete reference guide →</a></p>",
  "<p class=\"lesson-note\"><a href=\"/download/research.md\">دریافت راهنمای کامل مرجع (انگلیسی) ←</a></p>"),
 ("$('#researchCount').textContent=visible+' of '+cards.length+' references';", "$('#researchCount').textContent=faNum(visible)+' از '+faNum(cards.length)+' مرجع';"),

 # --- نتایج آزمایش‌ها --------------------------------------------------
 ("$('#breadcrumb').textContent='Experiment results';$('#main').innerHTML='<p class=\"loading\">Reading your experiment reports…</p>';",
  "$('#breadcrumb').textContent='نتایج آزمایش‌ها';$('#main').innerHTML='<p class=\"loading\">در حال خواندن گزارش‌های آزمایش شما…</p>';"),
 ("r.data.reload_verified===true?'✓ Reload verified':r.data.reload_verified===false?'! Reload check failed':'Recorded measurements'",
  "r.data.reload_verified===true?'✓ بازخوانی تأیید شد':r.data.reload_verified===false?'! بررسی بازخوانی ناموفق بود':'اندازه‌گیری‌های ثبت‌شده'"),
  ("<strong>Interpretation limits:</strong> ", "<strong>محدودیت‌های تفسیر:</strong> "),
 ("esc(r.data.split||'Measured run')", "esc(r.data.split||'اجرای اندازه‌گیری‌شده')"),
 ("esc((r.data.experiment||'Language model evaluation').replaceAll('-',' '))", "esc((r.data.experiment||'ارزیابی مدل زبانی').replaceAll('-',' '))"),
 ("<span class=\"eyebrow\">COMPARE YOUR EVIDENCE</span><h2>Baseline and experiment.</h2>",
  "<span class=\"eyebrow\">شواهد خود را مقایسه کنید</span><h2>خط پایه و آزمایش.</h2>"),
 ("['Baseline','Experiment'].map((label,n)=>'<label>'+label+'<select id=\"compare'+label+'\"",
  "['Baseline','Experiment'].map((label,n)=>'<label>'+(label==='Baseline'?'خط پایه':'آزمایش')+'<select id=\"compare'+label+'\""),
 ("'<p class=\"callout warning\">Choose reports from the same experiment and evaluation split. Different tasks or partitions are not directly comparable.</p>'",
  "'<p class=\"callout warning\">گزارش‌هایی از یک آزمایش و یک تقسیم ارزیابی انتخاب کنید. وظیفه‌ها یا بخش‌های متفاوت مستقیماً قابل مقایسه نیستند.</p>'"),
 ("'<p class=\"lesson-note\">A shared metric name does not guarantee a fair comparison. Check dataset, units, model, seed, sampling, and settings in both raw reports. Positive change means a larger number, not necessarily a better result.</p>",
  "'<p class=\"lesson-note\">هم‌نامی یک سنجه، مقایسهٔ منصفانه را تضمین نمی‌کند. مجموعه‌داده، واحدها، مدل، seed، نمونه‌گیری و تنظیمات را در هر دو گزارش خام بررسی کنید. «تغییر مثبت» یعنی عدد بزرگ‌تر، نه لزوماً نتیجهٔ بهتر.</p>"),
 ("<thead><tr><th>Measurement</th><th>Baseline</th><th>Experiment</th><th>Change</th></tr></thead>",
  "<thead><tr><th>سنجه</th><th>خط پایه</th><th>آزمایش</th><th>تغییر</th></tr></thead>"),
 ("'<p>No shared numeric metrics.</p>'", "'<p>سنجهٔ عددی مشترکی وجود ندارد.</p>'"),
 ("<span class=\"eyebrow\">YOUR EXPERIMENT NOTEBOOK</span><h1 class=\"page-title\">Make the evidence visible.</h1><p class=\"page-desc\">Actual measurements from your own runs. Inspect the results, compare a change, and keep the limitations in view.</p>",
  "<span class=\"eyebrow\">دفتر آزمایش شما</span><h1 class=\"page-title\">شواهد را دیدنی کنید.</h1><p class=\"page-desc\">اندازه‌گیری‌های واقعی از اجراهای خودتان. نتایج را بررسی کنید، یک تغییر را مقایسه کنید و محدودیت‌ها را در نظر داشته باشید.</p>"),
 ("<h3>Saved reports</h3><div class=\"metric\">'+data.length+'</div><p>Most recent reports in this project</p>",
  "<h3>گزارش‌های ذخیره‌شده</h3><div class=\"metric\">'+faNum(data.length)+'</div><p>تازه‌ترین گزارش‌های این پروژه</p>"),
 ("<h3>Verified reloads</h3><div class=\"metric\">'+data.filter(r=>r.data.reload_verified===true).length+'</div><p>Reports explicitly confirming model reload</p>",
  "<h3>بازخوانی‌های تأییدشده</h3><div class=\"metric\">'+faNum(data.filter(r=>r.data.reload_verified===true).length)+'</div><p>گزارش‌هایی که بازخوانی مدل را صریحاً تأیید می‌کنند</p>"),
 ("<h3>Next step</h3><div class=\"metric metric-label\">Compare.</div><p>Look beyond the training loss.</p>",
  "<h3>گام بعدی</h3><div class=\"metric metric-label\">مقایسه کنید.</div><p>فراتر از زیان آموزش را ببینید.</p>"),
 ("<div class=\"section-heading\"><h2>Saved measurements</h2><button class=\"button secondary small\" data-action=\"refresh\">Refresh ↻</button></div>",
  "<div class=\"section-heading\"><h2>اندازه‌گیری‌های ذخیره‌شده</h2><button class=\"button secondary small\" data-action=\"refresh\">تازه‌سازی ↻</button></div>"),
 ("<summary>Inspect settings and raw report</summary>", "<summary>بررسی تنظیمات و گزارش خام</summary>"),
 ("<h2>Your first result starts with a baseline.</h2><p>Run an experiment to produce measurements here. Course reference results remain separate from your own work.</p><a class=\"button primary\" href=\"#lesson/baseline\">Run a baseline →</a>",
  "<h2>نخستین نتیجهٔ شما با یک خط پایه آغاز می‌شود.</h2><p>یک آزمایش اجرا کنید تا اندازه‌گیری‌ها اینجا ساخته شوند. نتایج مرجع دوره جدا از کار خودتان می‌مانند.</p><a class=\"button primary\" href=\"#lesson/baseline\">اجرای یک خط پایه ←</a>"),

 # --- تم و کپی ---------------------------------------------------------
 ("$('#themeToggle').textContent=theme==='dark'?'Light theme':'Dark theme';$('#themeToggle').setAttribute('aria-label','Switch to '+(theme==='dark'?'light':'dark')+' theme');",
  "$('#themeToggle').textContent=theme==='dark'?'پوستهٔ روشن':'پوستهٔ تیره';$('#themeToggle').setAttribute('aria-label','تغییر به پوستهٔ '+(theme==='dark'?'روشن':'تیره'));"),
 ("toast('Copied to clipboard.');", "toast('در حافظهٔ موقت کپی شد.');"),
 ("toast('Clipboard is unavailable. Select the code and copy it manually.');", "toast('دسترسی به حافظهٔ موقت ممکن نیست. کد را انتخاب و دستی کپی کنید.');"),
 ]

if __name__ == '__main__':
    sys.exit(0 if apply('public/interface.js', PAIRS) else 1)
