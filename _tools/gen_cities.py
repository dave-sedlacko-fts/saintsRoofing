"""Generate the city landing pages and the service-areas hub for saintsroofing-llc.com.

Writes <slug>/index.html for each city in CITIES, plus service-areas/index.html.
Edit the CITIES data below (or add a new entry) and re-run:

    python3 _tools/gen_cities.py          # from the repo root

The header, footer and nav are defined in this file (HEADER / FOOTER), not shared
with the homepage, so a change to the homepage's nav or footer has to be made in
both places. When adding a city, also add it to sitemap.xml and to the
"Service Areas" footer links and contact section in index.html.

This folder starts with "_", so GitHub Pages (Jekyll) does not publish it.
"""
import json, os, sys, html

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://saintsroofing-llc.com"
PHONE = "(330) 942-5791"
TEL = "tel:+13309425791"
EMAIL = "santoseddie45@gmail.com"
BIZ_ID = SITE + "/#business"

CITIES = [
    {
        "slug": "youngstown-oh",
        "city": "Youngstown", "state": "OH", "state_full": "Ohio",
        "county": "Mahoning County",
        "title": "Roofing Contractor Youngstown, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Youngstown, OH from a licensed, insured roofer in nearby Poland. Free estimates: (330) 942-5791.",
        "lede": "Roof repair, replacement and storm damage help for Youngstown homes and businesses, from a locally owned roofer based just down the road in Poland.",
        "photo": "1",
        "intro": [
            "Saints Roofing LLC is based in Poland, right next door to Youngstown, so Youngstown is home turf for us. We work on homes and commercial buildings across the city and the surrounding Mahoning Valley, and because we're close by, getting out for an estimate or an urgent leak doesn't mean waiting on a crew from across the state.",
            "Youngstown has some of the oldest housing in the region, and older roofs come with their own problems. We take the time to look at the whole roof, not just the shingles, so you get an honest recommendation on whether a repair will hold or a replacement makes more sense.",
        ],
        "challenges_title": "What Youngstown Roofs Deal With",
        "challenges": [
            ("Older homes, older roof systems", "Many Youngstown homes date to the first half of the 1900s. Steep roofs, multiple layers of old shingles, aging wood decking and brick chimneys all need a closer look than a newer suburban roof."),
            ("Chimney and flashing leaks", "Worn flashing around chimneys, vents and dormers is one of the most common sources of leaks on older houses. Often it can be repaired without replacing the whole roof."),
            ("Northeast Ohio winters", "Repeated freeze-thaw cycles, heavy snow and ice dams along the eaves work water under shingles and into the attic. Good ventilation and proper ice-and-water protection make a big difference."),
            ("Spring and summer storms", "High winds and hail can lift or crack shingles without obvious damage from the ground. We'll inspect it and help you through the insurance process if there's a claim."),
        ],
        "areas": "We work throughout Youngstown, including the North Side, South Side, West Side and East Side, the Mill Creek Park area, and nearby Austintown, Boardman, Campbell, Struthers, Hubbard, Girard and Poland.",
        "faqs": [
            ("Can you replace a roof on an older Youngstown home?",
             "Yes. Older homes often have more than one layer of shingles or decking that needs repair. We inspect the roof first and tell you what we find before any work begins, so there are no surprises once the old roof comes off."),
            ("How quickly can you get to my house in Youngstown?",
             "We're based in Poland, just a short drive from Youngstown, so we can usually schedule estimates and inspections quickly. Call (330) 942-5791 to set up a time."),
            ("Do you help Youngstown homeowners with storm damage insurance claims?",
             "Yes. We assess storm damage and work with your insurance company to make the claims process as smooth as possible."),
        ],
    },
    {
        "slug": "boardman-oh",
        "city": "Boardman", "state": "OH", "state_full": "Ohio",
        "county": "Mahoning County",
        "title": "Roofing Contractor Boardman, OH | Saints Roofing LLC",
        "desc": "Boardman, OH roof repair, roof replacement & storm damage help from a licensed, insured roofer minutes away in Poland. Free estimates: (330) 942-5791.",
        "lede": "Your neighbors in Poland. Roof repair, full replacements and storm damage help for Boardman homes and businesses.",
        "photo": "6",
        "intro": [
            "Boardman sits right next to our home base in Poland, so Saints Roofing is about as local as a Boardman roofer gets. Whether it's a leak after a heavy rain, missing shingles after a windstorm or a roof that's simply reached the end of its life, we can be there fast and give you a straight answer.",
            "We work on homes across Boardman Township, from established neighborhoods to newer developments, along with the shops and offices along Market Street and Route 224.",
        ],
        "challenges_title": "Common Roofing Needs in Boardman",
        "challenges": [
            ("Roofs reaching the end of their life", "Much of Boardman was built out in the decades after World War II, and many homes are now on their second or third roof. Asphalt shingles typically last 20 to 30 years, so a lot of roofs here are due for replacement."),
            ("Ranches, split-levels and colonials", "Low-slope sections on ranches and the joints where split-level rooflines meet are common leak spots. We pay close attention to valleys, step flashing and transitions."),
            ("Ice dams and attic ventilation", "Poor attic ventilation leads to ice dams in winter and heat buildup in summer, both of which shorten a roof's life. We check ventilation as part of every replacement."),
            ("Commercial properties", "Retail and office buildings along the Route 224 and Market Street corridors often have flat or low-slope roofs. We handle commercial repairs and replacements too."),
        ],
        "areas": "We serve all of Boardman Township, including the neighborhoods around Boardman Park, the Southern Park area, the Market Street and Route 224 corridors, and neighboring Poland, Canfield, Austintown and Youngstown.",
        "faqs": [
            ("Are you a local Boardman roofer?",
             "Yes. Saints Roofing LLC is based in Poland, right next to Boardman Township. Being close by means quick estimates and a crew that's easy to reach after the job is done."),
            ("How do I know if my Boardman home needs a new roof?",
             "Curling, cracked or missing shingles, granules collecting in the gutters, repeated leaks or daylight in the attic are all signs. If your roof is 20 years old or more, a free inspection will tell you where it stands."),
            ("Do you do commercial roofing in Boardman?",
             "Yes. We handle commercial properties, including flat roofs and metal roofing, along with residential work."),
        ],
    },
    {
        "slug": "new-castle-pa",
        "city": "New Castle", "state": "PA", "state_full": "Pennsylvania",
        "county": "Lawrence County",
        "title": "Roofing Contractor New Castle, PA | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in New Castle, PA and Lawrence County. Licensed & insured roofer. Call (330) 942-5791 for a free estimate.",
        "lede": "Roof repair, replacement and storm damage help for New Castle and Lawrence County, just across the state line from our home base in Poland, OH.",
        "photo": "4",
        "intro": [
            "New Castle is a short drive east from our base in Poland, Ohio, and we're glad to serve homeowners and businesses across the state line in Lawrence County. You get the responsiveness of a nearby roofer and the same careful work we do on every job.",
            "New Castle has a lot of character in its housing, from the historic homes on North Hill to the neighborhoods and townships around the city. Those older homes deserve a roofer who takes the time to get the details right.",
        ],
        "challenges_title": "Roofing in New Castle and Lawrence County",
        "challenges": [
            ("Historic and older homes", "Large older homes, like those in the North Hill area, often have complex rooflines, dormers, turrets and chimneys. Those details need careful flashing work to stay watertight."),
            ("Western Pennsylvania weather", "Heavy snow, ice dams and freeze-thaw cycles all winter, followed by strong spring and summer storms, put a lot of stress on shingles and flashing."),
            ("Storm and wind damage", "Wind can lift and crease shingles in ways that are hard to see from the ground. We'll inspect your roof, document the damage and work with your insurance company on the claim."),
            ("Commercial and multi-unit buildings", "Downtown and commercial buildings often have flat or low-slope roofs that need different materials and attention than a typical house."),
        ],
        "areas": "We serve New Castle and the surrounding Lawrence County communities, including Neshannock Township, Shenango Township, Union Township and nearby areas along the Ohio line.",
        "faqs": [
            ("Do you work in Pennsylvania?",
             "Yes. Although we're based in Poland, Ohio, New Castle is only a short drive away, and we serve homeowners and businesses throughout the New Castle area."),
            ("Can you work on older or historic homes in New Castle?",
             "Yes. Older homes often have steep, complex rooflines and chimneys that need careful flashing. We inspect the whole roof first and explain your options before any work begins."),
            ("Do you offer free estimates in New Castle?",
             "Yes. Estimates are always free. Call (330) 942-5791 or send us a message to schedule one."),
        ],
    },
    {
        "slug": "canton-oh",
        "city": "Canton", "state": "OH", "state_full": "Ohio",
        "county": "Stark County",
        "title": "Roofing Contractor Canton, OH | Saints Roofing LLC",
        "desc": "Canton, OH roof repair, roof replacement & storm damage help across Stark County. Licensed & insured roofer. Call (330) 942-5791 for a free estimate.",
        "lede": "Residential and commercial roofing for Canton and Stark County: repairs, full replacements and storm damage help.",
        "photo": "2",
        "intro": [
            "Saints Roofing LLC serves homeowners and businesses throughout Canton and the surrounding Stark County communities. From a single leak to a complete tear-off and replacement, we bring the same quality work and clear communication to every job.",
            "Canton has a wide mix of housing, from older city neighborhoods to the newer subdivisions in the surrounding townships, and each comes with different roofing needs. We'll look at your roof and give you an honest recommendation for your home and budget.",
        ],
        "challenges_title": "Roofing Needs Around Canton",
        "challenges": [
            ("Older city homes", "Many homes in Canton's established neighborhoods have aging roofs, old flashing and multiple shingle layers that need a careful tear-off and a check of the decking underneath."),
            ("Suburban roofs due for replacement", "Homes in the townships around Canton built in the 1980s through 2000s are often on their original roof, which is now at or past its expected lifespan."),
            ("Storm damage", "Stark County sees strong thunderstorms with wind and hail. We assess the damage and work with your insurance company to help get your roof repaired or replaced."),
            ("Winter wear", "Snow load, ice dams and freeze-thaw cycles all take a toll. Proper underlayment, ice-and-water shield and ventilation help a new roof last."),
        ],
        "areas": "We serve Canton and nearby Stark County communities, including North Canton, Jackson Township, Plain Township, Perry Township, Louisville, Massillon and Alliance.",
        "faqs": [
            ("Do you serve all of Stark County?",
             "We serve Canton and the surrounding Stark County area, including North Canton, Jackson, Plain and Perry Townships, Louisville, Massillon and Alliance. Call (330) 942-5791 to check whether we cover your address."),
            ("Do you handle storm damage roof repair in Canton?",
             "Yes. We assess storm damage and work with your insurance company to make the claims process as smooth as possible."),
            ("Do you work on commercial roofs in Canton?",
             "Yes. Along with residential roofing, we handle commercial properties, including flat roofs and metal roofing."),
        ],
    },
    {
        "slug": "warren-oh",
        "city": "Warren", "state": "OH", "state_full": "Ohio",
        "county": "Trumbull County",
        "title": "Roofing Contractor Warren, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Warren, OH and Trumbull County. Licensed & insured roofer. Free estimates: (330) 942-5791.",
        "lede": "Roof repair, replacement and storm damage help for Warren and Trumbull County homes and businesses.",
        "photo": "3",
        "intro": [
            "Saints Roofing LLC serves homeowners and businesses throughout Warren and the rest of Trumbull County. It's a straight shot up from our base in Poland, so we can get out for estimates, inspections and repairs without a long wait.",
            "Warren's housing runs from historic homes near Courthouse Square to post-war neighborhoods and newer houses in the surrounding townships. Whatever you have, we'll inspect the whole roof and tell you plainly whether it needs a repair or a replacement.",
        ],
        "challenges_title": "What Warren Roofs Deal With",
        "challenges": [
            ("Heavier snow farther north", "Warren and northern Trumbull County sit closer to Lake Erie's snowbelt than the southern Mahoning Valley, so roofs here see more snow, more ice dams and more freeze-thaw damage."),
            ("Older homes and aging flashing", "Many homes in and around the city are decades old, with worn flashing at chimneys, vents and walls. Flashing failures cause a large share of leaks and can often be fixed without a new roof."),
            ("Original roofs in the townships", "Houses in Howland, Champion, Bazetta and Cortland built in the 1980s through 2000s are often on their original shingles, which are now at or past their expected life."),
            ("Wind and storm damage", "Strong spring and summer storms can lift and crease shingles. We'll inspect your roof and work with your insurance company if there's a claim."),
        ],
        "areas": "We serve Warren and nearby Trumbull County communities, including Howland Township, Girard, Champion, Bazetta, Cortland, Niles, Lordstown and Newton Falls.",
        "faqs": [
            ("Do you serve all of Trumbull County?",
             "We serve Warren and the surrounding Trumbull County communities, including Howland, Champion, Bazetta, Cortland, Niles, Lordstown and Newton Falls. Call (330) 942-5791 to check whether we cover your address."),
            ("Why do roofs in Warren get ice dams?",
             "Ice dams form when heat escaping from the attic melts snow on the roof and the water refreezes at the colder eaves. Warren gets more snow than areas farther south, so good attic ventilation and ice-and-water shield along the eaves are especially important here."),
            ("Do you help with storm damage insurance claims in Warren?",
             "Yes. We assess storm damage and work with your insurance company to make the claims process as smooth as possible."),
        ],
    },
    {
        "slug": "salem-oh",
        "city": "Salem", "state": "OH", "state_full": "Ohio",
        "county": "Columbiana County",
        "title": "Roofing Contractor Salem, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Salem, OH and Columbiana County. Licensed & insured roofer. Free estimates: (330) 942-5791.",
        "lede": "Roof repair, replacement and storm damage help for Salem and the surrounding Columbiana County communities.",
        "photo": "5",
        "intro": [
            "Saints Roofing LLC serves Salem and the nearby towns and townships of Columbiana County. It's a short drive south from our base in Poland, so we're close enough to respond quickly when you need an estimate or a repair.",
            "Salem has a long history and a lot of older homes, along with newer houses on the edges of town and in the surrounding countryside. We take the time to look at the whole roof and give you an honest recommendation for your home.",
        ],
        "challenges_title": "Roofing Needs Around Salem",
        "challenges": [
            ("Historic and older homes", "Salem's older neighborhoods have many homes with steep roofs, dormers, porches and chimneys. Those details need careful flashing to stay watertight, especially on houses with more than one layer of old shingles."),
            ("Rural and open properties", "Homes and outbuildings on open land around Salem take the full force of the wind, which can lift and crease shingles even when damage isn't visible from the ground."),
            ("Northeast Ohio winters", "Snow, ice dams and repeated freeze-thaw cycles work water under shingles. Good ventilation and ice-and-water protection help a new roof last."),
            ("Roofs reaching the end of their life", "Asphalt shingles typically last 20 to 30 years. If your roof is in that range and showing curling, cracking or granule loss, a free inspection will tell you where it stands."),
        ],
        "areas": "We serve Salem and nearby Columbiana County communities, including Columbiana, Leetonia, Lisbon, Washingtonville, Damascus and Perry and Goshen Townships.",
        "faqs": [
            ("Do you work in Salem and Columbiana County?",
             "Yes. We serve Salem and the surrounding area, including Columbiana, Leetonia, Lisbon, Washingtonville and Damascus. Call (330) 942-5791 to check whether we cover your address."),
            ("Can you work on older homes in Salem?",
             "Yes. Older homes often have steep, complex rooflines, chimneys and multiple layers of shingles. We inspect the whole roof first and explain your options before any work begins."),
            ("Do you offer free estimates in Salem?",
             "Yes. Estimates are always free. Call (330) 942-5791 or send us a message to schedule one."),
        ],
    },
    {
        "slug": "alliance-oh",
        "city": "Alliance", "state": "OH", "state_full": "Ohio",
        "county": "Stark County",
        "title": "Roofing Contractor Alliance, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Alliance, OH and the surrounding area. Licensed & insured roofer. Free estimates: (330) 942-5791.",
        "lede": "Residential and commercial roofing for Alliance and the surrounding communities: repairs, full replacements and storm damage help.",
        "photo": "about",
        "intro": [
            "Saints Roofing LLC serves homeowners, landlords and businesses in Alliance and the nearby communities on the eastern edge of Stark County. From a single leak to a full tear-off and replacement, we bring the same careful work to every job.",
            "Alliance has a mix of older homes near downtown and the University of Mount Union, rental properties, and newer houses in the surrounding townships. We'll look at your roof and give you a straight answer about what it needs.",
        ],
        "challenges_title": "Roofing in Alliance",
        "challenges": [
            ("Older homes near downtown", "Many homes in Alliance's established neighborhoods have aging roofs, old flashing and multiple shingle layers that call for a careful tear-off and a check of the decking underneath."),
            ("Rental and multi-unit properties", "Landlords need repairs done quickly and roofs that hold up without constant attention. We work on rental homes and multi-unit buildings as well as owner-occupied houses."),
            ("Storm and wind damage", "Strong thunderstorms with wind and hail move through the area every spring and summer. We assess the damage and work with your insurance company on the claim."),
            ("Winter wear", "Snow load, ice dams and freeze-thaw cycles all take a toll. Proper underlayment, ice-and-water shield and ventilation help a new roof last."),
        ],
        "areas": "We serve Alliance and nearby communities, including Sebring, Beloit, Marlboro, Lexington Township and Washington Township.",
        "faqs": [
            ("Do you work on rental properties in Alliance?",
             "Yes. We repair and replace roofs on rental homes and multi-unit buildings as well as owner-occupied homes."),
            ("Do you handle storm damage roof repair in Alliance?",
             "Yes. We assess storm damage and work with your insurance company to make the claims process as smooth as possible."),
            ("Do you offer free estimates in Alliance?",
             "Yes. Estimates are always free. Call (330) 942-5791 or send us a message to schedule one."),
        ],
    },
    {
        "slug": "massillon-oh",
        "city": "Massillon", "state": "OH", "state_full": "Ohio",
        "county": "Stark County",
        "title": "Roofing Contractor Massillon, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Massillon, OH and western Stark County. Licensed & insured roofer. Free estimates: (330) 942-5791.",
        "lede": "Roof repair, replacement and storm damage help for Massillon and western Stark County homes and businesses.",
        "photo": "roof-aerial",
        "intro": [
            "Saints Roofing LLC serves homeowners and businesses in Massillon and the surrounding communities of western Stark County. Whether you need a leak fixed, storm damage assessed or a complete new roof, we'll give you an honest recommendation and quality work.",
            "Massillon has older neighborhoods close to downtown and the Ohio & Erie Canal, along with newer subdivisions in the townships around the city. Each comes with different roofing needs, and we'll inspect your roof before recommending anything.",
        ],
        "challenges_title": "Roofing Needs in Massillon",
        "challenges": [
            ("Older city homes", "Many homes near downtown Massillon are decades old, with steep roofs, chimneys and worn flashing. A careful inspection shows whether a repair will hold or a replacement makes more sense."),
            ("Suburban roofs due for replacement", "Homes in the townships around Massillon built in the 1980s through 2000s are often on their original roof, which is now at or past its expected lifespan."),
            ("Storm damage", "Stark County sees strong thunderstorms with wind and hail. We assess the damage and work with your insurance company to help get your roof repaired or replaced."),
            ("Commercial buildings", "Flat and low-slope roofs on commercial buildings need different materials and attention than a typical house. We handle commercial repairs and replacements too."),
        ],
        "areas": "We serve Massillon and nearby communities, including Perry Township, Jackson Township, Navarre, Brewster, Canal Fulton and Beach City.",
        "faqs": [
            ("Do you serve Massillon and western Stark County?",
             "Yes. We serve Massillon and nearby communities, including Perry and Jackson Townships, Navarre, Brewster, Canal Fulton and Beach City. Call (330) 942-5791 to check whether we cover your address."),
            ("How do I know if my Massillon home needs a new roof?",
             "Curling, cracked or missing shingles, granules collecting in the gutters, repeated leaks or daylight in the attic are all signs. If your roof is 20 years old or more, a free inspection will tell you where it stands."),
            ("Do you work on commercial roofs in Massillon?",
             "Yes. Along with residential roofing, we handle commercial properties, including flat roofs and metal roofing."),
        ],
    },
    {
        "slug": "akron-oh",
        "city": "Akron", "state": "OH", "state_full": "Ohio",
        "county": "Summit County",
        "title": "Roofing Contractor Akron, OH | Saints Roofing LLC",
        "desc": "Roof repair, replacement & storm damage help in Akron, OH and Summit County. Licensed & insured roofer. Free estimates: (330) 942-5791.",
        "lede": "Residential and commercial roofing for Akron and Summit County: repairs, full replacements and storm damage help.",
        "photo": "roof-closeup",
        "intro": [
            "Saints Roofing LLC serves homeowners and businesses in Akron and the surrounding Summit County communities. From a small leak to a complete tear-off and replacement, we bring careful work and clear communication to every job.",
            "Much of Akron was built during the rubber boom of the early 1900s, and many of those homes are still standing in neighborhoods like Firestone Park and Goodyear Heights. Older roofs need a roofer who looks past the shingles to the flashing, decking and ventilation underneath.",
        ],
        "challenges_title": "What Akron Roofs Deal With",
        "challenges": [
            ("Early-1900s homes", "Akron has thousands of homes built in the early 1900s for the city's growing workforce. Steep roofs, multiple layers of old shingles and original wood decking all need a careful look."),
            ("Chimneys and flashing", "Brick chimneys and aging flashing around vents, dormers and walls are among the most common sources of leaks on older houses. Many can be fixed without replacing the whole roof."),
            ("Snow, ice and freeze-thaw", "Northeast Ohio winters bring snow load, ice dams and repeated freezing and thawing that work water under shingles. Good ventilation and ice-and-water shield are key."),
            ("Storm damage", "High winds and hail can damage shingles without obvious signs from the ground. We'll inspect your roof and help you through the insurance process if there's a claim."),
        ],
        "areas": "We serve Akron neighborhoods including Highland Square, West Akron, Firestone Park, Goodyear Heights, Ellet, Kenmore and North Hill, along with nearby Cuyahoga Falls, Stow, Tallmadge, Fairlawn and Barberton.",
        "faqs": [
            ("Can you replace a roof on an older Akron home?",
             "Yes. Older homes often have more than one layer of shingles or decking that needs repair. We inspect the roof first and tell you what we find before any work begins, so there are no surprises once the old roof comes off."),
            ("Do you serve the Akron suburbs?",
             "Yes. Along with Akron itself, we serve nearby communities including Cuyahoga Falls, Stow, Tallmadge, Fairlawn and Barberton. Call (330) 942-5791 to check whether we cover your address."),
            ("Do you help Akron homeowners with storm damage insurance claims?",
             "Yes. We assess storm damage and work with your insurance company to make the claims process as smooth as possible."),
        ],
    },
]

# Display order (nearest to Poland first): used for nav lists, footer links and the hub.
ORDER = ["youngstown-oh", "boardman-oh", "warren-oh", "new-castle-pa", "salem-oh",
         "alliance-oh", "canton-oh", "massillon-oh", "akron-oh"]
CITIES.sort(key=lambda c: ORDER.index(c["slug"]))

# Photo files: key -> (jpeg fallback, height). WebP versions are <key>-800.webp / <key>-1600.webp.
PHOTOS = {
    "1": ("1_compressed.jpeg", 900), "2": ("2_compressed.jpeg", 902), "3": ("3_compressed.jpeg", 902),
    "4": ("4_compressed.jpeg", 900), "5": ("5_compressed.jpeg", 902), "6": ("6_compressed.jpeg", 900),
    "about": ("about_compressed.jpeg", 902),
    "roof-aerial": ("roof-aerial_compressed.jpg", 902), "roof-closeup": ("roof-closeup_compressed.jpg", 902),
}

SERVICES = [
    ("Roof Replacement", "Complete tear-off and replacement with quality materials, proper underlayment and ventilation."),
    ("Roof Repair", "Leaks, missing or damaged shingles, flashing problems and other repairs, done right the first time."),
    ("Storm Damage", "Storm damage assessment and repair. We work with your insurance company to streamline the claim."),
    ("Commercial Roofing", "Flat roofs, metal roofing and more for commercial properties."),
    ("Roof Inspections", "A thorough inspection to catch small problems before they turn into costly repairs."),
    ("Gutters &amp; Siding", "Gutter installation and repair plus siding to protect the rest of your exterior."),
]

E = html.escape


def head(title, desc, path, schemas, og_image="hero_image_compressed.jpeg"):
    url = SITE + path
    blocks = "\n".join(
        '    <script type="application/ld+json">\n' + json.dumps(s, indent=4, ensure_ascii=False) + "\n    </script>"
        for s in schemas)
    font = "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&family=Open+Sans:wght@400;600&display=swap"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <!-- ===== START: Google Ads tracking ===== -->
    <!-- Google tag (from Google Ads) -->
    <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MBSDXJ9N"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
    </script>
    <!-- Click-to-call conversion: fires on every tel: link -->
    <script>
      document.addEventListener('click', function (e) {{
        var link = e.target.closest && e.target.closest('a[href^="tel:"]');
        if (link) {{
          gtag('event', 'conversion', {{
            'send_to': 'AW-16915010731/OltgCOKCwsodEKup2oE_',
            'value': 1.0,
            'currency': 'USD'
          }});
        }}
      }});
    </script>
    <!-- ===== END: Google Ads tracking ===== -->
    <title>{E(title)}</title>
    <meta name="description" content="{E(desc)}">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{E(title)}">
    <meta property="og:description" content="{E(desc)}">
    <meta property="og:image" content="{SITE}/images/{og_image}">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Saints Roofing LLC">
    <meta property="og:locale" content="en_US">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{E(title)}">
    <meta name="twitter:description" content="{E(desc)}">
    <meta name="twitter:image" content="{SITE}/images/{og_image}">
    <link rel="icon" href="/favicon.ico" sizes="48x48">
    <link rel="icon" href="/images/icon-192.png" type="image/png" sizes="192x192">
    <link rel="apple-touch-icon" href="/apple-touch-icon.png">
    <meta name="theme-color" content="#0f2337">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="preload" as="style" href="{font}">
    <link href="{font}" rel="stylesheet" media="print" onload="this.media='all'">
    <noscript><link href="{font}" rel="stylesheet"></noscript>
    <link rel="stylesheet" href="/styles.css">
{blocks}
</head>
<body>
'''


HEADER = '''    <header class="header">
        <div class="container header-inner">
            <a href="/" class="logo">
                <img src="/images/logo-trimmed_compressed.jpg" alt="Saints Roofing LLC" class="logo-img" width="97" height="60">
                <div class="logo-text-wrap">
                    <span class="logo-text">Saints Roofing</span>
                    <span class="logo-tagline">LLC</span>
                </div>
            </a>
            <nav class="nav" id="main-nav">
                <a href="/#about">About</a>
                <a href="/#services">Services</a>
                <a href="/#projects">Projects</a>
                <a href="/service-areas/">Service Areas</a>
                <a href="/#faq">FAQ</a>
                <a href="#estimate">Contact</a>
            </nav>
            <button class="nav-toggle" id="nav-toggle" aria-label="Toggle navigation">
                <span></span>
                <span></span>
                <span></span>
            </button>
        </div>
    </header>
'''


def city_links_html(indent="                "):
    return "\n".join(f'{indent}<a href="/{c["slug"]}/">{c["city"]}, {c["state"]}</a>' for c in CITIES)


FOOTER = f'''    <footer class="footer">
        <div class="container footer-inner">
            <div class="footer-brand">
                <span class="footer-logo">Saints Roofing LLC</span>
                <p>Professional roofing services in Northeast Ohio &amp; Western Pennsylvania. Serving Youngstown, Canton, Akron, New Castle, and the Mahoning Valley.</p>
            </div>
            <address class="footer-contact">
                <span>Saints Roofing LLC</span>
                <span>70 W McKinley Way, Poland, OH 44514</span>
                <a href="{TEL}">{PHONE}</a>
                <a href="mailto:{EMAIL}">{EMAIL}</a>
            </address>
            <div class="footer-links">
                <a href="/#about">About</a>
                <a href="/#services">Services</a>
                <a href="/#projects">Projects</a>
                <a href="/#faq">FAQ</a>
                <a href="#estimate">Contact</a>
            </div>
            <div class="footer-links footer-cities">
                <a href="/service-areas/">Service Areas:</a>
{city_links_html()}
            </div>
            <p class="footer-areas">Serving Youngstown, Austintown, Boardman, Poland, Struthers, Campbell, Hubbard, Girard, New Springfield, Warren, Cortland, Salem, Columbiana, Canton, Massillon, Alliance, Akron, the Mahoning Valley &amp; New Castle, PA</p>
            <div class="footer-bottom">
                <p>&copy; 2026 Saints Roofing LLC. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <!-- Mobile call bar -->
    <div class="mobile-cta" aria-label="Quick contact">
        <a href="{TEL}" class="mobile-cta-call">Call {PHONE}</a>
        <a href="#estimate" class="mobile-cta-estimate">Free Estimate</a>
    </div>

    <script src="/script.js"></script>
</body>
</html>
'''


def breadcrumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p}
                                for i, (n, p) in enumerate(items)]}


def breadcrumb_html(items):
    parts = []
    for i, (n, p) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<li aria-current="page">{E(n)}</li>')
        else:
            parts.append(f'<li><a href="{p}">{E(n)}</a></li>')
    return ('            <nav class="breadcrumb" aria-label="Breadcrumb"><ol>'
            + "".join(parts) + '</ol></nav>\n')


def page_hero(h1, lede, crumbs):
    return f'''    <section class="hero page-hero">
        <div class="hero-overlay"></div>
        <div class="container hero-content">
{breadcrumb_html(crumbs)}            <h1>{h1}</h1>
            <p>{lede}</p>
            <div class="hero-buttons">
                <a href="#estimate" class="btn btn-primary">Get a Free Estimate</a>
                <a href="{TEL}" class="btn btn-outline">Call {PHONE}</a>
            </div>
            <ul class="hero-trust">
                <li>Licensed &amp; Insured</li>
                <li>Locally Owned</li>
                <li>Free Estimates</li>
                <li>Insurance Claim Help</li>
            </ul>
        </div>
    </section>
'''


def estimate_section(page_label, city=None, area_text=None):
    """Free-estimate section with the contact form. page_label goes into the
    email subject and a hidden field so Eddie can see which page the lead came from."""
    where = f" in {E(city)}" if city else ""
    area = E(area_text) if area_text else "Youngstown, the Mahoning Valley, Stark County &amp; Western PA"
    label = E(page_label)
    return f'''    <section class="contact section" id="estimate">
        <div class="container">
            <h2 class="section-title centered">Get a Free Roof Estimate{where}</h2>
            <p class="section-subtitle">Tell us about your roof and we&rsquo;ll get back to you to set up a time. Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</p>
            <div class="contact-grid">
                <div class="contact-info">
                    <div class="contact-item">
                        <h3>Service Area</h3>
                        <address class="contact-address">Saints Roofing LLC<br>70 W McKinley Way<br>Poland, OH 44514</address>
                        <p><a href="https://www.google.com/maps/search/?api=1&amp;query=Saints+Roofing+LLC%2C+70+W+McKinley+Way%2C+Poland%2C+OH+44514" target="_blank" rel="noopener">Get directions</a></p>
                        <p>Serving {area} &amp; surrounding areas. <a href="/service-areas/">See all service areas</a></p>
                    </div>
                    <div class="contact-item">
                        <h3>Phone</h3>
                        <p><a href="{TEL}">{PHONE}</a></p>
                    </div>
                    <div class="contact-item">
                        <h3>Email</h3>
                        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
                    </div>
                    <div class="contact-item">
                        <h3>Why Saints Roofing</h3>
                        <p>Licensed &amp; insured &middot; Locally owned &middot; Free estimates &middot; Help with insurance claims</p>
                    </div>
                </div>
                <form class="contact-form" action="https://formsubmit.co/{EMAIL}" method="POST">
                    <input type="hidden" name="_subject" value="New estimate request from Saints Roofing website &ndash; {label} page">
                    <input type="hidden" name="_next" value="{SITE}/thank-you.html">
                    <input type="hidden" name="page" value="{label}">
                    <input type="text" name="_honey" style="display:none">
                    <div class="form-group">
                        <label for="name">Name</label>
                        <input type="text" id="name" name="name" autocomplete="name" required>
                    </div>
                    <div class="form-group">
                        <label for="phone">Phone</label>
                        <input type="tel" id="phone" name="phone" autocomplete="tel">
                    </div>
                    <div class="form-group">
                        <label for="email">Email</label>
                        <input type="email" id="email" name="email" autocomplete="email" required>
                    </div>
                    <div class="form-group">
                        <label for="message">Message</label>
                        <textarea id="message" name="message" rows="5" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Request Free Estimate</button>
                </form>
            </div>
        </div>
    </section>
'''


def build_city(c):
    path = f'/{c["slug"]}/'
    name = f'{c["city"]}, {c["state"]}'
    crumbs = [("Home", "/"), ("Service Areas", "/service-areas/"), (name, path)]
    service_schema = {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": SITE + path + "#service",
        "name": f"Roofing services in {name}",
        "serviceType": "Roofing contractor",
        "url": SITE + path,
        "provider": {"@id": BIZ_ID, "@type": "RoofingContractor", "name": "Saints Roofing LLC",
                     "telephone": "+1-330-942-5791", "url": SITE + "/",
                     "address": {"@type": "PostalAddress", "streetAddress": "70 W McKinley Way",
                                 "addressLocality": "Poland", "addressRegion": "OH",
                                 "postalCode": "44514", "addressCountry": "US"}},
        "areaServed": {"@type": "City", "name": c["city"],
                       "containedInPlace": {"@type": "AdministrativeArea", "name": f'{c["county"]}, {c["state_full"]}'}},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roofing services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": html.unescape(n)}}
                                                for n, _ in SERVICES]},
    }
    faq_schema = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                                 for q, a in c["faqs"]]}
    out = head(c["title"], c["desc"], path, [service_schema, breadcrumb_schema(crumbs), faq_schema],
               og_image=PHOTOS[c["photo"]][0])
    out += HEADER
    out += page_hero(f'Roofing Contractor in {E(c["city"])}, {c["state"]}', c["lede"], crumbs)

    intro = "\n".join(f"                    <p>{E(p)}</p>" for p in c["intro"])
    out += f'''
    <section class="section">
        <div class="container">
            <div class="about-grid">
                <div class="about-text">
                    <h2 class="section-title">Your {E(c["city"])} Roofing Team</h2>
{intro}
                </div>
                <div class="about-image">
                    <picture>
                        <source type="image/webp" srcset="/images/{c["photo"]}-800.webp 800w, /images/{c["photo"]}-1600.webp 1600w" sizes="(max-width: 992px) 100vw, 600px">
                        <img src="/images/{PHOTOS[c["photo"]][0]}" alt="Roofing project completed by Saints Roofing LLC" class="about-photo" width="1600" height="{PHOTOS[c["photo"]][1]}" loading="lazy" decoding="async">
                    </picture>
                </div>
            </div>
        </div>
    </section>
'''
    cards = "\n".join(f'''                <div class="service-card">
                    <h3>{E(t)}</h3>
                    <p>{E(d)}</p>
                </div>''' for t, d in c["challenges"])
    out += f'''
    <section class="services section">
        <div class="container">
            <h2 class="section-title centered">{E(c["challenges_title"])}</h2>
            <p class="section-subtitle">Local housing and weather shape what your roof needs</p>
            <div class="services-grid two-col">
{cards}
            </div>
        </div>
    </section>
'''
    svc = "\n".join(f'''                <div class="service-card">
                    <h3>{t}</h3>
                    <p>{d}</p>
                </div>''' for t, d in SERVICES)
    out += f'''
    <section class="section">
        <div class="container">
            <h2 class="section-title centered">Roofing Services in {E(c["city"])}</h2>
            <p class="section-subtitle">Residential and commercial roofing, from a single repair to a complete replacement</p>
            <div class="services-grid">
{svc}
            </div>
            <p class="areas-note">{E(c["areas"])}</p>
        </div>
    </section>
'''
    faqs = "\n".join(f'''                <details class="faq-item">
                    <summary>{E(q)}</summary>
                    <p>{E(a)}</p>
                </details>''' for q, a in c["faqs"])
    out += f'''
    <section class="faq section">
        <div class="container">
            <h2 class="section-title centered">{E(c["city"])} Roofing FAQ</h2>
            <div class="faq-list">
{faqs}
            </div>
        </div>
    </section>
'''
    out += estimate_section(f'{c["city"]}, {c["state"]}', c["city"], f'{c["city"]}, {c["county"]}')
    others = "\n".join(f'                <a href="/{o["slug"]}/" class="area-chip">{o["city"]}, {o["state"]}</a>'
                       for o in CITIES if o is not c)
    out += f'''
    <section class="section nearby">
        <div class="container">
            <h2 class="section-title centered">Other Areas We Serve</h2>
            <div class="area-chips">
{others}
                <a href="/service-areas/" class="area-chip">All service areas</a>
            </div>
        </div>
    </section>

'''
    out += FOOTER
    d = os.path.join(ROOT, c["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(out)


def build_hub():
    path = "/service-areas/"
    crumbs = [("Home", "/"), ("Service Areas", path)]
    title = "Roofing Service Areas in NE Ohio & Western PA | Saints Roofing"
    desc = "Saints Roofing LLC serves Youngstown, Warren, Canton, Akron, New Castle, PA and communities across the Mahoning Valley and Stark County. Free estimates."
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": "Saints Roofing service areas",
                "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                     "url": f'{SITE}/{c["slug"]}/', "name": f'Roofing in {c["city"]}, {c["state"]}'}
                                    for i, c in enumerate(CITIES)]}
    out = head(title, desc, path, [breadcrumb_schema(crumbs), itemlist])
    out += HEADER
    out += page_hero("Our Roofing Service Areas",
                     "Based in Poland, OH, we serve homeowners and businesses across the Mahoning Valley, Trumbull, Columbiana, Stark and Summit Counties, and Western Pennsylvania.",
                     crumbs)
    cards = "\n".join(f'''                <a href="/{c["slug"]}/" class="service-card area-card">
                    <h3>{c["city"]}, {c["state"]}</h3>
                    <p>{E(c["lede"])}</p>
                    <span class="area-card-link">Roofing in {c["city"]} &rarr;</span>
                </a>''' for c in CITIES)
    out += f'''
    <section class="services section">
        <div class="container">
            <h2 class="section-title centered">Where We Work</h2>
            <p class="section-subtitle">Choose your area to learn more about roofing services near you</p>
            <div class="services-grid two-col">
{cards}
            </div>
            <p class="areas-note">Our home base is Poland, OH, and we also serve the smaller communities around each of these cities. Not sure if we cover your address? Call <a href="{TEL}">{PHONE}</a>.</p>
        </div>
    </section>

'''
    out += estimate_section("Service Areas")
    out += FOOTER
    d = os.path.join(ROOT, "service-areas")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(out)


for c in CITIES:
    build_city(c)
build_hub()
print("built", [c["slug"] for c in CITIES] + ["service-areas"])
