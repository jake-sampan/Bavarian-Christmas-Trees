"""Compose site-deploy/visit-contact.html from the tree-care page scaffold.

Header, hero art, footer, help button and shared scripts come from tree-care.html;
the visit ticket + map come from the home page. Only the copy and the middle
sections are new. Facts used are the ones in the research library; anything
unconfirmed is marked with class="tbc".
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "site-deploy"
tc = (SRC / "tree-care.html").read_text(encoding="utf-8")
idx = (SRC / "index.html").read_text(encoding="utf-8")


def section(html, cls):
    return re.search(r'<section class="' + cls + r'.*?</section>', html, re.S).group(0)


def edge(html, cls):
    return re.search(r'<svg class="edge".*?</svg>', section(html, cls), re.S).group(0)


visit = section(idx, "visit")
vsvgs = re.findall(r"<svg viewBox=\"0 0 24 24\".*?</svg>", visit, re.S)
PIN, CLOCK, PHONE, ARROW = vsvgs[0], vsvgs[1], vsvgs[2], vsvgs[3]
MAP_PIN = re.search(r'<svg viewBox="0 0 40 52".*?</svg>', visit, re.S).group(0)
ticket = re.search(r'<div class="ticket">.*?<div class="map">.*?</div>\s*</div>', visit, re.S).group(0)
ticket = ticket.replace("<h3>Come make a day of it</h3>", "<h3>Bavarian Christmas Tree Farm</h3>")

daily = section(tc, "daily")
TIP_ICONS = re.findall(r"<li><svg.*?</svg>", daily, re.S)
TIP_ICONS = [t[4:] for t in TIP_ICONS]

MSG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zm3 6.5a1.5 1.5 0 1 0 0 .01zm5 0a1.5 1.5 0 1 0 0 .01zm5 0a1.5 1.5 0 1 0 0 .01z"/></svg>'
FB = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4a22 22 0 0 0-2.5-.1c-2.4 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8z"/></svg>'


CAL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 1h2v2h6V1h2v2h3a2 2 0 0 1 2 2v15a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h3zm13 8H4v11h16zM6 11h3v3H6zm5 0h3v3h-3zm5 0h3v3h-3zM6 16h3v3H6zm5 0h3v3h-3z"/></svg>'
TREE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1l5 6.5h-2.6L19 14h-3l4 6h-6.5v3h-3v-3H4l4-6H5l4.6-6.5H7z"/></svg>'
TAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="M2 3a1 1 0 0 1 1-1h8.6a1 1 0 0 1 .7.3l9.4 9.4a1 1 0 0 1 0 1.4l-8.6 8.6a1 1 0 0 1-1.4 0L2.3 12.3a1 1 0 0 1-.3-.7zm5.5 6a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3z"/></svg>'
CART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 4h4l1.2 3H21l-2 9H8.6l-.5 2H20v2H5.5l1.2-4.6L3.6 6H1zm7 18a2 2 0 1 1 0-4 2 2 0 0 1 0 4zm10 0a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/></svg>'

NEW_CSS = """
/* ============ visit & contact page ============ */
.find .road-head{padding-bottom:48px}
.find .ticket{margin-bottom:8px}
.find .edge,.when .edge,.reach .edge,.day .edge{height:clamp(120px,13vw,190px);margin-top:24px}
.tbc{font-style:italic;text-decoration:underline dotted;text-decoration-thickness:1px;text-underline-offset:4px;opacity:.85}
.ticket{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:var(--snow);color:var(--ink);box-shadow:var(--paper-shadow);position:relative;border-radius:4px}
.ticket::before{content:"";position:absolute;inset:10px;border:1px solid var(--gold);pointer-events:none;border-radius:2px}
.ticket>*{padding:40px 36px}
.ticket>*+*{border-left:1px dashed rgba(20,36,26,.3)}
.ticket h3{font-size:1.9rem;margin-bottom:18px}
.detail{display:grid;grid-template-columns:30px 1fr;gap:12px;padding:12px 0}
.detail svg{width:24px;height:24px;fill:var(--pine);margin-top:2px}
.detail strong{display:block;font-family:var(--display);font-weight:400;font-size:1.1rem}
.detail span{font-size:.92rem;color:var(--ink-soft)}
.detail span a{color:inherit;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.ticket .btn{margin-top:20px}
.ticket-photo{padding:22px}
.ticket-photo img{width:100%;height:100%;min-height:320px;object-fit:cover}
.map{display:flex;flex-direction:column;justify-content:center;gap:14px;background:var(--snow-shade);border-radius:0 4px 4px 0}
.map svg{width:40px;height:52px;fill:var(--red)}
.map strong{font-family:var(--display);font-weight:400;font-size:1.5rem}
.map-embed{width:100%;height:220px;border:0;border-radius:2px;box-shadow:0 2px 6px rgba(8,16,11,.18)}
.map .link{align-self:flex-start}
.copy-addr{align-self:flex-start;padding:0;border:0;background:none;font:inherit;font-size:.9rem;color:var(--ink-soft);text-decoration:underline dotted;text-underline-offset:4px;cursor:pointer}
.copy-addr:hover{color:var(--ink)}
.when{background:var(--snow)}
.when-grid,.reach-grid,.day-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:80px;align-items:start}
.when .tips{margin-top:36px}
.when .tips .tbc{display:block;margin-top:6px;font-size:.9rem}
.reach{background:var(--pine);color:var(--snow)}
.reach-grid{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}
.reach .lede{color:var(--on-night);margin-top:24px}
.reach .kinds-list svg{width:36px;height:36px;fill:var(--gold);filter:none;margin-top:4px}
.reach .kinds-list dd a{color:var(--snow);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}
.reach .kinds-list .tbc{color:var(--on-night)}
.reach-note{margin-top:28px;font-size:.92rem;color:var(--on-night);max-width:44ch}
.day{background:var(--snow)}
.day .tips{margin-top:36px}
.day .tips a{color:var(--red);font-weight:650}
.day-photo{margin:12px 0 0;transform:rotate(1.2deg)}
.day-photo img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.day-photo figcaption{margin-top:12px;font-size:.85rem;color:var(--ink-soft)}
@media (max-width:1100px){
 .ticket{grid-template-columns:1fr 1fr}
 .ticket .map{grid-column:1/-1;border-left:0;border-top:1px dashed rgba(20,36,26,.3);border-radius:0 0 4px 4px;min-height:200px}
}
@media (max-width:900px){
 .when-grid,.reach-grid,.day-grid{grid-template-columns:1fr;gap:36px}
 .day-photo{max-width:420px}
}
@media (max-width:640px){
 .ticket{grid-template-columns:1fr}
 .ticket>*{padding:30px 26px}
 .ticket>*+*{border-left:0;border-top:1px dashed rgba(20,36,26,.3)}
 .ticket-photo img{min-height:220px}
}
"""

MAIN = f"""
<section class="find" id="find" aria-labelledby="find-title" style="padding:0;background:var(--night)" tabindex="-1">
 <div class="wrap road-head">
  <h2 id="find-title">Where to find us</h2>
  <p>The farm is on Safari Run in Tallahassee. Use the map for directions, or call ahead if you would like help finding the way.</p>
 </div>
 <div class="wrap">
  {ticket}
 </div>
{edge(tc, "road")}
</section>

<section class="when has-edge" id="when" aria-labelledby="when-title" tabindex="-1">
 <div class="wrap when-grid">
  <div>
   <h2 class="section-title" id="when-title">When to come</h2>
   <p class="lede" style="margin-top:24px">Christmas trees are a fall and winter crop, so the farm opens for the holiday season. Please check the dates before you set out.</p>
   <ul class="tips">
    <li>{CAL}<div><h3>The season</h3><p>The farm welcomes visitors for the Christmas season.</p><span class="tbc">Opening and closing dates for this season to be confirmed</span></div></li>
    <li>{CLOCK}<div><h3>Opening hours</h3><p>Days and times can change through the season and with the weather.</p><span class="tbc">Current hours to be confirmed</span></div></li>
    <li>{PHONE}<div><h3>Before the season opens</h3><p>In past seasons, families who wanted to choose a tree early were asked to call ahead first. Give the farm a ring to arrange a visit.</p></div></li>
   </ul>
  </div>
  <article class="end" aria-labelledby="ready-title">
   <h2 id="ready-title">Before you set out</h2>
   <p>A little planning makes the afternoon easy.</p>
   <ol>
    <li><div><strong>Measure at home</strong><span>Note your ceiling height and the width of the spot where the tree will stand.</span></div></li>
    <li><div><strong>Dress for the field</strong><span>Wear closed shoes you don't mind getting muddy, and bring gloves.</span></div></li>
    <li><div><strong>Bring a way to carry it</strong><span>Rope or ratchet straps and an old blanket protect the tree and your car on the drive home.</span></div></li>
    <li><div><strong>Call if you're unsure</strong><span>For dates, hours or anything else, <a class="link" href="tel:+18505247343">call (850) 524-7343</a>.</span></div></li>
   </ol>
  </article>
 </div>
{edge(tc, "home")}
</section>

<section class="reach kinds has-edge on-dark" id="reach" aria-labelledby="reach-title" tabindex="-1">
 <div class="wrap reach-grid">
  <div class="kinds-copy">
   <h2 class="section-title" id="reach-title">Ways to reach the farm</h2>
   <p class="lede">The farm is family run, so a phone call is the quickest way to an answer. Ask about dates, hours, choosing and tagging a tree, or collecting one you have already chosen.</p>
   <p class="reach-note">There is no online booking. Trees are chosen in person at the farm.</p>
  </div>
  <dl class="kinds-list">
   <div>{PHONE}<div><dt>Call</dt><dd><a href="tel:+18505247343">(850) 524-7343</a>. The number on the farm sign and the Google listing.</dd></div></div>
   <div>{MSG}<div><dt>Text</dt><dd><a href="sms:+18505247343">Send a text to (850) 524-7343</a>. The farm has listed texting as a way to reach them in past seasons.<span class="tbc">Confirm that texts are still answered</span></dd></div></div>
   <div>{FB}<div><dt>Facebook</dt><dd><a href="https://www.facebook.com/bavarianchristmastrees/" target="_blank" rel="noopener">Bavarian Christmas Tree Farm on Facebook<span class="sr-only"> (opens in a new tab)</span></a>. Season news and photos from the fields.</dd></div></div>
   <div>{PIN}<div><dt>Visit</dt><dd>4352 Safari Run, Tallahassee, FL 32309. Also listed: <a href="tel:+18506687582">(850) 668-7582</a>.<span class="tbc">Confirm which numbers to list</span></dd></div></div>
  </dl>
 </div>
{edge(tc, "kinds")}
</section>

<section class="day has-edge" id="day" aria-labelledby="day-title" tabindex="-1">
 <div class="wrap day-grid">
  <div>
   <h2 class="section-title" id="day-title">On the day</h2>
   <p class="lede" style="margin-top:24px">Come ready to wander. Most families take their time walking the rows before they settle on the one.</p>
   <ul class="tips">
    <li>{TREE}<div><h3>Choose and cut, or pre-cut</h3><p>Walk the fields and pick a growing tree, or choose from trees that are already cut.</p></div></li>
    <li>{TAG}<div><h3>Tag it now, collect it later</h3><p>Found the one but not ready to take it home? It can be marked as yours and collected later. <a href="index.html#choose">How choosing and tagging works</a></p></div></li>
    <li>{CART}<div><h3>Help in the field</h3><p>Visitors mention friendly staff and wagons for getting trees back from the rows. Ask on the day if you'd like a hand.</p></div></li>
   </ul>
  </div>
  <figure class="frame day-photo">
   <img src="https://images.unsplash.com/photo-1576182293996-48feaf268a3d?auto=format&amp;fit=crop&amp;w=900&amp;q=80" alt="A man carrying a freshly cut Christmas tree toward a red truck" loading="lazy" width="900" height="1125">
   <figcaption>Stand-in photo. A farm photograph will replace it.</figcaption>
  </figure>
 </div>
{edge(tc, "daily")}
</section>
"""

CTA = section(tc, "visit care-cta")
CTA = CTA.replace("Questions about your tree?", "Questions before you come?")
CTA = re.sub(r'<p class="lede">.*?</p>', '<p class="lede">Call the farm and the family will be glad to help you plan your visit.</p>', CTA, flags=re.S)
CTA = CTA.replace('<a class="link" href="index.html#visit">Plan your visit</a>',
                  '<a class="link" href="https://www.google.com/maps/dir/?api=1&amp;destination=4352+Safari+Run%2C+Tallahassee%2C+FL+32309" target="_blank" rel="noopener">Get directions<span class="sr-only"> (opens in a new tab)</span></a>')

COPY_JS = """
/* copy the farm address */
(function(){
 const map=document.querySelector('.find .map');if(!map||!navigator.clipboard)return;
 const b=document.createElement('button');b.type='button';b.className='copy-addr';b.textContent='Copy the address';
 b.addEventListener('click',()=>navigator.clipboard.writeText('4352 Safari Run, Tallahassee, FL 32309').then(()=>{b.textContent='Address copied';setTimeout(()=>b.textContent='Copy the address',2400)}));
 map.appendChild(b);
})();
"""

page = tc
page = re.sub(r"<title>.*?</title>", "<title>Visit &amp; contact | Bavarian Christmas Trees</title>", page)
page = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="Find Bavarian Christmas Tree Farm at 4352 Safari Run, Tallahassee: directions, seasonal hours, and how to call, text or message the farm before your visit.">', page)
page = page.replace("</style>", NEW_CSS + "</style>", 1)

hero = section(page, "hero page-hero")
new_hero = re.sub(r"<h1>.*?</h1>", "<h1>Visit the farm</h1>", hero, flags=re.S)
new_hero = re.sub(r'<p class="hero-lead">.*?</p>',
                  '<p class="hero-lead">Everything you need to plan an afternoon among the trees: where the farm is, when to come, and the quickest ways to reach the family.</p>', new_hero, flags=re.S)
new_hero = re.sub(r'<ul class="jump".*?</ul>', """<ul class="jump" aria-label="On this page">
    <li><a href="#find">Where to find us</a></li>
    <li><a href="#when">When to come</a></li>
    <li><a href="#reach">Ways to reach us</a></li>
    <li><a href="#day">On the day</a></li>
   </ul>""", new_hero, flags=re.S)

main_start = page.index("<main>") + len("<main>")
main_end = page.index("</main>")
page = page[:main_start] + "\n" + new_hero + "\n" + MAIN + "\n" + CTA + "\n" + page[main_end:]

# drop the water-measure script, add the copy-address helper
page = re.sub(r"<script>\s*/\* water measure:.*?</script>", "<script>" + COPY_JS + "</script>", page, flags=re.S)

(SRC / "visit-contact.html").write_text(page, encoding="utf-8")
print("wrote visit-contact.html", len(page))

# mark this page current in the nav/footer, and point the help bubble at this page
page = (SRC / "visit-contact.html").read_text(encoding="utf-8")
page = page.replace('<a href="visit-contact.html" style="--i:4">', '<a href="visit-contact.html" aria-current="page" style="--i:4">')
page = page.replace('<a href="visit-contact.html">Visit &amp; contact</a>', '<a href="visit-contact.html" aria-current="page">Visit &amp; contact</a>')
page = page.replace('<a href="visit-contact.html">Hours &amp; directions <span>on the visit page</span></a>', '<a href="#find">Hours &amp; directions <span>on this page</span></a>')
(SRC / "visit-contact.html").write_text(page, encoding="utf-8")
