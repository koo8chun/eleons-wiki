"""Guide copy for Eleons Wiki — original wording, synthesized from public Beta guides & community chatter."""

HUB_INTROS = {
    "guides": """
<p>Eleons is slower than most Roblox creature games: long animations, stingy catch odds, and a real difficulty bump before Bloombright Ruins. Community guides (Destructoid, player Discord, <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a>) keep repeating the same early advice — speed up dialogue, train a tiny core team, stock heals before Marin, and farm trainers instead of every grass patch.</p>
<p>Start with the beginner route if you are brand new. Jump to catching, shiny, or Morfur pages if you already hit those walls.</p>
""",
    "pedia": """
<p>The in-game Pedia has about 139 slots. This wiki lists the names people search and discuss most in Beta week one — starters, Freever, Morfur branches, Mythicals — and links out when a page is still a stub.</p>
""",
}


def articles():
    A = {}

    A["/guides/eleons-beginner-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Beginner guide")],
        title="Eleons Beginner Guide: First Hours, Tips & First Gym Prep",
        description="Eleons Roblox beginner guide — settings, starter pick, Freever, trainer EXP, healing trees, and how to survive until Vinetune Town gym.",
        h1="Eleons Beginner Guide",
        sections=[
            ("What you are playing", """
<p><strong>Eleons</strong> (formerly <em>Eleon Adventures</em>) is Eleon Co.’s turn-based creature RPG on Roblox. Public Beta opened <strong>December 22, 2026 at 4:00 PM EST</strong>.</p>
<p>Loop: pick a starter → catch with Plates → beat trainers / Apex → fill the Pedia → co-op with up to two friends. Compared with Loomian Legacy–style games, Beta players on <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a> keep saying the early game feels strict on levels and catch rates — that is normal, not a broken install.</p>
<figure class="shot-frame" style="margin:1rem 0 0"><img src="/images/shot-explore.jpg" width="1280" height="720" alt="Trail through lush ruins — exploration mood" loading="lazy" /><figcaption>Early routes sit in the Everdant Wilds region (Lush Longtrail → Bloombright → Vinetune).</figcaption></figure>
"""),
            ("Do this before you walk", """
<ol>
<li>Open <strong>Settings → Interface</strong> and raise <strong>dialogue / animation speed</strong> (1.5× or 2×). Battles feel half as long.</li>
<li>Pick <strong>Scoraptor</strong> if you want the easiest first gym (Flora-heavy Marin). Cascub is the hardest into that gym; Vinuki is tanky but awkward early. Full compare on the <a href="/starters/">starters page</a>.</li>
<li>Remember: egg / shop gacha can surface creatures early, but open-world catches can reach the same lines for free.</li>
</ol>
"""),
            ("Read the grass", """
<p>Wild fights come from tall grass. Community videos and Reddit posts agree on the tells:</p>
<ul>
<li>Shaking / rustling patches = something is there.</li>
<li>Exclamation / orange marks = an encounter is about to start — walk around if you are not ready.</li>
<li>Don’t open menus standing in the open; wilds can walk into you.</li>
</ul>
<p>Unless a quest asks you to beat wilds, <strong>skip most grass</strong> early. EXP and craft mats come faster from trainers. Flee odds are terrible — if you get jumped, finishing the fight is usually faster than spamming Flee.</p>
"""),
            ("Build a tiny core team", """
<p>You can carry six. You should <strong>train one or two mains</strong> (starter + ice line), three max. Spreading XP is how people stall on Terry and the first gym.</p>
<ol>
<li>Catch <strong>Leaftid</strong> early on Lush Longtrail.</li>
<li>Cross for <a href="/eleons/freever/"><strong>Freever</strong></a> → evolve toward <strong>Brawlcicle</strong> (craft a Snow Star when you can).</li>
<li>Optional: an Electric status stick (Globorite / Zapfee line) for paralysis on bosses.</li>
</ol>
<p>Rarer Eleons are generally stronger than commons of the same stage — check the Fast Travel → Eleons tab for area rarities.</p>
"""),
            ("Route order people actually run", """
<ol>
<li><strong>Lush Longtrail</strong> — catch, craft HexaPlates (≈50 credits + 2 Plate Scraps on the bench; shop asks more), evolve early lines (Chordapillar ~Lv.9, Leaftid ~Lv.14, starters ~Lv.16).</li>
<li>Beat <strong>Terry</strong> (first hard trainer wall). Heal, check the <a href="/type-chart/">type chart</a>, come back a few levels higher if needed.</li>
<li><strong>Farm Longtrail trainers</strong> before Bloombright Ruins — that route is a known spike.</li>
<li>Push levels in Bloombright (community targets around trainer level 30 at the far end).</li>
<li>Enter <strong>Vinetune Town</strong> gym around Lv.30–35 with a bag full of heals — see the <a href="/guides/eleons-first-gym/">first gym guide</a>.</li>
</ol>
"""),
            ("Healing trees and inventory habits", """
<ul>
<li>Each route has a <strong>healing tree</strong> (party heal, ~10 minute rest).</li>
<li>Route chests refill (~10 min; some mega chests ~20).</li>
<li>Craft / buy <strong>antidotes</strong> in the HUB — status sticks cut both ways.</li>
<li><strong>Save healing items for Marin’s gym</strong>. Once the flower challenge starts, leaving resets progress.</li>
<li>Carry revives: knocked-out Eleons earn no XP.</li>
<li>Never hit <strong>Release</strong> on something you like. It does not undo.</li>
</ul>
"""),
            ("Status effects win fights", """
<p>Early boss and trainer walls melt if you bring paralysis / accuracy drops / defense breaks (examples players name: Globorite &amp; Zapfee for para, Samurain’s Wave Breaker, Dwarvert’s Incantation). Pair that with the move that scales off your <strong>higher</strong> Attack or Magic Attack — base Power alone lies. Speed is the other quiet god-stat for going first.</p>
"""),
            ("What is still locked in Beta", """
<p>Trading was off in Early Access and launch notes did not clearly turn it on. Breeding, nicknames, fishing, and mining were called unfinished. Co-op, PvP, and Route Survival work. Codes: none confirmed — <a href="/codes/">codes page</a>. Official chat: <a href="/discord/">Discord</a>.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-first-gym/", "First gym: Marin"),
            ("/guides/eleons-catching-guide/", "Catching &amp; Plates"),
            ("/guides/eleons-shiny-guide/", "Shiny hunting"),
            ("/tier-list/", "Tier list"),
            ("/community/", "Reddit &amp; links"),
        ],
    )

    A["/guides/eleons-catching-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Catching")],
        title="Eleons Catching Guide: Plates, Hold Back & Status Odds",
        description="How to catch Eleons — lower HP, Hold Back, sleep/para multipliers, HexaPlate to Ultimate FloraPlate ladder, and Morfur tips.",
        h1="Catching Eleons",
        sections=[
            ("The loop", """
<figure class="shot-frame" style="margin:0 0 1rem"><img src="/images/shot-catch.jpg" width="1280" height="720" alt="Throwing a capture plate at a wild Eleon" loading="lazy" /><figcaption>Weaken → status → Plate. Read the on-screen catch % before you throw.</figcaption></figure>
<ol>
<li>Start the wild fight and lower HP (lower is better — don’t KO).</li>
<li>Add a status if you can.</li>
<li>Throw a Capture Plate (up to four shakes).</li>
<li>It joins the party / storage, or the Plate is gone.</li>
</ol>
<p><strong>Hold Back</strong> (Skill Book 11 from an early Lush Longtrail request) leaves the target at 1 HP. Teach it to something on your catch squad.</p>
"""),
            ("Status multipliers players report", """
<div class="table-wrap"><table><thead><tr><th>Status</th><th>~Catch multiplier</th><th>Note</th></tr></thead><tbody>
<tr><td>Sleep</td><td>~2.5×</td><td>Best for rares / shinies</td></tr>
<tr><td>Panic</td><td>~2×</td><td>Strong when available</td></tr>
<tr><td>Paralyze / Freeze / etc.</td><td>~1.5×</td><td>Para is safest early</td></tr>
<tr><td>Poison / Burn</td><td>~1.5×</td><td>Can chip the target to death between throws</td></tr>
</tbody></table></div>
<p>Reddit threads complaining that “the % is lying” usually skipped status or threw while the target was still healthy.</p>
"""),
            ("Plate ladder (Everdant Wilds)", """
<div class="table-wrap"><table><thead><tr><th>Plate</th><th>~Power vs Hexa</th><th>Craft snapshot</th><th>Use for</th></tr></thead><tbody>
<tr><td>HexaPlate</td><td>1×</td><td>50 credits + 2 Plate Scrap (bench 1); shop ~300</td><td>Commons, first throws</td></tr>
<tr><td>FloraPlate</td><td>1.5×</td><td>80 credits + 3 Plate Scrap (bench 2)</td><td>Everyday Wilds catches</td></tr>
<tr><td>Advanced FloraPlate</td><td>2×</td><td>250 credits + scraps (bench 2)</td><td>3% encounters (Morfur, etc.)</td></tr>
<tr><td>Ultimate FloraPlate</td><td>3.25×</td><td>Heavy scraps + Legendary scrap (bench 5)</td><td>Legend / Mythical only</td></tr>
</tbody></table></div>
<p>Flora-line Plates only work on Eleons in Everdant Wilds. Routine: cheapest sensible Plate first → re-check HP/status → step up. Don’t Ultimate a Leaftid.</p>
<p>Apex Brawlcicle (bring Fire) is a common Plate Scrap farm.</p>
"""),
            ("Hard catch: Morfur", """
<p>Bloombright Ruins, roughly Lv.14–16, up to ~3% in the best patch, base catch value around 60. Soften gently (it is weak to Martial — don’t accidentally one-shot), Sleep if possible, start on Advanced FloraPlate. Full branch list: <a href="/guides/eleons-morfur-guide/">Morfur guide</a>.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-shiny-guide/", "Shiny guide"),
            ("/guides/eleons-morfur-guide/", "Morfur forms"),
            ("/eleons/freever/", "Freever"),
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
        ],
    )

    A["/guides/eleons-first-gym/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "First gym")],
        title="Eleons First Gym Guide: Dream Keeper Marin (Vinetune)",
        description="How to beat Eleons first gym — flower maze, hidden trainers, Marin’s Flora team, levels, and what to pack.",
        h1="First Gym: Dream Keeper Marin",
        sections=[
            ("Before you enter", """
<ul>
<li>Party around <strong>Lv.30–35</strong>.</li>
<li>Scoraptor / Fire coverage makes this gym dramatically easier; Cascub players should over-prepare.</li>
<li>Fill the bag with healing items and antidotes. <strong>Leaving the challenge resets it</strong> — you cannot pop out to the healing tree mid-run.</li>
<li>Bring Fire / Frost / Air / Toxic answers. Garden Cowl (craft) is reported to cut Flora damage ~20%.</li>
</ul>
"""),
            ("Flower maze flow", """
<p>Upstairs in the gym you cut / check flowers. Community guides describe about <strong>four fake flowers</strong> that spawn trainer fights before Marin. Clear them with HP to spare; then face the leader’s six Flora-leaning Eleons.</p>
<p>Winning unlocks vine cutting on routes — progress lock for exploration.</p>
"""),
            ("If you keep wiping", """
<ol>
<li>Rebattle Longtrail / Bloombright trainers (forfeit-on-last methods in the <a href="/guides/eleons-battles-guide/">battles &amp; EXP guide</a>).</li>
<li>Check green/red arrows mid-fight — trust the <a href="/type-chart/">type chart</a>.</li>
<li>Add a paralysis stick so Marin’s threats move less.</li>
</ol>
"""),
        ],
        related_links=[
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
            ("/guides/eleons-battles-guide/", "Battles &amp; EXP"),
            ("/type-chart/", "Type chart"),
            ("/starters/", "Starters"),
        ],
    )

    A["/guides/eleons-battles-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Battles")],
        title="Eleons Battles & EXP Farming Guide",
        description="Eleons battle tips — status, Speed, Attack vs Magic Attack, trainer EXP forfeit method, and Apex notes.",
        h1="Battles and EXP Farming",
        sections=[
            ("Read the fight UI", """
<figure class="shot-frame" style="margin:0 0 1rem"><img src="/images/shot-battle.jpg" width="1280" height="720" alt="Turn-based creature battle illustration" loading="lazy" /><figcaption>Green arrows = super effective. Red = resisted. Plan the turn; animations are slow even with speed settings up.</figcaption></figure>
<p>Use the move that scales with your <strong>higher</strong> Attack or Magic Attack when types are equal. Speed decides who acts first — early/mid game, going first wins more than raw Power.</p>
"""),
            ("Trainer EXP methods", """
<p>Fight the highest trainer you can clear. Two patterns players share:</p>
<ul>
<li><strong>Any trainer:</strong> KO all but the last Eleon → Forfeit → restart the route → repeat. You keep EXP from the KOs.</li>
<li><strong>Last-trainer bounce:</strong> Enter a high route, step back through the gate to the previous route’s end trainer, same forfeit trick — they stay available because you forfeited.</li>
</ul>
<p>Trainers beat wilds for mats and XP. Rebattles have cooldowns if you finish them cleanly.</p>
"""),
            ("Worthiness / stat rerolls", """
<p>To farm worthiness for rerolls, beat Eleons that are at least Lv.30 and not more than ~3 levels under yours. You can also hunt wilds with the A/S ranks you want and check stats from the button beside the name in combat before burning Plates.</p>
"""),
            ("Apex note", """
<p>Apex Brawlcicle is a launch poster fight — Fire types help. It also drops Plate Scraps for crafting. Bring heals; Apex packs hit harder than route trainers.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-first-gym/", "First gym"),
            ("/tier-list/", "Tier list"),
            ("/type-chart/", "Type chart"),
        ],
    )

    A["/guides/eleons-shiny-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Shiny")],
        title="Eleons Shiny Guide: Odds, Charms & Route Survival",
        description="Eleons shiny odds (~1/5500), charms, meals, friend boosts, Route Survival cards, and what to do when a shiny appears.",
        h1="Shiny Hunting",
        sections=[
            ("Base odds (launch reports)", """
<div class="table-wrap"><table><thead><tr><th>Context</th><th>~Odds</th></tr></thead><tbody>
<tr><td>Normal / Rare wild</td><td>1 in 5,500</td></tr>
<tr><td>Legendary / Mythical wild</td><td>1 in 1,000</td></tr>
<tr><td>Rare in Route Survival</td><td>1 in 275</td></tr>
<tr><td>Legendary in Survival</td><td>1 in 200</td></tr>
<tr><td>Mythical in Survival</td><td>1 in 120</td></tr>
</tbody></table></div>
<p>r/Eleons already has “is shiny hunting too hard?” threads — wild grass alone is the slow path. Survival + charms is the intended speedup.</p>
"""),
            ("Boosts that stack", """
<ul>
<li><strong>Gleaming Forest Charmlet</strong> — roughly +40–50% shiny chance in Everdant Wilds (craft / daily shop).</li>
<li><strong>Floral Prism Talisman</strong> — roughly +60–80% in the same region.</li>
<li><strong>Shiny Boost Burrito / Breakfast</strong> — 1.5× or 2× for an hour.</li>
<li><strong>Friends nearby</strong> — about +5% per friend up to +25% at five.</li>
<li><strong>Survival “Shiny Encounters” card</strong> — large stacking bonus (reports up to +200% at high rank).</li>
<li>Subscriptions (Eleons Plus / Roblox Plus) add smaller % — nice, not required.</li>
</ul>
<p>Ambush Eleons cannot be shiny; Alert Eleons cannot be caught — don’t pin a hunt on them.</p>
"""),
            ("When one appears", """
<ol>
<li>Do not nuke it. Hold Back or a resisted hit.</li>
<li>Sleep or Paralyze (avoid Poison/Burn chip).</li>
<li>Best Plate you own, first throw.</li>
</ol>
<p>Practice that order on commons so panic doesn’t waste the encounter.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-catching-guide/", "Catching guide"),
            ("/guides/eleons-morfur-guide/", "Morfur"),
            ("/discord/", "Discord"),
        ],
    )

    A["/guides/eleons-morfur-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Morfur")],
        title="Eleons Morfur Guide: All Evolution Stars & Best Forms",
        description="Morfur location, catch tips, level 38 evolution stars, and which form (Morblitz, Morthorn, Morsplit…) to craft first.",
        h1="Morfur Evolutions",
        sections=[
            ("Where and how to catch", """
<p>Wild in <strong>Bloombright Ruins</strong> (about Lv.14–16, up to ~3% in the best grass). Same odds day/night. Soften, Sleep, Advanced FloraPlate. Base catch is low (~60).</p>
<p>Pre-evo total base stats sit around 322; every star form jumps to ~530. Passive <em>Versatile</em> (match skill type) is lost on evolve — plan the form before you commit.</p>
"""),
            ("How evolution works", """
<ol>
<li>Raise Morfur to <strong>level 38</strong>.</li>
<li>Craft the matching <strong>evolution star</strong> at Crafting Bench level 2 (stars share a heavy mat recipe pattern: credits, Evo Star shell, bottled dreams, essences, pelts, dew, etc.).</li>
<li>Use the star. Permanent. Read the name twice.</li>
</ol>
<p>Empty <strong>Evo Star</strong> shells craft at bench 1 (cheap credits + Hard Pieces + Thick Pelts). Bottled dreams need elemental essences.</p>
"""),
            ("Which form first?", """
<ul>
<li><strong>Best overall (community):</strong> Morblitz (Ember Star) — strong attacking spread.</li>
<li><strong>Physical / speed:</strong> Morthorn (Foliage Star).</li>
<li><strong>Boss damage:</strong> Morsplit (Eclipse Star) — second-head damage reports.</li>
<li><strong>Bulk:</strong> Morquartz (physical) / Morswirl (special).</li>
</ul>
<p>Cover your starter’s holes: Scoraptor players often want Morfloat / Morthorn for Earth; Cascub players lean Morspark / Morblitz; Vinuki players often take Morblitz for Bug / Frost answers.</p>
"""),
        ],
        related_links=[
            ("/tier-list/", "Tier list"),
            ("/guides/eleons-catching-guide/", "Catching"),
            ("/eleons/", "All Eleons"),
        ],
    )

    A["/eleons/freever/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Freever")],
        title="Freever Eleons Guide: Evolution to Brawlcicle",
        description="Freever in Eleons — where to catch, Snow Star evolution, Brawlcicle tier placement, and Apex notes.",
        h1="Freever",
        sections=[
            ("Why it trends", """
<p><strong>Freever</strong> is the early catch almost every launch guide and Discord pin agrees on. It evolves into <strong>Brawlcicle</strong> (Frost / Martial), which sits in S-tier on most week-one lists and also appears as an Apex fight.</p>
"""),
            ("How to use it", """
<ul>
<li>Grab it on the early ice encounter after the Longtrail bridge stretch.</li>
<li>Craft / use a <strong>Snow Star</strong> when the evolution gate opens.</li>
<li>Train it as one of your 1–2 XP mains with the starter.</li>
<li>Fire coverage still matters — Apex Brawlcicle is a different problem than owning one.</li>
</ul>
<p>Pair with the <a href="/type-chart/">type chart</a> so you know what punches back.</p>
"""),
        ],
        related_links=[
            ("/tier-list/", "Tier list"),
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
            ("/guides/eleons-battles-guide/", "Battles &amp; EXP"),
        ],
    )

    A["/eleons/valograr/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Valograr")],
        title="Valograr Eleons: What We Know",
        description="Valograr trending search stub for Eleons — confirm typing and spawns in the live Pedia and Discord.",
        h1="Valograr",
        sections=[
            ("Trending name", """
<p><strong>Valograr</strong> spiked with other Eleons queries. Beta week data is still sorting which names are fully playable. This stub exists so the search lands on useful next steps.</p>
"""),
            ("Checklist", """
<div class="table-wrap"><table><thead><tr><th>Field</th><th>Status</th></tr></thead><tbody>
<tr><td>Name</td><td>Valograr (Trends / community)</td></tr>
<tr><td>Types / spawn</td><td>Verify in-game Pedia</td></tr>
<tr><td>Evolution</td><td>TBD</td></tr>
</tbody></table></div>
<p>Ask in <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a> or official Discord once you have a screenshot from the live client.</p>
"""),
        ],
        related_links=[
            ("/eleons/", "All Eleons"),
            ("/community/", "Community"),
            ("/tier-list/", "Tier list"),
        ],
    )

    A["/guides/eleons-early-access/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Early Access")],
        title="Eleons Early Access vs Public Beta",
        description="Eleons Early Access Dec 20 vs public Beta Dec 22 at 4 PM EST — what changed and what stayed locked.",
        h1="Eleons Early Access",
        sections=[
            ("Timeline", """
<ul>
<li><strong>Dec 20, 2026 · 4:00 PM EST</strong> — Early Access.</li>
<li><strong>Dec 22, 2026 · 4:00 PM EST</strong> — everyone in.</li>
</ul>
<p>Timezone table: <a href="/release/">release page</a>.</p>
"""),
            ("Launch feel", """
<p>Public notes: faster battles, certain escapes, healing trees, Petal Egg odds tweaks. Reddit launch-week threads still argue difficulty and animation length — settings speed helps; the catch curve is intentional for many Keepers.</p>
"""),
            ("Scam history reminder", """
<p>Months before launch, <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a> warned about fake Roblox experiences selling skip-queue passes. Play only via the official Roblox page linked from Discord / this wiki’s <a href="/community/">community</a> list.</p>
"""),
        ],
        related_links=[
            ("/release/", "Release date"),
            ("/updates/", "Updates"),
            ("/community/", "Community"),
        ],
    )

    A["/guides/eleons-free-rewards/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Free rewards")],
        title="Eleons Free Rewards: Petal Coins, Chests & Shop Freebies",
        description="How to earn free Petal Coins and items in Eleons without codes — daily quests, route chests, Mega Chest, healing trees.",
        h1="Free Rewards Without Codes",
        sections=[
            ("Why this page exists", """
<p>There are still <strong>no confirmed promo codes</strong> (<a href="/codes/">codes page</a>). Launch guides agree you can still farm a lot of free currency and mats every session.</p>
"""),
            ("Petal Coins from quests", """
<p>Clear <strong>daily and weekly quests</strong> first. Community write-ups put the launch ceiling around <strong>~76 Petal Coins per day</strong> across both sets (your own total can be lower). Spend them on Fallen Petal / Petal Egg event rewards when the shop shows them.</p>
<p>Some quests send you into <strong>Route Survival</strong> (unlocks after Lush Longtrail). Survival gives no EXP, fleeing costs HP, and the third flee ends the run — bring potions and a full leveled party.</p>
"""),
            ("Chests and trees", """
<ul>
<li><strong>Route chests</strong> — refill about every 10 minutes.</li>
<li><strong>Mega Chest</strong> — Bloombright Ruins near the waterfall; about every 20 minutes.</li>
<li><strong>Healing trees</strong> — full party heal, about every 10 minutes per route.</li>
<li><strong>Special Shop → Free rewards</strong> row — check whenever you visit the hub.</li>
</ul>
"""),
            ("Early Access mail", """
<p>EA Keepers reported a one-time thank-you mail (example contents from guides: Petal Coins, Heal Potions, FloraPlates / Advanced FloraPlates). Public Beta players should not expect the same mail.</p>
"""),
        ],
        related_links=[
            ("/codes/", "Codes"),
            ("/eleons/petulip/", "Petulip"),
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
        ],
    )

    A["/eleons/leaftid/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Leaftid")],
        title="Leaftid Eleons Guide: Orchardgami Line",
        description="Leaftid in Eleons — common Bug/Flora catch, evolution levels, and why guides recommend training it early.",
        h1="Leaftid",
        sections=[
            ("Why catch it", """
<p><strong>Leaftid</strong> is the “everywhere” early common. It evolves toward the <strong>Orchugami / Orchardgami</strong> line (Bug / Flora) and shows up constantly in week-one tier chatter as a safe XP sink that still finishes strong.</p>
"""),
            ("Play notes", """
<ul>
<li>Evolve around Lv.14 for the mid form (check in-game for exact gates).</li>
<li>Pairs well with a Fire starter for coverage holes.</li>
<li>Don’t burn Ultimate Plates on it — Hexa / FloraPlate is enough when HP is low.</li>
</ul>
"""),
        ],
        related_links=[
            ("/tier-list/", "Tier list"),
            ("/eleons/freever/", "Freever"),
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
        ],
    )

    A["/eleons/morfur/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Morfur")],
        title="Morfur Eleons: Location & Evolution Overview",
        description="Morfur in Eleons — Bloombright Ruins spawn, catch tips, and link to the full 16-form star guide.",
        h1="Morfur",
        sections=[
            ("Snapshot", """
<p>Rare wild in <strong>Bloombright Ruins</strong> (~Lv.14–16, up to ~3%). Low catch rate — Sleep + Advanced FloraPlate. Evolves at <strong>Lv.38</strong> with crafted stars into ~16 forms.</p>
<p>Full comparison (Morblitz, Morthorn, Morsplit…): <a href="/guides/eleons-morfur-guide/">Morfur evolution guide</a>.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-morfur-guide/", "Full Morfur guide"),
            ("/guides/eleons-catching-guide/", "Catching"),
            ("/tier-list/", "Tier list"),
        ],
    )

    A["/eleons/scoraptor/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Scoraptor")],
        title="Scoraptor Eleons: Fire Starter Line",
        description="Scoraptor starter guide — why it wins the first gym, evolution to Scorvern, and early coverage tips.",
        h1="Scoraptor",
        sections=[
            ("Role", """
<p>Fire starter. Best pick for <strong>Dream Keeper Marin</strong> (Flora gym). Line: Scoraptor → Scovello (~Lv.16) → <strong>Scorvern</strong> (Fire / Electric), a frequent S-tier final.</p>
"""),
            ("Coverage hole", """
<p>Struggles into Water / Earth early — grab Flora or Electric wilds (Leaftid, Globorite/Zapfee) so you are not soft-locked on the next wall.</p>
"""),
        ],
        related_links=[
            ("/starters/", "All starters"),
            ("/guides/eleons-first-gym/", "First gym"),
            ("/tier-list/", "Tier list"),
        ],
    )

    A["/eleons/cascub/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Cascub")],
        title="Cascub Eleons: Water Starter to Excalibear",
        description="Cascub Water starter — bulk, Samurain, Excalibear final, and why the first gym is harder.",
        h1="Cascub",
        sections=[
            ("Role", """
<p>Water starter with a knight final: Cascub → Samurain (~Lv.16) → <strong>Excalibear</strong> (Water / Metal). Bulkier than Scoraptor, but Marin’s Flora gym is an uphill fight — overlevel and pack Fire / Bug answers.</p>
"""),
        ],
        related_links=[
            ("/starters/", "Starters"),
            ("/guides/eleons-first-gym/", "First gym"),
            ("/tier-list/", "Tier list"),
        ],
    )

    A["/eleons/vinuki/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Vinuki")],
        title="Vinuki Eleons: Flora Starter to Floruxie",
        description="Vinuki Flora starter — Tynooki and Floruxie line, early weaknesses, and sustain notes.",
        h1="Vinuki",
        sections=[
            ("Role", """
<p>Flora starter (leaf-eared tanuki). Path toward <strong>Floruxie</strong> (Flora / Psychic). Tankier sustain fantasy, but early Bug / Flora matchups hurt — bring a Fire friend before the gym.</p>
"""),
        ],
        related_links=[
            ("/starters/", "Starters"),
            ("/eleons/scoraptor/", "Scoraptor"),
            ("/type-chart/", "Type chart"),
        ],
    )

    A["/eleons/petulip/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Petulip")],
        title="Petulip Eleons: Mythical Petal Egg Line",
        description="Petulip Mythical in Eleons — Fallen Petal event, Petal Coins, and Liligard final notes.",
        h1="Petulip",
        sections=[
            ("Event Mythical", """
<p><strong>Petulip</strong> is the Flora Mythical tied to the <strong>Fallen Petal / Petal Egg</strong> launch event. Guides point Petal Coins from daily quests at eggs that can hatch Petulip — then the line continues toward <strong>Liligard</strong> (Flora / Metal), an S-tier name on many lists.</p>
<p>Farm coins without codes: <a href="/guides/eleons-free-rewards/">free rewards guide</a>.</p>
"""),
        ],
        related_links=[
            ("/guides/eleons-free-rewards/", "Free rewards"),
            ("/codes/", "Codes"),
            ("/tier-list/", "Tier list"),
        ],
    )

    return A
