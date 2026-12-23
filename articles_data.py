"""Guide copy for Eleons Wiki — original wording, Beta-era facts."""

HUB_INTROS = {
    "guides": """
<p>Eleons is a turn-based creature collector on Roblox. You pick a starter, throw Plates at wild Eleons, clear the first gym in Vinetune Town, and climb from there with co-op friends.</p>
<p>If you just landed from a Google search, start with the beginner route, then the tier list and type chart. Those three pages answer most of the “what do I do / what should I catch” questions.</p>
""",
    "pedia": """
<p>The in-game Pedia has about 139 slots. Not every name is fully documented on day one of Beta, so this list prioritizes starters, early catches people search for (Freever, Leaftid), and the Legendary / Mythical names that keep showing up in Discord.</p>
<p>Types can stack (up to three). When something is still fuzzy in Beta, we mark it clearly instead of inventing stats.</p>
""",
}


def articles():
    A = {}

    A["/guides/eleons-beginner-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Beginner guide")],
        title="Eleons Beginner Guide: First Hours on Roblox",
        description="What to do first in Eleons Beta — pick a starter, catch Freever and Leaftid, beat the first gym, and use the type chart.",
        h1="Eleons Beginner Guide",
        sections=[
            ("What kind of game this is", """
<p><strong>Eleons</strong> (formerly <em>Eleon Adventures</em>) is a creature-catching, turn-based RPG by Eleon Co. on Roblox. Beta opened to everyone on <strong>December 22, 2026 at 4:00 PM EST</strong>.</p>
<p>Loop in one line: pick a starter → catch wild Eleons with Plates → battle trainers / Apex fights → fill the Pedia → optionally climb PvP. Up to three players can co-op story and hunting.</p>
"""),
            ("Pick a starter", """
<p>Three options:</p>
<ul>
<li><strong>Scoraptor</strong> (Fire) — easiest first gym, because Dream Keeper Marin leans Flora.</li>
<li><strong>Cascub</strong> (Water) — bulkier; line ends at Excalibear (Water / Metal).</li>
<li><strong>Vinuki</strong> (Flora) — sneaky tanuki line toward Floruxie.</li>
</ul>
<p>New Keepers who just want a smooth first gym usually take Scoraptor. Details on the <a href="/starters/">starters page</a>.</p>
"""),
            ("Early catches that matter", """
<p>Most launch guides agree on two commons:</p>
<ol>
<li><a href="/eleons/freever/"><strong>Freever</strong></a> → <strong>Brawlcicle</strong> (Frost / Martial) — early power spike.</li>
<li><strong>Leaftid</strong> → Orchugami / Orchardgami line — everywhere, solid Bug / Flora coverage.</li>
</ol>
<p>Then open the <a href="/tier-list/">tier list</a> before you dump every Plate into random shiny hunts.</p>
"""),
            ("First gym checkpoint", """
<p>First gym sits in <strong>Vinetune Town</strong>. Leader: <strong>Dream Keeper Marin</strong>, mostly Flora. Bring Fire / Bug / Air / Toxic answers and check the <a href="/type-chart/">type chart</a> before you spam the same move.</p>
"""),
            ("What is still off in Beta", """
<p>Trading was off in Early Access and launch notes did not flip it on. Breeding, nicknames, fishing, and mining were also called out as not ready. Co-op, PvP, and Route Survival do work. Codes: none confirmed yet — see <a href="/codes/">codes</a>.</p>
"""),
        ],
        related_links=[
            ("/starters/", "Starter guide"),
            ("/tier-list/", "Tier list"),
            ("/type-chart/", "Type chart"),
            ("/release/", "Release date &amp; 4 PM EST"),
        ],
    )

    A["/guides/eleons-catching-guide/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Catching")],
        title="How to Catch Eleons: Plates and Odds",
        description="How catching works in Eleons — lower HP, throw Plates, read catch chance, and what to farm early.",
        h1="Catching Eleons",
        sections=[
            ("The throw", """
<p>Weaken a wild Eleon, then throw a <strong>Plate</strong>. The UI shows catch chance before you commit — use that number, not vibes.</p>
<p>Better Plates cost more (craft / shop / Robux bundles). You can reach every area and Eleon without paying; paid stuff speeds cosmetics, eggs, and convenience.</p>
"""),
            ("Early Plate economy", """
<p>Don’t burn premium Plates on commons you will see again on Lush Longtrail. Save better Plates for rares, branching lines (Morfur forms), and anything Mythical / Legendary once you know the route.</p>
"""),
            ("Shiny note", """
<p>Community figure for shiny odds sits around <strong>1 in 5,500</strong> without boosts. Route Survival boost cards and event eggs can push that down — check Discord <code>#update-log</code> when numbers move.</p>
"""),
        ],
        related_links=[
            ("/eleons/", "All Eleons"),
            ("/eleons/freever/", "Freever"),
            ("/guides/eleons-beginner-guide/", "Beginner guide"),
        ],
    )

    A["/eleons/freever/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Freever")],
        title="Freever Eleons Guide: Evolution to Brawlcicle",
        description="Freever in Eleons Roblox — types, why guides recommend it early, and the Brawlcicle evolution line.",
        h1="Freever",
        sections=[
            ("Why everyone searches Freever", """
<p><strong>Freever</strong> is one of the first “actually good” wild catches in Beta. It evolves into <strong>Brawlcicle</strong> (Frost / Martial), which shows up in almost every early <a href="/tier-list/">tier list</a> in S-tier territory.</p>
<p>If Google Trends dumped you here: yes, it’s worth hunting before you over-invest in a mid starter evolution.</p>
"""),
            ("Typing snapshot", """
<p><span class="type-pill type-frost">Frost</span> <span class="type-pill type-martial">Martial</span> on the final form. That combo hits a lot of early Flora / Dark / Metal problems and survives gym pressure better than a pure basic attacker.</p>
"""),
            ("How to use it", """
<p>Catch Freever early, evolve when the level gate allows, then build a team that covers what Brawlcicle hates (check resistances on the <a href="/type-chart/">type chart</a>). Pair with a Fire starter or Electric coverage so you are not stuck into a hard counter.</p>
"""),
        ],
        related_links=[
            ("/tier-list/", "Tier list"),
            ("/type-chart/", "Type chart"),
            ("/eleons/", "All Eleons list"),
        ],
    )

    A["/eleons/valograr/"] = dict(
        nav="/eleons/",
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons"), ("#", "Valograr")],
        title="Valograr Eleons: What We Know",
        description="Valograr is trending with Eleons searches — what the name refers to and how we’ll update this page as Beta data lands.",
        h1="Valograr",
        sections=[
            ("Trending name", """
<p><strong>Valograr</strong> spiked alongside other Eleons queries (tier list, type chart, Discord). In early Beta, community lists are still sorting which names are fully playable vs trailer / datamine leftovers.</p>
<p>This page is a stub so the search lands somewhere useful. When spawn location, typing, and evolution are confirmed in-game, they go in the table below.</p>
"""),
            ("Confirmed so far", """
<div class="table-wrap"><table><thead><tr><th>Field</th><th>Status</th></tr></thead><tbody>
<tr><td>Name</td><td>Valograr (community / Trends)</td></tr>
<tr><td>Types</td><td>TBD — verify in Pedia</td></tr>
<tr><td>Rarity / spawn</td><td>TBD</td></tr>
<tr><td>Evolution</td><td>TBD</td></tr>
</tbody></table></div>
<p>Cross-check the live game and official Discord before you spend Plates hunting a name that might still be incomplete in Beta.</p>
"""),
        ],
        related_links=[
            ("/eleons/", "All Eleons"),
            ("/discord/", "Discord"),
            ("/tier-list/", "Tier list"),
        ],
    )

    A["/guides/eleons-early-access/"] = dict(
        nav="/guides/",
        crumbs=[("/", "Home"), ("/guides/", "Guides"), ("#", "Early Access")],
        title="Eleons Early Access vs Full Beta",
        description="Eleons Early Access opened Dec 20, 2026; public Beta followed Dec 22 at 4 PM EST. What changed and what is still locked.",
        h1="Eleons Early Access",
        sections=[
            ("Timeline", """
<ul>
<li><strong>Dec 20, 2026 · 4:00 PM EST</strong> — Early Access for selected players.</li>
<li><strong>Dec 22, 2026 · 4:00 PM EST</strong> — Beta open to everyone on Roblox.</li>
</ul>
<p>Both times match the “4pm est” spike in Google Trends. Full timezone table sits on the <a href="/release/">release page</a>.</p>
"""),
            ("Launch patch feel", """
<p>Public notes called out faster battles, certain escapes, healing trees, and Petal Egg odds changes. Expect more balance swings — the game is explicitly in Beta.</p>
"""),
            ("Still locked / unfinished", """
<p>Trading building exists in the lobby but was off in Early Access. Don’t buy accounts or “trade middleman” services. Official chat is <a href="/discord/">discord.gg/eleons</a>.</p>
"""),
        ],
        related_links=[
            ("/release/", "Release date"),
            ("/updates/", "Updates"),
            ("/codes/", "Codes"),
        ],
    )

    return A
