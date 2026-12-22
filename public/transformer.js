/* Local, dependency-free 3D schematic of all original Transformer layers. */
(function(root){
  'use strict';
  const templates = [
    ['source', 'تعبیه‌های ورودی + موقعیت‌ها', -2.05, -3.3, 'encoder', 'شناسه‌های توکن به بردارهای آموخته‌شده تبدیل می‌شوند و در مدل اصلی بردارهای موقعیت سینوسی به آن‌ها افزوده می‌شود. کدگذار (encoder) کل توالی منبع را یک‌جا دریافت می‌کند.'],
    ['enc-attention', 'خودتوجهی چندسَره', -2.05, -1.8, 'encoder', 'پرسش‌ها (query)، کلیدها (key) و مقدارها (value) از جریان کدگذار می‌آیند. هر موقعیت منبع می‌تواند به همهٔ موقعیت‌های غیرحاشیه‌ای (non-padding) توجه کند. مدل پایهٔ اصلی هشت سَر (head) با تصویرهای خطیِ آموخته‌شدهٔ جداگانه داشت.'],
    ['enc-norm-1', 'جمع و نرمال‌سازی', -2.05, -1.1, 'norm', 'ورودی زیرلایهٔ توجه را به خروجی آن بیفزایید، سپس نرمال‌سازی لایه (layer normalization) را اعمال کنید. در آموزش، مدل اصلی پیش از این جمع، dropout را روی خروجی زیرلایه اعمال می‌کند. این یک اتصال باقی‌مانده (residual) با نرمال‌سازیِ پسین است.'],
    ['enc-ffn', 'شبکهٔ پیشرو', -2.05, 0, 'encoder', 'دو تبدیل خطیِ آموخته‌شده با یک ReLU میان آن‌ها، در هر موقعیت اعمال می‌شوند. درون یک لایه، وزن‌های یکسانِ شبکهٔ پیشرو روی همهٔ موقعیت‌ها به کار می‌رود؛ لایه‌های مختلف پارامترهای خودشان را دارند.'],
    ['enc-norm-2', 'جمع و نرمال‌سازی → حافظهٔ کدگذار', -2.05, 0.7, 'norm', 'زیرلایهٔ پیشرو هم یک جمع باقی‌مانده و یک نرمال‌سازی لایهٔ دیگر دارد. پس از هر شش لایهٔ کدگذار، نمایش‌های نهایی کدگذار کلیدها و مقدارها را برای توجه متقابل در همهٔ لایه‌های کدگشا تأمین می‌کنند.'],
    ['target', 'تعبیه‌های پیشوند خروجی + موقعیت‌ها', 2.05, -3.3, 'decoder', 'در آموزش، توکن‌های هدف جابه‌جا (shift) می‌شوند تا هر موقعیت توکن بعدی را پیش‌بینی کند. در استنتاج، پیشوند شامل توکن‌هایی است که تا این لحظه تولید شده‌اند. تعبیه‌ها و اطلاعات موقعیت وارد کدگشا می‌شوند.'],
    ['dec-attention', 'توجه چندسَرهٔ ماسک‌دار', 2.05, -2.2, 'decoder', 'پرسش‌ها، کلیدها و مقدارها از جریان کدگشا می‌آیند. ماسک علّی (causal mask) مانع می‌شود که هر موقعیت توکن‌های بعدی را ببیند. آموزش می‌تواند موقعیت‌های شناخته‌شدهٔ هدف را به‌صورت موازی پردازش کند، بدون آن‌که آینده را آشکار کند.'],
    ['dec-norm-1', 'جمع و نرمال‌سازی', 2.05, -1.5, 'norm', 'یک جمع باقی‌مانده و یک نرمال‌سازی لایه، خودتوجهی ماسک‌دار را در بر می‌گیرد. محدودیت علّی به محاسبهٔ توجه مربوط است، نه به مرحلهٔ نرمال‌سازی.'],
    ['cross', 'توجه متقابل کدگذار–کدگشا', 2.05, -0.5, 'cross', 'پرسش‌ها از کدگشا می‌آیند. کلیدها و مقدارها از خروجی نهایی کدگذار می‌آیند. این کار باعث می‌شود خروجی تولیدشده به توالی منبع مشروط شود. اتصال نارنجی نشان‌دهندهٔ حافظهٔ کدگذار است، نه یک بلوک خودتوجهی تازه.'],
    ['dec-norm-2', 'جمع و نرمال‌سازی', 2.05, 0.2, 'norm', 'یک جمع باقی‌مانده و یک نرمال‌سازی لایه، توجه متقابل را در بر می‌گیرد. بردارهای حاصل از زیرلایهٔ پیشروی کدگشا عبور می‌کنند.'],
    ['dec-ffn', 'شبکهٔ پیشرو', 2.05, 1.2, 'decoder', 'کدگشا هم ویژگی‌ها را در هر موقعیت به‌طور مستقل با یک شبکهٔ پیشرو تبدیل می‌کند. توجه اطلاعات را میان موقعیت‌ها می‌آمیزد؛ این زیرلایه ویژگی‌های حاصل را تبدیل می‌کند.'],
    ['dec-norm-3', 'جمع و نرمال‌سازی → لایهٔ بعد', 2.05, 1.9, 'norm', 'سومین جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ کدگشا را کامل می‌کند. این ساختار را شش بار با پارامترهای آموخته‌شدهٔ متفاوت تکرار کنید، سپس خروجی نهایی کدگشا را به تصویر واژگان بفرستید.'],
    ['output', 'تصویر خطی + softmax', 2.05, 3, 'output', 'نمایش نهایی کدگشا را به logitهایی به اندازهٔ واژگان تصویر کنید، سپس آن‌ها را به احتمال توکن تبدیل کنید. یک توکن انتخاب کنید و برای تولید خودبازگشتی (autoregressive) تکرار کنید. این صحنه آموزش یا تولید زبان را پیاده‌سازی نمی‌کند.']
  ].map(([id, label, x, y, family, description]) => ({id, label, x, y, family, description}));
  const palette={encoder:'#efbd70',decoder:'#70dcc5',cross:'#9bb7ff',ffn:'#bf9beb',norm:'#8296b1',output:'#f2b1d1'};
  const pattern={encoder:['enc-attention','enc-norm-1','enc-ffn','enc-norm-2'],decoder:['dec-attention','dec-norm-1','cross','dec-norm-2','dec-ffn','dec-norm-3']};
  const layerKey=p=>p.layer?`${p.stack}:${p.layer}`:'';
  const fa=v=>String(v).replace(/[0-9]/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);
  const layerName=key=>{const [stack,n]=key.split(':');return `${stack==='encoder'?'کدگذار':'کدگشا'} · لایهٔ ${fa(n)}`};
  const shortNames={'source':'منبع + موقعیت','target':'پیشوند + موقعیت','enc-attention':'خودتوجهی','enc-norm-1':'جمع + نرمال','enc-norm-2':'جمع + نرمال','enc-ffn':'پیشرو','dec-attention':'توجه ماسک‌دار','dec-norm-1':'جمع + نرمال','dec-norm-2':'جمع + نرمال','dec-norm-3':'جمع + نرمال','cross':'توجه متقابل','dec-ffn':'پیشرو','output':'خطی + softmax'};
  function buildModel(){
    const parts=[],edges=[],layers=[];
    const add=(templateId,stack,layer=0,order=0)=>{
      const t=templates.find(p=>p.id===templateId),id=layer?`${stack}-${layer}-${templateId}`:templateId;
      let label=t.label;
      if(templateId==='enc-norm-2')label=layer===6?'جمع + نرمال → حافظهٔ کدگذار':'جمع + نرمال → لایهٔ بعدی کدگذار';
      if(templateId==='dec-norm-3')label=layer===6?'جمع + نرمال → سر واژگان':'جمع + نرمال → لایهٔ بعدی کدگشا';
      const p={...t,id,templateId,label,stack,layer,order,family:templateId.includes('ffn')?'ffn':t.family};parts.push(p);return p;
    };
    const edge=(from,to,kind='main')=>edges.push({from,to,kind});
    for(const stack of ['encoder','decoder']){
      let previous=add(stack==='encoder'?'source':'target',stack).id;
      for(let layer=1;layer<=6;layer++){
        const nodes=pattern[stack].map((id,i)=>add(id,stack,layer,i));
        layers.push({key:`${stack}:${layer}`,stack,number:layer,ids:nodes.map(p=>p.id)});
        for(let i=0;i<nodes.length;i++){
          edge(previous,nodes[i].id);
          if(i%2===0)edge(previous,nodes[i+1].id,'residual');
          previous=nodes[i].id;
        }
        if(stack==='decoder')edge('encoder-6-enc-norm-2',nodes[2].id,'memory');
      }
      if(stack==='decoder')edge(previous,add('output','output').id);
    }
    return {parts,edges,layers};
  }
  const model=buildModel(),parts=model.parts;
  function sceneFor(focus='',spread=false){
    let nodes,edges;
    if(!focus){
      nodes=parts.map(p=>{
        // A whole layer occupies one depth plane. Its internal operations run upward.
        const depthGap=spread?2.65:1.75,front=2.5*depthGap;
        const y=p.id==='output'?4.15:p.layer?(p.order-(pattern[p.stack].length-1)/2)*(p.stack==='encoder'?1.4:1):-4;
        const z=p.layer?front-(p.layer-1)*depthGap:p.id==='output'?-front:front;
        return {...p,x:p.stack==='encoder'?-3.7:3.7,y,z,dx:1.35,dy:p.family==='norm'?.08:.14,dz:.22};
      });
      edges=model.edges.filter(e=>e.kind!=='residual');
    }else{
      const group=model.layers.find(l=>l.key===focus);
      if(!group)return sceneFor('',spread);
      const gap=spread?1.22:.95;
      nodes=group.ids.map(id=>parts.find(p=>p.id===id)).map(p=>({...p,x:group.stack==='decoder'?.7:0,y:(p.order-(group.ids.length-1)/2)*gap,z:0,dx:1.55,dy:p.family==='norm'?.13:.22,dz:.85}));
      const bottom=nodes[0],top=nodes[nodes.length-1];
      const originalInput=model.edges.find(e=>e.kind==='main'&&e.to===bottom.id).from;
      const originalOutput=model.edges.find(e=>e.kind==='main'&&e.from===top.id)?.to||'context-encoder-memory';
      const outside=(id,label,x,y,family)=>({id,label,x,y,z:0,dx:1.25,dy:.17,dz:.5,family,context:true,stack:group.stack,layer:0,templateId:'context'});
      nodes.push(outside(originalInput,group.number===1?'تعبیه‌ها + موقعیت‌ها':`از لایهٔ ${fa(group.number-1)} ${group.stack==='encoder'?'کدگذار':'کدگشا'}`,bottom.x,bottom.y-1.15,group.stack));
      nodes.push(outside(originalOutput,group.number===6?(group.stack==='encoder'?'حافظهٔ نهایی کدگذار':'به خطی + softmax'):`به لایهٔ ${fa(group.number+1)} ${group.stack==='encoder'?'کدگذار':'کدگشا'}`,top.x,top.y+1.15,group.stack));
      if(group.stack==='decoder')nodes.push(outside('encoder-6-enc-norm-2','حافظهٔ نهایی کدگذار',-3.3,-.5,'encoder'));
      const ids=new Set(nodes.map(p=>p.id));edges=model.edges.filter(e=>ids.has(e.from)&&ids.has(e.to));
      if(originalOutput==='context-encoder-memory')edges.push({from:top.id,to:originalOutput,kind:'main'});
    }
    return {nodes,edges};
  }
  const defaultCamera=()=>({yaw:-.60,pitch:.31,zoom:1,panX:0,panY:0});
  function attention(q,causal){const scores=[q/Math.sqrt(2),0,causal?-Infinity:q/Math.sqrt(2)],top=Math.max(...scores),exp=scores.map(x=>Math.exp(x-top)),sum=exp.reduce((a,b)=>a+b,0),weights=exp.map(x=>x/sum);return{scores,weights,output:[2*(weights[0]+weights[2]),2*(weights[1]+weights[2])]};}
  function project(p,camera,width,height){
    const x=p[0]*Math.cos(camera.yaw)+p[2]*Math.sin(camera.yaw),depth=-p[0]*Math.sin(camera.yaw)+p[2]*Math.cos(camera.yaw);
    const y=p[1]*Math.cos(camera.pitch)-depth*Math.sin(camera.pitch),z=p[1]*Math.sin(camera.pitch)+depth*Math.cos(camera.pitch);
    const scale=Math.min(width/17,height/13)*camera.zoom*22/(22-z);
    return[width/2+x*scale+camera.panX,height/2-y*scale+camera.panY,z];
  }
  function inside(point,polygon){let hit=false;for(let i=0,j=polygon.length-1;i<polygon.length;j=i++){const a=polygon[i],b=polygon[j];if((a[1]>point[1])!==(b[1]>point[1])&&point[0]<(b[0]-a[0])*(point[1]-a[1])/(b[1]-a[1])+a[0])hit=!hit;}return hit;}
  let dispose=null;
  function cleanup(){if(dispose)dispose();dispose=null;}
  function mount(){
    cleanup();if(root.location.hash!=='#lesson/transformer-world'||!document.querySelector('.reading'))return;
    const host=document.createElement('section');host.className='tx-explorer';host.setAttribute('aria-label','کاوشگر تعاملی ترنسفورمر');
    const componentOptions=()=>['source','target','output'].map(id=>parts.find(p=>p.id===id)).map(p=>`<option value="${p.id}">${p.label}</option>`).join('')+model.layers.map(l=>`<optgroup label="${layerName(l.key)}">${l.ids.map(id=>{const p=parts.find(p=>p.id===id);return `<option value="${id}">${p.label}</option>`}).join('')}</optgroup>`).join('');
    host.innerHTML=`<div class="tx-heading"><div><span class="tx-kicker">درون ترنسفورمر ۲۰۱۷</span><h2>کل مدل. لایه به لایه.</h2><p>شش بلوک کدگذار و شش بلوک کدگشا در عمق گسترده شده‌اند. عملیات درون هر بلوک از پایین به بالا اجرا می‌شود.</p></div><span class="tx-badge">۱۲ لایه · ۶۳ جزء</span></div>
      <div class="tx-layer-nav"><button type="button" class="tx-overview" data-tx="all" aria-pressed="true">کل مدل</button><div class="tx-layer-rows">${['encoder','decoder'].map(stack=>`<div><span>${stack==='encoder'?'کدگذار':'کدگشا'}</span>${model.layers.filter(l=>l.stack===stack).map(l=>`<button type="button" data-layer="${l.key}" aria-label="بررسی ${layerName(l.key)}" aria-pressed="false">${fa(l.number)}</button>`).join('')}</div>`).join('')}</div><p>یک لایه را انتخاب کنید تا مسیرهای توجه، شبکهٔ پیشرو و اتصال‌های باقی‌ماندهٔ آن باز شود.</p></div>
      <div class="tx-stage"><canvas tabindex="0" aria-label="ترنسفورمر سه‌بعدی با شش لایهٔ کدگذار و شش لایهٔ کدگشا. کلیدهای جهت می‌چرخانند، Shift و جهت جابه‌جا می‌کنند، + و − بزرگ‌نمایی می‌کنند و Home بازنشانی می‌کند. دکمه‌های لایه و منوی اجزا انتخاب با صفحه‌کلید را ممکن می‌کنند." aria-describedby="tx-help"></canvas><p class="tx-canvas-fallback" hidden>مرورگر شما نمی‌تواند نمای سه‌بعدی را ترسیم کند. از دکمه‌های لایه، منوی اجزا و فعالیت عددی زیر استفاده کنید.</p><div class="tx-stage-legend" aria-hidden="true"><span>● توجه کدگذار</span><span>● توجه کدگشا</span><span>● توجه متقابل</span><span>● شبکهٔ پیشرو</span><span>● جمع و نرمال</span></div><div class="tx-stage-caption" role="status">لایهٔ ۱ در جلو ← لایهٔ ۶ در عقب · ۶ بلوک در هر پشته</div></div>
      <div class="tx-toolbar" aria-label="کنترل‌های نمای سه‌بعدی"><button type="button" data-tx="in" aria-label="بزرگ‌نمایی">＋</button><button type="button" data-tx="out" aria-label="کوچک‌نمایی">−</button><button type="button" data-tx="reset">بازنشانی نما</button><button type="button" data-tx="front">نمای روبه‌رو</button><label><input type="checkbox" id="tx-spread"> جداسازی لایه‌های عمقی</label><label><input type="checkbox" id="tx-labels" checked> برچسب‌ها</label><label><input type="checkbox" id="tx-connections" checked> اتصال‌ها</label><output id="tx-zoom" aria-label="سطح بزرگ‌نمایی">۱۰۰٪</output></div>
      <p class="tx-help" id="tx-help">بکشید تا بچرخد · با Shift و کشیدن یا کشیدن با کلید راست جابه‌جا کنید · با اسکرول بزرگ‌نمایی کنید · لمسی: یک انگشت می‌چرخاند، دو انگشت جابه‌جا و بزرگ‌نمایی می‌کند. صفحه‌کلید: کلیدهای جهت می‌چرخانند، Shift + جهت جابه‌جا می‌کند، + / − بزرگ‌نمایی و Home بازنشانی می‌کند. در نمای روبه‌رو لایه‌های عمقی روی هم می‌افتند؛ برای دیدن فاصلهٔ آن‌ها بچرخانید.</p>
      <div class="tx-tour"><div><span class="tx-kicker">محاسبه را دنبال کنید</span><p id="tx-tour-status" aria-live="polite"></p></div><button type="button" data-tx="previous" aria-label="جزء قبلی">جزء قبلی →</button><button type="button" data-tx="next" aria-label="جزء بعدی">جزء بعدی ←</button></div>
      <div class="tx-inspect"><div><label for="tx-component">یک جزء را بررسی کنید</label><select id="tx-component">${componentOptions()}</select><button type="button" data-tx="detail" class="tx-detail-button">بازکردن لایهٔ انتخاب‌شده</button><p class="tx-model-note">هندسهٔ شماتیک است، نه فعال‌سازی واقعی یا اندازهٔ واقعی پارامترها. پیوندهای نارنجی حافظهٔ نهایی کدگذار را به هر لایهٔ کدگشا می‌رسانند. مسیرهای خط‌چین در نمای جزئیات، جمع‌های باقی‌مانده هستند.</p></div><div class="tx-detail" aria-live="polite"><span id="tx-family"></span><h3 id="tx-part-title"></h3><p id="tx-part-description"></p><div id="tx-heads" hidden><span>۸ سَر توجه موازی</span><div>${Array.from({length:8},(_,i)=>`<i>${fa(i+1)}</i>`).join('')}</div><small>هر سَر تصویرهای پرسش، کلید و مقدار خودش را دارد. خروجی آن‌ها را به هم بچسبانید و سپس تصویر کنید.</small></div></div></div>
      <div class="tx-attention"><div><span class="tx-kicker">یک سَر توجه را امتحان کنید</span><h3>کدام اطلاعات عبور می‌کند؟</h3><p>پرسش در موقعیت B: <code>q = [<output id="tx-q-value">1.0</output>, 0]</code>. کلیدها و مقدارها ثابت می‌مانند. این بردارها ساختگی‌اند و آموزش ندیده‌اند.</p><label for="tx-query">مؤلفهٔ اول پرسش</label><input type="range" id="tx-query" min="-2" max="2" value="1" step="0.1"><label class="tx-mask"><input type="checkbox" id="tx-mask"> اعمال ماسک علّی (پنهان‌کردن موقعیت آیندهٔ C)</label></div><div><div class="tx-weights" aria-label="Attention weights">${['A · گذشته','B · اکنون','C · آینده'].map((s,i)=>`<div><span>${s}</span><div class="tx-meter"><i data-weight="${i}"></i></div><output data-probability="${i}"></output></div>`).join('')}</div><p class="tx-result" role="status" aria-live="polite"></p><p class="tx-model-note">امتیازها = qKᵀ / √2؛ تابع softmax امتیازهای مجاز را به وزن تبدیل می‌کند. خروجی = جمع وزن‌دار مقدارها. بردارهای حل‌شدهٔ نمونه در درس زیر آمده است.</p></div></div>`;
    document.querySelector('.lesson-layout').before(host);
    const find=s=>host.querySelector(s),canvas=find('canvas'),stage=find('.tx-stage');
    let context=null;try{context=canvas.getContext('2d');}catch(_){}
    if(!context){canvas.hidden=true;find('.tx-canvas-fallback').hidden=false;host.querySelectorAll('.tx-toolbar button,.tx-toolbar input').forEach(e=>e.disabled=true);}
    let camera=defaultCamera(),width=800,height=690,selected='source',focus='',spread=false,labels=true,connections=true,frame=0,dead=false,hitFaces=[],scene=sceneFor();
    const controller=new AbortController(),signal=controller.signal;
    const on=(target,event,callback,options={})=>target.addEventListener(event,callback,{...options,signal});
    function schedule(){if(!dead&&!frame&&context)frame=root.requestAnimationFrame(()=>{frame=0;draw();});}
    function resetCamera(){camera=defaultCamera();zoom(1);}
    function setFocus(key){focus=key;scene=sceneFor(focus,spread);host.querySelectorAll('[data-layer]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.layer===focus)));find('[data-tx=all]').setAttribute('aria-pressed',String(!focus));find('.tx-stage-caption').textContent=focus?`${layerName(focus)} · پیوسته: مسیر اصلی · خط‌چین: باقی‌مانده · نارنجی: حافظهٔ کدگذار`:'لایهٔ ۱ در جلو ← لایهٔ ۶ در عقب · ۶ بلوک در هر پشته';resetCamera();}
    function choose(id){
      const p=parts.find(p=>p.id===id);if(!p)return;selected=id;
      if(focus&&layerKey(p)!==focus)setFocus(layerKey(p));
      find('#tx-component').value=id;find('#tx-family').textContent=p.layer?layerName(layerKey(p)):p.stack==='output'?'توزیع خروجی':p.stack==='encoder'?'ورودی کدگذار':'ورودی کدگشا';
      find('#tx-part-title').textContent=p.label;
      let description=p.description;
      if(p.templateId==='enc-norm-2')description=`جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ ${fa(p.layer)} کدگذار را کامل می‌کند. `+(p.layer===6?'این نمایش‌های نهایی کدگذار کلیدها و مقدارها را برای توجه متقابل در همهٔ شش لایهٔ کدگشا فراهم می‌کنند.':`خروجی به لایهٔ ${fa(p.layer+1)} کدگذار می‌رود. توجه متقابل از خروجی نهایی لایهٔ ۶ استفاده می‌کند، نه از این نمایش میانی.`);
      if(p.templateId==='dec-norm-3')description=`جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ ${fa(p.layer)} کدگشا را کامل می‌کند. `+(p.layer===6?'خروجی به تصویر واژگان و softmax می‌رود.':`خروجی به لایهٔ ${fa(p.layer+1)} کدگشا می‌رود که پارامترهای آموخته‌شدهٔ آن جداگانه است.`);
      if(p.layer&&p.templateId!=='enc-norm-2'&&p.templateId!=='dec-norm-3')description+=` این لایهٔ ${fa(p.layer)} ${p.stack==='encoder'?'کدگذار':'کدگشا'} است؛ پارامترهای آن با لایه‌های دیگر به اشتراک گذاشته نمی‌شود.`;
      find('#tx-part-description').textContent=description;find('#tx-heads').hidden=!['encoder','decoder','cross'].includes(p.family)||!p.layer;
      find('[data-tx=detail]').disabled=!p.layer;
      const index=parts.indexOf(p);find('#tx-tour-status').textContent=`${fa(index+1)} / ${fa(parts.length)} · ${p.layer?layerName(layerKey(p))+' · ':''}${shortNames[p.templateId]}`;
      find('[data-tx=previous]').disabled=index===0;find('[data-tx=next]').disabled=index===parts.length-1;schedule();
    }
    function zoom(factor){camera.zoom=Math.max(.55,Math.min(3,camera.zoom*factor));find('#tx-zoom').textContent=Math.round(camera.zoom*100)+'٪';schedule();}
    const position=p=>[p.x,p.y,p.z];
    function projectPoint(p){const fit=focus?1.45:(spread?.59:.78)*(width<650?1.12:1);return project(p,{...camera,zoom:camera.zoom*fit,panY:camera.panY-(focus?0:height*.035)},width,height);}
    function line(points,color,dashed=false,lineWidth=1){context.beginPath();points.map(projectPoint).forEach((p,i)=>i?context.lineTo(p[0],p[1]):context.moveTo(p[0],p[1]));context.strokeStyle=color;context.lineWidth=lineWidth;context.setLineDash(dashed?[5,4]:[]);context.stroke();context.setLineDash([]);}
    function arrow(points,color,dashed=false){line(points,color,dashed,focus?1.6:1);const a=projectPoint(points[points.length-2]),b=projectPoint(points[points.length-1]),angle=Math.atan2(b[1]-a[1],b[0]-a[0]),size=focus?6:4;context.beginPath();context.moveTo(b[0],b[1]);context.lineTo(b[0]-size*Math.cos(angle-.5),b[1]-size*Math.sin(angle-.5));context.lineTo(b[0]-size*Math.cos(angle+.5),b[1]-size*Math.sin(angle+.5));context.closePath();context.fillStyle=color;context.fill();}
    function label(text,at,{color='#e5edf6',size=11,align='center'}={}){const p=projectPoint(at);context.font=`600 ${size}px Vazirmatn, system-ui, sans-serif`;context.textAlign=align;context.textBaseline='middle';const tw=context.measureText(text).width,x=align==='left'?p[0]:align==='right'?p[0]-tw:p[0]-tw/2;context.fillStyle='#081423e8';context.fillRect(x-4,p[1]-size/2-3,tw+8,size+6);context.fillStyle=color;context.fillText(text,p[0],p[1]);}
    function draw(){
      context.clearRect(0,0,width,height);hitFaces=[];
      const floor=focus?-4.9:-4.8,extent=focus?3:spread?8:6;
      for(let x=-6;x<=6;x++)line([[x,floor,-extent],[x,floor,extent]],'#162b40');
      for(let z=-extent;z<=extent;z++)line([[-6,floor,z],[6,floor,z]],'#162b40');
      // Enclose every complete layer so its four/six component plates form one block.
      if(!focus)for(const group of [...model.layers].reverse()){
        const first=scene.nodes.find(n=>n.id===group.ids[0]),last=scene.nodes.find(n=>n.id===group.ids[group.ids.length-1]);
        const x0=first.x-1.65,x1=first.x+1.65,y0=first.y-.43,y1=last.y+.43,z0=first.z-.32,z1=first.z+.32;
        const color=group.ids.includes(selected)?'#dceafa':group.stack==='encoder'?'#947449':'#3f8d81';
        line([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1],[x0,y0,z1]],color,false,group.ids.includes(selected)?1.8:.8);
        line([[x0,y1,z1],[x0,y1,z0],[x1,y1,z0],[x1,y1,z1]],color);
        line([[x1,y1,z0],[x1,y0,z0],[x1,y0,z1]],color);
      }
      if(connections)for(const edge of scene.edges){
        const a=scene.nodes.find(p=>p.id===edge.from),b=scene.nodes.find(p=>p.id===edge.to);if(!a||!b)continue;
        const start=position(a),end=position(b);let points,color;
        if(edge.kind==='memory'){
          start[0]+=a.dx;end[0]-=b.dx;
          const rail=focus?-1.5:0;
          points=[start,[rail,start[1],a.z],[rail,end[1],b.z],end];color='#d7a559';
        }else if(edge.kind==='residual'){
          start[0]+=a.dx;end[0]+=b.dx;const rail=b.x+b.dx+.45;
          points=[start,[rail,start[1],0],[rail,end[1],0],end];color='#aebdd0';
        }else{
          start[1]+=a.dy;end[1]-=b.dy;
          if(!focus&&a.layer&&b.layer&&a.layer!==b.layer){
            const rail=a.x+(a.stack==='encoder'?-1.95:1.95);
            points=[start,[rail,start[1]+.35,a.z],[rail,start[1]+.35,b.z],[rail,end[1]-.35,b.z],end];
          }else points=[start,end];
          color=b.stack==='encoder'?'#8f7958':'#4f9488';
        }
        arrow(points,color,edge.kind==='residual');
      }
      const faces=[];
      for(const p of scene.nodes){
        const {x,y,z,dx,dy,dz}=p;
        const vertices=[[-dx,-dy,-dz],[dx,-dy,-dz],[dx,dy,-dz],[-dx,dy,-dz],[-dx,-dy,dz],[dx,-dy,dz],[dx,dy,dz],[-dx,dy,dz]].map(v=>projectPoint([v[0]+x,v[1]+y,v[2]+z]));
        [[0,1,2,3],[4,5,6,7],[0,4,7,3],[1,5,6,2],[3,2,6,7],[0,1,5,4]].forEach((indices,index)=>{const points=indices.map(i=>vertices[i]);faces.push({part:p,points,depth:points.reduce((n,v)=>n+v[2],0)/4,index});});
      }
      faces.sort((a,b)=>a.depth-b.depth);
      for(const face of faces){
        const {points,part,index}=face,highlight=part.id===selected;
        context.beginPath();points.forEach((p,i)=>i?context.lineTo(p[0],p[1]):context.moveTo(p[0],p[1]));context.closePath();
        context.globalAlpha=1;context.fillStyle='#101d2e';context.fill();context.globalAlpha=part.context?.18:highlight?.9:[.16,.48,.25,.35,.68,.14][index];context.fillStyle=palette[part.family];context.fill();
        context.globalAlpha=1;context.strokeStyle=highlight?'#f6f8ff':palette[part.family];context.lineWidth=highlight?1.8:.55;context.stroke();if(!part.context)hitFaces.push(face);
        if(index===4&&part.layer&&['encoder','decoder','cross'].includes(part.family)){
          // Eight visible strips identify parallel attention heads, not measured activations.
          for(let i=1;i<8;i++){const x=part.x-part.dx+2*part.dx*i/8;line([[x,part.y+part.dy,part.z-part.dz],[x,part.y+part.dy,part.z+part.dz]],'#0a1828',false,.7);}
        }
      }
      if(labels){
        if(!focus){
          for(const group of model.layers){
            const p=scene.nodes.find(n=>n.id===group.ids[0]),last=scene.nodes.find(n=>n.id===group.ids[group.ids.length-1]);
            const left=group.stack==='encoder';label(`${left?'ک':'گ'}${fa(group.number)}`,[p.x-1.6,last.y+.68,p.z+.36],{color:left?'#efbd70':'#70dcc5',size:width<500?10:12,align:'left'});
          }
          for(const stack of ['encoder','decoder']){
            const front=scene.nodes.filter(p=>p.stack===stack&&p.layer===1),top=front[front.length-1];
            label(`${stack==='encoder'?'کدگذار':'کدگشا'} · ۶ لایه`,[top.x,5.7,0],{color:palette[stack],size:width<650?10:14});
            // Label the complete foreground layer without requiring a click or hover.
            for(const p of front)label(shortNames[p.templateId],[p.x,p.y,p.z+p.dz+.06],{color:p.family==='norm'?'#e5edf6':palette[p.family],size:width<650?10:12});
          }
          for(const id of ['source','target','output']){const p=scene.nodes.find(n=>n.id===id);label(shortNames[id],[p.x,p.y+(id==='output'?.65:-.42),p.z+.3],{size:width<650?10:12});}
          const p=scene.nodes.find(n=>n.id===selected);if(p?.layer>1)label(`${p.stack==='encoder'?'ک':'گ'}${fa(p.layer)} · ${shortNames[p.templateId]}`,[p.x,p.y,p.z+p.dz+.06],{color:'#fff',size:width<650?10:12});
        }else for(const p of scene.nodes)label(p.context?p.label:shortNames[p.templateId],[p.x,p.y,p.z+p.dz+.05],{color:p.id===selected?'#fff':'#d1deeb',size:width<600?9:12});
      }
    }
    function resize(){if(dead)return;const rect=stage.getBoundingClientRect();width=Math.max(1,rect.width||800);height=Math.max(1,rect.height||690);const ratio=Math.min(root.devicePixelRatio||1,2);canvas.width=Math.round(width*ratio);canvas.height=Math.round(height*ratio);if(context)context.setTransform(ratio,0,0,ratio,0,0);schedule();}
    function updateAttention(){const q=Number(find('#tx-query').value),masked=find('#tx-mask').checked,r=attention(q,masked);find('#tx-q-value').textContent=q.toFixed(1);r.weights.forEach((p,i)=>{find(`[data-weight="${i}"]`).style.width=(p*100)+'%';find(`[data-probability="${i}"]`).textContent=(p*100).toFixed(1)+'٪';});find('.tx-result').textContent=`خروجی وزن‌دار = [${r.output.map(x=>x.toFixed(4)).join(', ')}]. ${masked?'موقعیت آیندهٔ C مسدود شده است.':'هر سه موقعیت قابل مشاهده‌اند.'}`;}
    on(find('#tx-component'),'change',e=>choose(e.target.value));
    on(find('#tx-spread'),'change',e=>{spread=e.target.checked;scene=sceneFor(focus,spread);schedule();});
    on(find('#tx-labels'),'change',e=>{labels=e.target.checked;schedule();});
    on(find('#tx-connections'),'change',e=>{connections=e.target.checked;schedule();});
    for(const input of [find('#tx-query'),find('#tx-mask')])on(input,'input',updateAttention);
    on(host,'click',e=>{
      const button=e.target.closest('button');if(!button)return;
      if(button.dataset.layer){setFocus(button.dataset.layer);choose(model.layers.find(l=>l.key===focus).ids[0]);return;}
      const action=button.dataset.tx;
      if(action==='all')setFocus('');if(action==='detail')setFocus(layerKey(parts.find(p=>p.id===selected)));
      if(action==='in')zoom(1.15);if(action==='out')zoom(1/1.15);if(action==='reset')resetCamera();if(action==='front'){camera=defaultCamera();camera.yaw=0;camera.pitch=0;zoom(1);}
      if(action==='previous'||action==='next'){const index=parts.findIndex(p=>p.id===selected)+(action==='next'?1:-1);if(parts[index])choose(parts[index].id);}
    });
    on(canvas,'keydown',e=>{if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','+','=','-','_','Home'].includes(e.key))return;e.preventDefault();if(e.key==='Home')resetCamera();else if(['+','='].includes(e.key))zoom(1.1);else if(['-','_'].includes(e.key))zoom(1/1.1);else{const horizontal=['ArrowLeft','ArrowRight'].includes(e.key),amount=['ArrowLeft','ArrowUp'].includes(e.key)?-1:1;if(e.shiftKey)camera[horizontal?'panX':'panY']+=amount*18;else camera[horizontal?'yaw':'pitch']+=amount*.08;camera.pitch=Math.max(-1.15,Math.min(1.15,camera.pitch));schedule();}});
    on(canvas,'wheel',e=>{e.preventDefault();zoom(Math.exp(-Math.max(-150,Math.min(150,e.deltaY))*.002));},{passive:false});on(canvas,'contextmenu',e=>e.preventDefault());
    const pointers=new Map();let gesture=null;
    function pair(){const p=[...pointers.values()];return{x:(p[0].x+p[1].x)/2,y:(p[0].y+p[1].y)/2,d:Math.hypot(p[0].x-p[1].x,p[0].y-p[1].y)};}
    on(canvas,'pointerdown',e=>{if(e.button!==0&&e.button!==2)return;canvas.focus({preventScroll:true});pointers.set(e.pointerId,{x:e.clientX,y:e.clientY,startX:e.clientX,startY:e.clientY,moved:false,pan:e.shiftKey||e.button===2});canvas.setPointerCapture?.(e.pointerId);if(pointers.size>=2){pointers.forEach(p=>p.moved=true);gesture=pair();}});
    on(canvas,'pointermove',e=>{const p=pointers.get(e.pointerId);if(!p)return;const dx=e.clientX-p.x,dy=e.clientY-p.y;p.x=e.clientX;p.y=e.clientY;if(Math.hypot(p.x-p.startX,p.y-p.startY)>4)p.moved=true;if(pointers.size>=2){const next=pair();if(gesture){camera.panX+=next.x-gesture.x;camera.panY+=next.y-gesture.y;if(gesture.d>0)zoom(next.d/gesture.d);}gesture=next;}else if(p.pan||e.shiftKey){camera.panX+=dx;camera.panY+=dy;}else{camera.yaw+=dx*.007;camera.pitch=Math.max(-1.15,Math.min(1.15,camera.pitch+dy*.007));}schedule();});
    function release(e){const p=pointers.get(e.pointerId);if(p&&e.type==='pointerup'&&!p.moved&&!p.pan){const rect=canvas.getBoundingClientRect(),point=[e.clientX-rect.left,e.clientY-rect.top],face=[...hitFaces].reverse().find(f=>inside(point,f.points));if(face)choose(face.part.id);}pointers.delete(e.pointerId);gesture=null;if(canvas.hasPointerCapture?.(e.pointerId))canvas.releasePointerCapture(e.pointerId);}
    for(const event of ['pointerup','pointercancel','lostpointercapture'])on(canvas,event,release);
    const observer=root.ResizeObserver?new ResizeObserver(resize):null;observer?.observe(stage);if(!observer)on(root,'resize',resize);
    dispose=()=>{dead=true;controller.abort();observer?.disconnect();if(frame)root.cancelAnimationFrame(frame);pointers.clear();host.remove();};choose(selected);updateAttention();resize();
  }
  root.TransformerExplorer={mount,cleanup};
  if(typeof module!=='undefined'&&module.exports)module.exports={attention,project,inside,parts,model,sceneFor};
})(typeof window!=='undefined'?window:globalThis);
