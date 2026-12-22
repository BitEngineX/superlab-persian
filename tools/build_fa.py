#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ساخت course.json فارسی از منبع انگلیسی + فایل‌های ترجمه.

منبع دست‌نخوردهٔ انگلیسی:  content/course.en.json
ترجمه‌ها:                  translations/fa/lessons/<id>.json
                           translations/fa/references/<key>.json
                           translations/fa/welcome.json

خروجی: public/course.json

هر فیلدی که ترجمه نشده باشد از انگلیسی پر می‌شود، بنابراین سایت در هر مرحله
از کار سالم و قابل استفاده می‌ماند. ساختار (شناسه‌ها، شماره‌ها، دستورها،
نشانی‌ها، پاسخ درست آزمون) همیشه از منبع انگلیسی گرفته می‌شود تا هیچ چیز
به‌هم نریزد.
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fa_fragments import finalize_html, isolate_math

ROOT = pathlib.Path(__file__).resolve().parent.parent
EN = ROOT / 'content' / 'course.en.json'
TR = ROOT / 'translations' / 'fa'
OUT = ROOT / 'public' / 'course.json'

TOPIC_FA = {
    'Architecture': 'معماری',
    'Assessment': 'ارزیابی پایانی',
    'Attention': 'توجه (attention)',
    'Benchmark literacy': 'سواد بنچمارک',
    'Capstone': 'پروژهٔ پایانی',
    'Classical models': 'مدل‌های کلاسیک',
    'Data engineering': 'مهندسی داده',
    'Decision systems': 'سامانه‌های تصمیم',
    'Deep learning': 'یادگیری عمیق',
    'Distillation': 'تقلیل (distillation)',
    'Engineering foundations': 'مبانی مهندسی',
    'Environment': 'محیط اجرا',
    'Evaluation': 'ارزیابی',
    'Fine-tuning': 'تنظیم دقیق (fine-tuning)',
    'Foundations': 'مبانی',
    'From scratch': 'از صفر',
    'Generative foundations': 'مبانی مولد',
    'Inference': 'استنتاج (inference)',
    'Inference systems': 'سامانه‌های استنتاج',
    'Judge reliability': 'اعتبار داور',
    'Landmark research': 'پژوهش ماندگار',
    'Language foundations': 'مبانی زبان',
    'Neural networks': 'شبکه‌های عصبی',
    'Optional cloud': 'ابر اختیاری',
    'Orientation': 'جهت‌گیری',
    'Policy gradients': 'گرادیان سیاست',
    'Post-training': 'آموزش پسین',
    'Preference learning': 'یادگیری ترجیح',
    'Pretraining': 'پیش‌آموزش',
    'Quantization': 'کوانتیزه‌سازی',
    'Reinforcement learning': 'یادگیری تقویتی',
    'Research mechanisms': 'سازوکارهای پژوهشی',
    'Retrieval': 'بازیابی (retrieval)',
    'Retrieval engineering': 'مهندسی بازیابی',
    'Reward design': 'طراحی پاداش',
    'Specialization': 'تخصصی‌سازی',
    'Training choices': 'انتخاب‌های آموزش',
    'Transfer learning': 'یادگیری انتقالی',
    'Unsupervised learning': 'یادگیری بدون‌ناظر',
    'Vision': 'بینایی ماشین',
}

SCOPE_FA = {
    'Cloud procedure and cost-planning activity; rental not executed in verification':
        'فعالیت رویهٔ ابری و برنامه‌ریزی هزینه؛ اجارهٔ ماشین در فرایند راستی‌آزمایی اجرا نشده است',
    'Design activity and decision assessment': 'فعالیت طراحی و سنجش تصمیم',
    'Design activity and evidence assessment': 'فعالیت طراحی و سنجش شواهد',
    'Design and explanation activity': 'فعالیت طراحی و توضیح',
    'Fictional data generation, auditing, and three trained classifier comparisons':
        'تولید دادهٔ ساختگی، حسابرسی داده و مقایسهٔ سه طبقه‌بند آموزش‌دیده',
    'Hardware-specific extension; graphics-processor execution not validated in the CPU release':
        'گسترش وابسته به سخت‌افزار؛ اجرای پردازندهٔ گرافیکی در نسخهٔ CPU اعتبارسنجی نشده است',
    'Interactive architecture and historical evidence; no model training':
        'معماری تعاملی و شواهد تاریخی؛ بدون آموزش مدل',
    'Local teaching implementation': 'پیاده‌سازی آموزشی محلی',
    'Local teaching implementation with measured outputs': 'پیاده‌سازی آموزشی محلی با خروجی‌های اندازه‌گیری‌شده',
    'Pretrain a tiny encoder, then compare three classification branches':
        'پیش‌آموزش یک کدگذار کوچک، سپس مقایسهٔ سه شاخهٔ طبقه‌بندی',
    'Retrieval evaluation plus real pretrained generation; no generator training':
        'ارزیابی بازیابی به‌همراه تولید واقعی با مدل پیش‌آموزش‌دیده؛ بدون آموزش مولد',
    'Run and evaluate a pretrained model': 'اجرا و ارزیابی یک مدل پیش‌آموزش‌دیده',
    'Simplified research mechanisms; not vendor-model reproductions':
        'سازوکارهای پژوهشی ساده‌شده؛ بازتولید مدل‌های تجاری نیست',
    'Simulated bias audit plus optional real pretrained local judge':
        'حسابرسی سوگیری شبیه‌سازی‌شده به‌همراه داور محلی واقعی و اختیاری',
    'Small numerical mechanism demonstration': 'نمایش عددی کوچک از یک سازوکار',
    'Tiny training from random weights, evaluation, and reload':
        'آموزش کوچک از وزن‌های تصادفی، ارزیابی و بازخوانی مدل',
}


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def load_meta():
    path = TR / 'meta.json'
    return load(path) if path.exists() else {}


def main():
    en = load(EN)
    meta = load_meta()
    lessons = en['lessons']
    missing = {'lesson': [], 'reference': [], 'welcome': False}
    report = []

    out_lessons = []
    for lesson in lessons:
        lid = lesson['id']
        path = TR / 'lessons' / (lid + '.json')
        tr = dict(meta.get(lid, {}))
        tr.update(load(path) if path.exists() else {})
        item = {
            'id': lid,
            'number': lesson['number'],
            'title': tr.get('title', lesson['title']),
            'description': tr.get('description', lesson['description']),
            'topic': TOPIC_FA.get(lesson['topic'], tr.get('topic', lesson['topic'])),
            'track': lesson['track'],                     # کلید داخلی، انگلیسی می‌ماند
            'kind': lesson['kind'],
            'scope': SCOPE_FA.get(lesson['scope'], tr.get('scope', lesson['scope'])),
            'html': None,   # پایین‌تر، پس از ادغام مراجع ساخته می‌شود
            'commands': lesson['commands'],               # دستورها هرگز ترجمه نمی‌شوند
            'quiz': same_quiz(lesson['quiz'], tr.get('quiz'), lid),
            'references': merge_refs(lesson.get('references') or [], tr.get('references')),
        }
        item['html'] = finalize_html(tr.get('html', lesson['html']), item['references'])
        item['translated'] = bool(tr.get('html'))
        if 'interactive' in lesson:
            item['interactive'] = lesson['interactive']
        if 'needs' in lesson:
            item['needs'] = lesson['needs']
        if 'source' in lesson:
            item['source'] = lesson['source']
        if 'saved_model' in lesson:
            item['saved_model'] = lesson['saved_model']
        out_lessons.append(item)

        got = sum(1 for k in ('title', 'description', 'html') if tr.get(k))
        report.append((lesson['number'], lid, got, 3, path.exists()))
        if not path.exists():
            missing['lesson'].append(lid)

    out_refs = {}
    for key, ref in en['references'].items():
        path = TR / 'references' / (key + '.json')
        tr = dict(meta.get(lid, {}))
        tr.update(load(path) if path.exists() else {})
        entry = {
            'title': tr.get('title', ref['title']),
            'html': isolate_math(tr.get('html', ref['html'])),
        }
        for extra in ref:
            if extra not in entry:
                entry[extra] = ref[extra]
        out_refs[key] = entry
        if not path.exists():
            missing['reference'].append(key)

    welcome_path = TR / 'welcome.json'
    welcome = en['welcome']
    if welcome_path.exists():
        welcome = isolate_math(load(welcome_path).get('html', welcome))
    else:
        missing['welcome'] = True

    data = {'lessons': out_lessons, 'references': out_refs, 'welcome': welcome}
    validate(lessons, data)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    done = sum(1 for r in report if r[2] == 3)
    print('نوشته شد: %s' % OUT.relative_to(ROOT))
    print('درس‌های کامل‌شده: %d از %d' % (done, len(report)))
    print('مراجع ترجمه‌شده: %d از %d' % (len(out_refs) - len(missing['reference']), len(out_refs)))
    print('مقدمه: %s' % ('ترجمه شده' if not missing['welcome'] else 'انگلیسی'))
    if missing['lesson']:
        print('درس‌های بدون ترجمه: %s' % ', '.join(missing['lesson']))
    if missing['reference']:
        print('مراجع بدون ترجمه: %s' % ', '.join(missing['reference']))


def same_quiz(en_quiz, tr_quiz, lid):
    """ساختار آزمون از منبع انگلیسی، متن از ترجمه؛ تعداد گزینه‌ها باید یکی باشد."""
    tr_quiz = tr_quiz or {}
    options = list(en_quiz['options'])
    tr_options = tr_quiz.get('options') or []
    if tr_options:
        if len(tr_options) != len(options):
            raise SystemExit('خطا در %s: تعداد گزینه‌های آزمون برابر نیست (%d != %d)'
                             % (lid, len(tr_options), len(options)))
        options = list(tr_options)
    return {
        'question': tr_quiz.get('question', en_quiz['question']),
        'options': options,
        'correct': en_quiz['correct'],
        'explanation': tr_quiz.get('explanation', en_quiz['explanation']),
    }


def merge_refs(en_refs, tr_refs):
    tr_refs = tr_refs or []
    out = []
    for i, ref in enumerate(en_refs):
        tr = tr_refs[i] if i < len(tr_refs) else {}
        out.append({
            'title': tr.get('title', ref['title']),
            'url': ref['url'],
            'why': tr.get('why', ref['why']),
        })
    return out


def validate(en_lessons, data):
    lessons = data['lessons']
    assert len(lessons) == len(en_lessons), 'تعداد درس‌ها تغییر کرده است'
    for got, want in zip(lessons, en_lessons):
        assert got['id'] == want['id'] and got['number'] == want['number'], 'ترتیب درس‌ها به‌هم خورده است: %s' % want['id']
        assert got['commands'] == want['commands'], 'دستورهای درس %s تغییر کرده‌اند' % want['id']
        assert got['track'] == want['track'], 'مسیر درس %s تغییر کرده است' % want['id']
        assert got['kind'] == want['kind'], 'نوع درس %s تغییر کرده است' % want['id']
        assert len(got['quiz']['options']) == len(want['quiz']['options']), 'گزینه‌های آزمون %s' % want['id']
        assert 0 <= got['quiz']['correct'] < len(got['quiz']['options']), 'پاسخ درست آزمون %s' % want['id']
        assert len(got['references']) == len(want['references']), 'مراجع درس %s' % want['id']
        for a, b in zip(got['references'], want['references']):
            assert a['url'] == b['url'], 'نشانی مرجع درس %s تغییر کرده است' % want['id']
    assert set(data['references']) == set(json.loads(EN.read_text(encoding='utf-8'))['references']), 'کلیدهای مرجع تغییر کرده‌اند'


if __name__ == '__main__':
    main()
