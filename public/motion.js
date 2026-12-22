'use strict';
/* Schematic teaching animations: no model results or measured weights are invented. */
let motionTimer=null,motionStep=0;
const MOTION_LESSONS={
  'attention-cache':{title:'توجه (attention) را زنده ببینید.',labels:['پرسش','کلیدها','وزن‌ها','مقدارها','خروجی'],steps:[
    '۱ / ۴ — یک پرسش (query) انتخاب کنید: نمایشی که می‌پرسد کدام توکن‌های موجود اهمیت دارند.',
    '۲ / ۴ — پرسش را با هر کلید مجاز مقایسه کنید. امتیازها را مقیاس کنید و ماسک توجه (attention mask) را اعمال کنید.',
    '۳ / ۴ — تابع softmax امتیازهای مجاز را به وزن‌هایی تبدیل می‌کند که مجموعشان یک است.',
    '۴ / ۴ — با همین وزن‌ها بردارهای مقدار (value) را ترکیب کنید تا خروجی این پرسش ساخته شود.'
  ]},
  'expert-routing':{title:'یک توکن را در میان متخصص‌ها دنبال کنید.',labels:['توکن','مسیریاب','متخصص ۱','متخصص ۲','متخصص ۳','متخصص ۴','ترکیب'],steps:[
    '۱ / ۴ — نمایش یک توکن وارد مسیریاب (router) می‌شود.',
    '۲ / ۴ — مسیریاب به متخصص‌ها امتیاز می‌دهد. در این مثال آموزشی top-1، متخصص ۱ انتخاب می‌شود.',
    '۳ / ۴ — متخصص انتخاب‌شده توکن را پردازش می‌کند. بقیهٔ متخصص‌ها برای این توکن غیرفعال می‌مانند.',
    '۴ / ۴ — خروجی انتخاب‌شده را با احتمال مسیریابی‌اش وزن‌دار کنید. همهٔ متخصص‌ها همچنان حافظهٔ مدل را اشغال می‌کنند.'
  ]}
};
function motionNode(x,y,label,cls=''){return '<g class="motion-node '+cls+'"><rect x="'+x+'" y="'+y+'" width="98" height="44" rx="10"/><text x="'+(x+49)+'" y="'+(y+27)+'" text-anchor="middle">'+label+'</text></g>';}
function motionGraphic(id){
  if(id==='expert-routing')return '<path class="motion-edge" d="M108 114H148M246 114H265V31H300M265 114V87H300M265 114V143H300M265 114V199H300M398 31H430V114H462M398 87H430M398 143H430V114M398 199H430V114"/>'+motionNode(10,92,'توکن','input-node')+motionNode(148,92,'مسیریاب','router-node')+['۱','۲','۳','۴'].map((n,i)=>motionNode(300,9+i*56,'متخصص '+n,'expert expert-'+i)).join('')+motionNode(462,92,'ترکیب','output-node');
  return '<path class="motion-edge" d="M108 65H168M108 161H140V87H168M266 87H290M388 87H420V135H462M388 183H420V135"/>'+motionNode(10,43,'پرسش','input-node')+motionNode(10,139,'کلیدها','input-node')+motionNode(168,65,'امتیازها','router-node')+motionNode(290,65,'وزن‌ها','weights-node')+motionNode(290,161,'مقدارها','value-node')+motionNode(462,113,'خروجی','output-node');
}
function enhanceMotion(){
  clearTimeout(motionTimer);motionTimer=null;motionStep=0;
  const id=route().split('/')[1],spec=MOTION_LESSONS[id],article=document.querySelector('.lesson-layout .reading');if(!spec||!article)return;
  const section=document.createElement('section');section.className='concept-motion';section.dataset.model=id;section.dataset.step='0';
  section.innerHTML='<div class="section-heading"><div><span class="eyebrow">یک مدل ذهنی متحرک</span><h2>'+spec.title+'</h2></div><span class="tag">تصویرسازی مفهومی</span></div><svg viewBox="0 0 580 240" role="img" aria-label="'+(id==='expert-routing'?'یک توکن از میان یک مسیریاب به یکی از چهار متخصص می‌رود و خروجی آن وزن‌دار می‌شود.':'یک پرسش و چند کلید، امتیازها و وزن‌ها را می‌سازند؛ مقدارهای وزن‌دار خروجی را شکل می‌دهند.')+'">'+motionGraphic(id)+'</svg><p class="motion-caption" aria-live="polite"></p><div class="motion-controls"><button class="button secondary small" data-motion="play">پخش توضیح</button><button class="button secondary small" data-motion="next">گام بعد ←</button><button class="text-button" data-motion="reset">از نو</button></div><p class="fineprint">این گام‌ها تصویری‌اند و فعال‌سازی واقعی مدل نیستند. '+(matchMedia('(prefers-reduced-motion: reduce)').matches?'حالت حرکت کاهش‌یافته فعال است. با «گام بعد» پیش بروید.':'تا زمانی که «پخش توضیح» را نزنید چیزی اجرا نمی‌شود.')+'</p>';
  article.prepend(section);
  const paint=()=>{section.dataset.step=String(motionStep);section.querySelector('.motion-caption').textContent=spec.steps[motionStep];};
  const stop=()=>{clearTimeout(motionTimer);motionTimer=null;section.querySelector('[data-motion=play]').textContent='پخش توضیح';};
  const advance=()=>{if(!section.isConnected){stop();return;}if(motionStep===3){stop();return;}motionStep++;paint();motionTimer=setTimeout(advance,3500);};
  section.querySelector('[data-motion=play]').onclick=()=>{if(motionTimer){stop();return;}if(matchMedia('(prefers-reduced-motion: reduce)').matches){motionStep=(motionStep+1)%4;paint();return;}motionStep=0;paint();section.querySelector('[data-motion=play]').textContent='توقف';motionTimer=setTimeout(advance,3500);};
  section.querySelector('[data-motion=next]').onclick=()=>{stop();motionStep=(motionStep+1)%4;paint();};
  section.querySelector('[data-motion=reset]').onclick=()=>{stop();motionStep=0;paint();};paint();
}
