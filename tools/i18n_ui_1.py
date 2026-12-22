#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ابزار جایگزینی رشته‌های رابط کاربری (فاز ۱: background.js و motion.js).

قواعد ایمنی:
* هر جفت (کهنه -> نو) باید دقیقاً یک بار در فایل پیدا شود.
* اگر رشتهٔ نو از قبل موجود باشد، جفت «انجام‌شده» تلقی و رد می‌شود (idempotent).
* در صورت خطا هیچ فایلی نوشته نمی‌شود.
"""
import sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

PAIRS = {
 'public/background.js': [
  ("dimmed?'Original video':'Dim video'", "dimmed?'ویدیوی اصلی':'تیره\u200cکردن ویدیو'"),
  ("dimmed?'Show original video brightness':'Dim background video for reading'", "dimmed?'نمایش روشنایی اصلی ویدیو':'تیره\u200cکردن ویدیوی پس\u200cزمینه برای مطالعه'"),
  ("dimmed?'Restore the original video brightness':'Use the dimmed reading background'", "dimmed?'بازگرداندن روشنایی اصلی ویدیو':'استفاده از پس\u200cزمینهٔ تیرهٔ مطالعه'"),
  ("playing?'Pause motion':'Play motion'", "playing?'توقف حرکت':'پخش حرکت'"),
  ("playing?'Pause background video':'Play background video'", "playing?'توقف ویدیوی پس\u200cزمینه':'پخش ویدیوی پس\u200cزمینه'"),
  ("backgroundMedia.matches&&backgroundPreference!=='on'?'Reduced motion is enabled. Play to opt in.':'Pause or play the decorative video background'",
   "backgroundMedia.matches&&backgroundPreference!=='on'?'حالت حرکت کاهش\u200cیافته فعال است. برای پخش، خودتان انتخاب کنید.':'توقف یا پخش ویدیوی تزئینی پس\u200cزمینه'"),
 ],
 'public/motion.js': [
  ("'attention-cache':{title:'See attention happen.',labels:['Query','Keys','Weights','Values','Output'],steps:[",
   "'attention-cache':{title:'توجه (attention) را زنده ببینید.',labels:['پرسش','کلیدها','وزن\u200cها','مقدارها','خروجی'],steps:["),
  ("'1 / 4 — Choose a query: the representation asking which available tokens matter.',",
   "'۱ / ۴ — یک پرسش (query) انتخاب کنید: نمایشی که می\u200cپرسد کدام توکن\u200cهای موجود اهمیت دارند.',"),
  ("'2 / 4 — Compare the query with each allowed key. Scale the scores and apply the attention mask.',",
   "'۲ / ۴ — پرسش را با هر کلید مجاز مقایسه کنید. امتیازها را مقیاس کنید و ماسک توجه (attention mask) را اعمال کنید.',"),
  ("'3 / 4 — Softmax converts the allowed scores into weights that sum to one.',",
   "'۳ / ۴ — تابع softmax امتیازهای مجاز را به وزن\u200cهایی تبدیل می\u200cکند که مجموعشان یک است.',"),
  ("'4 / 4 — Use those weights to combine the value vectors into the output for this query.'",
   "'۴ / ۴ — با همین وزن\u200cها بردارهای مقدار (value) را ترکیب کنید تا خروجی این پرسش ساخته شود.'"),
  ("'expert-routing':{title:'Follow a token through the experts.',labels:['Token','Router','Expert 1','Expert 2','Expert 3','Expert 4','Mix'],steps:[",
   "'expert-routing':{title:'یک توکن را در میان متخصص\u200cها دنبال کنید.',labels:['توکن','مسیریاب','متخصص ۱','متخصص ۲','متخصص ۳','متخصص ۴','ترکیب'],steps:["),
  ("'1 / 4 — A token representation enters the router.',", "'۱ / ۴ — نمایش یک توکن وارد مسیریاب (router) می\u200cشود.',"),
  ("'2 / 4 — The router scores the experts. In this top-1 teaching example, expert 1 is selected.',",
   "'۲ / ۴ — مسیریاب به متخصص\u200cها امتیاز می\u200cدهد. در این مثال آموزشی top-1، متخصص ۱ انتخاب می\u200cشود.',"),
  ("'3 / 4 — The selected expert processes the token. The other experts stay inactive for this token.',",
   "'۳ / ۴ — متخصص انتخاب\u200cشده توکن را پردازش می\u200cکند. بقیهٔ متخصص\u200cها برای این توکن غیرفعال می\u200cمانند.',"),
  ("'4 / 4 — Weight the selected output by its routing probability. All experts still occupy model memory.'",
   "'۴ / ۴ — خروجی انتخاب\u200cشده را با احتمال مسیریابی\u200cاش وزن\u200cدار کنید. همهٔ متخصص\u200cها همچنان حافظهٔ مدل را اشغال می\u200cکنند.'"),
  ("motionNode(10,92,'Token','input-node')+motionNode(148,92,'Router','router-node')+[0,1,2,3].map((n)=>motionNode(300,9+n*56,'Expert '+(n+1),'expert expert-'+n)).join('')+motionNode(462,92,'Mix','output-node')",
   "motionNode(10,92,'توکن','input-node')+motionNode(148,92,'مسیریاب','router-node')+['۱','۲','۳','۴'].map((n,i)=>motionNode(300,9+i*56,'متخصص '+n,'expert expert-'+i)).join('')+motionNode(462,92,'ترکیب','output-node')"),
  ("motionNode(10,43,'Query','input-node')+motionNode(10,139,'Keys','input-node')+motionNode(168,65,'Scores','router-node')+motionNode(290,65,'Weights','weights-node')+motionNode(290,161,'Values','value-node')+motionNode(462,113,'Output','output-node')",
   "motionNode(10,43,'پرسش','input-node')+motionNode(10,139,'کلیدها','input-node')+motionNode(168,65,'امتیازها','router-node')+motionNode(290,65,'وزن\u200cها','weights-node')+motionNode(290,161,'مقدارها','value-node')+motionNode(462,113,'خروجی','output-node')"),
  ("<span class=\"eyebrow\">A MOVING MENTAL MODEL</span>", "<span class=\"eyebrow\">یک مدل ذهنی متحرک</span>"),
  ("<span class=\"tag\">Conceptual illustration</span>", "<span class=\"tag\">تصویرسازی مفهومی</span>"),
  ("(id==='expert-routing'?'A token passes through a router to one of four experts; its output is weighted.':'A query and keys produce scores and weights; weighted values form an output.')",
   "(id==='expert-routing'?'یک توکن از میان یک مسیریاب به یکی از چهار متخصص می\u200cرود و خروجی آن وزن\u200cدار می\u200cشود.':'یک پرسش و چند کلید، امتیازها و وزن\u200cها را می\u200cسازند؛ مقدارهای وزن\u200cدار خروجی را شکل می\u200cدهند.')"),
  ("<button class=\"button secondary small\" data-motion=\"play\">Play explanation</button><button class=\"button secondary small\" data-motion=\"next\">Next step →</button><button class=\"text-button\" data-motion=\"reset\">Reset</button>",
   "<button class=\"button secondary small\" data-motion=\"play\">پخش توضیح</button><button class=\"button secondary small\" data-motion=\"next\">گام بعد ←</button><button class=\"text-button\" data-motion=\"reset\">از نو</button>"),
  ("Illustrative steps, not recorded model activations. ", "این گام\u200cها تصویری\u200cاند و فعال\u200cسازی واقعی مدل نیستند. "),
  ("\'Reduced motion is on. Use Next step to advance.\':\'Nothing plays until you choose Play.\'",
   "\'حالت حرکت کاهش\u200cیافته فعال است. با «گام بعد» پیش بروید.\':\'تا زمانی که «پخش توضیح» را نزنید چیزی اجرا نمی\u200cشود.\'"),
  ("section.querySelector('[data-motion=play]').textContent='Play explanation';", "section.querySelector('[data-motion=play]').textContent='پخش توضیح';"),
  ("section.querySelector('[data-motion=play]').textContent='Pause';", "section.querySelector('[data-motion=play]').textContent='توقف';"),
 ],
}


def apply(path_rel, pairs):
    path = ROOT / path_rel
    text = original = path.read_text(encoding='utf-8')
    problems = []
    applied = 0
    for old, new in pairs:
        count = text.count(old)
        if count == 0 and new in text:
            continue
        if count != 1:
            problems.append((count, old[:100]))
            continue
        text = text.replace(old, new)
        applied += 1
    if problems:
        for count, snippet in problems:
            print('MISS %s (count=%d): %s' % (path_rel, count, snippet), file=sys.stderr)
        return False
    if text != original:
        path.write_text(text, encoding='utf-8')
    print('OK   %s  (%d new, %d total pairs)' % (path_rel, applied, len(pairs)))
    return True


if __name__ == '__main__':
    ok = True
    for rel, pairs in PAIRS.items():
        ok = apply(rel, pairs) and ok
    sys.exit(0 if ok else 1)
