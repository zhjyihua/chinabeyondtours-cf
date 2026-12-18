#!/usr/bin/env python3
# China Beyond Tours — static site generator (EN inbound lead-gen site)
import os, json, html
BASE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(BASE, "public")
DOMAIN = "https://chinabeyondtours.hu-chat.workers.dev"  # switch to https://chinabeyondtours.com after domain purchase+binding
from voices import VOICES, voice_card, build_voices
GSC_META = '<meta name="google-site-verification" content="ZcZhD468NQxhOg34HDVBcnHnDOWntLRaBzYRUsqSrH8" />'  # Google Search Console verification (workers.dev property, 2026-12-17)

CSS = """
:root{--ink:#1e2a26;--paper:#faf6ef;--jade:#2e6e5e;--verm:#c0452f;--gold:#c9a24b;--mut:#5c6a64;--card:#fffdf8;--line:#e7ddcb}
*{box-sizing:border-box}body{margin:0;font-family:Inter,-apple-system,'Segoe UI',Roboto,sans-serif;background:var(--paper);color:var(--ink);line-height:1.65}
h1,h2,h3,.serif{font-family:Fraunces,Georgia,'Times New Roman',serif;line-height:1.15}
a{color:var(--jade);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;background:rgba(250,246,239,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);z-index:9}
.nav{display:flex;align-items:center;gap:26px;padding:14px 0}
.logo{font-family:Fraunces,Georgia,serif;font-size:22px;font-weight:700;color:var(--ink)}
.logo span{color:var(--verm)}
.nav nav{display:flex;gap:20px;margin-left:auto;font-size:15px}
.nav nav a{color:var(--ink)}
.btn{display:inline-block;background:var(--verm);color:#fff!important;padding:11px 22px;border-radius:999px;font-weight:600}
.btn:hover{background:#a83a27;text-decoration:none}
.btn.ghost{background:transparent;color:var(--ink)!important;border:1.5px solid var(--ink)}
.hero{position:relative;color:#fff}
.hero img{width:100%;height:520px;object-fit:cover;display:block;filter:brightness(.72)}
.hero .over{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center}
.hero h1{font-size:52px;margin:0 0 12px;max-width:640px}
.hero p{font-size:19px;max-width:560px;margin:0 0 24px}
.kicker{letter-spacing:.18em;text-transform:uppercase;font-size:12px;font-weight:700;color:var(--gold)}
section{padding:56px 0}
.sec-head{display:flex;align-items:end;justify-content:space-between;gap:20px;margin-bottom:26px}
.sec-head h2{font-size:34px;margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.card img{width:100%;height:170px;object-fit:cover;display:block}
.card .b{padding:16px 18px 20px}
.card h3{margin:0 0 6px;font-size:20px}
.card p{margin:0 0 10px;color:var(--mut);font-size:14.5px}
.meta{font-size:12.5px;color:var(--gold);font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.price{font-weight:700;color:var(--verm)}
.page-hero img{width:100%;height:380px;object-fit:cover;display:block}
.prose{max-width:760px}
.prose h2{font-size:27px;margin:34px 0 10px}
.prose h3{font-size:20px;margin:24px 0 8px}
.prose p,.prose li{font-size:16.5px}
.note{background:#f3ecdc;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:22px 0}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:15px}
th,td{border:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{background:#f3ecdc}
form.inq{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:26px;max-width:680px}
form.inq label{display:block;font-weight:600;margin:16px 0 6px;font-size:14.5px}
form.inq input,form.inq textarea,form.inq select{width:100%;padding:11px 12px;border:1px solid var(--line);border-radius:9px;font-size:15px;background:#fff}
form.inq .req{color:var(--verm)}
footer{border-top:1px solid var(--line);padding:36px 0 48px;color:var(--mut);font-size:14px}
footer .cols{display:flex;gap:40px;flex-wrap:wrap}
footer a{color:var(--mut)}
.badge{display:inline-block;background:var(--jade);color:#fff;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;letter-spacing:.05em}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px}
@media(max-width:760px){.two{grid-template-columns:1fr}.hero h1{font-size:36px}.hero img{height:420px}.nav{flex-wrap:wrap;gap:10px 14px;padding:10px 0}.nav nav{margin-left:0;flex-wrap:wrap;gap:8px 14px;font-size:14px;align-items:center}.logo{font-size:19px;white-space:nowrap}.btn{padding:9px 16px}}
"""

def page(title, desc, body, path="/", hero_img=None):
    canonical = DOMAIN + path
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | China Beyond Tours</title>
<meta name="description" content="{html.escape(desc)}">
{GSC_META}
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
{f'<meta property="og:image" content="{DOMAIN}{hero_img}">' if hero_img else ''}
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="wrap nav"><a class="logo" href="/">China <span>Beyond</span> Tours</a>
<nav><a href="/destinations/">Destinations</a><a href="/tours/">Sample Routes</a><a href="/guides/">Guides</a><a href="/voices/">Voices</a><a href="/about.html">About</a><a class="btn" href="/plan.html">Plan my trip</a></nav></div></header>
{body}
<footer><div class="wrap cols">
<div style="max-width:340px"><div class="logo" style="font-size:19px">China <span>Beyond</span> Tours</div>
<p>Local-lens guides and route planning for travelers who want the China beyond the skylines. Sample routes are fulfilled by licensed partner travel agencies in China; we plan, they operate.</p></div>
<div><b>Destinations</b><br><a href="/destinations/beijing.html">Beijing</a><br><a href="/destinations/western-sichuan.html">Western Sichuan</a><br><a href="/destinations/wenzhou.html">Wenzhou &amp; Southern Zhejiang</a><br><a href="/destinations/">All destinations</a></div>
<div><b>Guides</b><br><a href="/guides/visa-free-entry.html">Visa-free entry</a><br><a href="/guides/payments-and-apps.html">Payments &amp; apps</a><br><a href="/guides/trains-and-getting-around.html">Trains &amp; getting around</a><br><a href="/guides/internet-and-sim.html">Internet &amp; SIM</a></div>
<div><b>Company</b><br><a href="/about.html">About us</a><br><a href="/plan.html">Plan my trip</a><br><a href="/privacy.html">Privacy</a></div>
</div><div class="wrap"><p style="margin-top:24px">China Beyond Tours is a travel information and trip-planning site, not a travel agency. Tours are quoted, contracted and operated by licensed travel agency partners in China; we may earn a referral commission when a partner operates your trip. Sample prices are planning estimates, not quotes.</p><p>© 2026 China Beyond Tours. Travel rules change — always verify entry requirements with official sources before you travel.</p></div></footer>
</body></html>"""

def write(path, content):
    full = os.path.join(PUB, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)
    return path

DEST = [
 # slug, name, region, days, img, tagline, why, highlights(list), season, getting, local_lens, sketch(list of (day, text))
 ("beijing","Beijing","North China","3–5 days","/img/beijing.jpg",
  "Imperial landmarks, hutong lanes, and the smoothest first landing in China.",
  "Beijing is where most first trips should start: the Forbidden City and the Great Wall anchor the history, while hutong neighborhoods,798-style art districts and a serious food scene keep it from feeling like a museum. It is also the easiest arrival — direct flights, English signage, and the 240-hour transit scheme all work in your favor.",
  ["Forbidden City & Jingshan Park sunset","Mutianyu Great Wall (quieter than Badaling)","Temple of Heaven morning tai chi","Hutong walks around Nanluoguxiang & Shichahai"],
  "Sep–Oct and Apr–May are best; winters are cold and clear, summers hot.",
  "Capital (PEK) and Daxing (PKX) airports; metro covers the center; book Forbidden City tickets online in advance — they sell out.",
  "Skip the tour-group photo stops. Do the Forbidden City at opening, then cross to Jingshan for the rooftop view, and spend the evening eating in a hutong courtyard restaurant where the menu has no English — point at what the next table ordered.",
  [("Day 1","Arrive, Temple of Heaven, hutong dinner"),("Day 2","Forbidden City + Jingshan + National Museum"),("Day 3","Mutianyu Great Wall day trip"),("Day 4","Summer Palace or 798, Peking duck farewell")]),
 ("shanghai","Shanghai","East China","2–4 days","/img/shanghai.jpg",
  "China's easiest modern city — stylish, food-obsessed, and a perfect soft landing.",
  "Shanghai is the gentlest introduction to China: a walkable French Concession, world-class food at every price, and the Bund skyline for the postcard shot. It pairs naturally with Suzhou and Hangzhou by fast train, which makes it the hub of the classic east-China route.",
  ["The Bund at blue hour","French Concession lane houses & cafés","Yu Garden & old-city snacks","Shanghai Museum East (free, superb)"],
  "Mar–May and Sep–Nov; summer is humid, winter grey but mild.",
  "Pudong (PVG) and Hongqiao (SHA) airports; metro is excellent; Hongqiao station is your rail hub for Suzhou/Hangzhou.",
  "Shanghai is not China — and that's the point of starting here. Use it to learn the apps, the payment system and the metro, then take the train somewhere slower. Our east-China route does exactly that.",
  [("Day 1","Arrive, Bund at dusk, xiaolongbao crawl"),("Day 2","French Concession walk, Shanghai Museum"),("Day 3","Day trip to Suzhou gardens"),("Day 4","Zhujiajiao water town or departure")]),
 ("xian","Xi'an","Northwest China","2–3 days","/img/xian.jpg",
  "Terracotta warriors, a complete Ming city wall, and China's best street food.",
  "Xi'an was the capital for a thousand years and still eats like it. The Terracotta Army is the headline, but the Muslim Quarter's night market and a bike ride on the 14km city wall are what travelers talk about afterward. It is the classic second stop after Beijing — 4.5 hours by fast train.",
  ["Terracotta Army (go at opening)","City wall cycle at sunset","Muslim Quarter food streets","Big Wild Goose Pagoda & Shaanxi History Museum"],
  "Mar–May and Sep–Oct; summers are hot.",
  "Fast train from Beijing (4.5h) or Chengdu (3.5h); Terracotta Army is ~1h from the center — book tickets in advance.",
  "Order roujiamo (the original burger) and biangbiang noodles in the Muslim Quarter, then walk them off on the wall. Skip the 'Tang dynasty show' upsells; the street is the show.",
  [("Day 1","Arrive, Muslim Quarter dinner"),("Day 2","Terracotta Army + Huaqing Palace"),("Day 3","City wall cycle, Shaanxi History Museum")]),
 ("chengdu","Chengdu","Southwest China","3–4 days","/img/chengdu.jpg",
  "Pandas, teahouses, and the spiciest, happiest food city in China.",
  "Chengdu runs on a different clock: morning tea, long lunches, mahjong in the park. The panda base is the draw, but the city's real product is its pace — and its hotpot. Chengdu is also the gateway to Western Sichuan, our favorite corner of the country (see that page).",
  ["Giant panda base at opening time","People's Park teahouses","Hotpot & Sichuan street food","Jinli old street at night"],
  "Mar–Jun and Sep–Nov; pandas are most active on cool mornings.",
  "Tianfu (TFU) airport; metro to the panda base area plus a short taxi. Book panda tickets online — daily caps apply.",
  "Do the panda base first thing, then surrender the afternoon to a teahouse. Chengdu rewards travelers who stop optimizing.",
  [("Day 1","Arrive, Jinli & hotpot dinner"),("Day 2","Panda base + People's Park tea"),("Day 3","Sichuan cooking class or Dujiangyan day trip"),("Day 4","Onward to Western Sichuan or departure")]),
 ("guilin","Guilin & Yangshuo","South China","3–4 days","/img/guilin.jpg",
  "Karst peaks, the Li River, and countryside cycling between rice fields.",
  "The Li River landscape — limestone peaks rising from green water — is the image on China's 20-yuan note, and it still stops people mid-sentence. Base in Yangshuo for cycling, bamboo rafting and village walks; Guilin city is the transport hub.",
  ["Li River cruise Guilin → Yangshuo","Yulong River bamboo rafting","Cycling the Yangshuo countryside","Longji rice terraces (day trip)"],
  "Apr–Oct for green scenery; misty mornings year-round; avoid peak domestic holidays.",
  "Fast train to Guilin or Yangshuo station; the classic route is train in, river cruise down, fly/train out.",
  "Skip the big cruise ship crowds: take the smaller raft sections on the Yulong River and cycle between villages. The scenery is the same; the silence is better.",
  [("Day 1","Arrive Guilin, Reed Flute Cave"),("Day 2","Li River to Yangshuo, West Street evening"),("Day 3","Yulong rafting + countryside cycling"),("Day 4","Longji terraces or departure")]),
 ("zhangjiajie","Zhangjiajie","Central South China","3–4 days","/img/zhangjiajie.jpg",
  "The 'Avatar' mountains — sandstone pillars floating in mist.",
  "Zhangjiajie's quartzite pillars inspired the floating mountains in Avatar, and in person they are stranger than the film. Cable cars and glass walkways make the heights accessible; the national forest park needs two full days to do properly.",
  ["Zhangjiajie National Forest Park (2 days)","Tianmen Mountain & glass skywalk","Bailong Elevator (world's tallest outdoor lift)","Grand Canyon glass bridge"],
  "Apr–Jun and Sep–Oct for clearest views; mist is part of the show but heavy rain closes trails.",
  "Direct flights from major cities or fast train to Zhangjiajie West; stay in Wulingyuan for park access.",
  "Weather decides everything here — build in a buffer day and swap Tianmen Mountain to whichever morning is clearest. Local guides watch the forecast hourly; so should you.",
  [("Day 1","Arrive Wulingyuan, Golden Whip Stream"),("Day 2","Forest park: Yuanjiajie & Tianzi Mountain"),("Day 3","Tianmen Mountain"),("Day 4","Glass bridge or departure")]),
 ("yunnan","Yunnan: Dali, Lijiang & Shangri-La","Southwest China","5–7 days","/img/yunnan.jpg",
  "Old towns, snow mountains, and China's most diverse minority cultures.",
  "Yunnan is a country within a country: Bai villages around Erhai Lake, Naxi canals in Lijiang, Tibetan monasteries in Shangri-La. The classic route climbs in altitude as it goes — Dali (2,000m), Lijiang (2,400m), Shangri-La (3,200m) — which is also the right way to acclimatize.",
  ["Dali old town & Erhai Lake cycling","Lijiang old town & Jade Dragon Snow Mountain","Tiger Leaping Gorge hike","Songzanlin Monastery, Shangri-La"],
  "Mar–Jun and Sep–Nov; winters are sunny and cold at altitude.",
  "Fly into Kunming or Dali; fast trains link Kunming–Dali–Lijiang; Shangri-La is a scenic drive or short flight from Lijiang.",
  "Lijiang's old town is beautiful and busy. Sleep in Shuhe or Baisha village instead — same canals and mountain views, a fraction of the crowds.",
  [("Day 1–2","Dali: old town, Erhai west shore villages"),("Day 3–4","Lijiang: old town, snow mountain cable car"),("Day 5","Tiger Leaping Gorge"),("Day 6–7","Shangri-La: monastery & grasslands")]),
 ("hangzhou-suzhou","Hangzhou & Suzhou","East China","2–3 days","/img/hangzhou.jpg",
  "West Lake mist, Longjing tea fields, and China's finest classical gardens.",
  "Hangzhou and Suzhou are the refined counterpoint to Shanghai: tea hills and lake causeways in one, canal lanes and scholar gardens in the other. Both are under an hour from Shanghai by fast train, which makes them the easiest high-value addition to any east-China trip.",
  ["West Lake causeways at dawn","Longjing tea villages & tasting","Humble Administrator's Garden, Suzhou","Suzhou canal neighborhoods & silk museum"],
  "Mar–May (tea harvest) and Sep–Nov; lotus blooms in Jul–Aug.",
  "Fast trains from Shanghai: 45 min to Suzhou, 1h to Hangzhou. Do Suzhou as a day trip, Hangzhou with an overnight.",
  "Rent a bike and ride the West Lake's Su Causeway before 8am — mist on the water, locals doing tai chi, and the lake almost to yourself.",
  [("Day 1","Suzhou gardens + canal walk (from Shanghai)"),("Day 2","Hangzhou: West Lake + Lingyin Temple"),("Day 3","Longjing tea village, return to Shanghai")]),
 ("western-sichuan","Western Sichuan: the Tibetan–Qiang Corridor","Sichuan","5–7 days","/img/sichuan-west.jpg",
  "Stone watchtowers, snow peaks and grasslands — the China most visitors never see.",
  "West of Chengdu the road climbs into Aba Prefecture: Qiang stone villages in Maoxian and Lixian, Tibetan grasslands around Hongyuan and Ruoergai, and Jiuzhaigou's impossible blue lakes. This is our home ground — our team documents these counties street by street — and it is the strongest 'beyond the skylines' route in China.",
  ["Jiuzhaigou valley lakes & waterfalls","Maoxian: ancient Qiang city & stone towers","Lixian: Taoping Qiang village (2,000 years old)","Hongyuan–Ruoergai grasslands & Yellow River bend"],
  "May–Oct; Jiuzhaigou is spectacular in mid-October autumn color; winters are harsh at altitude.",
  "Fly Chengdu–Jiuzhaigou (1h) or drive the corridor over 2 days. Important: Jiuzhaigou/Aba is OUTSIDE the permitted area of the 240-hour visa-free transit scheme — transit visitors cannot go; the 30-day unilateral visa-free entry or a regular visa covers it. See our visa guide.",
  "Most visitors fly in, see Jiuzhaigou, and leave. The corridor towns between Chengdu and the lakes — Maoxian's watchtowers at dusk, Lixian's stone lanes — are the real story, and almost empty of foreign tourists.",
  [("Day 1","Chengdu → Maoxian, Qiang city at dusk"),("Day 2","Lixian: Taoping village & Zagunao river towns"),("Day 3–4","Jiuzhaigou valley (full day inside)"),("Day 5","Huanglong travertine pools"),("Day 6–7","Grasslands of Hongyuan/Ruoergai, return to Chengdu")]),
 ("wenzhou","Wenzhou & Southern Zhejiang","Zhejiang","3–5 days","/img/wenzhou.jpg",
  "River islands, ancient villages and the Nanxi River — slow China at its best.",
  "Wenzhou is famous for its merchants; travelers know it less. That's a shame: Jiangxin Island's twin pagodas, the 800-year-old villages along the Nanxi River, Yandang Mountain's peaks, and some of the best seafood in Zhejiang. This is our team's home base — we run a weekend guide to this region for local families, and we know its back roads.",
  ["Jiangxin Island & twin pagodas","Nanxi River ancient villages (Cangpo, Furong)","Yandang Mountain","Wenzhou old city food streets"],
  "Mar–Jun and Sep–Nov; summers hot with typhoon risk Jul–Sep.",
  "Fast train from Hangzhou (2h) or Shanghai (3h); Wenzhou airport connects major cities. Nanxi River villages are 1h by car from the city.",
  "Cangpo village still runs on its Song-dynasty water system. Go on a weekday, hire the village boatman, and eat fish from the river at a farmhouse table.",
  [("Day 1","Wenzhou old city, Jiangxin Island"),("Day 2","Nanxi River: Cangpo & Furong villages"),("Day 3","Yandang Mountain"),("Day 4–5","Coast: Dongtou islands or Taishun covered bridges")]),
]

TOURS = [
 ("beijing-city-break","4-Day Beijing City Break","Short city escape · 4 days / 3 nights","$1,280","/img/beijing.jpg",
  "A focused capital-city route balancing the Great Wall, imperial landmarks and neighborhood texture for visitors short on time.",
  ["Great Wall at Mutianyu with private guide","Forbidden City with advance tickets secured","Hutong food walk with a local host","Airport fast-track arrival assistance"],
  [("Day 1","Arrive Beijing, Temple of Heaven, hutong dinner"),("Day 2","Forbidden City, Jingshan sunset, National Museum"),("Day 3","Mutianyu Great Wall, Summer Palace"),("Day 4","798 art district or free morning, departure")]),
 ("guilin-yangshuo","5-Day Guilin & Yangshuo Adventure","Scenic retreat · 5 days / 4 nights","$1,720","/img/guilin.jpg",
  "A private outdoor route through karst country: river scenery, countryside cycling and adjustable adventure options with room for weather and recovery.",
  ["Li River cruise with upper-deck seating","Yulong River bamboo rafting","Countryside cycling with village stops","Longji rice terraces day trip"],
  [("Day 1","Arrive Guilin, Reed Flute Cave"),("Day 2","Li River cruise to Yangshuo"),("Day 3","Yulong rafting + cycling"),("Day 4","Longji rice terraces"),("Day 5","Departure from Guilin")]),
 ("east-china-escape","6-Day Shanghai, Suzhou & Hangzhou Escape","Urban + scenic · 6 days / 5 nights","$1,890","/img/shanghai.jpg",
  "A polished east-China route pairing Shanghai's energy with water-town elegance and Hangzhou's lake-and-tea calm. Rail-connected throughout.",
  ["French Concession walking tour","Suzhou classical gardens with garden historian","Longjing tea village tasting","West Lake dawn bike ride"],
  [("Day 1","Arrive Shanghai, Bund at dusk"),("Day 2","Shanghai: concession, museum, food crawl"),("Day 3","Suzhou gardens day trip"),("Day 4","Train to Hangzhou, West Lake"),("Day 5","Longjing tea villages, Lingyin Temple"),("Day 6","Departure")]),
 ("western-sichuan-corridor","7-Day Western Sichuan Tibetan–Qiang Corridor","Signature route · 7 days / 6 nights","$2,450","/img/sichuan-west.jpg",
  "Our signature route: from Chengdu up the Min River through Qiang stone towns to Jiuzhaigou and the grasslands. Designed by a team that documents these counties for a living.",
  ["Jiuzhaigou full-day with early entry","Taoping Qiang village with local host","Maoxian ancient Qiang city at dusk","Hongyuan grasslands & nomad family visit"],
  [("Day 1","Chengdu → Maoxian"),("Day 2","Lixian & Taoping village"),("Day 3","To Jiuzhaigou, Tibetan village evening"),("Day 4","Jiuzhaigou valley"),("Day 5","Huanglong pools"),("Day 6","Hongyuan grasslands"),("Day 7","Return to Chengdu")]),
 ("wenzhou-slow","5-Day Wenzhou & Nanxi River Slow Travel","Hidden gem · 5 days / 4 nights","$1,580","/img/wenzhou.jpg",
  "Ancient river villages, covered bridges and the best seafood in Zhejiang — a slow route through our home region that almost no foreign itinerary includes.",
  ["Cangpo & Furong ancient villages","Yandang Mountain peaks","Taishun covered bridges","Farmhouse river-fish dinner"],
  [("Day 1","Arrive Wenzhou, Jiangxin Island"),("Day 2","Nanxi River villages"),("Day 3","Yandang Mountain"),("Day 4","Taishun bridges & hot springs"),("Day 5","Departure")]),
 ("yunnan-classic","8-Day Yunnan: Dali, Lijiang & Shangri-La","Grand route · 8 days / 7 nights","$2,680","/img/yunnan.jpg",
  "The classic Yunnan climb done properly: lake villages, Naxi old towns, a gorge hike and Tibetan monasteries, with altitude gained gradually.",
  ["Erhai Lake west-shore villages","Jade Dragon Snow Mountain cable car","Tiger Leaping Gorge hike","Songzanlin Monastery at dawn"],
  [("Day 1–2","Dali & Erhai Lake"),("Day 3–4","Lijiang & snow mountain"),("Day 5","Tiger Leaping Gorge"),("Day 6–7","Shangri-La"),("Day 8","Fly out via Kunming")]),
]

GUIDES = [
 ("visa-free-entry","Visa-Free Entry to China, Explained (2026)","/img/hero.jpg",
  "Two schemes now let most Western travelers enter China without a visa. Here is exactly how each works, who qualifies, and the one regional limit that catches people out.",
  """
<h2>The two schemes at a glance</h2>
<table><tr><th></th><th>30-day unilateral visa-free entry</th><th>240-hour visa-free transit</th></tr>
<tr><td><b>Who</b></td><td>Ordinary passport holders from 50 listed countries (incl. UK, Canada, Australia, NZ, Japan, South Korea, most of Europe)</td><td>Ordinary passport holders from 57 listed countries (incl. the USA)</td></tr>
<tr><td><b>Stay</b></td><td>Up to 30 days per entry</td><td>Up to 240 hours (10 days)</td></tr>
<tr><td><b>Key condition</b></td><td>Tourism/business/family visit purpose</td><td>Confirmed onward ticket to a <i>third</i> country or region within 240 hours; entry via a designated port</td></tr>
<tr><td><b>Where you can go</b></td><td>Anywhere in mainland China</td><td>Permitted areas in 24 provincial-level regions — with local limits (see below)</td></tr>
<tr><td><b>Validity</b></td><td>Extended to 31 Dec 2028 for 49 of the 50 countries</td><td>Ongoing; country list expanded Aug 2026</td></tr></table>
<h2>The catch: transit area limits</h2>
<p>The 240-hour transit scheme restricts you to permitted areas. Most famous destinations are fine, but some are not: <b>Aba Prefecture in Sichuan — including Jiuzhaigou — is outside Sichuan's permitted transit area</b>. If Jiuzhaigou is on your list and you hold a US passport (transit-only), you need a regular tourist visa instead. Travelers on the 30-day unilateral scheme face no such limit.</p>
<h2>How the 240 hours are counted</h2>
<p>The clock starts at 00:00 on the day <i>after</i> you enter. Enter on a Monday and your 240 hours run to 00:00 the following Friday week — effectively up to 11 calendar days on the ground. Your passport must have at least 3 months' validity.</p>
<h2>Before you fly</h2>
<ul><li>Check your nationality against the current National Immigration Administration (NIA) lists — they change.</li>
<li>For transit: book the onward ticket to a third country/region <i>before</i> departure and carry the confirmation.</li>
<li>Airlines verify eligibility at check-in; a printed copy of the policy summary helps at smaller airports.</li></ul>
<div class="note"><b>Our policy:</b> we check your eligibility route-by-route during planning, but entry rules change without much notice. Always verify with the NIA or your nearest Chinese consulate before booking non-refundable travel. Policy summary checked December 2026.</div>
"""),
 ("payments-and-apps","Payments & Apps: How to Actually Pay for Things","/img/food.jpg",
  "China runs on QR codes. Foreign visitors can now join in — here's the setup that works, in the order you should do it.",
  """
<h2>Set up before you land</h2>
<ul><li><b>Alipay</b> — download the international version, register with your home phone number, and link a Visa/Mastercard. Foreign-card payments work at most merchants; a small fee applies above certain amounts.</li>
<li><b>WeChat Pay</b> — link a foreign card inside WeChat (Me → Services → Wallet). Acceptance is near-universal.</li>
<li><b>Cash</b> — still accepted by law, but many small vendors struggle with change. Carry a small amount of RMB for taxis and markets.</li></ul>
<h2>The apps that matter</h2>
<table><tr><th>Need</th><th>App</th><th>Notes</th></tr>
<tr><td>Maps & navigation</td><td>Amap (Gaode) / Apple Maps</td><td>Google Maps data is outdated in China; Amap has an English mode</td></tr>
<tr><td>Ride-hailing</td><td>DiDi</td><td>English interface; pay by card or Alipay</td></tr>
<tr><td>Trains & hotels</td><td>Trip.com</td><td>English, foreign cards, passport-based train booking</td></tr>
<tr><td>Food delivery</td><td>Meituan / Ele.me</td><td>Chinese-only UI; hotel concierges will order for you</td></tr>
<tr><td>Translation</td><td>Microsoft Translator / Google Translate offline packs</td><td>Download Chinese offline before arrival</td></tr></table>
<h2>Common traps</h2>
<ul><li>Foreign-card QR payments sometimes fail at tiny street stalls — cash backup solves it.</li>
<li>Attraction tickets increasingly require advance online booking with passport details (Forbidden City, panda base, Jiuzhaigou). Book early; we handle this on planned routes.</li>
<li>Keep your passport on you: hotels, trains and many attractions check it.</li></ul>
"""),
 ("trains-and-getting-around","Trains & Getting Around China","/img/train.jpg",
  "China's high-speed rail network is the best way to see the country: fast, cheap, and city-center to city-center. Here's how to use it like a local.",
  """
<h2>Booking</h2>
<p>Foreigners book with passport numbers. Trip.com is the easiest English-language route (small service fee); the official 12306 app now supports foreign passports and cards too. Tickets release 15 days ahead; popular routes on weekends and holidays sell out — book as early as your window opens.</p>
<h2>At the station</h2>
<ul><li>Arrive 45–60 minutes early for big stations; security and ID checks take time.</li>
<li>Foreign passports use the staffed manual gate at ticket checks — look for the lane with an officer.</li>
<li>Your passport <i>is</i> your ticket; the gate scans it. Keep the booking confirmation on your phone as backup.</li></ul>
<h2>Choosing trains</h2>
<table><tr><th>Code</th><th>Type</th><th>Speed</th></tr>
<tr><td>G</td><td>High-speed, main lines</td><td>300–350 km/h</td></tr>
<tr><td>D</td><td>EMU, regional</td><td>200–250 km/h</td></tr>
<tr><td>C</td><td>Intercity</td><td>200 km/h</td></tr></table>
<p>Second class is comfortable and cheap; first class adds legroom for little money. Business class on G trains is a lie-flat seat — occasionally cheaper than a short flight.</p>
<h2>Beyond rail</h2>
<p>Metro systems in major cities accept Alipay/WeChat QR or contactless cards in some cities. DiDi covers cars. For rural routes (Western Sichuan, Nanxi River), a private car with driver is the practical choice — included in our sample routes.</p>
"""),
 ("internet-and-sim","Internet, SIM & eSIM in China","/img/tea.jpg",
  "Staying connected in China is easy; staying connected to <i>your</i> internet takes one decision before you fly.",
  """
<h2>Your options</h2>
<table><tr><th>Option</th><th>Cost</th><th>Access to Google/WhatsApp/Instagram</th></tr>
<tr><td>Travel eSIM (bought before arrival)</td><td>$$</td><td>Usually yes — most travel eSIMs route data outside China</td></tr>
<tr><td>Home carrier roaming</td><td>$$$</td><td>Yes — roaming traffic exits via your home network</td></tr>
<tr><td>Local Chinese SIM</td><td>$</td><td>No — local data follows local rules</td></tr>
<tr><td>Hotel/café Wi-Fi</td><td>Free</td><td>No</td></tr></table>
<h2>Our recommendation</h2>
<p>Buy a travel eSIM before departure and activate it on landing — you keep your apps, maps and messaging with zero setup. Add a local SIM only if you need a Chinese number for app registrations or deliveries; airport counters sell them with passport registration in about 10 minutes.</p>
<h2>Offline prep</h2>
<ul><li>Download offline maps and translation packs before you fly.</li>
<li>Screenshot hotel addresses in Chinese — taxi drivers navigate by them.</li>
<li>Save your itinerary, tickets and our contact details offline.</li></ul>
<div class="note">Connectivity rules and app availability change; the table above reflects the situation as of December 2026. We confirm the current setup for your route during planning.</div>
"""),
]

def dest_card(d):
    return f"""<a class="card" href="/destinations/{d[0]}.html"><img src="{d[4]}" alt="{d[1]}"><div class="b">
<div class="meta">{d[2]} · {d[3]}</div><h3>{d[1]}</h3><p>{d[5]}</p><span>Explore →</span></div></a>"""

def tour_card(t):
    return f"""<a class="card" href="/tours/{t[0]}.html"><img src="{t[4]}" alt="{t[1]}"><div class="b">
<div class="meta">{t[2]}</div><h3>{t[1]}</h3><p>{t[5]}</p><span class="price">From {t[3]} / traveler</span></div></a>"""

def guide_card(g):
    return f"""<a class="card" href="/guides/{g[0]}.html"><img src="{g[2]}" alt="{g[1]}"><div class="b">
<div class="meta">Practical guide</div><h3>{g[1]}</h3><p>{g[3]}</p><span>Read →</span></div></a>"""

# HOME
home = f"""
<div class="hero"><img src="/img/hero.jpg" alt="The Great Wall of China">
<div class="over wrap"><div class="kicker">China, from the inside</div>
<h1>The skylines are not China.</h1>
<p>Stone villages, river towns, grassland roads — we plan routes into the China most visitors never see, with the practical details handled.</p>
<div><a class="btn" href="/plan.html">Plan my trip</a> <a class="btn ghost" style="color:#fff!important;border-color:#fff" href="/destinations/">Explore destinations</a></div>
</div></div>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">Start somewhere</div><h2>Destinations</h2></div><a href="/destinations/">View all →</a></div>
<div class="grid">{''.join(dest_card(d) for d in DEST)}</div></div></section>
<section style="background:#f3ecdc"><div class="wrap">
<div class="sec-head"><div><div class="kicker">Sample routes</div><h2>Routes we can build for you</h2></div><a href="/tours/">All routes →</a></div>
<div class="grid">{''.join(tour_card(t) for t in TOURS[:3])}</div>
<p style="color:var(--mut);font-size:14px;margin-top:16px">Sample routes with planning-estimate prices. Final routes are customized to your dates and fulfilled by licensed partner travel agencies in China.</p>
</div></section>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">Before you go</div><h2>Practical guides</h2></div><a href="/guides/">All guides →</a></div>
<div class="grid">{''.join(guide_card(g) for g in GUIDES)}</div></div></section>
<section><div class="wrap">
<div class="sec-head"><div><div class="kicker">China, Through Their Eyes</div><h2>Real visitors, real posts</h2></div><a href="/voices/">All voices →</a></div>
<p style="color:var(--mut);max-width:640px;margin:-8px 0 22px">What foreign visitors actually post about China — the wonder, the friction, and the occasional $150 lesson. Praise and criticism, linked to the originals, with what it means for your trip.</p>
<div class="grid">{''.join(voice_card(v) for v in VOICES[:3])}</div></div></section>
<section style="background:var(--jade);color:#fff"><div class="wrap" style="text-align:center">
<h2 style="font-size:32px;margin:0 0 10px">Have a route or pace in mind?</h2>
<p style="max-width:560px;margin:0 auto 22px">Tell us what would make this trip yours. We reply by email with route options and honest advice — an inquiry starts a conversation, it does not confirm a booking.</p>
<a class="btn" href="/plan.html">Plan my China trip</a></div></section>
"""
write("/index.html", page("China Beyond Tours — Local-lens China travel planning", "Guides, destinations and sample routes for the China beyond the skylines: Western Sichuan, Wenzhou, Yunnan and the classics, planned by locals.", home, "/", "/img/hero.jpg"))

# DESTINATIONS INDEX
write("/destinations/index.html", page("China Destinations", "Ten destination collections: the classics plus Western Sichuan and Wenzhou & Southern Zhejiang, with days, highlights and local-lens notes.",
f"""<section><div class="wrap"><div class="kicker">Cities, regions & their sights</div>
<h1 style="font-size:40px;margin:8px 0 6px">Follow your curiosity.</h1>
<p style="color:var(--mut);max-width:620px">Start with a city or region. Each collection tells you who it's for, how long to stay, and what a local would do there.</p>
<div class="grid" style="margin-top:26px">{''.join(dest_card(d) for d in DEST)}</div></div></section>""", "/destinations/"))

for d in DEST:
    slug,name,region,days,img,tag,why,high,season,getting,lens,sketch = d
    hl = "".join(f"<li>{h}</li>" for h in high)
    sk = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a,b in sketch)
    body = f"""
<div class="page-hero"><img src="{img}" alt="{name}"></div>
<section><div class="wrap"><div class="prose">
<div class="kicker">{region} · {days}</div><h1 style="font-size:40px;margin:8px 0">{name}</h1>
<p style="font-size:18px">{tag}</p><p>{why}</p>
<h2>Highlights</h2><ul>{hl}</ul>
<h2>When to go</h2><p>{season}</p>
<h2>Getting there & around</h2><p>{getting}</p>
<h2>A local lens</h2><p>{lens}</p>
<h2>Sample sketch ({days})</h2><table>{sk}</table>
<div class="note"><b>Want this built around your dates?</b> We turn sketches into day-by-day routes with hotels, trains and tickets handled by our licensed partners. <a href="/plan.html">Tell us about your trip →</a></div>
</div></div></section>"""
    write(f"/destinations/{slug}.html", page(f"{name} Travel Guide", tag, body, f"/destinations/{slug}.html", img))

# TOURS
write("/tours/index.html", page("Sample Routes", "Sample private routes across China with planning-estimate prices, fulfilled by licensed partner agencies.",
f"""<section><div class="wrap"><div class="kicker">Sample routes</div>
<h1 style="font-size:40px;margin:8px 0 6px">Routes we can build for you</h1>
<p style="color:var(--mut);max-width:640px">These are starting points, not fixed packages. Prices are planning estimates per traveler for private departure (2 travelers, mid-range hotels, private guide & car where noted); your final quote depends on dates and choices. Routes are operated by licensed partner travel agencies in China.</p>
<div class="grid" style="margin-top:26px">{''.join(tour_card(t) for t in TOURS)}</div></div></section>""", "/tours/"))

for t in TOURS:
    slug,name,meta,price,img,desc,inc,itin = t
    il = "".join(f"<li>{i}</li>" for i in inc)
    it = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a,b in itin)
    body = f"""
<div class="page-hero"><img src="{img}" alt="{name}"></div>
<section><div class="wrap"><div class="prose">
<div class="kicker">{meta}</div><h1 style="font-size:38px;margin:8px 0">{name}</h1>
<p style="font-size:18px">{desc}</p>
<p><span class="badge">Private departure</span> <span class="price" style="font-size:19px">From {price} / traveler</span> <span style="color:var(--mut)">(planning estimate)</span></p>
<h2>What's included in the estimate</h2><ul>{il}</ul>
<h2>Day by day</h2><table>{it}</table>
<div class="note">Every route is customized before booking: dates, pace, hotel level and interests. Operation (guides, vehicles, tickets) is handled by licensed partner travel agencies in China; we design the route and stay your point of contact. <a href="/plan.html">Ask about this route →</a></div>
</div></div></section>"""
    write(f"/tours/{slug}.html", page(name, desc, body, f"/tours/{slug}.html", img))

# GUIDES
write("/guides/index.html", page("China Travel Guides", "Practical, checked guides: visa-free entry, payments and apps, trains, internet and SIM.",
f"""<section><div class="wrap"><div class="kicker">Before you go</div>
<h1 style="font-size:40px;margin:8px 0 6px">Practical guides</h1>
<p style="color:var(--mut);max-width:620px">The details that decide whether a China trip feels easy or exhausting — checked against official sources and flagged where rules change.</p>
<div class="grid" style="margin-top:26px">{''.join(guide_card(g) for g in GUIDES)}</div></div></section>""", "/guides/"))

for g in GUIDES:
    slug,title,img,desc,body_html = g
    body = f"""
<div class="page-hero"><img src="{img}" alt="{title}"></div>
<section><div class="wrap"><div class="prose">
<div class="kicker">Practical guide</div><h1 style="font-size:36px;margin:8px 0">{title}</h1>
<p style="font-size:17.5px">{desc}</p>{body_html}
<div class="note"><b>Planning a trip?</b> We check these details against your exact route and dates. <a href="/plan.html">Plan my trip →</a></div>
</div></div></section>"""
    write(f"/guides/{slug}.html", page(title, desc, body, f"/guides/{slug}.html", img))

# PLAN
plan_body = """
<section><div class="wrap">
<div class="kicker">Plan your China trip</div>
<h1 style="font-size:40px;margin:8px 0 6px">Tell us about your trip</h1>
<p style="color:var(--mut);max-width:620px">Share what you know so far. We'll reply by email to discuss your route and options. Fields marked * are required; everything else is optional.</p>
<form class="inq" id="inqForm">
<label>Full name <span class="req">*</span></label><input name="name" required maxlength="80">
<label>Email <span class="req">*</span></label><input name="email" type="email" required maxlength="120">
<label>What would make this trip yours? <span class="req">*</span></label>
<textarea name="dream" required maxlength="2000" rows="4" placeholder="e.g. Ten days in October, two of us. We love food and old towns, dislike crowds, and want to see Jiuzhaigou without rushing."></textarea>
<label>Travel timeframe</label><input name="timeframe" maxlength="120" placeholder="e.g. Mid-October 2027, flexible ±1 week">
<label>Traveler count</label><input name="travelers" maxlength="40" placeholder="e.g. 2 adults">
<label>Interests</label><input name="interests" maxlength="300" placeholder="e.g. food, hiking, photography, history">
<label>Route you're asking about (optional)</label>
<select name="route"><option value="">Not sure yet — advise me</option>
<option>4-Day Beijing City Break</option><option>5-Day Guilin & Yangshuo Adventure</option>
<option>6-Day Shanghai, Suzhou & Hangzhou Escape</option><option>7-Day Western Sichuan Tibetan–Qiang Corridor</option>
<option>5-Day Wenzhou & Nanxi River Slow Travel</option><option>8-Day Yunnan: Dali, Lijiang & Shangri-La</option>
<option>Custom route</option></select>
<label style="font-weight:400"><input type="checkbox" name="consent" required style="width:auto"> I consent to being contacted about my trip inquiry and understand this site stores my request securely. <span class="req">*</span></label>
<label style="font-weight:400"><input type="checkbox" name="referral_consent" style="width:auto"> I agree that China Beyond Tours may share my contact details and trip brief with a named licensed travel agency partner so they can quote and operate my trip. If I leave this unchecked, my inquiry stays with China Beyond Tours only.</label>
<p id="inqMsg" style="margin:14px 0 0"></p>
<button class="btn" type="submit" style="border:0;cursor:pointer;margin-top:14px">Send inquiry</button>
<p style="color:var(--mut);font-size:13.5px;margin-top:12px">An inquiry starts a conversation. It does not confirm a booking, and no payment is taken on this site.</p>
</form></div></section>
<script>
document.getElementById('inqForm').addEventListener('submit',async e=>{
 e.preventDefault();
 const f=e.target,msg=document.getElementById('inqMsg');
 const data=Object.fromEntries(new FormData(f).entries());
 data.consent=!!f.consent.checked;
 data.referral_consent=!!f.referral_consent.checked;
 msg.textContent='Sending…';
 try{
  const r=await fetch('/api/inquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});
  const j=await r.json();
  if(j.ok){msg.innerHTML='Thank you — your inquiry is in. Your reference is <b>'+j.ref+'</b>. We reply by email, usually within one business day.';f.reset();}
  else{msg.textContent='Something went wrong: '+(j.error||'please try again')+'.';}
 }catch(err){msg.textContent='Network error — please try again in a moment.';}
});
</script>
"""
write("/plan.html", page("Plan Your China Trip", "Tell us about your trip and we'll reply by email with route options and honest advice.", plan_body, "/plan.html"))

# ABOUT
about_body = """
<section><div class="wrap"><div class="prose">
<div class="kicker">About us</div><h1 style="font-size:38px;margin:8px 0">China, from the inside.</h1>
<p>China Beyond Tours is run by a small team based in Wenzhou, Zhejiang. Our lead planner is a rural planning professional who documents China's counties and old towns street by street — the same fieldwork behind our Western Sichuan and Wenzhou routes.</p>
<p>We started this site because the China we know — stone watchtowers above the Min River, Song-dynasty villages on the Nanxi, teahouse mornings in Chengdu — rarely appears in foreign itineraries, and because the practical side of visiting China (visa-free rules, payments, trains, tickets) has become easier than its reputation.</p>
<h2>How we work</h2>
<ul><li><b>We plan.</b> Routes, pacing, hotels, trains and tickets, designed around your dates and interests.</li>
<li><b>Licensed partners operate.</b> Guides, vehicles and on-the-ground services are delivered by licensed travel agencies in China. We do not take tour payments on this site.</li>
<li><b>We stay your contact.</b> One email thread from first inquiry to your flight home.</li></ul>
<h2>Our standards</h2>
<ul><li>Entry and policy information is checked against official sources and dated; where rules change, we say so.</li>
<li>Sample prices are labelled planning estimates, never bait.</li>
<li>We recommend the quieter gate, the earlier train and the village over the viewpoint queue — and we tell you when a famous sight isn't worth your day.</li></ul>
<p><a class="btn" href="/plan.html">Plan my trip</a></p>
</div></div></section>
"""
write("/about.html", page("About China Beyond Tours", "A Wenzhou-based planning team documenting China's counties and old towns, designing routes beyond the skylines.", about_body, "/about.html"))

privacy_body = """
<section><div class="wrap"><div class="prose">
<div class="kicker">Privacy</div><h1 style="font-size:36px;margin:8px 0">Privacy notice</h1>
<p><i>Last updated: 17 December 2026.</i></p>
<h2>What we collect</h2>
<p>When you send a trip inquiry we store the details you provide (name, email, trip description and optional fields) so we can reply and plan your route. We do not collect payment details on this site.</p>
<h2>How we use it</h2>
<ul><li>To reply to your inquiry and prepare route options.</li>
<li>With your agreement, to share the necessary details with the licensed partner agency that would operate your trip. The inquiry form asks for this agreement separately; if you do not tick that box, we do not pass your details to any partner.</li>
<li>We may earn a referral commission from a partner agency when it operates your trip. This never changes the price the agency quotes you.</li>
<li>We do not sell personal data, and we do not send marketing email without your consent.</li></ul>
<h2>Storage & retention</h2>
<p>Inquiries are stored in our Cloudflare-hosted database. We keep them while your trip is being planned and for up to 24 months afterwards for reference, then delete them. You may ask us to delete your data at any time by replying to our email.</p>
<h2>Cookies & analytics</h2>
<p>This site uses no advertising cookies. Basic, privacy-respecting traffic measurement may be used to understand which guides help travelers.</p>
<h2>Contact</h2>
<p>Questions about this notice: reply to any email from us, or use the inquiry form on the <a href="/plan.html">Plan my trip</a> page.</p>
</div></div></section>
"""
write("/privacy.html", page("Privacy Notice", "How China Beyond Tours handles inquiry data.", privacy_body, "/privacy.html"))
# ADMIN (operator only; token stays in the browser tab, never sent anywhere except this site's API)
admin_body = """
<section><div class="wrap"><div class="prose">
<div class="kicker">Operator</div><h1 style="font-size:32px;margin:8px 0">Inquiry inbox</h1>
<p>Paste your ADMIN_TOKEN to load inquiries. The token is kept only in this tab's session storage and sent only to this site's API.</p>
<form id="tokForm" style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0">
<input id="tok" type="password" placeholder="ADMIN_TOKEN" autocomplete="off" style="flex:1;min-width:220px;padding:11px 12px;border:1px solid var(--line);border-radius:9px;font-size:15px">
<button class="btn" type="submit" style="border:0;cursor:pointer">Load inquiries</button>
</form>
<p id="admMsg" style="color:var(--mut)"></p>
<div id="admList"></div>
</div></div></section>
<script>
const msg=document.getElementById('admMsg'),list=document.getElementById('admList'),inp=document.getElementById('tok');
inp.value=sessionStorage.getItem('cbt_admin_token')||'';
function esc(s){return String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
async function load(){
 const t=inp.value.trim(); if(!t){msg.textContent='Enter the token first.';return}
 sessionStorage.setItem('cbt_admin_token',t); msg.textContent='Loading…'; list.innerHTML='';
 try{
  const r=await fetch('/api/admin/inquiries',{headers:{'Authorization':'Bearer '+t}});
  const j=await r.json();
  if(!j.ok){msg.textContent='Unauthorized — check the token.';return}
  const rows=j.inquiries||[];
  msg.textContent=rows.length? rows.length+' inquiry(ies), newest first.' : 'No inquiries yet.';
  list.innerHTML=rows.map(q=>'<div style="border:1px solid var(--line);border-radius:12px;padding:16px;margin:12px 0;background:var(--card)"><b>'+esc(q.ref)+'</b> · '+esc(q.created_at)+' · '+esc(q.status)+' · 转介同意: '+(q.referral_consent?'是':'否')+'<br><b>'+esc(q.name)+'</b> &lt;'+esc(q.email)+'&gt;<br>'+esc(q.dream)+'<br><span style="color:var(--mut)">'+[q.timeframe,q.travelers,q.interests,q.route].filter(Boolean).map(esc).join(' · ')+'</span></div>').join('');
 }catch(e){msg.textContent='Network error — try again.'}
}
document.getElementById('tokForm').addEventListener('submit',e=>{e.preventDefault();load()});
if(inp.value) load();
</script>
"""
write("/admin.html", page("Inquiry Inbox", "Operator inquiry inbox.", admin_body, "/admin.html"))

# sitemap + robots
urls = ["/", "/destinations/", "/tours/", "/guides/", "/plan.html", "/about.html", "/privacy.html"]
urls += [f"/destinations/{d[0]}.html" for d in DEST]
urls += [f"/tours/{t[0]}.html" for t in TOURS]
urls += [f"/guides/{g[0]}.html" for g in GUIDES]
urls += build_voices(page, write)
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f"<url><loc>{DOMAIN}{u}</loc></url>")
sm.append("</urlset>")
write("/sitemap.xml", "\n".join(sm))
write("/robots.txt", f"User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: {DOMAIN}/sitemap.xml\n")

print("pages:", len(urls))
