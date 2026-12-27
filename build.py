# -*- coding: utf-8 -*-
import html, json

CSS = """
:root{--cream:#f7f2e8;--card:#ffffff;--ink:#1c1a17;--muted:#6f665a;--accent:#1f6b4f;--num:#a35a24}
*{box-sizing:border-box}
body{margin:0;background:var(--cream);color:var(--ink);font:17px/1.7 system-ui,-apple-system,"Segoe UI","Noto Naskh Arabic",Tahoma,Arial,sans-serif}
.page{max-width:1000px;margin:0 auto;padding:0 22px 90px}
header.bar{padding:22px 0 0}
.brand{font-weight:800;font-size:15px}
.brand a{color:var(--ink);text-decoration:none}
.hero{padding:44px 0 0}
.heroGrid{display:grid;grid-template-columns:1fr 330px;gap:44px;align-items:center}
.hero h1{font-size:46px;line-height:1.24;margin:0 0 16px;letter-spacing:-.6px;text-align:right}
.hero p.lead{margin:0 0 26px;color:var(--muted);font-size:18px;max-width:760px;text-align:right}
.chips{display:flex;gap:12px;flex-wrap:wrap;margin:0 0 22px}
.chip{background:var(--card);border-radius:14px;padding:14px 22px;min-width:150px}
.chip b{display:block;color:var(--num);font-size:26px;font-weight:800;line-height:1.1}
.chip span{font-size:13px;color:var(--muted)}
.priceRow{display:flex;align-items:baseline;gap:12px;margin:0 0 20px;flex-wrap:wrap}
.priceRow b{font-size:30px;font-weight:800;letter-spacing:-.5px}
.priceRow span{color:var(--muted);font-size:14px}
.ctas{display:flex;gap:12px;flex-wrap:wrap}
.cta{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;font-size:16px;padding:15px 30px;border-radius:14px}
.cta.alt{background:transparent;color:var(--accent);border:1.5px solid var(--accent)}
section.sec{margin-top:58px}
section.sec h2{font-size:26px;margin:0 0 20px;letter-spacing:-.3px;text-align:right}
.cards{display:grid;gap:16px;grid-template-columns:repeat(4,1fr)}
.cards.three{grid-template-columns:repeat(3,1fr)}
.card{background:var(--card);border-radius:14px;padding:13px 16px;display:grid;grid-template-columns:auto 1fr;column-gap:10px;row-gap:3px;align-items:baseline;min-height:104px;align-content:start}
.card .n{grid-area:1/1;color:var(--num);font-weight:800;font-size:19px;line-height:1.2}
.card .t{grid-area:1/2;font-weight:700;font-size:16.5px;line-height:1.35}
.card .d{grid-area:2/1/3/3;color:var(--muted);font-size:13.5px;line-height:1.5;overflow:hidden;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical}
.sep{margin:14px 0 0;background:var(--card);border-radius:14px;padding:14px 18px;color:var(--muted);font-size:14.5px;line-height:1.65}
.sep b{color:var(--ink)}
.faq .row{padding:18px 0;border-top:1px solid rgba(28,26,23,.10)}
.faq .row:first-child{border-top:0;padding-top:0}
.faq .q{font-weight:700;font-size:16.5px;margin:0 0 6px}
.faq .a{color:var(--muted);font-size:15px;margin:0;line-height:1.65}
.finalCta{margin-top:58px;background:var(--card);border-radius:18px;padding:30px 26px}
.finalCta h2{margin:0 0 8px;font-size:26px}
.finalCta p{color:var(--muted);margin:0 0 20px;font-size:15.5px}
.phone{background:var(--card);border-radius:26px;padding:9px;box-shadow:0 14px 34px rgba(28,26,23,.10);border:1px solid rgba(28,26,23,.06)}
.phone img{width:100%;display:block;border-radius:19px}
footer.foot{margin-top:58px;color:var(--muted);font-size:13px}
@media (max-width:900px){.cards,.cards.three{grid-template-columns:repeat(2,1fr)}.heroGrid{grid-template-columns:1fr;gap:26px}.phone{max-width:330px;margin:0 auto}.hero h1{font-size:32px}}
@media (max-width:560px){.cards,.cards.three{grid-template-columns:1fr}.hero h1{font-size:30px}.chip{min-width:0;flex:1;padding:12px 14px}.card{min-height:0;padding:13px 16px}section.sec{margin-top:44px}.hero{padding-top:34px}}
"""

AR='٠١٢٣٤٥٦٧٨٩'
def lat(x):
    return ''.join(str(AR.index(c)) if c in AR else c for c in str(x))
def card(n,t,d):
    return '<div class="card"><div class="n">%s</div><div class="t">%s</div><div class="d">%s</div></div>'%(html.escape(lat(n)),html.escape(t),html.escape(d))
def section(title,cards,cls='cards'):
    return '<section class="sec"><h2>%s</h2><div class="%s">%s</div></section>'%(html.escape(title),cls,''.join(cards))
def faq_section(title,items):
    rows=''.join('<div class="row"><p class="q">%s</p><p class="a">%s</p></div>'%(html.escape(q),html.escape(a)) for q,a in items)
    return '<section class="sec faq"><h2>%s</h2>%s</section>'%(html.escape(title),rows)

WA='https://wa.me/201041665487?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B4%D9%88%D9%81%20%D8%A3%D9%88%D9%84%20%D8%B1%D8%AF'

secs=[
 section('٢٤ سؤال بيوصلوا كل يوم',[
  card('١','السعر كام؟','أول سؤال، وأكتر واحد بيضيع'),
  card('٢','في مقاسي؟','قبل ما تسأل عن المقاس'),
  card('٣','لسه متوفر؟','الرد المتأخر = بيشتري من غيرك'),
  card('٤','الشحن بكام؟','مصاريف الشحن بتقفل الأوردر'),
  card('٥','يوصل امتى؟','ميعاد غامض = عميل بيسيب'),
  card('٦','أقدر أدفع عند الاستلام؟','الدفع بيقلق نص الزباين'),
  card('٧','أرجع لو مش عاجبني؟','الاسترجاع بيمنع الشراء'),
  card('٨','انت فين؟','الثقة بتبدأ من المكان'),
 ]),
 section('إيه اللي بيوفر عليك',[
  card('١','وقت الرد','بدل ما تكتب كل رد من الأول'),
  card('٢','أوردرات بتضيع','الرد السريع بيسدل قبل ما يفكر'),
  card('٣','نفس الرد ٢٠ مرة','تنسخ بدل ما تعيد الصياغة'),
  card('٤','رد بيبيع','مش رد بيقول «تمام» وخلاص'),
 ],'cards three'),
 section('٦ مواضيع',[
  card('١','السعر','بكام، في خصم، ليه أغلى، شامل الشحن'),
  card('٢','المقاس والمواصفات','المقاس، الخامة، الألوان'),
  card('٣','التوفر','متوفر، بيرجع امتى، الكمية، الجديد'),
  card('٤','الشحن','بكام، يوصل امتى، المحافظات، الاستلام'),
  card('٥','الدفع','عند الاستلام، فودافون كاش، تقسيط، فاتورة'),
  card('٦','الثقة والاسترجاع','انت فين، الاسترجاع، الضمان، صور حقيقية'),
 ],'cards three')
 + '<p class="sep"><b>أول رد = قبل الأوردر.</b> الرسالة اللي بعد الأوردر (تأكيد، شحن، استلام، تقييم) دي منتج تاني اسمه <b>رسائل المتابعة</b>.</p>'
 + section('لمين',[
  card('١','أكل بيتي','أسعار وأوزان ومواعيد'),
  card('٢','ملابس','مقاسات واستبدال'),
  card('٣','إكسسوارات','أسئلة كتير وأوردرات صغيرة'),
  card('٤','مستحضرات','مكونات واستخدام'),
 ],'cards three'),
]
faq=faq_section('أسئلة بتتكرر',[
 ('الردود بتبعت لوحدها؟','لأ. انت بتنسخها وتبعتها من رقم متجرك على واتساب. مفيش ربط بحسابك ولا أتمتة.'),
 ('بتشتغل على إيه؟','على الموبايل أو اللابتوب من المتصفح. مفيش تحميل ولا حساب، والبيانات بتفضل على جهازك.'),
 ('الردود جاهزة زي ما هي؟','لأ، هي مكتوبة ببياناتك (اسم المتجر، المنتج، السعر، التوصيل، الدفع) وبصياغة تناسب نبرتك، وانت تعدّلها زي ما تحب.'),
 ('بتاخد وقت قد إيه؟','دقيقة تملأ الخانات، وبعدها كل رد بيتنسخ بضغطة.'),
])
final=('<section class="finalCta"><h2>ابدأ بأول رد النهاردة</h2>'
 '<p>ابعتلنا على واتساب ونجهزلك الردود على بيانات متجرك.</p>'
 '<div class="ctas"><a class="cta" href="%s">اطلب الديمو على واتساب</a>'
 '<a class="cta alt" href="./app.html">جرّب الأداة دلوقتي</a></div></section>')%WA

def page(title,h1,lead,chips,price,price_note,secs,hero_img):
    chip_html=''.join('<div class="chip"><b>%s</b><span>%s</span></div>'%(html.escape(a),html.escape(b)) for a,b in chips)
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(lead)s">
<style>%(css)s</style></head><body><div class="page">
<header class="bar"><div class="brand"><a href="./">أول رد</a></div></header>
<div class="hero"><div class="heroGrid"><div class="heroText">
<h1>%(h1)s</h1><p class="lead">%(lead)s</p>
<div class="chips">%(chips)s</div>
<div class="priceRow"><b>%(price)s</b><span>%(note)s</span></div>
<div class="ctas"><a class="cta" href="%(wa)s">اطلب الديمو على واتساب</a><a class="cta alt" href="./app.html">جرّب الأداة دلوقتي</a></div>
</div><div class="phone"><img src="shot.png" alt="لقطة من التطبيق"></div></div></div>
%(secs)s
<footer class="foot">أول رد — أداة ردود جاهزة للبائعين على واتساب. بتشتغل على جهازك من غير حساب. الردود قوالب: راجع أي سطر فيه وعد (سعر/شحن/استبدال) على سياستك قبل الإرسال.</footer>
</div></body></html>"""%dict(title=html.escape(title),css=CSS,h1=html.escape(h1),lead=html.escape(lead),chips=chip_html,
        price=html.escape(price),note=html.escape(price_note),wa=WA,secs=''.join(secs)+faq+final,hero_img=hero_img)

open('index.html','w',encoding='utf-8').write(page(
 'أول رد — ٢٤ رد جاهز على أسئلة الزباين',
 'العميل بيسأل «بكام؟» وانت لسه بتفكر تكتب إيه',
 '٢٤ سؤال بيوصلوا كل يوم على واتساب، ولكل واحد رد جاهز ببيانات متجرك — تنسخه وتبعت.',
 [('٢٤','رد'),('٣','نبرات'),('٦','مواضيع')],
 '149 ج.م','دفعة واحدة · مفيش اشتراك شهري', secs, 'shot.png'))
print('index ok')
