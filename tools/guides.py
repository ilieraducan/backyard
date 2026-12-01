"""Build SEO buyer guides into /guides/<slug>/index.html plus /guides/ index and sitemap.xml."""
import json, pathlib, datetime, html
R = pathlib.Path('/home/claude/backyard')
BASE = 'https://ilieraducan.github.io/backyard/'
TAG = 'backyardhom03-20'
TODAY = datetime.date.today().isoformat()

def amz(asin, text='Check price on Amazon'):
    return f'<a class="btn" rel="sponsored nofollow" href="https://www.amazon.com/dp/{asin}?tag={TAG}">{text} &rarr;</a>'

CSS = """:root{--bg:#faf7f2;--text:#2b2620;--muted:#6b6258;--accent:#b5541b;--accent-dark:#8f4114;--card:#fff;--border:#e6ddd1}
@media (prefers-color-scheme: dark){:root{--bg:#1d1a17;--text:#efe8de;--muted:#b3a99c;--card:#27231f;--border:#3a342e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:18px/1.65 Georgia,serif}
.wrap{max-width:740px;margin:0 auto;padding:24px 16px 48px}
.disclosure{font:13px/1.4 system-ui,sans-serif;color:var(--muted);border-bottom:1px solid var(--border);padding-bottom:12px;margin-bottom:20px}
nav.crumbs{font:14px system-ui,sans-serif;color:var(--muted);margin-bottom:8px}nav.crumbs a{color:var(--accent)}
h1{font-size:2rem;line-height:1.2;margin:0 0 8px}h2{font-size:1.45rem;margin:32px 0 8px}h3{font-size:1.15rem;margin:22px 0 6px}
.lead{font-size:1.12rem;color:var(--muted)}.updated{font:13px system-ui,sans-serif;color:var(--muted)}
.box{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:16px 18px;margin:18px 0}
.box h3{margin-top:0}.tag{display:inline-block;font:600 12px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:#fff;background:var(--accent);padding:3px 8px;border-radius:4px}
table{width:100%;border-collapse:collapse;font:15px/1.4 system-ui,sans-serif;margin:14px 0}th,td{border:1px solid var(--border);padding:8px;text-align:left;vertical-align:top}th{background:var(--card)}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font:600 15px/1.2 system-ui,sans-serif;padding:11px 16px;border-radius:8px;margin:6px 0}
.btn:hover{background:var(--accent-dark)}a{color:var(--accent)}
.warn{border-left:4px solid var(--accent);padding:8px 14px;background:var(--card);margin:16px 0}
.small{font:14px/1.5 system-ui,sans-serif;color:var(--muted)}footer{margin-top:40px;border-top:1px solid var(--border);padding-top:16px}
ul li,ol li{margin:6px 0}"""

def page(slug, title, desc, h1, lead, body, faq=None, related=()):
    url = f'{BASE}guides/{slug}/'
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
           "dateModified": TODAY, "author": {"@type": "Organization", "name": "Backyard Homestead Ideas"},
           "mainEntityOfPage": url}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    faqhtml = ''
    if faq:
        faqhtml = '<h2>Quick answers</h2>' + ''.join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q, a in faq)
    rel = ' &middot; '.join(f'<a href="{BASE}guides/{s}/">{t}</a>' for s, t in related)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="article">
<script type="application/ld+json">{json.dumps(ld)}</script>
<style>{CSS}</style></head><body><div class="wrap">
<p class="disclosure">Disclosure: some links on this page are affiliate links. As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. We don't accept free products, and we only describe what a product is and what to look for.</p>
<nav class="crumbs"><a href="{BASE}">Home</a> &rsaquo; <a href="{BASE}guides/">Guides</a></nav>
<h1>{h1}</h1>
<p class="updated">Updated {datetime.date.today().strftime('%B %Y')}</p>
<p class="lead">{lead}</p>
{body}
{faqhtml}
<p>More guides: {rel} &middot; <a href="{BASE}gear/">All our homestead gear picks</a></p>
<footer><p class="small">Safety information here follows the USDA Complete Guide to Home Canning and the National Center for Home Food Preservation (nchfp.uga.edu). Always follow a tested recipe and your canner's manual. Prices and product details change, so check the current listing on Amazon.</p></footer>
</div></body></html>"""

G = []

# 1 best pressure canner for beginners
G.append(dict(slug='best-pressure-canner-for-beginners',
 title='Best Pressure Canner for Beginners (2026): 3 Easy Picks + What to Look For',
 desc='The best pressure canners for beginners: Presto 23-quart, Presto induction and T-fal 22-quart compared. Jar capacity, dial vs weighted gauge, and the safety rules first-timers need.',
 h1='Best Pressure Canner for Beginners',
 lead="If you want to can green beans, corn, soup, stock or meat, you need a pressure canner. A water bath can't get these low-acid foods hot enough to be safe. Here are three beginner-friendly stovetop canners and how to choose between them.",
 body=f"""
<div class="box"><span class="tag">Quick picks</span>
<ul><li><b>Most popular all-rounder:</b> Presto 23-Quart Pressure Canner (dial gauge)</li>
<li><b>For induction cooktops:</b> Presto 23-Quart Induction Compatible Canner</li>
<li><b>Budget, no gauge testing:</b> T-fal 22-Quart Pressure Canner (5/10/15 psi regulator)</li></ul></div>

<h2>What a beginner actually needs</h2>
<ul>
<li><b>A real stovetop pressure canner.</b> The USDA and the National Center for Home Food Preservation do not recommend electric multi-cookers (Instant Pot type) for pressure canning, even if they have a "canning" button.</li>
<li><b>Room for at least 4 quart jars.</b> USDA processing times are tested for canners that hold four or more quart jars. All three picks hold 7 quarts.</li>
<li><b>A gauge you understand.</b> A dial gauge shows the exact pressure and must be tested for accuracy once a year. A weighted regulator (5, 10, 15 psi) doesn't need testing, but at altitudes above 1,000 feet you usually have to use the 15-pound setting.</li>
<li><b>Works on your stove.</b> Plain aluminum canners don't work on induction. Very heavy, full canners can also be a problem on some glass tops, so check your stove's manual.</li>
</ul>

<h2>The 3 picks</h2>
<div class="box"><h3>1. Presto 23-Quart Pressure Canner and Cooker</h3>
<p><b>Best for:</b> most beginners on gas or electric coil/smooth-top stoves.</p>
<ul><li>Dial gauge that shows the full range of pressures, helpful at higher altitude</li>
<li>Holds about 7 quart jars, 20 pint jars (double-stacked) or 24 half-pints</li>
<li>Doubles as a water-bath canner for jams, pickles and salsa</li>
<li>Comes with a rack and an instruction and recipe book</li></ul>
<p><b>Keep in mind:</b> plain aluminum, so not for induction. Get the dial gauge tested every year (many county Extension offices do it, sometimes free).</p>
{amz('B0000BYCFU')}</div>

<div class="box"><h3>2. Presto 23-Quart Induction Compatible Pressure Canner</h3>
<p><b>Best for:</b> anyone with an induction cooktop.</p>
<ul><li>Same 23-quart design with a stainless-steel-clad base for induction</li>
<li>Holds about 7 quarts, 20 pints or 26 half-pints</li>
<li>Also works on gas, electric and smooth-top ranges</li></ul>
<p><b>Keep in mind:</b> usually costs more than the standard Presto, and it's still a dial-gauge canner that needs a yearly gauge test.</p>
{amz('B07PYLD742')}</div>

<div class="box"><h3>3. T-fal 22-Quart Pressure Canner</h3>
<p><b>Best for:</b> beginners on a budget who prefer a weighted regulator.</p>
<ul><li>Pressure control with 5, 10 and 15 psi settings</li>
<li>Holds about 7 quart jars, 16 pints or 26 half-pints (double-stacked), two racks included</li>
<li>Heavy-gauge polished aluminum</li></ul>
<p><b>Keep in mind:</b> with a weighted regulator you can't fine-tune pressure, so above 1,000 feet you'll usually process at 15 psi. Not for induction.</p>
{amz('B01KWZEERC')}</div>

<h2>Side by side</h2>
<table><tr><th></th><th>Presto 23-qt</th><th>Presto 23-qt induction</th><th>T-fal 22-qt</th></tr>
<tr><td>Pressure control</td><td>Dial gauge</td><td>Dial gauge</td><td>5/10/15 psi regulator</td></tr>
<tr><td>Quart jars</td><td>7</td><td>7</td><td>7</td></tr>
<tr><td>Pint jars (stacked)</td><td>20</td><td>20</td><td>16</td></tr>
<tr><td>Induction</td><td>No</td><td>Yes</td><td>No</td></tr>
<tr><td>Yearly gauge test</td><td>Yes</td><td>Yes</td><td>No</td></tr></table>
<p>Still deciding between the two most common ones? Read <a href="{BASE}guides/presto-vs-t-fal-pressure-canner/">Presto vs T-fal: which pressure canner to buy</a>.</p>

<h2>Beginner safety rules</h2>
<div class="warn"><ul>
<li>Only use tested recipes: the free USDA Complete Guide to Home Canning, nchfp.uga.edu, or the Ball Complete Book of Home Preserving.</li>
<li>Vent the canner for 10 minutes before closing the vent, and adjust pressure for your altitude.</li>
<li>Let the canner cool down on its own until pressure is zero. Never force it open.</li>
<li>If pressure drops below the target during processing, bring it back up and start the time again from zero.</li></ul></div>
<p>New to all of this? Start with our checklist: <a href="{BASE}guides/what-you-need-to-start-canning/">what you need to start canning</a>.</p>
""",
 faq=[('Can I use an Instant Pot as a pressure canner?', 'No. The USDA and the National Center for Home Food Preservation do not recommend electric multi-cookers for pressure canning, even models with a canning button. Use a stovetop pressure canner that holds at least 4 quart jars.'),
      ('Dial gauge or weighted gauge: which is better for beginners?', 'Both are safe when used correctly. A weighted regulator needs no yearly testing and is simple to read by sound. A dial gauge lets you set exact pressures, which helps at higher altitudes, but it must be tested for accuracy every year.'),
      ('Can a pressure canner be used for water bath canning?', 'Yes. Many large pressure canners, including the Presto 23-quart, can be used as a boiling water canner for high-acid foods when the lid is not locked and pressurized. Check your manual for the jar capacity.')],
 related=[('presto-vs-t-fal-pressure-canner', 'Presto vs T-fal'), ('what-you-need-to-start-canning', 'What you need to start canning')]))

# 2 Presto vs T-fal
G.append(dict(slug='presto-vs-t-fal-pressure-canner',
 title='Presto vs T-fal Pressure Canner: Which One Should You Buy?',
 desc='Presto 23-quart vs T-fal 22-quart pressure canner: dial gauge vs 5/10/15 psi regulator, jar capacity, induction, altitude and upkeep compared for home canners.',
 h1='Presto vs T-fal Pressure Canner',
 lead="The Presto 23-quart and the T-fal 22-quart are two of the most popular stovetop pressure canners in the US. Both hold 7 quart jars. The big difference is how they show and control pressure.",
 body=f"""
<div class="box"><span class="tag">Short answer</span>
<p><b>Choose Presto</b> if you live at higher altitude, want to see the exact pressure, or need an induction model.<br>
<b>Choose T-fal</b> if you live at low altitude, want to skip yearly gauge testing, and want a lower price.</p></div>

<h2>The key difference: dial gauge vs weighted regulator</h2>
<p><b>Presto</b> canners use a <b>dial gauge</b>. The needle shows the pressure inside, so you can hold exactly the pressure a recipe asks for at your altitude (for example 11 or 12 psi). The trade-off: a dial gauge should be tested for accuracy once a year, and replaced if it is off by more than 2 pounds.</p>
<p><b>T-fal</b> uses <b>selective pressure control with 5, 10 and 15 psi settings</b>. A weighted control doesn't need yearly testing. The trade-off: you can't set in-between pressures, so above 1,000 feet you'll generally process at 15 psi.</p>

<h2>Comparison</h2>
<table><tr><th></th><th>Presto 23-quart</th><th>T-fal 22-quart</th></tr>
<tr><td>Pressure control</td><td>Dial gauge</td><td>5 / 10 / 15 psi settings</td></tr>
<tr><td>Quart jars</td><td>7</td><td>7</td></tr>
<tr><td>Pint jars (double-stacked)</td><td>20</td><td>16</td></tr>
<tr><td>Half-pints (stacked)</td><td>24 (26 on induction model)</td><td>26</td></tr>
<tr><td>Racks included</td><td>1</td><td>2</td></tr>
<tr><td>Induction version</td><td>Yes (separate model)</td><td>No</td></tr>
<tr><td>Yearly gauge test</td><td>Yes</td><td>No</td></tr>
<tr><td>Water bath use</td><td>Yes</td><td>Yes</td></tr></table>

<h2>Which is better for you?</h2>
<h3>Pick the Presto if...</h3>
<ul><li>You live above 1,000 feet and want to can at the exact recommended pressure</li>
<li>You have an induction cooktop (get the induction-compatible model)</li>
<li>You'll can lots of pints: it fits more of them</li></ul>
{amz('B0000BYCFU', 'Presto 23-Quart on Amazon')} {amz('B07PYLD742', 'Presto Induction on Amazon')}
<h3>Pick the T-fal if...</h3>
<ul><li>You live at low altitude where 10 psi is the standard</li>
<li>You don't want to arrange a gauge test every year</li>
<li>You want a lower-cost way to start pressure canning</li></ul>
{amz('B01KWZEERC', 'T-fal 22-Quart on Amazon')}

<h2>Either way</h2>
<div class="warn"><p>Both are aluminum stovetop canners. Use tested recipes only, vent for 10 minutes before pressurizing, adjust for altitude, and let the canner depressurize naturally. Never can low-acid foods in an electric multi-cooker.</p></div>
<p>See all three beginner picks in our guide to the <a href="{BASE}guides/best-pressure-canner-for-beginners/">best pressure canner for beginners</a>.</p>
""",
 faq=[('Does the T-fal pressure canner need gauge testing?', 'T-fal uses a pressure control with fixed 5, 10 and 15 psi settings. Weighted pressure controls do not need the yearly accuracy test that dial gauges need, though you should still inspect the gasket and vents before each season.'),
      ('Which holds more jars, Presto or T-fal?', 'Both hold 7 quart jars. The Presto 23-quart holds more pints when double-stacked (about 20 vs 16 for the T-fal).'),
      ('Does the Presto pressure canner work on induction?', 'The standard Presto 23-quart is plain aluminum and does not work on induction. Presto sells a separate 23-quart induction-compatible model with a stainless-steel-clad base.')],
 related=[('best-pressure-canner-for-beginners', 'Best pressure canner for beginners'), ('what-you-need-to-start-canning', 'What you need to start canning')]))

# 3 what you need to start canning
G.append(dict(slug='what-you-need-to-start-canning',
 title='What You Need to Start Canning: A Simple Beginner Checklist',
 desc='Everything you need to start home canning: water bath vs pressure canning, jars and new lids, jar lifter, funnel, headspace tool and tested recipes. A short, safe beginner checklist.',
 h1='What You Need to Start Canning',
 lead="You don't need a lot of gear to start canning, but you do need the right few things and a tested recipe. Here's the short list, split by the two canning methods.",
 body=f"""
<h2>First: which method will you use?</h2>
<ul><li><b>Water bath canning</b> is for high-acid foods: jams, jellies, most fruits, pickles, and tomatoes or salsa with added acid (lemon juice or vinegar as the recipe says). It's the easiest place to start.</li>
<li><b>Pressure canning</b> is required for low-acid foods: plain vegetables like green beans and corn, beans, soups, stock, meat and fish. These must reach temperatures only a pressure canner can reach.</li></ul>

<h2>The checklist</h2>
<div class="box"><h3>For every canner</h3>
<ol><li><b>Canning jars</b> (half-pint, pint or quart). Jars can be reused if they have no chips or cracks.</li>
<li><b>New lids every time</b>, plus screw bands. Bands can be reused; flat lids should not.</li>
<li><b>Jar lifter</b> to move hot jars safely.</li>
<li><b>Wide-mouth funnel</b> to keep jar rims clean.</li>
<li><b>Headspace / bubble tool</b> to measure the space at the top and release air bubbles.</li>
<li><b>A tested recipe</b> from the USDA Complete Guide to Home Canning (free online), nchfp.uga.edu, or the Ball Complete Book of Home Preserving.</li></ol></div>

<div class="box"><h3>For water bath canning, add</h3>
<ul><li>A large, deep pot with a lid that covers jars by 1 inch of water</li>
<li>A rack so jars don't sit on the bottom of the pot</li></ul>
<p>A starter kit bundles the pot, rack and small tools in one box:</p>
{amz('B0FQCMQRKM', 'Water bath starter kit on Amazon')}
<p>Already have a big stockpot? Just get the small tools and a rack:</p>
{amz('B0B54GH26T', 'Canning tool kit on Amazon')}</div>

<div class="box"><h3>For pressure canning, add</h3>
<ul><li>A stovetop pressure canner that holds at least 4 quart jars (electric multi-cookers are not recommended for canning)</li></ul>
<p>Our picks and how to choose: <a href="{BASE}guides/best-pressure-canner-for-beginners/">best pressure canner for beginners</a>.</p></div>

<div class="box"><h3>The recipe book most beginners start with</h3>
<p>Hundreds of tested recipes for jams, pickles, salsas and pressure-canned foods.</p>
{amz('0778801314', 'Ball Complete Book of Home Preserving')}</div>

<h2>Nice to have later</h2>
<ul><li>Kitchen timer and a ladle</li><li>Clean towels to set hot jars on</li><li>Labels or a marker for the date</li><li>A food mill or blender for sauces and butters</li></ul>

<h2>5 beginner mistakes to avoid</h2>
<div class="warn"><ol>
<li>Using an old family or internet recipe that hasn't been tested. Stick to USDA, NCHFP or Ball.</li>
<li>Water bath canning low-acid foods like green beans. That needs a pressure canner.</li>
<li>Forgetting altitude. Above 1,000 feet, processing times or pressures go up.</li>
<li>Reusing flat lids. Use new ones each time.</li>
<li>Tightening bands too hard. "Fingertip tight" lets air escape during processing.</li></ol></div>
<p>Ready for your first batch? Try <a href="{BASE}tips/how-to-can-apple-butter/">how to can apple butter</a>, an easy water-bath recipe.</p>
""",
 faq=[('What is the easiest thing to can for a beginner?', 'High-acid foods in a water bath canner are easiest: jams, apple butter, applesauce and many pickles. Follow a tested recipe exactly.'),
      ('Do I need a pressure canner to start canning?', 'No. You can start with water bath canning for jams, fruits and pickles. You only need a pressure canner for low-acid foods like plain vegetables, beans, soups and meat.'),
      ('Can I reuse canning lids?', 'Reuse jars and screw bands if they are in good shape, but use new flat lids every time so they seal properly.')],
 related=[('best-pressure-canner-for-beginners', 'Best pressure canner for beginners'), ('best-seed-starting-kit', 'Best seed starting kit')]))

# 4 best seed starting kit
G.append(dict(slug='best-seed-starting-kit',
 title='Best Seed Starting Kit for Beginners (Trays, Lights and Seeds)',
 desc='The best seed starting kit for beginners: trays with domes, a grow light and easy seeds. Plus when to start seeds indoors, how much light seedlings need and how to avoid leggy plants.',
 h1='Best Seed Starting Kit for Beginners',
 lead="Starting seeds indoors gives you stronger plants, more variety and a head start on spring, for a fraction of the price of buying transplants. A good setup is just three things: trays with domes, enough light, and easy seeds.",
 body=f"""
<div class="box"><span class="tag">Quick picks</span>
<ul><li><b>All-in-one:</b> Seed starter trays with built-in LED lights (5 pack)</li>
<li><b>Stronger light for a shelf:</b> clip-on full-spectrum grow light</li>
<li><b>Easy first seeds:</b> 15-herb seed kit or a heirloom vegetable seed vault</li></ul></div>

<h2>What a seed starting kit needs</h2>
<ul><li><b>Cell trays with a humidity dome.</b> The dome keeps seeds moist until they sprout; take it off once they're up.</li>
<li><b>Light.</b> A sunny window is rarely enough in late winter. Seedlings without enough light grow tall, thin and floppy ("leggy"). Plan on about 14&ndash;16 hours of light a day, with LED lights a few inches above the leaves (follow the light's instructions).</li>
<li><b>Seed starting mix.</b> A light, sterile mix, not garden soil.</li>
<li><b>Easy seeds.</b> Herbs, lettuce, tomatoes and peppers are classic first crops.</li></ul>

<h2>Our picks</h2>
<div class="box"><h3>Seed Starter Trays with LED Grow Lights (5 pack)</h3>
<p><b>Best for:</b> a complete beginner setup on a shelf or windowsill.</p>
<ul><li>Cell trays with humidity domes and small built-in LED lights</li>
<li>Everything in one box, so you can start right away</li></ul>
<p><b>Keep in mind:</b> small built-in lights are weaker than a dedicated grow light; for tomatoes and peppers you may want extra light.</p>
{amz('B0CDX3GLDS')}</div>

<div class="box"><h3>Clip-on Full Spectrum Grow Light</h3>
<p><b>Best for:</b> adding strong, adjustable light over trays you already have.</p>
<ul><li>Adjustable heads you can lower close to the seedlings</li>
<li>Helps seedlings grow short and sturdy instead of leggy</li></ul>
{amz('B085CDPSMR')}</div>

<div class="box"><h3>Easy seeds to start with</h3>
<p><b>Herbs:</b> basil, parsley, cilantro, dill. Easy, fast and useful in the kitchen.</p>
{amz('B07JCFWJ98', '15-herb seed kit on Amazon')}
<p><b>A whole garden:</b> a heirloom vegetable seed collection. Heirlooms let you save seeds for next year.</p>
{amz('B08S7S98L2', 'Heirloom seed vault on Amazon')}</div>

<h2>When to start seeds indoors</h2>
<p>Most vegetables are started indoors about <b>6&ndash;8 weeks before your last spring frost</b>. Look up your average last frost date by ZIP code, count back, and write the dates on your calendar. Fast growers like squash and cucumbers need only 3&ndash;4 weeks; peppers often like 8&ndash;10.</p>

<h2>5 tips for strong seedlings</h2>
<ol><li>Keep the mix moist but not soggy; water from below if you can.</li>
<li>Remove the dome as soon as most seeds sprout.</li>
<li>Keep lights close and on a timer.</li>
<li>A small fan on low for an hour a day makes stems sturdier.</li>
<li>Harden off: put seedlings outside a little longer each day for about a week before planting.</li></ol>
<p>Planning where it all goes? See our <a href="{BASE}garden/">beginner raised bed plan</a>.</p>
""",
 faq=[('When should I start seeds indoors?', 'Most vegetables are started 6 to 8 weeks before your average last spring frost date. Peppers often need 8 to 10 weeks, and fast crops like squash and cucumbers only 3 to 4.'),
      ('How many hours of light do seedlings need?', 'About 14 to 16 hours a day under grow lights. Too little light makes seedlings tall, thin and weak.'),
      ('Why are my seedlings leggy?', 'Leggy seedlings are usually not getting enough light, or the light is too far away. Lower the light, give longer hours, and keep temperatures moderate once seeds have sprouted.')],
 related=[('what-you-need-to-start-canning', 'What you need to start canning'), ('best-pressure-canner-for-beginners', 'Best pressure canner for beginners')]))

for g in G:
    d = R / 'guides' / g['slug']; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page(g['slug'], g['title'], g['desc'], g['h1'], g['lead'], g['body'], g.get('faq'), g['related']))

# guides index
items = ''.join(f'<li><a href="{BASE}guides/{g["slug"]}/">{g["h1"]}</a><br><span class="small">{html.escape(g["desc"])}</span></li>' for g in G)
(R / 'guides' / 'index.html').write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Homestead Buying Guides | Backyard Homestead</title><meta name="description" content="Beginner buying guides for backyard homesteaders: pressure canners, canning supplies and seed starting kits.">
<link rel="canonical" href="{BASE}guides/"><style>{CSS}</style></head><body><div class="wrap">
<nav class="crumbs"><a href="{BASE}">Home</a></nav><h1>Homestead Buying Guides</h1>
<p class="lead">Plain-English guides to the gear beginners actually need.</p><ul>{items}</ul>
<p><a href="{BASE}gear/">See all our gear picks &rarr;</a></p></div></body></html>""")

# sitemap: all index.html pages under site (skip tools/brand/pins/tiktok/media/chitalnya)
skip = {'tools', 'brand', 'pins', 'tiktok', 'media', 'chitalnya', '.git'}
urls = []
for p in sorted(R.rglob('index.html')):
    rel = p.relative_to(R)
    if rel.parts[0] in skip: continue
    path = '' if len(rel.parts) == 1 else '/'.join(rel.parts[:-1]) + '/'
    urls.append(BASE + path)
(R / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
print(len(G), 'guides;', len(urls), 'urls in sitemap')
