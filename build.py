#!/usr/bin/env python3
"""Generate static Eleons wiki pages for eleons-wiki.online."""

from __future__ import annotations

from html import escape
from pathlib import Path

from articles_data import HUB_INTROS, articles as load_articles

ROOT = Path(__file__).resolve().parent
SITE = "https://eleons-wiki.online"
BRAND = "Eleons Wiki"
BRAND_SHORT = "Eleons Wiki"
UPDATED = "2026-12-23"
ROBLOX_GAME = "https://www.roblox.com/games/135338626509366/Eleons"
DISCORD = "https://discord.gg/eleons"

NAV = [
    ("/eleons/", "All Eleons"),
    ("/tier-list/", "Tier List"),
    ("/type-chart/", "Type Chart"),
    ("/starters/", "Starters"),
    ("/guides/", "Guides"),
    ("/discord/", "Discord"),
    ("/release/", "Release"),
]

TYPES_17 = [
    "Basic", "Flora", "Water", "Fire", "Electric", "Earth", "Dark", "Frost",
    "Metal", "Air", "Martial", "Psychic", "Soul", "Bug", "Toxic", "Fairy", "Mystic",
]

# Compact matchup notes for common attack → defense (2=super, 0.5=resist, 0=immune). Incomplete Beta chart.
# Rows = attack type index, cols = defense type index. Default 1.0 omitted.
MATCHUPS = {
    # Fire
    ("Fire", "Flora"): 2, ("Fire", "Frost"): 2, ("Fire", "Bug"): 2, ("Fire", "Metal"): 2,
    ("Fire", "Water"): 0.5, ("Fire", "Fire"): 0.5, ("Fire", "Earth"): 0.5,
    # Water
    ("Water", "Fire"): 2, ("Water", "Earth"): 2, ("Water", "Metal"): 0.5,
    ("Water", "Water"): 0.5, ("Water", "Flora"): 0.5,
    # Flora
    ("Flora", "Water"): 2, ("Flora", "Earth"): 2, ("Flora", "Fire"): 0.5,
    ("Flora", "Flora"): 0.5, ("Flora", "Bug"): 0.5, ("Flora", "Metal"): 0.5, ("Flora", "Air"): 0.5,
    # Electric
    ("Electric", "Water"): 2, ("Electric", "Air"): 2, ("Electric", "Earth"): 0,
    ("Electric", "Electric"): 0.5, ("Electric", "Flora"): 0.5,
    # Frost
    ("Frost", "Flora"): 2, ("Frost", "Earth"): 2, ("Frost", "Air"): 2, ("Frost", "Fire"): 0.5,
    ("Frost", "Water"): 0.5, ("Frost", "Metal"): 0.5,
    # Earth
    ("Earth", "Fire"): 2, ("Earth", "Electric"): 2, ("Earth", "Metal"): 2, ("Earth", "Air"): 0,
    ("Earth", "Flora"): 0.5, ("Earth", "Bug"): 0.5,
    # Martial
    ("Martial", "Basic"): 2, ("Martial", "Frost"): 2, ("Martial", "Metal"): 2,
    ("Martial", "Air"): 0.5, ("Martial", "Psychic"): 0.5, ("Martial", "Fairy"): 0.5, ("Martial", "Bug"): 0.5,
    # Bug
    ("Bug", "Flora"): 2, ("Bug", "Psychic"): 2, ("Bug", "Dark"): 2,
    ("Bug", "Fire"): 0.5, ("Bug", "Martial"): 0.5, ("Bug", "Metal"): 0.5, ("Bug", "Fairy"): 0.5,
    # Metal
    ("Metal", "Frost"): 2, ("Metal", "Fairy"): 2, ("Metal", "Fire"): 0.5, ("Metal", "Water"): 0.5,
    ("Metal", "Electric"): 0.5, ("Metal", "Metal"): 0.5,
    # Fairy
    ("Fairy", "Martial"): 2, ("Fairy", "Dark"): 2, ("Fairy", "Mystic"): 0.5, ("Fairy", "Metal"): 0.5, ("Fairy", "Fire"): 0.5,
    # Dark
    ("Dark", "Psychic"): 2, ("Dark", "Soul"): 2, ("Dark", "Martial"): 0.5, ("Dark", "Dark"): 0.5, ("Dark", "Fairy"): 0.5,
    # Air
    ("Air", "Flora"): 2, ("Air", "Bug"): 2, ("Air", "Martial"): 2, ("Air", "Electric"): 0.5, ("Air", "Metal"): 0.5,
    # Psychic
    ("Psychic", "Martial"): 2, ("Psychic", "Toxic"): 2, ("Psychic", "Dark"): 0, ("Psychic", "Metal"): 0.5, ("Psychic", "Psychic"): 0.5,
    # Soul
    ("Soul", "Psychic"): 2, ("Soul", "Soul"): 2, ("Soul", "Dark"): 0.5,
    # Toxic
    ("Toxic", "Flora"): 2, ("Toxic", "Fairy"): 2, ("Toxic", "Earth"): 0.5, ("Toxic", "Metal"): 0, ("Toxic", "Toxic"): 0.5,
    # Mystic (community chart: strong vs Fire/Water/Fairy/self; weak to Flora/Metal/Toxic/self)
    ("Mystic", "Fire"): 2, ("Mystic", "Water"): 2, ("Mystic", "Fairy"): 2, ("Mystic", "Mystic"): 2,
    ("Mystic", "Flora"): 0.5, ("Mystic", "Metal"): 0.5, ("Mystic", "Toxic"): 0.5,
    # Basic
    ("Basic", "Metal"): 0.5, ("Basic", "Soul"): 0,
}

ELEONS_SEED = [
    ("Scoraptor", "Fire", "Starter", "Chosen at start → Scovello → Scorvern"),
    ("Cascub", "Water", "Starter", "Chosen at start → Samurain → Excalibear"),
    ("Vinuki", "Flora", "Starter", "Chosen at start → Tynooki → Floruxie"),
    ("Freever", "Frost / Martial", "Common", "Early catch → Brawlcicle"),
    ("Leaftid", "Bug / Flora", "Common", "Common wild → Orchugami line"),
    ("Kindernal", "Fire / Air", "Common", "Line → Flitchili → Quinferno"),
    ("Decompear", "Flora / Toxic", "Rare", "Lush Longtrail → Pestipith"),
    ("Globorite", "Electric / Earth", "Common", "→ Magnatlas"),
    ("Morfur", "Varies", "Rare", "Many star / stone branch forms"),
    ("Petulip", "Flora", "Mythical", "Petal Egg / event line"),
    ("Liligard", "Flora / Metal", "Mythical", "Petulip line final"),
    ("Serrukey", "Metal / Martial", "Mythical", "High-end hunt"),
    ("Puppetear", "Soul", "Mythical", "Secret quest → Jestear path"),
    ("Swordvereign", "Earth / Metal", "Legendary", "Legendary hunt"),
    ("Brawlcicle", "Frost / Martial", "Apex / evolved", "Freever final / Apex fights"),
    ("Excalibear", "Water / Metal", "Rare", "Cascub final form"),
    ("Scorvern", "Fire / Electric", "Rare", "Scoraptor final form"),
    ("Floruxie", "Flora / Psychic", "Rare", "Vinuki final form"),
]


def abs_url(path: str) -> str:
    if path == "/":
        return SITE + "/"
    return SITE + path.rstrip("/") + "/"


def nav_html(active: str | None) -> tuple[str, str]:
    desk = []
    mob = []
    for href, label in NAV:
        cur = ' aria-current="page"' if active == href else ""
        desk.append(f'<a href="{href}"{cur}>{escape(label)}</a>')
        mob.append(f'<a href="{href}"{cur}>{escape(label)}</a>')
    return (
        f'<nav class="nav-desktop" aria-label="Primary">{"".join(desk)}</nav>'
        f'<button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav">Menu</button>'
        f'<div class="header-right" aria-hidden="true"></div>'
    ), f'<nav id="mobile-nav" class="nav-mobile" data-nav-mobile aria-label="Mobile">{"".join(mob)}</nav>'


def breadcrumbs(items: list[tuple[str, str]]) -> str:
    parts = ['<nav class="breadcrumbs" aria-label="Breadcrumb">']
    for i, (href, label) in enumerate(items):
        if i:
            parts.append("<span>/</span>")
        if i == len(items) - 1:
            parts.append(f"<span>{escape(label)}</span>")
        else:
            parts.append(f'<a href="{href}">{escape(label)}</a>')
    parts.append("</nav>")
    return "".join(parts)


def ad(kind: str = "leader") -> str:
    return f'<aside class="ad-slot {kind}" aria-hidden="true">Advertisement</aside>'


def related(links: list[tuple[str, str]]) -> str:
    items = "".join(
        f'<a class="card" href="{href}"><h3>{title}</h3><p class="meta">Continue reading</p></a>'
        for href, title in links
    )
    return f'<section class="section"><h2>Related guides</h2><div class="grid grid-2">{items}</div></section>'


def page(
    *,
    path: str,
    title: str,
    description: str,
    active_nav: str | None,
    body: str,
    crumbs: list[tuple[str, str]] | None = None,
    json_ld: str | None = None,
) -> str:
    desk, mob = nav_html(active_nav)
    crumb = breadcrumbs(crumbs) if crumbs else ""
    ld = f'<script type="application/ld+json">{json_ld}</script>' if json_ld else ""
    canonical = abs_url(path)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#1B4D3E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{escape(BRAND)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}/images/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(description)}">
<meta name="twitter:image" content="{SITE}/images/hero.jpg">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=Figtree:wght@400;550;650;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
{ld}
</head>
<body>
<a class="skip" href="#main-content">Skip to main content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="{escape(BRAND)}">
      <img class="brand-mark" src="/favicon.svg" width="36" height="36" alt="" />
      <span class="brand-name">{escape(BRAND_SHORT)}</span>
    </a>
    {desk}
  </div>
  {mob}
</header>
<main id="main-content" class="wrap">
{crumb}
{body}
</main>
<footer class="site-footer">
  <div class="footer-inner">
    <nav class="footer-nav" aria-label="Footer">
      <a href="/eleons/">All Eleons</a>
      <a href="/tier-list/">Tier List</a>
      <a href="/type-chart/">Type Chart</a>
      <a href="/starters/">Starters</a>
      <a href="/guides/">Guides</a>
      <a href="/discord/">Discord</a>
      <a href="/release/">Release</a>
      <a href="/codes/">Codes</a>
      <a href="/about/">About</a>
      <a href="/privacy-policy/">Privacy</a>
      <a href="/terms-of-service/">Terms</a>
      <a href="/copyright/">Copyright</a>
    </nav>
    <p class="disclaimer">{escape(BRAND)} is an unofficial fan resource for the Roblox experience Eleons (formerly Eleon Adventures). Not affiliated with Eleon Co., Roblox Corporation, or any rights holder. Beta details change — verify in-game and on the official Discord.</p>
    <p>© 2026 {escape(BRAND)}. See <a href="/copyright/">Copyright</a>.</p>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def home() -> str:
    body = f"""
<section class="hero">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="Sunlit meadow adventure scene for Eleons Wiki" fetchpriority="high" />
  <div class="hero-copy">
    <div class="eyebrow">Roblox · Creature collector · Unofficial wiki</div>
    <h1>Eleons Wiki</h1>
    <p class="lede">All Eleons, tier list, type chart, starters, Discord, and the Dec 22 Beta launch at <strong>4:00 PM EST</strong> — built for the searches people are actually typing.</p>
    <div class="stats">
      <span class="chip">Beta live</span>
      <span class="chip">139 Pedia slots</span>
      <span class="chip">17 types</span>
      <span class="chip">Updated {UPDATED}</span>
    </div>
  </div>
</section>
{ad()}
<section class="section">
  <div class="section-head"><h2>Jump to a hot page</h2><a href="/guides/">All guides →</a></div>
  <div class="grid grid-3 hub-list">
    <a class="card" href="/eleons/"><h3>All Eleons</h3><p>Starters, Freever, Mythicals, and the names showing up in Trends.</p><p class="meta">eleons wiki · all eleons</p></a>
    <a class="card" href="/tier-list/"><h3>Tier list</h3><p>Early and late picks — Brawlcicle, Scorvern, Pestipith, and more.</p><p class="meta">eleons tier list</p></a>
    <a class="card" href="/type-chart/"><h3>Type chart</h3><p>All 17 types with a quick matchup matrix for Beta battles.</p><p class="meta">eleons type chart</p></a>
    <a class="card" href="/release/"><h3>Release &amp; 4 PM EST</h3><p>Early Access Dec 20, public Beta Dec 22 — times by zone.</p><p class="meta">release date · 4pm est</p></a>
    <a class="card" href="/discord/"><h3>Discord</h3><p>Official invite, what channels matter, scam warnings.</p><p class="meta">eleons discord</p></a>
    <a class="card" href="/eleons/freever/"><h3>Freever</h3><p>Why this early catch keeps trending and how it becomes Brawlcicle.</p><p class="meta">freever</p></a>
  </div>
</section>
<section class="section">
  <h2>The three starters</h2>
  <div class="starter-grid">
    <div class="starter-card">
      <h3>Scoraptor</h3>
      <div class="type-row"><span class="type-pill type-fire">Fire</span></div>
      <p>Easiest first gym. Evolves toward Scorvern (Fire / Electric).</p>
    </div>
    <div class="starter-card">
      <h3>Cascub</h3>
      <div class="type-row"><span class="type-pill type-water">Water</span></div>
      <p>Sturdy line into Excalibear (Water / Metal).</p>
    </div>
    <div class="starter-card">
      <h3>Vinuki</h3>
      <div class="type-row"><span class="type-pill type-flora">Flora</span></div>
      <p>Leaf-eared tanuki path toward Floruxie.</p>
    </div>
  </div>
  <p style="margin-top:1rem"><a class="btn btn-primary" href="/starters/">Full starter guide</a>
  <a class="btn" href="{ROBLOX_GAME}" rel="noopener noreferrer" target="_blank">Play on Roblox</a></p>
</section>
<section class="section">
  <h2>What is Eleons?</h2>
  <p>Eleons is Eleon Co.’s turn-based creature RPG on Roblox (same project formerly called Eleon Adventures). Catch Eleons with Plates, fill a ~139-entry Pedia, clear gyms, run Apex fights, and party up with up to two friends.</p>
  <div class="grid grid-3" style="margin-top:1rem">
    <div class="panel"><h3>Platform</h3><p>Roblox · PC, mobile, console</p></div>
    <div class="panel"><h3>Mode</h3><p>Story, co-op, PvP, Route Survival</p></div>
    <div class="panel"><h3>Status</h3><p>Public Beta since Dec 22, 2026</p></div>
  </div>
</section>
{ad("rect")}
<section class="section faq">
  <h2>FAQ</h2>
  <details open>
    <summary>Is Eleons out yet?</summary>
    <p>Yes — public Beta since Tuesday, Dec 22, 2026 at 4:00 PM EST. <a href="/release/">Release times</a></p>
  </details>
  <details>
    <summary>Where is the official Discord?</summary>
    <p><a href="{DISCORD}" rel="noopener noreferrer" target="_blank">discord.gg/eleons</a> — details on our <a href="/discord/">Discord page</a>.</p>
  </details>
  <details>
    <summary>What are the best Eleons early?</summary>
    <p>Freever → Brawlcicle and Leaftid’s line show up constantly. Full ranking on the <a href="/tier-list/">tier list</a>.</p>
  </details>
  <details>
    <summary>Is this the same as Eleon Adventures?</summary>
    <p>Yes. Same studio and game; the name shortened to Eleons after the 2026 rebuild.</p>
  </details>
</section>
<div class="cta-band">
  <div>
    <h2>Need the type chart mid-fight?</h2>
    <p>Seventeen types stack. Keep the matrix open on a second tab.</p>
  </div>
  <a class="btn btn-sun" href="/type-chart/">Open type chart</a>
</div>
"""
    ld = (
        '{"@context":"https://schema.org","@type":"WebSite","name":"%s","url":"%s/",'
        '"potentialAction":{"@type":"SearchAction","target":"%s/?q={search_term_string}","query-input":"required name=search_term_string"}}'
        % (BRAND, SITE, SITE)
    )
    return page(
        path="/",
        title="Eleons Wiki: All Eleons, Tier List & Type Chart (Roblox)",
        description="Unofficial Eleons Roblox wiki — all Eleons, tier list, type chart, starters, Discord, Freever, and Dec 22 Beta release at 4 PM EST.",
        active_nav=None,
        body=body,
        json_ld=ld,
    )


def eleons_hub() -> str:
    rows = []
    for name, types, rarity, note in ELEONS_SEED:
        link = f'<a href="/eleons/freever/">{escape(name)}</a>' if name == "Freever" else escape(name)
        if name == "Valograr":
            link = f'<a href="/eleons/valograr/">{escape(name)}</a>'
        rows.append(
            f"<tr><td>{link}</td><td>{escape(types)}</td><td>{escape(rarity)}</td><td>{escape(note)}</td></tr>"
        )
    # ensure Valograr row exists for Trends
    rows.append(
        '<tr><td><a href="/eleons/valograr/">Valograr</a></td><td>TBD</td><td>Trending</td><td>Stub — confirm in live Pedia</td></tr>'
    )
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <p class="updated" style="color:rgba(243,250,246,.75)">Updated {UPDATED}</p>
    <h1>All Eleons</h1>
    <p class="lede">Searchable seed list for the Beta Pedia — starters, Freever, Mythicals, and other names people are hunting right now.</p>
  </div>
</section>
{ad()}
<section class="section">
  <div class="quick"><strong>Tip:</strong> In-game Pedia shows ~139 slots. This table is a wiki seed, not a datamine dump. Cross-check types in battle.</div>
  <div class="table-wrap"><table><thead><tr><th>Eleon</th><th>Types</th><th>Rarity</th><th>Notes</th></tr></thead><tbody>
  {''.join(rows)}
  </tbody></table></div>
</section>
<section class="section">
  <h2>Featured pages</h2>
  <div class="grid grid-2">
    <a class="card" href="/eleons/freever/"><h3>Freever</h3><p>Early S-tier path into Brawlcicle.</p><p class="meta">Hot search</p></a>
    <a class="card" href="/eleons/valograr/"><h3>Valograr</h3><p>Trends stub — filled as Beta confirms data.</p><p class="meta">Trending</p></a>
  </div>
</section>
{related([("/tier-list/", "Tier list"), ("/type-chart/", "Type chart"), ("/starters/", "Starters")])}
"""
    return page(
        path="/eleons/",
        title="All Eleons List: Pedia Names, Types & Evolutions",
        description="List of Eleons in the Roblox Beta — starters, Freever, Mythicals, Legendaries, and trending names like Valograr.",
        active_nav="/eleons/",
        body=body,
        crumbs=[("/", "Home"), ("/eleons/", "All Eleons")],
    )


def tier_list_page() -> str:
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <p class="updated" style="color:rgba(243,250,246,.75)">Updated {UPDATED}</p>
    <h1>Eleons Tier List</h1>
    <p class="lede">Best Eleons for early Beta progression, gyms, and Apex — aggregated from launch-week community lists. Expect reshuffles.</p>
  </div>
</section>
{ad()}
<section class="section">
  <div class="quick"><strong>Disclaimer:</strong> Base stats and full movepools are still incomplete in public guides. Treat S-tier as “strong consensus,” not gospel.</div>
  <div class="tier">
    <div class="tier-row"><div class="tier-label tier-s">S</div><div class="tier-body">
      <span class="tag">Brawlcicle</span><span class="tag">Scorvern</span><span class="tag">Quinferno</span>
      <span class="tag">Liligard</span><span class="tag">Magnatlas</span><span class="tag">Pestipith</span><span class="tag">Accoldt</span>
    </div></div>
    <div class="tier-row"><div class="tier-label tier-a">A</div><div class="tier-body">
      <span class="tag">Excalibear</span><span class="tag">Floruxie</span><span class="tag">Orchardgami</span>
      <span class="tag">Swordvereign</span><span class="tag">Squirumptious</span><span class="tag">Dreadrakel</span>
      <span class="tag">Jestear</span><span class="tag">Morblitz</span>
    </div></div>
    <div class="tier-row"><div class="tier-label tier-b">B</div><div class="tier-body">
      <span class="tag">Merriswing</span><span class="tag">Onisage</span><span class="tag">Quiquill</span>
      <span class="tag">Durgeode</span><span class="tag">Callipea</span><span class="tag">other Morfur branches</span>
    </div></div>
    <div class="tier-row"><div class="tier-label tier-c">C</div><div class="tier-body">
      <span class="tag">Niche Morfur forms</span><span class="tag">Early filler until evolved</span>
    </div></div>
  </div>
</section>
<section class="section">
  <h2>Quick picks</h2>
  <ul>
    <li><strong>Best early catch:</strong> <a href="/eleons/freever/">Freever</a> → Brawlcicle.</li>
    <li><strong>Best starter for first gym:</strong> Scoraptor (Fire into Flora gym).</li>
    <li><strong>Best common everywhere:</strong> Leaftid → Orchugami line.</li>
    <li><strong>Secret chase:</strong> Puppetear quest into Jestear (when unlocked).</li>
  </ul>
</section>
{related([("/type-chart/", "Type chart"), ("/eleons/", "All Eleons"), ("/starters/", "Starters")])}
"""
    return page(
        path="/tier-list/",
        title="Eleons Tier List: Best Eleons Ranked (Beta)",
        description="Eleons Roblox tier list for Beta — S-tier Brawlcicle, Scorvern, Pestipith, and early-game picks.",
        active_nav="/tier-list/",
        body=body,
        crumbs=[("/", "Home"), ("/tier-list/", "Tier List")],
    )


def type_chart_page() -> str:
    head = "".join(f"<th>{escape(t[:3])}</th>" for t in TYPES_17)
    rows_html = []
    for atk in TYPES_17:
        cells = [f'<td>{escape(atk)}</td>']
        for df in TYPES_17:
            v = MATCHUPS.get((atk, df), 1)
            if v == 2:
                cells.append('<td class="cell-2">2</td>')
            elif v == 0.5:
                cells.append('<td class="cell-05">½</td>')
            elif v == 0:
                cells.append('<td class="cell-0">0</td>')
            else:
                cells.append('<td class="cell-1">·</td>')
        rows_html.append("<tr>" + "".join(cells) + "</tr>")

    pills = " ".join(
        f'<span class="type-pill type-{t.lower()}">{escape(t)}</span>' for t in TYPES_17
    )
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <p class="updated" style="color:rgba(243,250,246,.75)">Updated {UPDATED}</p>
    <h1>Eleons Type Chart</h1>
    <p class="lede">All 17 types. Attack type is the row; defense type is the column. Multipliers stack when an Eleon has two or three types.</p>
  </div>
</section>
{ad()}
<section class="section">
  <div class="quick"><strong>Beta note:</strong> Some matchups (especially Metal / Dark / Psychic edges) are still being verified by players. In battle, green double arrows = super effective.</div>
  <p>{pills}</p>
  <div class="chart-legend">
    <span><i class="swatch swatch-2"></i> 2× super</span>
    <span><i class="swatch swatch-1"></i> 1× neutral</span>
    <span><i class="swatch swatch-05"></i> ½ resist</span>
    <span><i class="swatch swatch-0"></i> 0 immune</span>
  </div>
  <div class="table-wrap">
    <table class="type-matrix"><thead><tr><th>Atk \\ Def</th>{head}</tr></thead>
    <tbody>{''.join(rows_html)}</tbody></table>
  </div>
</section>
<section class="section">
  <h2>How stacking works</h2>
  <p>Fire into a Flora / Bug target is 2 × 2 = <strong>4×</strong>. If one type is weak and the other resists, they cancel toward neutral. Plan teams on the <a href="/tier-list/">tier list</a> with this matrix open.</p>
</section>
{related([("/tier-list/", "Tier list"), ("/starters/", "Starters"), ("/guides/eleons-beginner-guide/", "Beginner guide")])}
"""
    return page(
        path="/type-chart/",
        title="Eleons Type Chart: All 17 Types & Matchups",
        description="Interactive-style Eleons type chart for Roblox Beta — 17 types, weaknesses, resistances, and stacking rules.",
        active_nav="/type-chart/",
        body=body,
        crumbs=[("/", "Home"), ("/type-chart/", "Type Chart")],
    )


def starters_page() -> str:
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>Eleons Starters</h1>
    <p class="lede">Scoraptor, Cascub, or Vinuki — which starter to pick for the first gym and long-term lines.</p>
  </div>
</section>
{ad()}
<section class="section">
  <div class="starter-grid">
    <div class="starter-card">
      <h3>Scoraptor</h3>
      <div class="type-row"><span class="type-pill type-fire">Fire</span></div>
      <p><strong>Pick if:</strong> you want the smoothest first gym (Marin is Flora-heavy).</p>
      <p>Line: Scoraptor → Scovello (Lv. 16) → Scorvern (Fire / Electric).</p>
    </div>
    <div class="starter-card">
      <h3>Cascub</h3>
      <div class="type-row"><span class="type-pill type-water">Water</span></div>
      <p><strong>Pick if:</strong> you want bulk and a knight final form.</p>
      <p>Line: Cascub → Samurain (Lv. 16) → Excalibear (Water / Metal).</p>
    </div>
    <div class="starter-card">
      <h3>Vinuki</h3>
      <div class="type-row"><span class="type-pill type-flora">Flora</span></div>
      <p><strong>Pick if:</strong> you like the tanuki aesthetic and Psychic coverage later.</p>
      <p>Line: Vinuki → Tynooki → Floruxie (Flora / Psychic).</p>
    </div>
  </div>
</section>
<section class="section">
  <h2>After you pick</h2>
  <ol>
    <li>Catch <a href="/eleons/freever/">Freever</a> ASAP.</li>
    <li>Grab a Leaftid on the early routes.</li>
    <li>Open the <a href="/type-chart/">type chart</a> before Marin.</li>
  </ol>
</section>
{related([("/guides/eleons-beginner-guide/", "Beginner guide"), ("/tier-list/", "Tier list"), ("/type-chart/", "Type chart")])}
"""
    return page(
        path="/starters/",
        title="Eleons Starters Guide: Scoraptor, Cascub, Vinuki",
        description="Which Eleons starter to choose — Scoraptor, Cascub, or Vinuki — with evolutions and first-gym advice.",
        active_nav="/starters/",
        body=body,
        crumbs=[("/", "Home"), ("/starters/", "Starters")],
    )


def release_page() -> str:
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <span class="badge badge-live">Beta live</span>
    <h1>Eleons Release Date</h1>
    <p class="lede">Public Beta launched <strong>Tuesday, December 22, 2026 at 4:00 PM EST</strong> — the same “4pm est” spike in Google Trends.</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Key times</h2>
  <div class="table-wrap"><table><thead><tr><th>Event</th><th>When</th></tr></thead><tbody>
  <tr><td>Early Access</td><td>Dec 20, 2026 · 4:00 PM EST</td></tr>
  <tr><td>Public Beta</td><td>Dec 22, 2026 · 4:00 PM EST (21:00 UTC)</td></tr>
  <tr><td>US West</td><td>1:00 PM PST on launch day</td></tr>
  <tr><td>UK</td><td>9:00 PM GMT</td></tr>
  <tr><td>Central Europe</td><td>10:00 PM CET</td></tr>
  <tr><td>Philippines</td><td>5:00 AM Wed (PH time)</td></tr>
  </tbody></table></div>
  <p style="margin-top:1rem"><a class="btn btn-primary" href="{ROBLOX_GAME}" rel="noopener noreferrer" target="_blank">Open Eleons on Roblox</a></p>
</section>
<section class="section">
  <h2>Name change</h2>
  <p><strong>Eleon Adventures</strong> was the old title. After the February 2026 rebuild, Eleon Co. ships the game as <strong>Eleons</strong>. Same Discord, same Roblox group family.</p>
</section>
{related([("/guides/eleons-early-access/", "Early Access notes"), ("/updates/", "Updates"), ("/discord/", "Discord")])}
"""
    return page(
        path="/release/",
        title="Eleons Release Date: 4 PM EST Beta Launch Times",
        description="Eleons Roblox release date — Early Access Dec 20 and public Beta Dec 22, 2026 at 4:00 PM EST, with timezone conversions.",
        active_nav="/release/",
        body=body,
        crumbs=[("/", "Home"), ("/release/", "Release")],
    )


def discord_page() -> str:
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>Eleons Discord</h1>
    <p class="lede">Official community for patch notes, codes (when they exist), and Beta bug chatter.</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Official invite</h2>
  <p><a class="btn btn-primary" href="{DISCORD}" rel="noopener noreferrer" target="_blank">Join discord.gg/eleons</a></p>
  <p style="margin-top:1rem">Also bookmark the <a href="{ROBLOX_GAME}" rel="noopener noreferrer" target="_blank">Roblox game page</a> so you do not land on clones.</p>
</section>
<section class="section">
  <h2>Channels worth pinning</h2>
  <ul>
    <li><strong>#update-log</strong> — real patch notes, buffs, nerfs.</li>
    <li><strong>#announcements</strong> — launches, events, trailer drops.</li>
    <li>Forum / feedback links posted by staff for bug reports.</li>
  </ul>
</section>
<section class="section">
  <h2>Scam warning</h2>
  <p>Nobody from Eleon Co. needs your password, backup codes, or “middleman trade” while trading is disabled. If a DM promises free Mythicals for login, block it.</p>
</section>
{related([("/codes/", "Codes"), ("/community/", "More links"), ("/release/", "Release date")])}
"""
    return page(
        path="/discord/",
        title="Eleons Discord: Official Invite & Channels",
        description="Official Eleons Discord (discord.gg/eleons) — update-log, announcements, and how to avoid trade scams.",
        active_nav="/discord/",
        body=body,
        crumbs=[("/", "Home"), ("/discord/", "Discord")],
    )


def codes_page() -> str:
    body = f"""
<h1>Eleons Codes</h1>
<p class="lede">Checked {UPDATED}. No working promo codes confirmed for Eleons Beta yet.</p>
{ad()}
<section class="section">
  <div class="panel">
    <p style="margin:0"><span class="badge badge-off">None active</span> When Eleon Co. drops codes, they usually hit Discord announcements first. This page will list redeem steps and a copy button row.</p>
  </div>
</section>
<section class="section">
  <h2>Where codes will show up</h2>
  <ol>
    <li><a href="/discord/">Official Discord</a> announcements / milestones.</li>
    <li>Roblox event pages tied to launch parties.</li>
    <li>This codes table (after we verify redeem in-client).</li>
  </ol>
</section>
{related([("/discord/", "Discord"), ("/updates/", "Updates")])}
"""
    return page(
        path="/codes/",
        title="Eleons Codes: Active List (Beta)",
        description="Eleons Roblox codes list — none confirmed yet for Beta; check Discord announcements.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/codes/", "Codes")],
    )


def community_page() -> str:
    body = f"""
<h1>Community &amp; official links</h1>
<p class="lede">Canonical places only. If a link is not on this list, treat it as unverified.</p>
{ad()}
<section class="section">
  <div class="grid grid-2">
    <div class="panel"><h3>Roblox</h3><p><a href="{ROBLOX_GAME}" rel="noopener noreferrer" target="_blank">Play Eleons</a></p></div>
    <div class="panel"><h3>Discord</h3><p><a href="{DISCORD}" rel="noopener noreferrer" target="_blank">discord.gg/eleons</a></p></div>
    <div class="panel"><h3>X</h3><p><a href="https://x.com/EleonsOnline" rel="noopener noreferrer" target="_blank">@EleonsOnline</a></p></div>
    <div class="panel"><h3>YouTube</h3><p><a href="https://www.youtube.com/watch?v=W-y4gMAmagc" rel="noopener noreferrer" target="_blank">Official trailer</a></p></div>
  </div>
</section>
{related([("/discord/", "Discord guide"), ("/codes/", "Codes")])}
"""
    return page(
        path="/community/",
        title="Eleons Community: Roblox, Discord & Socials",
        description="Official Eleons links — Roblox game, Discord, X, and YouTube trailer.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/community/", "Community")],
    )


def updates_page() -> str:
    body = f"""
<h1>Eleons Updates</h1>
<p class="lede">Newest player-facing notes first. Not a full changelog dump.</p>
{ad()}
<section class="section">
  <div class="panel">
    <h3>2026-12-22 · Public Beta</h3>
    <p>Open to everyone at 4:00 PM EST. Faster battles, certain escapes, healing trees, Petal Egg odds tweaks.</p>
  </div>
  <div class="panel" style="margin-top:.75rem">
    <h3>2026-12-20 · Early Access</h3>
    <p>Selected Keepers in 48 hours early — first live look at routes, types, shinies.</p>
  </div>
  <div class="panel" style="margin-top:.75rem">
    <h3>2026-12-16 · Official trailer</h3>
    <p>Launch time locked: Dec 22 · 4:00 PM EST.</p>
  </div>
</section>
{related([("/release/", "Release date"), ("/guides/eleons-early-access/", "Early Access")])}
"""
    return page(
        path="/updates/",
        title="Eleons Updates Timeline",
        description="Eleons Roblox update timeline — Beta launch, Early Access, trailer, newest first.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/updates/", "Updates")],
    )


def guides_hub() -> str:
    intro = HUB_INTROS["guides"]
    cards = "".join(
        f'<a class="card" href="{href}"><h3>{escape(t)}</h3><p>{escape(d)}</p><p class="meta">Guide</p></a>'
        for href, t, d in [
            ("/guides/eleons-beginner-guide/", "Beginner guide", "First hours, gym, early catches."),
            ("/guides/eleons-catching-guide/", "Catching & Plates", "How throws and odds work."),
            ("/guides/eleons-early-access/", "Early Access", "EA vs public Beta timeline."),
            ("/starters/", "Starters", "Scoraptor, Cascub, Vinuki."),
            ("/tier-list/", "Tier list", "Best Eleons right now."),
            ("/type-chart/", "Type chart", "17-type matchups."),
        ]
    )
    body = f"""
<section class="hero" style="min-height:220px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>Guides</h1>
    <p class="lede">Practical Eleons pages ordered for people coming from Google Trends, not a lore dump.</p>
  </div>
</section>
{ad()}
<section class="section"><h2>Before you click around</h2>{intro}</section>
<section class="section"><h2>All guides</h2><div class="grid grid-2 hub-list">{cards}</div></section>
"""
    return page(
        path="/guides/",
        title="Eleons Guides: Beginner, Catching, Early Access",
        description="Eleons Roblox guides — beginner route, catching with Plates, Early Access notes, starters, tier list.",
        active_nav="/guides/",
        body=body,
        crumbs=[("/", "Home"), ("/guides/", "Guides")],
    )


def article(
    *,
    path: str,
    nav: str,
    crumbs: list[tuple[str, str]],
    title: str,
    description: str,
    h1: str,
    sections: list[tuple[str, str]],
    related_links: list[tuple[str, str]],
) -> str:
    toc = []
    blocks = []
    for i, (heading, html) in enumerate(sections):
        sid = f"s{i+1}"
        toc.append(f'<li><a href="#{sid}">{escape(heading)}</a></li>')
        blocks.append(f'<section class="section" id="{sid}"><h2>{escape(heading)}</h2>{html}</section>')
    body = f"""
<p class="updated">Updated {UPDATED}</p>
<h1>{escape(h1)}</h1>
<p class="lede">{escape(description)}</p>
{ad()}
<div class="layout-article">
  <div>
    {"".join(blocks)}
    {related(related_links)}
  </div>
  <aside class="toc" aria-label="On this page">
    <h2>On this page</h2>
    <ol>{"".join(toc)}</ol>
  </aside>
</div>
"""
    return page(
        path=path,
        title=title,
        description=description,
        active_nav=nav,
        body=body,
        crumbs=crumbs,
    )


def legal(kind: str) -> str:
    if kind == "privacy":
        body = f"""
<h1>Privacy Policy</h1>
<p>Last updated {UPDATED}</p>
<p>{escape(BRAND)} is a static informational site. We do not require accounts and do not run a member database.</p>
<p>If advertising partners (for example Google AdSense) are enabled later, those partners may use cookies under their own policies.</p>
<p>CDN or host logs may keep basic request metadata for security. We do not knowingly collect personal information from children.</p>
"""
        return page(
            path="/privacy-policy/",
            title="Privacy Policy",
            description="Privacy Policy for Eleons Wiki.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/privacy-policy/", "Privacy Policy")],
        )
    if kind == "terms":
        body = f"""
<h1>Terms of Service</h1>
<p>Last updated {UPDATED}</p>
<p>By using {escape(BRAND)}, you agree to these terms. This is an unofficial fan site about Eleons on Roblox. It is not affiliated with Eleon Co. or Roblox Corporation.</p>
<p>Guides are provided as-is. Beta systems change. Always confirm in-game.</p>
"""
        return page(
            path="/terms-of-service/",
            title="Terms of Service",
            description="Terms of Service for Eleons Wiki.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/terms-of-service/", "Terms of Service")],
        )
    if kind == "copyright":
        body = f"""
<h1>Copyright</h1>
<p>Last updated {UPDATED}</p>
<p><strong>Roblox</strong> and related marks belong to Roblox Corporation. <strong>Eleons</strong>, Eleon Adventures, and related characters, names, and art belong to Eleon Co. and their rights holders. This site is not affiliated with them.</p>
<p>Original text on {escape(BRAND)} is written for this fan resource. Hero artwork on this site is original illustrative art, not official Eleon Co. key art.</p>
"""
        return page(
            path="/copyright/",
            title="Copyright",
            description="Copyright notice for Eleons Wiki.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/copyright/", "Copyright")],
        )
    body = f"""
<h1>About</h1>
<p>{escape(BRAND)} is an unofficial fan wiki for the Roblox game Eleons — structured around the Google Trends queries people actually search: all Eleons, tier list, type chart, Discord, Freever, release / 4 PM EST.</p>
<p>Domain: <strong>eleons-wiki.online</strong>. Not connected to Eleon Co. or Roblox.</p>
<p><a href="/privacy-policy/">Privacy</a> · <a href="/terms-of-service/">Terms</a> · <a href="/copyright/">Copyright</a></p>
"""
    return page(
        path="/about/",
        title="About Eleons Wiki",
        description="About Eleons Wiki — unofficial Roblox fan site on eleons-wiki.online.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/about/", "About")],
    )


def write(path: str, html: str) -> None:
    if path == "/":
        out = ROOT / "index.html"
    else:
        out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


def sitemap(urls: list[str]) -> None:
    items = []
    for u in urls:
        loc = abs_url(u) if u != "/" else SITE + "/"
        items.append(
            f"<url><loc>{loc}</loc><lastmod>{UPDATED}</lastmod><changefreq>daily</changefreq></url>"
        )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(items)
        + "\n</urlset>\n",
        encoding="utf-8",
    )


def main() -> None:
    arts = load_articles()
    urls: list[str] = ["/"]

    write("/", home())
    for path, fn in [
        ("/eleons/", eleons_hub),
        ("/tier-list/", tier_list_page),
        ("/type-chart/", type_chart_page),
        ("/starters/", starters_page),
        ("/release/", release_page),
        ("/discord/", discord_page),
        ("/codes/", codes_page),
        ("/community/", community_page),
        ("/updates/", updates_page),
        ("/guides/", guides_hub),
        ("/about/", lambda: legal("about")),
        ("/privacy-policy/", lambda: legal("privacy")),
        ("/terms-of-service/", lambda: legal("terms")),
        ("/copyright/", lambda: legal("copyright")),
    ]:
        write(path, fn())
        urls.append(path)

    for path, meta in arts.items():
        crumbs = [(a, b) if a != "#" else (path, b) for a, b in meta["crumbs"]]
        write(
            path,
            article(
                path=path,
                nav=meta["nav"],
                crumbs=crumbs,
                title=meta["title"],
                description=meta["description"],
                h1=meta["h1"],
                sections=meta["sections"],
                related_links=meta["related_links"],
            ),
        )
        urls.append(path)

    (ROOT / "robots.txt").write_text(
        f"User-Agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8",
    )
    sitemap(urls)
    print(f"done · {len(urls)} urls · site={SITE}")


if __name__ == "__main__":
    main()
