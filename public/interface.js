'use strict';
/* Local interface helpers. No remote fonts, editors, analytics, or CDN calls. */
function faNum(v){return String(v).replace(/[0-9]/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);}
const TRACKS = {
  'Foundations': {icon:'۰۱', text:'شهود بسازید، یک خط پایه انتخاب کنید و خانواده‌های مدل را بشناسید.', tone:'violet'},
  'Language models': {icon:'۰۲', text:'یک مدل کوچک را اجرا کنید. آموزش دهید، سازگار کنید و پیش‌بینی‌هایش را بررسی کنید.', tone:'cyan'},
  'Build and retrieve': {icon:'۰۳', text:'سامانه‌های عصبی بسازید و آن‌ها را به شواهد کاربردی وصل کنید.', tone:'mint'},
  'Modern language engineering': {icon:'۰۴', text:'توجه (attention)، آموزش پسین، ارزیابی و سرو کردن مدل.', tone:'amber'}
};
/* نام نمایشی مسیرها؛ کلیدهای اصلی انگلیسی می‌مانند تا منطق برنامه و
   ذخیرهٔ وضعیت در مرورگر دست‌نخورده بماند. */
const TRACK_FA = {'Foundations':'پایه‌ها','Language models':'مدل‌های زبانی','Build and retrieve':'ساخت و بازیابی','Modern language engineering':'مهندسی مدرن زبان'};
const trackName = t => TRACK_FA[t] || t;
/* نام فارسی نسخهٔ منتشرشده؛ شناسهٔ نسخه دست‌نخورده می‌ماند. */
const RELEASE_FA = {'Transformer Explorer — Labeled Depth Stacks':'کاوشگر ترنسفورمر — پشته‌های عمقی برچسب‌دار'};
const releaseName = n => RELEASE_FA[n] || n;
let navQuery='', researchTopic='All', researchQuery='', resultReports=[], diagramScale=1;
function trackList(){return Object.keys(TRACKS).filter(t=>course.lessons.some(l=>l.track===t));}
function completed(items){return items.filter(l=>state.done.includes(l.id)).length;}
function nextLesson(items=course.lessons){return items.find(l=>l.id===state.last&&!state.done.includes(l.id))||items.find(l=>!state.done.includes(l.id))||items[0];}
function renderNavigation(){
  $('#lessonCount').textContent=faNum(course.lessons.length);
  const current=route(), active=course.lessons.find(l=>current==='lesson/'+l.id), q=navQuery.toLowerCase();
  $('#lessonNav').innerHTML=trackList().map(t=>{
    const all=course.lessons.filter(l=>l.track===t);
    const visible=all.filter(l=>(l.title+' '+l.topic+' '+l.html.replace(/<[^>]*>/g,' ')).toLowerCase().includes(q));
    if(!visible.length)return '';
    const open=q||active?.track===t||(state.navOpen||[]).includes(t)||(!active&&nextLesson()?.track===t);
    return '<details class="nav-group" data-group="'+esc(t)+'" '+(open?'open':'')+'><summary><span>'+esc(trackName(t))+'</span><small>'+faNum(completed(all))+'/'+faNum(all.length)+'</small></summary>'+visible.map(l=>
      '<a href="#lesson/'+l.id+'" class="lesson-link '+(current==='lesson/'+l.id?'active ':'')+(state.done.includes(l.id)?'done':'')+'" '+(current==='lesson/'+l.id?'aria-current="page"':'')+'><span class="lesson-number">'+(state.done.includes(l.id)?'✓':faNum(String(l.number).padStart(2,'0')))+'</span><span>'+esc(l.title)+'<small class="nav-kind">'+(l.kind==='concept'?'مفهومی':'آزمایشگاه اجراشدنی')+'</small></span></a>').join('')+'</details>';
  }).join('')||'<p class="search-empty" role="status">درسی با این جست‌وجو پیدا نشد.</p>';
  document.querySelectorAll('[data-nav]').forEach(a=>a.classList.toggle('active',a.dataset.nav===current));
  $('#sidebar').classList.remove('open');$('#menuButton').setAttribute('aria-expanded','false');
  $('#releaseLabel').textContent=releaseName(session.workspace?.name||'Midnight')+' · '+faNum(course.lessons.length)+' درس';
  $('#releaseBadge').textContent=faNum(course.lessons.length)+' درس · '+releaseName(session.workspace?.name||'Midnight');
}
function lessonCard(l){
  return '<a class="course-card '+(state.done.includes(l.id)?'done':'')+'" href="#lesson/'+l.id+'"><span class="index">'+(state.done.includes(l.id)?'✓':faNum(String(l.number).padStart(2,'0')))+'</span><div><span class="kind-tag '+l.kind+'">'+kindLabel(l)+'</span><h3>'+esc(l.title)+'</h3><p>'+esc(l.description)+'</p></div><span class="card-meta">'+esc(l.topic)+'<span>↗</span></span></a>';
}
function renderHome(){
  const next=nextLesson(), done=completed(course.lessons), total=course.lessons.length;
  $('#breadcrumb').textContent='کارگاه یادگیری';
  const cards=trackList().map(t=>{const items=course.lessons.filter(l=>l.track===t),n=completed(items),info=TRACKS[t];
    return '<button class="track-card '+info.tone+'" data-action="track" data-track="'+esc(t)+'"><span class="track-number">'+info.icon+' / مسیر یادگیری</span><h3>'+esc(trackName(t))+'</h3><p>'+info.text+'</p><div class="track-bottom"><span>'+faNum(n)+' از '+faNum(items.length)+' کامل شده</span><span aria-hidden="true">↗</span></div><progress max="'+items.length+'" value="'+n+'" aria-label="پیشرفت مسیر "+esc(trackName(t))+""></progress></button>';}).join('');
  return '<section class="hero"><div><span class="eyebrow">کارگاه یادگیری ماشین شما</span><h1>مدل بسازید.<br><em>هر گام را بفهمید.</em></h1><p class="page-desc">از نخستین گرادیان تا مهندسی مدرن زبان. ایده را بخوانید، آزمایش را اجرا کنید و شواهد را نگه دارید.</p><div class="hero-actions"><a class="button primary" href="#lesson/'+next.id+'">'+(done||state.last?'ادامهٔ یادگیری':'شروع نخستین آزمایش')+' <span>↗</span></a><a class="button secondary" href="#ref/research-landmarks">پژوهش‌ها را ببینید</a></div><div class="hero-meta"><span class="status-dot"></span> پایتون محلی <span>·</span> '+faNum(total)+' درس <span>·</span> آزمایش‌های خودتان</div></div></section>'+
  '<section class="resume-strip"><div><span class="eyebrow">گام بعدی</span><span class="tag">درس '+faNum(String(next.number).padStart(2,'0'))+'</span></div><div><h2>'+esc(next.title)+'</h2><p>'+esc(next.description)+'</p></div><a class="button secondary" href="#lesson/'+next.id+'"" class="button secondary" href="#lesson/'+next.id+'">بازکردن درس ←</a></section>'+
  '<section class="stats" aria-label="Course status"><div class="stat-card"><span class="stat-label">پیشرفت شما</span><div class="stat-value">'+faNum(done)+' <small>از '+faNum(total)+' کامل</small></div><progress class="course-progress" value="'+done+'" max="'+total+'"></progress></div><div class="stat-card"><span class="stat-label">پژوهش و مرجع</span><div class="stat-value">'+faNum(Object.keys(course.references).length)+' <small>راهنمای پیوسته</small></div><a class="text-link" href="#ref/research-landmarks">ایده‌ها را دنبال کنید ←</a></div><div class="stat-card"><span class="stat-label">محیط اجرای محلی</span><div class="stat-value">'+(session.runtime.ready?'آمادهٔ اجرا':'نیازمند راه‌اندازی')+'</div><p class="stat-note">پایتون '+esc(faNum(session.runtime.python||''))+' · به‌طور پیش‌فرض پردازنده (CPU)</p></div></section>'+
  '<section><div class="section-heading"><div><span class="eyebrow">مهارت بعدی خود را انتخاب کنید</span><h2>چهار مسیر. یک آزمایشگاه به‌هم‌پیوسته.</h2></div><a class="text-link" href="#ref/ml-atlas">دیدن اطلس مدل‌ها ←</a></div><div class="track-grid">'+cards+'</div></section>'+
  '<details id="lessonCatalog" class="catalog" '+(trackFilter!=='All'?'open':'')+'><summary><span>مرور فهرست درس‌ها</span><small>'+faNum(total)+' درس</small></summary><div class="track-filters">'+['All',...trackList()].map(t=>'<button class="button secondary small '+(t===trackFilter?'selected':'')+'" data-action="track" data-track="'+esc(t)+'">'+(t==='All'?'همه':esc(trackName(t)))+'</button>').join('')+'</div><div class="course-list">'+course.lessons.filter(l=>trackFilter==='All'||l.track===trackFilter).map(lessonCard).join('')+'</div></details>'+
  '<section class="home-resources"><a class="resource-card" href="#workbench"><span class="resource-icon cyan">&gt;_</span><div><h3>میزکار پایتون شما</h3><p>بنویسید، اجرا کنید، بررسی کنید، تکرار کنید.</p></div><span>↗</span></a><a class="resource-card" href="#ref/research-landmarks"><span class="resource-icon violet">⌕</span><div><h3>ایده‌های پشت مدل‌ها</h3><p>مقاله‌های ماندگار، پیوسته به درس‌های شما.</p></div><span>↗</span></a><a class="resource-card" href="#workspace"><span class="resource-icon mint">◇</span><div><h3>کارگاه خود را بشناسید</h3><p>نسخه، پوشهٔ منبع و راهنمای به‌روزرسانی.</p></div><span>↗</span></a></section>';
}
function workspaceView(){
  $('#breadcrumb').textContent='دربارهٔ این کارگاه';const w=session.workspace;
  if(!w)return '<article class="reading"><h1>سرور به‌روزشده را دوباره اجرا کنید</h1><p>این رابط به یک سرور قدیمی وصل است. اجراکننده را با Ctrl+C متوقف کنید و start-lab.cmd را از پوشهٔ تازه استخراج‌شده اجرا کنید.</p></article>';
  return '<section class="reference-head"><span class="eyebrow">بدانید چه چیزی در حال اجراست</span><h1 class="page-title">دربارهٔ این کارگاه.</h1><p class="page-desc">این اطلاعات از فرایند پایتونی می‌آید که همین صفحه را سرو می‌کند.</p></section><article class="reading"><div class="workspace-facts">'+[['نسخه',w.release],['دوره',faNum(w.lessons)+' درس · '+faNum(w.references)+' راهنمای مرجع'],['پوشهٔ سروکننده',w.project_folder],['فایل فهرست',w.catalog_file],['برنامهٔ اجرایی پایتون',w.python]].map(([k,v])=>'<div><span>'+k+'</span><code>'+esc(v)+'</code></div>').join('')+'</div>'+
  (!w.catalog_matches_release?'<div class="callout warning"><strong>فهرست درس‌ها با نسخه هم‌خوان نیست.</strong><p>این نسخه '+faNum(w.expected_lessons)+' درس انتظار دارد. دستور <code>python build_course.py</code> را در پوشهٔ سروکننده اجرا کنید و سپس دوباره راه بیندازید.</p></div>':'<div class="callout success"><strong>✓ فهرست درس‌ها با این نسخه هم‌خوان است.</strong></div>')+
  '<h2>چرا یک نسخهٔ دیگر ۳۴ درس نشان می‌دهد؟</h2><p>هر پوشهٔ استخراج‌شده یک نسخهٔ جداست. به‌روزرسانی‌های GitHub و ZIPهای تازه، سرور پایتونیِ در حال اجرا را تغییر نمی‌دهند. سروری که هنوز به پورت 8765 گوش می‌دهد می‌تواند همان پوشهٔ قدیمی را سرو کند.</p><ol><li>پنجرهٔ اجراکنندهٔ قدیمی را با <strong>Ctrl+C</strong> ببندید.</li><li>کل بستهٔ به‌روزشده را در پوشه‌ای جدا استخراج کنید. پوشهٔ قدیمی را به‌عنوان نسخهٔ پشتیبان نگه دارید.</li><li>پوشهٔ تازه را که شامل <code>server.py</code> و <code>start-lab.cmd</code> است باز کنید و اجرا کنید. در صورت نیاز با <code>SML_LAB_PYTHON</code> از محیط موجود استفاده کنید.</li><li>نشانی‌ای را که اجراکننده چاپ می‌کند باز کنید. نسخه و پوشهٔ سروکننده را همین‌جا بررسی کنید.</li></ol><p>پیشرفت مرورگر شما به همان نشانی و همان نمایهٔ مرورگر گره خورده است. برای حفظ پیشرفت، از <code>http://localhost:8765</code> استفاده کنید. پوشه‌های <code>lab/outputs</code>، <code>lab/inputs</code> و <code>runs</code> را فقط زمانی به پوشهٔ تازه کپی کنید که مقصد خالی باشد و نسخهٔ پشتیبان اصلی را نگه دارید. محیط مجازی را جابه‌جا نکنید؛ به مفسر موجود آن اشاره کنید.</p><p><a href="#ref/windows">راهنمای کامل راه‌اندازی ویندوز را بخوانید ←</a></p></article>';
}
function highlightCode(text){
  const re=/(#[^\n]*|\/\/[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\b(?:False|True|None|false|true|null|def|class|return|import|from|as|if|elif|else|for|while|in|with|try|except|raise|async|await|const|let|function|new|and|or|not|pass|break)\b|\b\d+(?:\.\d+)?\b|\b[A-Za-z_]\w*(?=\s*\())/g;
  let out='',last=0;for(const m of text.matchAll(re)){
    out+=esc(text.slice(last,m.index));const t=m[0];
    const cls=/^(#|\/\/)/.test(t)?'comment':/^["']/.test(t)?'string':/^\d/.test(t)?'number':/^\w+$/.test(t)&&/^\s*\(/.test(text.slice(m.index+t.length))?'function':'keyword';
    out+='<span class="syntax-'+cls+'">'+esc(t)+'</span>';last=m.index+t.length;
  }return out+esc(text.slice(last));
}
function updateEditor(){
  const input=$('#codeEditor'),paint=$('#editorHighlight');if(!input||!paint)return;
  paint.innerHTML=highlightCode(input.value)+'\n';
  $('#editorLines').textContent=Array.from({length:input.value.split('\n').length},(_,i)=>i+1).join('\n');
  paint.parentElement.scrollTop=input.scrollTop;paint.parentElement.scrollLeft=input.scrollLeft;$('#editorLines').scrollTop=input.scrollTop;
}
function enhanceWorkbench(){
  const editor=$('#codeEditor');if(!editor)return;
  const panel=editor.closest('.editor-panel'),grid=document.createElement('div');grid.className='workbench-grid';
  panel.before(grid);const column=document.createElement('section');column.className='workbench-code';grid.append(column);column.append(panel);
  const quick=$('.workbench-quick'),source=$('#sourceDetails');column.append(quick,source);
  const guide=document.createElement('aside');guide.className='workbench-guide';
  guide.innerHTML='<span class="eyebrow">چرخهٔ آزمایش شما</span><h2>هر بار یک تغییر.</h2><ol class="build-steps"><li><strong>پیش‌بینی</strong><p>بنویسید فکر می‌کنید چه چیزی تغییر می‌کند.</p></li><li><strong>اجرا</strong><p>یک نمونه انتخاب کنید، کد را ویرایش کنید و پایتون را اجرا کنید.</p></li><li><strong>بررسی</strong><p>خروجی واقعی فرایند را در کنسول پایین بخوانید.</p></li><li><strong>نگه‌داشتن شواهد</strong><p>اسکریپت و گزارش را ذخیره کنید. گزارش‌های مدل را در «نتایج» مقایسه کنید.</p></li></ol><a class="button secondary full" href="#results">دیدن نتایج آزمایش‌ها ←</a>';
  grid.append(guide);
  const wrap=document.createElement('div');wrap.className='code-editor';editor.before(wrap);
  wrap.innerHTML='<pre id="editorLines" class="editor-lines" aria-hidden="true"></pre><pre class="editor-paint" aria-hidden="true"><code id="editorHighlight"></code></pre>';
  wrap.append(editor);editor.setAttribute('wrap','off');editor.addEventListener('scroll',updateEditor);updateEditor();
  const copy=document.createElement('button');copy.className='button secondary small';copy.dataset.action='copy-editor';copy.textContent='کپی کد';$('.editor-footer').prepend(copy);
}
function enhanceReading(){
  document.querySelectorAll('.reading .code-block').forEach((block,i)=>{
    const code=block.querySelector('code');if(!code)return;
    const raw=code.textContent;block.dataset.code=raw;block.id='code-example-'+i;
    code.innerHTML=raw.split('\n').map((rawLine,n)=>{const line=highlightCode(rawLine);return '<span class="code-line"><span class="line-number" aria-hidden="true">'+(n+1)+'</span>'+line+'</span>';}).join('\n');
    const label=block.querySelector('.code-label');if(label)label.insertAdjacentHTML('beforeend','<button class="text-button" data-action="copy-code" data-target="'+block.id+'">کپی</button>');
  });
  document.querySelectorAll('.reading p').forEach(p=>{
    const first=p.firstElementChild;if(first?.tagName!=='STRONG')return;
    const text=first.textContent.toLowerCase();
    if(/worked|numerical|example|نمونهٔ حل‌شده|حل‌شده|مثال عددی|نمونهٔ عددی|برای نمونه/.test(text))p.classList.add('learning-callout','example-callout');
    else if(/assessment|checkpoint|explain|ارزیابی|ایستگاه بررسی|توضیح دهید|شرح دهید/.test(text))p.classList.add('learning-callout','evidence-callout');
    else if(/limitation|warning|scope|production|محدودیت|هشدار|دامنهٔ کاربرد|محیط واقعی|تولیدی/.test(text))p.classList.add('learning-callout','warning-callout');
    else if(/algorithm|build from|change one|inspect|الگوریتم|بسازید|یک تغییر|بررسی کنید/.test(text))p.classList.add('learning-callout','build-callout');
  });
  const article=$('.lesson-layout .reading'),side=$('.lesson-side');
  if(article&&side){
    const headings=[...article.querySelectorAll('h2,h3,h4')];const first=article.querySelector('h2');
    if(first&&first===article.firstElementChild)first.classList.add('chapter-opening');
    if(headings.length){const outline=document.createElement('nav');outline.className='lesson-outline';outline.setAttribute('aria-label','در این صفحه');outline.innerHTML='<span class="eyebrow">در این صفحه</span>'+headings.slice(0,16).map((h,i)=>{h.id='reading-section-'+i;return '<button data-action="section" data-target="'+h.id+'">'+esc(h.textContent)+'</button>';}).join('');side.prepend(outline);}
  }
}
function configureDiagrams(){
  const light=document.documentElement.dataset.theme==='light';
  mermaid.initialize({startOnLoad:false,securityLevel:'strict',theme:'base',
    themeVariables:{background:light?'#ffffff':'#10192c',primaryColor:light?'#ede9fe':'#28284d',primaryTextColor:light?'#17233a':'#e6edf7',primaryBorderColor:light?'#6d5acb':'#a78bfa',secondaryColor:light?'#e0f2fe':'#15364b',tertiaryColor:light?'#d1fae5':'#16382f',lineColor:light?'#4b617e':'#8da9c8',textColor:light?'#17233a':'#e6edf7',edgeLabelBackground:light?'#ffffff':'#131c31',fontFamily:'Vazirmatn, Segoe UI, system-ui, sans-serif',fontSize:'16px',clusterBkg:light?'#f3f6fc':'#131c31',clusterBorder:light?'#cad5e5':'#354563'},
    flowchart:{htmlLabels:false,useMaxWidth:true}});
}
function decorateDiagrams(){
  document.querySelectorAll('.diagram').forEach((box,i)=>{
    const svg=box.querySelector('svg');if(!svg)return;
    box.id='diagram-'+i;
    if(!box.querySelector('.diagram-tools')){const tools=document.createElement('div');tools.className='diagram-tools';tools.innerHTML='<span>نمودار تعاملی</span><button class="button secondary small" data-action="expand-diagram" data-target="'+box.id+'">بزرگ‌نمایی ↗</button>';box.prepend(tools);}
    svg.querySelectorAll('.node').forEach(n=>{
      const t=n.textContent.toLowerCase();let role='';
      if(/\b(input|data|tokens|queries|keys|values)\b|ورودی|داده|توکن|پرسش|کلید|مقدار/.test(t))role='input';
      else if(/\b(loss|gradient|reward|objective)\b|زیان|گرادیان|پاداش|هدف/.test(t))role='signal';
      else if(/\b(output|prediction|answer|completion)\b|خروجی|پیش‌بینی|پاسخ|تکمیل/.test(t))role='output';
      if(role)n.setAttribute('data-role',role);
    });
  });
}
function openDiagram(id){
  const source=document.getElementById(id)?.querySelector('svg');if(!source)return;
  const copy=source.cloneNode(true),ids=[copy,...copy.querySelectorAll('[id]')].filter(n=>n.id).map(n=>n.id).sort((a,b)=>b.length-a.length);
  const rename=new Map(ids.map(id=>[id,id+'-expanded']));
  for(const node of [copy,...copy.querySelectorAll('*')]){
    for(const attr of [...node.attributes]){
      let value=attr.value;
      if(attr.name==='id')value=rename.get(value)||value;
      else for(const [oldId,newId] of rename){value=value.replaceAll('url(#'+oldId+')','url(#'+newId+')');if(value==='#'+oldId)value='#'+newId;}
      node.setAttribute(attr.name,value);
    }
    if(node.tagName.toLowerCase()==='style')node.textContent=node.textContent.replaceAll('#'+source.id,'#'+rename.get(source.id));
  }
  copy.style.maxWidth='none';copy.style.width='100%';copy.style.height='auto';
  $('#diagramCanvas').replaceChildren(copy);diagramScale=1;$('#diagramDialog').showModal();
}
function zoomDiagram(delta){diagramScale=delta===0?1:Math.min(4,Math.max(.5,diagramScale+delta));const svg=$('#diagramCanvas svg');if(svg)svg.style.width=diagramScale*100+'%';}
function renderResearch(r){
  $('#breadcrumb').textContent='پژوهش‌های ماندگار';
  const doc=new DOMParser().parseFromString(r.html,'text/html');const rows=[];let lastTable=null;
  doc.querySelectorAll('table').forEach((table,i)=>{
    if(!table.querySelector('a[href^="http"]'))return;
    let h=table.closest('.table-scroll')||table;while(h.previousElementSibling&&!/^H[1-4]$/.test(h.previousElementSibling.tagName))h=h.previousElementSibling;
    const topic=h.previousElementSibling?.textContent||'پژوهش';lastTable=table.closest('.table-scroll')||table;
    [...table.querySelectorAll('tr')].slice(1).forEach(tr=>{const cells=tr.querySelectorAll('td');if(cells.length>=3)rows.push({topic,title:cells[0].innerHTML,idea:cells[1].innerHTML,connection:cells[2].innerHTML,text:tr.textContent.toLowerCase()});});
  });
  let tail='';for(let node=lastTable?.nextElementSibling;node;node=node.nextElementSibling)tail+=node.outerHTML;
  const topics=[...new Set(rows.map(r=>r.topic))];
  return '<section class="reference-head"><span class="eyebrow">ایده‌های پشت مدل‌ها</span><h1 class="page-title">پژوهش‌های ماندگار.</h1><p class="page-desc">پرسش‌هایی را دنبال کنید که یادگیری ماشین را شکل دادند. هر مقاله یک ایده را به چیزی وصل می‌کند که می‌توانید در آزمایشگاه بخوانید یا بسازید. این یک مسیر مطالعهٔ گزیده است؛ تمرین‌های کوچک آموزشی بازتولید نتایج کامل پژوهش نیستند.</p><div class="research-controls"><label>یافتن یک مقاله<input id="researchSearch" type="search" value="'+esc(researchQuery)+'" placeholder="توجه، LoRA، یادگیری تقویتی…"></label><label>حوزهٔ پژوهش<select id="researchTopic"><option>همه</option>'+topics.map(t=>'<option '+(researchTopic===t?'selected':'')+'>'+esc(t)+'</option>').join('')+'</select></label></div><p id="researchCount" class="lesson-note" role="status"></p></section><div class="research-timeline">'+rows.map((r,i)=>'<article class="paper-card" data-topic="'+esc(r.topic)+'" data-search="'+esc(r.text)+'"><span class="timeline-dot"></span><span class="eyebrow">'+esc(r.topic)+'</span><h2>'+r.title+'</h2><p>'+r.idea+'</p><div class="paper-connection"><span>در آزمایشگاه شما</span><p>'+r.connection+'</p></div></article>').join('')+'</div><article class="reading research-tail">'+tail+'</article><p class="lesson-note"><a href="/download/research.md">دریافت راهنمای کامل مرجع (انگلیسی) ←</a></p>';
}
function filterResearch(){
  const cards=[...document.querySelectorAll('.paper-card')];let visible=0;
  for(const c of cards){c.hidden=(researchTopic!=='All'&&c.dataset.topic!==researchTopic)||!c.dataset.search.includes(researchQuery.toLowerCase());if(!c.hidden)visible++;}
  if($('#researchCount'))$('#researchCount').textContent=faNum(visible)+' از '+faNum(cards.length)+' مرجع';
}
function numericMetrics(report){
  const values={};function walk(obj,prefix='',depth=0){if(depth>3||!obj||typeof obj!=='object'||Array.isArray(obj))return;
    for(const [k,v] of Object.entries(obj)){const key=prefix?prefix+'.'+k:k;if(typeof v==='number'&&Number.isFinite(v))values[key]=v;else if(v&&typeof v==='object')walk(v,key,depth+1);}}
  walk(report.metrics||{});for(const k of ['accuracy','schema_valid_rate','validation_loss_before','validation_loss_after'])if(Number.isFinite(report[k]))values[k]=report[k];return values;
}
function metricLabel(key){return key.replaceAll('_',' ').replaceAll('.',' · ');}
function formatMetric(v){return Number.isInteger(v)?v.toLocaleString():v.toLocaleString(undefined,{maximumSignificantDigits:5});}
function reportSummary(r){
  const metrics=Object.entries(numericMetrics(r.data)).slice(0,8);
  return '<div class="report-overview"><div><span class="eyebrow">'+esc(r.data.split||'اجرای اندازه‌گیری‌شده')+'</span><h3>'+esc((r.data.experiment||'ارزیابی مدل زبانی').replaceAll('-',' '))+'</h3><p class="report-path">'+esc(r.path)+'</p></div><span class="status-tag '+(r.data.reload_verified===true?'success':r.data.reload_verified===false?'failure':'neutral')+'">'+(r.data.reload_verified===true?'✓ بازخوانی تأیید شد':r.data.reload_verified===false?'! بررسی بازخوانی ناموفق بود':'اندازه‌گیری‌های ثبت‌شده')+'</span></div><div class="metric-grid">'+metrics.map(([k,v])=>'<div><span>'+esc(metricLabel(k))+'</span><strong>'+formatMetric(v)+'</strong></div>').join('')+'</div>'+(r.data.limitations?'<p class="result-limits"><strong>محدودیت‌های تفسیر:</strong> '+esc(r.data.limitations)+'</p>':'');
}
function comparisonControls(data){
  if(data.length<2)return '';
  return '<section class="comparison-panel"><div class="section-heading"><div><span class="eyebrow">شواهد خود را مقایسه کنید</span><h2>خط پایه و آزمایش.</h2></div></div><div class="compare-selects">'+['Baseline','Experiment'].map((label,n)=>'<label>'+(label==='Baseline'?'خط پایه':'آزمایش')+'<select id="compare'+label+'">'+data.map((r,i)=>'<option value="'+i+'" '+(i===n?'selected':'')+'>'+esc(r.path)+'</option>').join('')+'</select></label>').join('')+'</div><div id="comparisonTable"></div></section>';
}
function updateComparison(){
  if(!$('#comparisonTable'))return;const a=resultReports[Number($('#compareBaseline').value)],b=resultReports[Number($('#compareExperiment').value)];
  if(!a||!b)return;
  if((a.data.experiment||'language')!==(b.data.experiment||'language')||a.data.split!==b.data.split){$('#comparisonTable').innerHTML='<p class="callout warning">گزارش‌هایی از یک آزمایش و یک تقسیم ارزیابی انتخاب کنید. وظیفه‌ها یا بخش‌های متفاوت مستقیماً قابل مقایسه نیستند.</p>';return;}
  const x=numericMetrics(a.data),y=numericMetrics(b.data),keys=Object.keys(x).filter(k=>k in y);
  $('#comparisonTable').innerHTML='<p class="lesson-note">هم‌نامی یک سنجه، مقایسهٔ منصفانه را تضمین نمی‌کند. مجموعه‌داده، واحدها، مدل، seed، نمونه‌گیری و تنظیمات را در هر دو گزارش خام بررسی کنید. «تغییر مثبت» یعنی عدد بزرگ‌تر، نه لزوماً نتیجهٔ بهتر.</p><div class="table-scroll"><table><thead><tr><th>سنجه</th><th>خط پایه</th><th>آزمایش</th><th>تغییر</th></tr></thead><tbody>'+keys.map(k=>'<tr><td>'+esc(metricLabel(k))+'</td><td>'+formatMetric(x[k])+'</td><td>'+formatMetric(y[k])+'</td><td class="metric-delta">'+(y[k]-x[k]>0?'+':'')+formatMetric(y[k]-x[k])+'</td></tr>').join('')+'</tbody></table></div>'+(keys.length?'':'<p>سنجهٔ عددی مشترکی وجود ندارد.</p>');
}
function afterRender(){
  updateBackgroundRoute();
  enhanceReading();enhanceWorkbench();filterResearch();updateComparison();enhanceMotion();TransformerExplorer.mount();
  document.querySelectorAll('a[href^="http"]').forEach(a=>{a.target="_blank";a.rel="noopener noreferrer";});
  document.querySelectorAll('.practice-card').forEach((card,i)=>{card.classList.add('build-card');});
}
function setTheme(theme){
  document.documentElement.dataset.theme=theme;localStorage.setItem('super-lab-theme',theme);
  if($('#themeToggle')){$('#themeToggle').textContent=theme==='dark'?'پوستهٔ روشن':'پوستهٔ تیره';$('#themeToggle').setAttribute('aria-label','تغییر به پوستهٔ '+(theme==='dark'?'روشن':'تیره'));}
  configureDiagrams();
}
async function copyText(value){
  try{await navigator.clipboard.writeText(value);toast('در حافظهٔ موقت کپی شد.');}
  catch{toast('دسترسی به حافظهٔ موقت ممکن نیست. کد را انتخاب و دستی کپی کنید.');}
}
function initInterface(){
  initBackgroundVideo();
  $('#main').addEventListener('keydown',e=>{if(e.target.getAttribute('role')!=='tab'||!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();const tabs=[...document.querySelectorAll('[role=tab]')],i=tabs.indexOf(e.target),n=e.key==='Home'?0:e.key==='End'?tabs.length-1:(i+(e.key==='ArrowRight'?1:-1)+tabs.length)%tabs.length;tabs[n].click();document.querySelectorAll('[role=tab]')[n]?.focus();});
  $('.skip-link').onclick=e=>{e.preventDefault();$('#main').focus();$('#main').scrollIntoView();};
  setTheme(localStorage.getItem('super-lab-theme')==='light'?'light':'dark');
  $('#themeToggle').onclick=async()=>{setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark');await render();};
  $('#lessonSearch').addEventListener('input',e=>{navQuery=e.target.value;renderNavigation();if(innerWidth<=760){$('#sidebar').classList.add('open');$('#menuButton').setAttribute('aria-expanded','true');}});
  $('#lessonNav').addEventListener('toggle',e=>{if(!e.target.matches('.nav-group'))return;state.navOpen=[...$('#lessonNav').querySelectorAll('.nav-group[open]')].map(n=>n.dataset.group);save();},true);
  $('#consoleHeight').addEventListener('input',e=>document.documentElement.style.setProperty('--console-height',e.target.value+'px'));
  $('#diagramClose').onclick=()=>$('#diagramDialog').close();$('#diagramZoomIn').onclick=()=>zoomDiagram(.25);$('#diagramZoomOut').onclick=()=>zoomDiagram(-.25);$('#diagramZoomReset').onclick=()=>zoomDiagram(0);
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){$('#sidebar').classList.remove('open');$('#menuButton').setAttribute('aria-expanded','false');}});
  $('#main').addEventListener('input',e=>{if(e.target.id==='codeEditor')updateEditor();if(e.target.id==='researchSearch'){researchQuery=e.target.value;filterResearch();}});
  $('#main').addEventListener('change',e=>{if(e.target.id==='templateSelect')updateEditor();if(e.target.id==='researchTopic'){researchTopic=e.target.value;filterResearch();}if(e.target.id.startsWith('compare'))updateComparison();});
  $('#main').addEventListener('click',e=>{const b=e.target.closest('[data-action]');if(!b)return;
    if(b.dataset.action==='copy-code')copyText(document.getElementById(b.dataset.target).dataset.code);
    if(b.dataset.action==='copy-editor')copyText($('#codeEditor').value);
    if(b.dataset.action==='expand-diagram')openDiagram(b.dataset.target);
    if(b.dataset.action==='section')document.getElementById(b.dataset.target)?.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});
  });
}
async function renderResults(version){
  $('#breadcrumb').textContent='نتایج آزمایش‌ها';$('#main').innerHTML='<p class="loading">در حال خواندن گزارش‌های آزمایش شما…</p>';
  const data=await api('/api/results');if(version!==routeVersion)return;resultReports=data;
  const training=data.find(r=>(r.data.loss_log||r.data.history)?.length);
  $('#main').innerHTML='<section class="reference-head"><span class="eyebrow">دفتر آزمایش شما</span><h1 class="page-title">شواهد را دیدنی کنید.</h1><p class="page-desc">اندازه‌گیری‌های واقعی از اجراهای خودتان. نتایج را بررسی کنید، یک تغییر را مقایسه کنید و محدودیت‌ها را در نظر داشته باشید.</p></section>'+
    (data.length?'<div class="results-grid"><div class="result-card"><h3>گزارش‌های ذخیره‌شده</h3><div class="metric">'+faNum(data.length)+'</div><p>تازه‌ترین گزارش‌های این پروژه</p></div><div class="result-card"><h3>بازخوانی‌های تأییدشده</h3><div class="metric">'+faNum(data.filter(r=>r.data.reload_verified===true).length)+'</div><p>گزارش‌هایی که بازخوانی مدل را صریحاً تأیید می‌کنند</p></div><div class="result-card"><h3>گام بعدی</h3><div class="metric metric-label">مقایسه کنید.</div><p>فراتر از زیان آموزش را ببینید.</p></div></div>'+comparisonControls(data)+(training?lossChart(training):'')+
    '<div class="section-heading"><h2>اندازه‌گیری‌های ذخیره‌شده</h2><button class="button secondary small" data-action="refresh">تازه‌سازی ↻</button></div><div class="report-list">'+data.map(r=>'<section class="report-card">'+reportSummary(r)+reportPlots(r)+'<details class="report-item"><summary>بررسی تنظیمات و گزارش خام</summary><pre>'+esc(JSON.stringify(r.data,null,2))+'</pre></details></section>').join('')+'</div>':
    '<div class="empty-state"><span class="resource-icon cyan">▥</span><h2>نخستین نتیجهٔ شما با یک خط پایه آغاز می‌شود.</h2><p>یک آزمایش اجرا کنید تا اندازه‌گیری‌ها اینجا ساخته شوند. نتایج مرجع دوره جدا از کار خودتان می‌مانند.</p><a class="button primary" href="#lesson/baseline">اجرای یک خط پایه ←</a></div>');
}
