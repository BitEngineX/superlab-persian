#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فاز ۲: فارسی‌سازی رشته‌های کاوشگر سه‌بعدی ترنسفورمر (public/transformer.js)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from i18n_ui_1 import apply  # همان موتور ایمن جایگزینی

PAIRS = [
 # --- قالب‌های اجزای مدل: برچسب و توضیح ---------------------------------
 ("['source', 'Source embeddings + positions', -2.05, -3.3, 'encoder', 'Token IDs become learned vectors; sinusoidal position vectors are added in the original model. The encoder receives the complete source sequence.']",
  "['source', 'تعبیه‌های ورودی + موقعیت‌ها', -2.05, -3.3, 'encoder', 'شناسه‌های توکن به بردارهای آموخته‌شده تبدیل می‌شوند و در مدل اصلی بردارهای موقعیت سینوسی به آن‌ها افزوده می‌شود. کدگذار (encoder) کل توالی منبع را یک‌جا دریافت می‌کند.']"),
 ("['enc-attention', 'Multi-head self-attention', -2.05, -1.8, 'encoder', 'Queries, keys, and values come from the encoder stream. Each source position can attend to all non-padding source positions. The original base model used eight heads with separate learned projections.']",
  "['enc-attention', 'خودتوجهی چندسَره', -2.05, -1.8, 'encoder', 'پرسش‌ها (query)، کلیدها (key) و مقدارها (value) از جریان کدگذار می‌آیند. هر موقعیت منبع می‌تواند به همهٔ موقعیت‌های غیرحاشیه‌ای (non-padding) توجه کند. مدل پایهٔ اصلی هشت سَر (head) با تصویرهای خطیِ آموخته‌شدهٔ جداگانه داشت.']"),
 ("['enc-norm-1', 'Add & Norm', -2.05, -1.1, 'norm', 'Add the attention sublayer input to its output, then apply layer normalization. During training the original model applies dropout to the sublayer output before this addition. This is a residual connection with post-normalization.']",
  "['enc-norm-1', 'جمع و نرمال‌سازی', -2.05, -1.1, 'norm', 'ورودی زیرلایهٔ توجه را به خروجی آن بیفزایید، سپس نرمال‌سازی لایه (layer normalization) را اعمال کنید. در آموزش، مدل اصلی پیش از این جمع، dropout را روی خروجی زیرلایه اعمال می‌کند. این یک اتصال باقی‌مانده (residual) با نرمال‌سازیِ پسین است.']"),
 ("['enc-ffn', 'Feed-forward network', -2.05, 0, 'encoder', 'Two learned linear transformations with a ReLU between them operate at every position. Within a layer the same feed-forward weights are applied to each position; different layers have their own parameters.']",
  "['enc-ffn', 'شبکهٔ پیشرو', -2.05, 0, 'encoder', 'دو تبدیل خطیِ آموخته‌شده با یک ReLU میان آن‌ها، در هر موقعیت اعمال می‌شوند. درون یک لایه، وزن‌های یکسانِ شبکهٔ پیشرو روی همهٔ موقعیت‌ها به کار می‌رود؛ لایه‌های مختلف پارامترهای خودشان را دارند.']"),
 ("['enc-norm-2', 'Add & Norm → encoder memory', -2.05, 0.7, 'norm', 'The feed-forward sublayer has another residual addition and layer normalization. After all six encoder layers, the final encoder representations supply keys and values to cross-attention in every decoder layer.']",
  "['enc-norm-2', 'جمع و نرمال‌سازی → حافظهٔ کدگذار', -2.05, 0.7, 'norm', 'زیرلایهٔ پیشرو هم یک جمع باقی‌مانده و یک نرمال‌سازی لایهٔ دیگر دارد. پس از هر شش لایهٔ کدگذار، نمایش‌های نهایی کدگذار کلیدها و مقدارها را برای توجه متقابل در همهٔ لایه‌های کدگشا تأمین می‌کنند.']"),
 ("['target', 'Output-prefix embeddings + positions', 2.05, -3.3, 'decoder', 'During training, target tokens are shifted so a position predicts the following token. At inference, the prefix contains tokens generated so far. Embeddings and position information enter the decoder.']",
  "['target', 'تعبیه‌های پیشوند خروجی + موقعیت‌ها', 2.05, -3.3, 'decoder', 'در آموزش، توکن‌های هدف جابه‌جا (shift) می‌شوند تا هر موقعیت توکن بعدی را پیش‌بینی کند. در استنتاج، پیشوند شامل توکن‌هایی است که تا این لحظه تولید شده‌اند. تعبیه‌ها و اطلاعات موقعیت وارد کدگشا می‌شوند.']"),
 ("['dec-attention', 'Masked multi-head attention', 2.05, -2.2, 'decoder', 'Queries, keys, and values come from the decoder stream. A causal mask prevents each position from seeing later target tokens. Training can process known target positions in parallel without revealing the future.']",
  "['dec-attention', 'توجه چندسَرهٔ ماسک‌دار', 2.05, -2.2, 'decoder', 'پرسش‌ها، کلیدها و مقدارها از جریان کدگشا می‌آیند. ماسک علّی (causal mask) مانع می‌شود که هر موقعیت توکن‌های بعدی را ببیند. آموزش می‌تواند موقعیت‌های شناخته‌شدهٔ هدف را به‌صورت موازی پردازش کند، بدون آن‌که آینده را آشکار کند.']"),
 ("['dec-norm-1', 'Add & Norm', 2.05, -1.5, 'norm', 'A residual addition and layer normalization wrap masked self-attention. The causal restriction belongs to the attention computation, not to the normalization step.']",
  "['dec-norm-1', 'جمع و نرمال‌سازی', 2.05, -1.5, 'norm', 'یک جمع باقی‌مانده و یک نرمال‌سازی لایه، خودتوجهی ماسک‌دار را در بر می‌گیرد. محدودیت علّی به محاسبهٔ توجه مربوط است، نه به مرحلهٔ نرمال‌سازی.']"),
 ("['cross', 'Encoder–decoder cross-attention', 2.05, -0.5, 'cross', 'Queries come from the decoder. Keys and values come from the final encoder output. This lets the generated output condition on the source sequence. The orange connection denotes encoder memory, not a new self-attention block.']",
  "['cross', 'توجه متقابل کدگذار–کدگشا', 2.05, -0.5, 'cross', 'پرسش‌ها از کدگشا می‌آیند. کلیدها و مقدارها از خروجی نهایی کدگذار می‌آیند. این کار باعث می‌شود خروجی تولیدشده به توالی منبع مشروط شود. اتصال نارنجی نشان‌دهندهٔ حافظهٔ کدگذار است، نه یک بلوک خودتوجهی تازه.']"),
 ("['dec-norm-2', 'Add & Norm', 2.05, 0.2, 'norm', 'A residual addition and layer normalization wrap cross-attention. The resulting vectors continue through the decoder feed-forward sublayer.']",
  "['dec-norm-2', 'جمع و نرمال‌سازی', 2.05, 0.2, 'norm', 'یک جمع باقی‌مانده و یک نرمال‌سازی لایه، توجه متقابل را در بر می‌گیرد. بردارهای حاصل از زیرلایهٔ پیشروی کدگشا عبور می‌کنند.']"),
 ("['dec-ffn', 'Feed-forward network', 2.05, 1.2, 'decoder', 'The decoder also transforms features independently at each position using a feed-forward network. Attention mixes information across positions; this sublayer transforms the resulting features.']",
  "['dec-ffn', 'شبکهٔ پیشرو', 2.05, 1.2, 'decoder', 'کدگشا هم ویژگی‌ها را در هر موقعیت به‌طور مستقل با یک شبکهٔ پیشرو تبدیل می‌کند. توجه اطلاعات را میان موقعیت‌ها می‌آمیزد؛ این زیرلایه ویژگی‌های حاصل را تبدیل می‌کند.']"),
 ("['dec-norm-3', 'Add & Norm → next layer', 2.05, 1.9, 'norm', 'A third residual addition and layer normalization finish the decoder layer. Repeat the layer structure six times with different learned parameters, then send the final decoder output to the vocabulary projection.']",
  "['dec-norm-3', 'جمع و نرمال‌سازی → لایهٔ بعد', 2.05, 1.9, 'norm', 'سومین جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ کدگشا را کامل می‌کند. این ساختار را شش بار با پارامترهای آموخته‌شدهٔ متفاوت تکرار کنید، سپس خروجی نهایی کدگشا را به تصویر واژگان بفرستید.']"),
 ("['output', 'Linear projection + softmax', 2.05, 3, 'output', 'Project the final decoder representation into vocabulary-sized logits, then turn them into token probabilities. Choose a token and repeat for autoregressive generation. The scene does not implement training or generate language.']",
  "['output', 'تصویر خطی + softmax', 2.05, 3, 'output', 'نمایش نهایی کدگشا را به logitهایی به اندازهٔ واژگان تصویر کنید، سپس آن‌ها را به احتمال توکن تبدیل کنید. یک توکن انتخاب کنید و برای تولید خودبازگشتی (autoregressive) تکرار کنید. این صحنه آموزش یا تولید زبان را پیاده‌سازی نمی‌کند.']"),

 # --- نام لایه‌ها و نام‌های کوتاه --------------------------------------
 ("const layerName=key=>{const [stack,n]=key.split(':');return `${stack==='encoder'?'Encoder':'Decoder'} layer ${n}`};",
  "const fa=v=>String(v).replace(/[0-9]/g,d=>'۰۱۲۳۴۵۶۷۸۹'[d]);\n  const layerName=key=>{const [stack,n]=key.split(':');return `${stack==='encoder'?'کدگذار':'کدگشا'} · لایهٔ ${fa(n)}`};"),
 ("const shortNames={'source':'Source + positions','target':'Prefix + positions','enc-attention':'Self-attention','enc-norm-1':'Add & Norm','enc-norm-2':'Add & Norm','enc-ffn':'Feed-forward','dec-attention':'Masked attention','dec-norm-1':'Add & Norm','dec-norm-2':'Add & Norm','dec-norm-3':'Add & Norm','cross':'Cross-attention','dec-ffn':'Feed-forward','output':'Linear + softmax'};",
  "const shortNames={'source':'منبع + موقعیت','target':'پیشوند + موقعیت','enc-attention':'خودتوجهی','enc-norm-1':'جمع + نرمال','enc-norm-2':'جمع + نرمال','enc-ffn':'پیشرو','dec-attention':'توجه ماسک‌دار','dec-norm-1':'جمع + نرمال','dec-norm-2':'جمع + نرمال','dec-norm-3':'جمع + نرمال','cross':'توجه متقابل','dec-ffn':'پیشرو','output':'خطی + softmax'};"),
 ("if(templateId==='enc-norm-2')label=layer===6?'Add & Norm → encoder memory':'Add & Norm → next encoder layer';",
  "if(templateId==='enc-norm-2')label=layer===6?'جمع + نرمال → حافظهٔ کدگذار':'جمع + نرمال → لایهٔ بعدی کدگذار';"),
 ("if(templateId==='dec-norm-3')label=layer===6?'Add & Norm → vocabulary head':'Add & Norm → next decoder layer';",
  "if(templateId==='dec-norm-3')label=layer===6?'جمع + نرمال → سر واژگان':'جمع + نرمال → لایهٔ بعدی کدگشا';"),

 # --- صحنه‌سازی --------------------------------------------------------
 ("nodes.push(outside(originalInput,group.number===1?'Embeddings + positions':`From ${group.stack} layer ${group.number-1}`,bottom.x,bottom.y-1.15,group.stack));",
  "nodes.push(outside(originalInput,group.number===1?'تعبیه‌ها + موقعیت‌ها':`از لایهٔ ${fa(group.number-1)} ${group.stack==='encoder'?'کدگذار':'کدگشا'}`,bottom.x,bottom.y-1.15,group.stack));"),
 ("nodes.push(outside(originalOutput,group.number===6?(group.stack==='encoder'?'Final encoder memory':'To linear + softmax'):`To ${group.stack} layer ${group.number+1}`,top.x,top.y+1.15,group.stack));",
  "nodes.push(outside(originalOutput,group.number===6?(group.stack==='encoder'?'حافظهٔ نهایی کدگذار':'به خطی + softmax'):`به لایهٔ ${fa(group.number+1)} ${group.stack==='encoder'?'کدگذار':'کدگشا'}`,top.x,top.y+1.15,group.stack));"),
 ("if(group.stack==='decoder')nodes.push(outside('encoder-6-enc-norm-2','Final encoder memory',-3.3,-.5,'encoder'));",
  "if(group.stack==='decoder')nodes.push(outside('encoder-6-enc-norm-2','حافظهٔ نهایی کدگذار',-3.3,-.5,'encoder'));"),

 # --- قلم بوم سه‌بعدی ---------------------------------------------------
 ("context.font=`600 ${size}px system-ui, sans-serif`;",
  "context.font=`600 ${size}px Vazirmatn, system-ui, sans-serif`;"),

 # --- پوستهٔ کاوشگر -----------------------------------------------------
 ("host.setAttribute('aria-label','Interactive Transformer explorer');",
  "host.setAttribute('aria-label','کاوشگر تعاملی ترنسفورمر');"),
 ("<span class=\"tx-kicker\">INSIDE THE 2017 TRANSFORMER</span><h2>The whole model. Layer by layer.</h2><p>Six encoder blocks and six decoder blocks extend into depth. Operations inside each block run bottom to top.</p></div><span class=\"tx-badge\">12 layers · 63 components</span>",
  "<span class=\"tx-kicker\">درون ترنسفورمر ۲۰۱۷</span><h2>کل مدل. لایه به لایه.</h2><p>شش بلوک کدگذار و شش بلوک کدگشا در عمق گسترده شده‌اند. عملیات درون هر بلوک از پایین به بالا اجرا می‌شود.</p></div><span class=\"tx-badge\">۱۲ لایه · ۶۳ جزء</span>"),
 ("aria-pressed=\"true\">Whole model</button>", "aria-pressed=\"true\">کل مدل</button>"),
 (">Select a layer to unfold its attention, feed-forward, and residual paths.</p>",
  ">یک لایه را انتخاب کنید تا مسیرهای توجه، شبکهٔ پیشرو و اتصال‌های باقی‌ماندهٔ آن باز شود.</p>"),
 ("${stack==='encoder'?'Encoder':'Decoder'}</span>", "${stack==='encoder'?'کدگذار':'کدگشا'}</span>"),
 ("aria-label=\"Inspect ${layerName(l.key).toLowerCase()}\"", "aria-label=\"بررسی ${layerName(l.key)}\""),
 ("aria-label=\"3D Transformer with six encoder and six decoder layers. Arrow keys rotate, Shift and arrows pan, plus and minus zoom, Home resets. Layer buttons and the component menu provide keyboard selection.\"",
  "aria-label=\"ترنسفورمر سه‌بعدی با شش لایهٔ کدگذار و شش لایهٔ کدگشا. کلیدهای جهت می‌چرخانند، Shift و جهت جابه‌جا می‌کنند، + و − بزرگ‌نمایی می‌کنند و Home بازنشانی می‌کند. دکمه‌های لایه و منوی اجزا انتخاب با صفحه‌کلید را ممکن می‌کنند.\""),
 (">Your browser cannot draw the 3D view. Use the layer buttons, component menu, and numerical activity below.</p>",
  ">مرورگر شما نمی‌تواند نمای سه‌بعدی را ترسیم کند. از دکمه‌های لایه، منوی اجزا و فعالیت عددی زیر استفاده کنید.</p>"),
 ("<span>● Encoder attention</span><span>● Decoder attention</span><span>● Cross-attention</span><span>● Feed-forward</span><span>● Add & Norm</span>",
  "<span>● توجه کدگذار</span><span>● توجه کدگشا</span><span>● توجه متقابل</span><span>● شبکهٔ پیشرو</span><span>● جمع و نرمال</span>"),
 (">Layer 1 at the front → layer 6 at the back · 6 blocks per stack</div>",
  ">لایهٔ ۱ در جلو ← لایهٔ ۶ در عقب · ۶ بلوک در هر پشته</div>"),
 ("aria-label=\"3D view controls\"><button type=\"button\" data-tx=\"in\" aria-label=\"Zoom in\">＋</button><button type=\"button\" data-tx=\"out\" aria-label=\"Zoom out\">−</button><button type=\"button\" data-tx=\"reset\">Reset view</button><button type=\"button\" data-tx=\"front\">Front view</button><label><input type=\"checkbox\" id=\"tx-spread\"> Separate depth layers</label><label><input type=\"checkbox\" id=\"tx-labels\" checked> Labels</label><label><input type=\"checkbox\" id=\"tx-connections\" checked> Connections</label><output id=\"tx-zoom\" aria-label=\"Zoom level\">100%</output>",
  "aria-label=\"کنترل‌های نمای سه‌بعدی\"><button type=\"button\" data-tx=\"in\" aria-label=\"بزرگ‌نمایی\">＋</button><button type=\"button\" data-tx=\"out\" aria-label=\"کوچک‌نمایی\">−</button><button type=\"button\" data-tx=\"reset\">بازنشانی نما</button><button type=\"button\" data-tx=\"front\">نمای روبه‌رو</button><label><input type=\"checkbox\" id=\"tx-spread\"> جداسازی لایه‌های عمقی</label><label><input type=\"checkbox\" id=\"tx-labels\" checked> برچسب‌ها</label><label><input type=\"checkbox\" id=\"tx-connections\" checked> اتصال‌ها</label><output id=\"tx-zoom\" aria-label=\"سطح بزرگ‌نمایی\">۱۰۰٪</output>"),
 ("<p class=\"tx-help\" id=\"tx-help\">Drag to rotate · Shift-drag or right-drag to pan · Scroll to zoom · Touch: one finger rotates, two pan and zoom. Keyboard: arrows rotate, Shift + arrows pan, + / − zoom, Home resets. A head-on view overlaps the depth layers; rotate to see their separation.</p>",
  "<p class=\"tx-help\" id=\"tx-help\">بکشید تا بچرخد · با Shift و کشیدن یا کشیدن با کلید راست جابه‌جا کنید · با اسکرول بزرگ‌نمایی کنید · لمسی: یک انگشت می‌چرخاند، دو انگشت جابه‌جا و بزرگ‌نمایی می‌کند. صفحه‌کلید: کلیدهای جهت می‌چرخانند، Shift + جهت جابه‌جا می‌کند، + / − بزرگ‌نمایی و Home بازنشانی می‌کند. در نمای روبه‌رو لایه‌های عمقی روی هم می‌افتند؛ برای دیدن فاصلهٔ آن‌ها بچرخانید.</p>"),
 ("<span class=\"tx-kicker\">FOLLOW THE CALCULATION</span>", "<span class=\"tx-kicker\">محاسبه را دنبال کنید</span>"),
 ("aria-label=\"Previous component\">← Previous</button><button type=\"button\" data-tx=\"next\" aria-label=\"Next component\">Next →</button>",
  "aria-label=\"جزء قبلی\">جزء قبلی →</button><button type=\"button\" data-tx=\"next\" aria-label=\"جزء بعدی\">جزء بعدی ←</button>"),
 ("<label for=\"tx-component\">INSPECT A COMPONENT</label>", "<label for=\"tx-component\">یک جزء را بررسی کنید</label>"),
 (">Open selected layer</button>", ">بازکردن لایهٔ انتخاب‌شده</button>"),
 ("<p class=\"tx-model-note\">Schematic geometry, not real activations or parameter sizes. Orange links carry final encoder memory to every decoder layer. Dashed paths in detail views are residual additions.</p>",
  "<p class=\"tx-model-note\">هندسهٔ شماتیک است، نه فعال‌سازی واقعی یا اندازهٔ واقعی پارامترها. پیوندهای نارنجی حافظهٔ نهایی کدگذار را به هر لایهٔ کدگشا می‌رسانند. مسیرهای خط‌چین در نمای جزئیات، جمع‌های باقی‌مانده هستند.</p>"),
 ("<span>8 PARALLEL ATTENTION HEADS</span>", "<span>۸ سَر توجه موازی</span>"),
 ("<small>Each head has its own query, key, and value projections. Concatenate their outputs, then project.</small>",
  "<small>هر سَر تصویرهای پرسش، کلید و مقدار خودش را دارد. خروجی آن‌ها را به هم بچسبانید و سپس تصویر کنید.</small>"),
 ("<span class=\"tx-kicker\">TRY ONE ATTENTION HEAD</span><h3>Which information gets through?</h3><p>Query at position B: <code>q = [<output id=\"tx-q-value\">1.0</output>, 0]</code>. Keys and values stay fixed. These vectors are invented, not trained.</p><label for=\"tx-query\">Query's first coordinate</label>",
  "<span class=\"tx-kicker\">یک سَر توجه را امتحان کنید</span><h3>کدام اطلاعات عبور می‌کند؟</h3><p>پرسش در موقعیت B: <code>q = [<output id=\"tx-q-value\">1.0</output>, 0]</code>. کلیدها و مقدارها ثابت می‌مانند. این بردارها ساختگی‌اند و آموزش ندیده‌اند.</p><label for=\"tx-query\">مؤلفهٔ اول پرسش</label>"),
 ("> Apply a causal mask (hide future position C)</label>", "> اعمال ماسک علّی (پنهان‌کردن موقعیت آیندهٔ C)</label>"),
 ("['A · past','B · current','C · future']", "['A · گذشته','B · اکنون','C · آینده']"),
 ("<p class=\"tx-model-note\">Scores = qKᵀ / √2; softmax turns allowed scores into weights. Output = weighted sum of values. The worked vectors appear in the lesson below.</p>",
  "<p class=\"tx-model-note\">امتیازها = qKᵀ / √2؛ تابع softmax امتیازهای مجاز را به وزن تبدیل می‌کند. خروجی = جمع وزن‌دار مقدارها. بردارهای حل‌شدهٔ نمونه در درس زیر آمده است.</p>"),

 # --- منطق انتخاب جزء ---------------------------------------------------
 ("find('#tx-family').textContent=p.layer?layerName(layerKey(p)).toUpperCase():p.stack==='output'?'OUTPUT DISTRIBUTION':`${p.stack.toUpperCase()} INPUT`;",
  "find('#tx-family').textContent=p.layer?layerName(layerKey(p)):p.stack==='output'?'توزیع خروجی':p.stack==='encoder'?'ورودی کدگذار':'ورودی کدگشا';"),
 ("if(p.templateId==='enc-norm-2')description=`Residual addition and layer normalization finish encoder layer ${p.layer}. `+(p.layer===6?'These final encoder representations provide keys and values to cross-attention in all six decoder layers.':`The output continues into encoder layer ${p.layer+1}. Cross-attention uses the final output of layer 6, not this intermediate representation.`);",
  "if(p.templateId==='enc-norm-2')description=`جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ ${fa(p.layer)} کدگذار را کامل می‌کند. `+(p.layer===6?'این نمایش‌های نهایی کدگذار کلیدها و مقدارها را برای توجه متقابل در همهٔ شش لایهٔ کدگشا فراهم می‌کنند.':`خروجی به لایهٔ ${fa(p.layer+1)} کدگذار می‌رود. توجه متقابل از خروجی نهایی لایهٔ ۶ استفاده می‌کند، نه از این نمایش میانی.`);"),
 ("if(p.templateId==='dec-norm-3')description=`Residual addition and layer normalization finish decoder layer ${p.layer}. `+(p.layer===6?'The output goes to the vocabulary projection and softmax.':`The output continues into decoder layer ${p.layer+1}, whose learned parameters are separate.`);",
  "if(p.templateId==='dec-norm-3')description=`جمع باقی‌مانده و نرمال‌سازی لایه، لایهٔ ${fa(p.layer)} کدگشا را کامل می‌کند. `+(p.layer===6?'خروجی به تصویر واژگان و softmax می‌رود.':`خروجی به لایهٔ ${fa(p.layer+1)} کدگشا می‌رود که پارامترهای آموخته‌شدهٔ آن جداگانه است.`);"),
 ("description+=` This is ${p.stack} layer ${p.layer}; parameters are not shared with other layers.`;",
  "description+=` این لایهٔ ${fa(p.layer)} ${p.stack==='encoder'?'کدگذار':'کدگشا'} است؛ پارامترهای آن با لایه‌های دیگر به اشتراک گذاشته نمی‌شود.`;"),
 ("find('#tx-part-description').textContent=description;", "find('#tx-part-description').textContent=description;"),
 ("find('#tx-tour-status').textContent=`${index+1} / ${parts.length} · ${p.layer?layerName(layerKey(p))+' · ':''}${shortNames[p.templateId]}`;",
  "find('#tx-tour-status').textContent=`${fa(index+1)} / ${fa(parts.length)} · ${p.layer?layerName(layerKey(p))+' · ':''}${shortNames[p.templateId]}`;"),
 ("find('#tx-zoom').textContent=Math.round(camera.zoom*100)+'%';", "find('#tx-zoom').textContent=Math.round(camera.zoom*100)+'٪';"),
 ("label(`${left?'E':'D'}${group.number}`,[p.x-1.6,last.y+.68,p.z+.36]", "label(`${left?'ک':'گ'}${fa(group.number)}`,[p.x-1.6,last.y+.68,p.z+.36]"),
 ("label(`${stack.toUpperCase()} · 6 layers`,[top.x,5.7,0]", "label(`${stack==='encoder'?'کدگذار':'کدگشا'} · ۶ لایه`,[top.x,5.7,0]"),
 ("label(`${p.stack==='encoder'?'E':'D'}${p.layer} · ${shortNames[p.templateId]}`", "label(`${p.stack==='encoder'?'ک':'گ'}${fa(p.layer)} · ${shortNames[p.templateId]}`"),

 # --- وضعیت‌ها ---------------------------------------------------------
 ("find('.tx-stage-caption').textContent=focus?`${layerName(focus)} · solid: main path · dashed: residual · orange: encoder memory`:'Layer 1 at the front → layer 6 at the back · 6 blocks per stack';",
  "find('.tx-stage-caption').textContent=focus?`${layerName(focus)} · پیوسته: مسیر اصلی · خط‌چین: باقی‌مانده · نارنجی: حافظهٔ کدگذار`:'لایهٔ ۱ در جلو ← لایهٔ ۶ در عقب · ۶ بلوک در هر پشته';"),
 ("find('.tx-result').textContent=`Weighted output = [${r.output.map(x=>x.toFixed(4)).join(', ')}]. ${masked?'Future position C is blocked.':'All three positions are visible.'}`;",
  "find('.tx-result').textContent=`خروجی وزن‌دار = [${r.output.map(x=>x.toFixed(4)).join(', ')}]. ${masked?'موقعیت آیندهٔ C مسدود شده است.':'هر سه موقعیت قابل مشاهده‌اند.'}`;"),
]

if __name__ == '__main__':
    sys.exit(0 if apply('public/transformer.js', PAIRS) else 1)
