#!/usr/bin/env python3
"""Generate static Eleons wiki pages for eleons-wiki.online."""

from __future__ import annotations

import json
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
    ("/codes/", "Codes"),
    ("/faq/", "FAQ"),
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

# name, types, rarity, note, optional detail slug under /eleons/<slug>/
ELEONS_SEED = [
    ("Scoraptor", "Fire", "Starter", "Chosen at start → Scovello → Scorvern", "scoraptor"),
    ("Cascub", "Water", "Starter", "Chosen at start → Samurain → Excalibear", "cascub"),
    ("Vinuki", "Flora", "Starter", "Chosen at start → Tynooki → Floruxie", "vinuki"),
    ("Freever", "Frost / Martial", "Common", "Early catch → Brawlcicle", "freever"),
    ("Brawlcicle", "Frost / Martial", "Apex / evolved", "Freever final / Apex fights", "freever"),
    ("Leaftid", "Bug / Flora", "Common", "Common wild → Orchugami line", "leaftid"),
    ("Orchardgami", "Bug / Flora", "Common", "Leaftid final form", "leaftid"),
    ("Kindernal", "Fire / Air", "Common", "Line → Flitchili → Quinferno", None),
    ("Quinferno", "Fire / Air", "Common", "Kindernal final — S-tier lists", None),
    ("Decompear", "Flora / Toxic", "Rare", "Lush Longtrail → Pestipith", None),
    ("Pestipith", "Flora / Toxic", "Rare", "Early S-tier evolution", None),
    ("Globorite", "Electric / Earth", "Common", "→ Magnatlas · para stick", None),
    ("Magnatlas", "Electric / Earth", "Common", "Globorite final", None),
    ("Zapfee", "Bug / Electric", "Uncommon", "Status / Stingadin line", None),
    ("Morfur", "Varies", "Rare", "Bloombright · 16 star forms", "morfur"),
    ("Morblitz", "Fire", "Rare", "Morfur Ember Star — best overall", "morfur"),
    ("Morthorn", "Flora", "Rare", "Morfur Foliage Star", "morfur"),
    ("Morsplit", "Dark", "Rare", "Morfur Eclipse Star · bosses", "morfur"),
    ("Petulip", "Flora", "Mythical", "Petal Egg / Fallen Petal event", "petulip"),
    ("Liligard", "Flora / Metal", "Mythical", "Petulip line final", "petulip"),
    ("Serrukey", "Metal / Martial", "Mythical", "High-end hunt", None),
    ("Puppetear", "Soul", "Mythical", "Secret quest → Jestear", None),
    ("Jestear", "Dark", "Mythical", "Puppetear secret path", None),
    ("Swordvereign", "Earth / Metal", "Legendary", "Legendary hunt", None),
    ("Excalibear", "Water / Metal", "Rare", "Cascub final form", "cascub"),
    ("Scorvern", "Fire / Electric", "Rare", "Scoraptor final form", "scoraptor"),
    ("Floruxie", "Flora / Psychic", "Rare", "Vinuki final form", "vinuki"),
    ("Chordapillar", "Bug / Fairy", "Common", "Evolves ~Lv.9 → Symphonifly", None),
    ("Symphonifly", "Bug / Fairy", "Common", "Chordapillar final", None),
    ("Valograr", "TBD", "Trending", "Trends stub — confirm in Pedia", "valograr"),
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
    ), f'<nav id="mobile-nav" class="nav-mobile" data-nav-mobile aria-label="Mobile">{"".join(mob)}<a href="/search/">Search</a><a href="/discord/">Discord</a><a href="/release/">Release</a></nav>'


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
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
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
      <img class="brand-mark" src="/images/icon.png" width="36" height="36" alt="" />
      <span class="brand-name">{escape(BRAND_SHORT)}</span>
    </a>
    {desk}
    <div class="header-right">
      <a class="btn search-btn" href="/search/">Search</a>
    </div>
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
      <a href="/faq/">FAQ</a>
      <a href="/search/">Search</a>
      <a href="/discord/">Discord</a>
      <a href="/community/">Community</a>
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
    <div class="eyebrow">Unofficial fan wiki · Roblox</div>
    <h1>Eleons Roblox Wiki: All Eleons, Tier List &amp; Type Chart</h1>
    <p class="lede">Eleons (formerly Eleon Adventures) is out now. Find types, evolutions, spawns, shiny odds and the first gym — plus codes, Discord, and the Dec 22 Beta launch at <strong>4:00 PM EST</strong>.</p>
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
    <a class="card" href="/codes/"><h3>Codes &amp; freebies</h3><p>No codes yet — Petal Coins, chests, and redeem steps ready.</p><p class="meta">eleons codes</p></a>
    <a class="card" href="/faq/"><h3>FAQ</h3><p>Release, starters, shinies, trading, Discord — short answers.</p><p class="meta">faq</p></a>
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
<section class="section">
  <h2>In-game vibe</h2>
  <div class="shot-strip">
    <figure class="shot-frame"><img src="/images/shot-explore.jpg" width="1280" height="720" alt="Lush exploration trail" loading="lazy" /><figcaption>Explore Everdant Wilds</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-catch.jpg" width="1280" height="720" alt="Catching with a Plate" loading="lazy" /><figcaption>Catch with Plates</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-battle.jpg" width="1280" height="720" alt="Turn-based battle" loading="lazy" /><figcaption>Turn-based battles</figcaption></figure>
    <figure class="shot-frame"><img src="/images/hero.jpg" width="1280" height="720" alt="Meadow adventure scene" loading="lazy" /><figcaption>Keepers on the trail</figcaption></figure>
  </div>
</section>
{ad("rect")}
<section class="section">
  <h2>Popular guides right now</h2>
  <div class="grid grid-2 hub-list">
    <a class="card" href="/guides/eleons-beginner-guide/"><h3>Beginner guide</h3><p>Settings, grass tells, tiny team, route order to Marin.</p><p class="meta">Start here</p></a>
    <a class="card" href="/guides/eleons-first-gym/"><h3>First gym</h3><p>Flower maze, heals, Flora matchups for Dream Keeper Marin.</p><p class="meta">Vinetune</p></a>
    <a class="card" href="/guides/eleons-catching-guide/"><h3>Catching &amp; Plates</h3><p>Hold Back, sleep odds, Hexa → Ultimate ladder.</p><p class="meta">Plates</p></a>
    <a class="card" href="/guides/eleons-shiny-guide/"><h3>Shiny hunting</h3><p>1/5500 base, charms, Survival cards, cold-hands catch drill.</p><p class="meta">Shiny</p></a>
    <a class="card" href="/guides/eleons-morfur-guide/"><h3>Morfur forms</h3><p>Level 38 stars — Morblitz, Morthorn, Morsplit and more.</p><p class="meta">Evo</p></a>
    <a class="card" href="/guides/eleons-battles-guide/"><h3>Battles &amp; EXP</h3><p>Trainer forfeit farm, Speed, Apex scraps.</p><p class="meta">Grind</p></a>
  </div>
</section>
<section class="section faq">
  <h2>FAQ</h2>
  <details open>
    <summary>Is Eleons out yet?</summary>
    <p>Yes — public Beta since Tuesday, Dec 22, 2026 at 4:00 PM EST. <a href="/release/">Release times</a></p>
  </details>
  <details>
    <summary>Where is the official Discord / Reddit?</summary>
    <p>Discord: <a href="{DISCORD}" rel="noopener noreferrer" target="_blank">discord.gg/eleons</a>. Fan subreddit: <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a>. Full list on <a href="/community/">community</a>.</p>
  </details>
  <details>
    <summary>What are the best Eleons early?</summary>
    <p>Freever → Brawlcicle and Leaftid’s line show up constantly. Full ranking on the <a href="/tier-list/">tier list</a>.</p>
  </details>
  <details>
    <summary>Why do people say catch rates feel bad?</summary>
    <p>Beta catch odds are tight until you add Sleep/Para and step up Plates. Read the <a href="/guides/eleons-catching-guide/">catching guide</a>.</p>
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
        title="Eleons Roblox Wiki: All Eleons, Tier List & Type Chart",
        description="Eleons (formerly Eleon Adventures) is out now. Find types, evolutions, spawns, shiny odds and the first gym, updated on launch day.",
        active_nav=None,
        body=body,
        json_ld=ld,
    )


def eleons_hub() -> str:
    rows = []
    for name, types, rarity, note, slug in ELEONS_SEED:
        link = (
            f'<a href="/eleons/{escape(slug)}/">{escape(name)}</a>'
            if slug
            else escape(name)
        )
        hay = f"{name} {types} {rarity} {note}".lower()
        rows.append(
            f'<tr data-eleon-row data-filter="{escape(hay)}">'
            f"<td>{link}</td><td>{escape(types)}</td>"
            f"<td>{escape(rarity)}</td><td>{escape(note)}</td></tr>"
        )
    body = f"""
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <p class="updated" style="color:rgba(243,250,246,.75)">Updated {UPDATED}</p>
    <h1>All Eleons</h1>
    <p class="lede">Filterable Beta Pedia seed — {len(ELEONS_SEED)} named entries with starters, Freever, Morfur forms, Mythicals, and Trends stubs.</p>
  </div>
</section>
{ad()}
<section class="section">
  <div class="quick"><strong>Tip:</strong> In-game Pedia shows ~139 slots. This table is a wiki seed. Cross-check types in battle.</div>
  <label class="filter-bar" for="eleon-filter">
    <span>Filter list</span>
    <input id="eleon-filter" type="search" placeholder="Try Freever, Mythical, Frost…" data-eleon-filter autocomplete="off" />
  </label>
  <p class="filter-meta" data-eleon-count></p>
  <div class="table-wrap"><table><thead><tr><th>Eleon</th><th>Types</th><th>Rarity</th><th>Notes</th></tr></thead><tbody>
  {''.join(rows)}
  </tbody></table></div>
</section>
<section class="section">
  <h2>Featured pages</h2>
  <div class="grid grid-3">
    <a class="card" href="/eleons/freever/"><h3>Freever</h3><p>Early S-tier path into Brawlcicle.</p><p class="meta">Hot search</p></a>
    <a class="card" href="/eleons/leaftid/"><h3>Leaftid</h3><p>Everywhere common → Orchardgami.</p><p class="meta">Early catch</p></a>
    <a class="card" href="/eleons/morfur/"><h3>Morfur</h3><p>Sixteen star forms from Bloombright.</p><p class="meta">Branch evo</p></a>
    <a class="card" href="/eleons/petulip/"><h3>Petulip</h3><p>Fallen Petal / Petal Egg Mythical.</p><p class="meta">Event</p></a>
    <a class="card" href="/eleons/scoraptor/"><h3>Scoraptor</h3><p>Best first-gym starter line.</p><p class="meta">Starter</p></a>
    <a class="card" href="/eleons/valograr/"><h3>Valograr</h3><p>Trends stub — confirm in live Pedia.</p><p class="meta">Trending</p></a>
  </div>
</section>
{related([("/tier-list/", "Tier list"), ("/type-chart/", "Type chart"), ("/starters/", "Starters"), ("/search/", "Site search")])}
"""
    return page(
        path="/eleons/",
        title="All Eleons List: Pedia Names, Types & Evolutions",
        description="Searchable list of Eleons in the Roblox Beta — starters, Freever, Morfur, Mythicals, Legendaries, and trending names.",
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
  <h2>Community consensus (Beta week one)</h2>
  <p>Destructoid and Beebom-style starter write-ups, plus Discord chatter, land in the same place: <strong>Scoraptor</strong> wins the early type chart into Vinetune. Cascub’s Panic is swingy. Vinuki sustains with lifesteal tools later but eats Bug / Flora pressure early.</p>
  <p>You are not locked out of the other two forever — late bosses / drops can surface the missing starters — so optimizing the first gym is the real decision.</p>
</section>
<section class="section">
  <h2>After you pick</h2>
  <ol>
    <li>Catch <a href="/eleons/freever/">Freever</a> ASAP and keep XP on starter + ice.</li>
    <li>Grab a Leaftid on the early routes.</li>
    <li>If you skipped Scoraptor, hunt a wild Fire (Kindernal line) before Marin.</li>
    <li>Open the <a href="/type-chart/">type chart</a> and pack heals for the <a href="/guides/eleons-first-gym/">first gym</a>.</li>
  </ol>
</section>
{related([("/guides/eleons-beginner-guide/", "Beginner guide"), ("/tier-list/", "Tier list"), ("/type-chart/", "Type chart")])}
"""
    return page(
        path="/starters/",
        title="Eleons Starters Guide: Scoraptor, Cascub, Vinuki",
        description="Which Eleons starter to choose — Scoraptor, Cascub, or Vinuki — with evolutions, community consensus, and first-gym advice.",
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
<section class="hero" style="min-height:240px">
  <img class="hero-media" src="/images/shot-catch.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <p class="updated" style="color:rgba(243,250,246,.75)">Checked {UPDATED}</p>
    <h1>Eleons Codes</h1>
    <p class="lede">No working promo codes confirmed yet. Use free quests, chests, and shop freebies while you wait — details below.</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Active codes</h2>
  <div class="panel">
    <p style="margin:0"><span class="badge badge-off">None active</span> Eleon Co. has not posted a redeemable code since public Beta (Dec 22, 2026). Lists that show “working codes” without Discord/X proof are usually wrong.</p>
  </div>
</section>
<section class="section">
  <h2>Expired codes</h2>
  <div class="panel"><p style="margin:0">Empty — nothing official has expired yet.</p></div>
</section>
<section class="section">
  <h2>Free rewards that work without codes</h2>
  <div class="table-wrap"><table><thead><tr><th>Reward</th><th>Where</th><th>How often</th></tr></thead><tbody>
  <tr><td>Up to ~76 Petal Coins</td><td>Daily + weekly quests</td><td>Daily</td></tr>
  <tr><td>Route chests</td><td>Most routes</td><td>~10 minutes</td></tr>
  <tr><td>Mega Chest</td><td>Bloombright Ruins (waterfall area)</td><td>~20 minutes</td></tr>
  <tr><td>Healing tree</td><td>Every route</td><td>~10 minutes</td></tr>
  <tr><td>Shop freebies row</td><td>Special Shop home</td><td>Check in-game</td></tr>
  <tr><td>Early Access mail</td><td>In-game mail (EA Keepers)</td><td>One-time gift</td></tr>
  </tbody></table></div>
  <p style="margin-top:1rem">Deep dive: <a href="/guides/eleons-free-rewards/">free rewards &amp; Petal Coins guide</a>.</p>
</section>
<section class="section" id="redeem">
  <h2>How to redeem (when codes exist)</h2>
  <ol>
    <li>Launch the real Eleons experience by Eleon Co.</li>
    <li>Open the Game Menu — look for a Codes tab (also check Settings / Special Shop; players disagree whether the box is live yet).</li>
    <li>Paste exactly, including capitals → Redeem → check bag / mail.</li>
  </ol>
  <p>No real code asks for your Roblox password, cookies, or a download.</p>
</section>
<section class="section">
  <h2>Where new codes will appear</h2>
  <ol>
    <li><a href="/discord/">Official Discord</a> announcements</li>
    <li><a href="https://x.com/EleonsOnline" rel="noopener noreferrer" target="_blank">@EleonsOnline</a></li>
    <li>This page (after we verify redeem in-client)</li>
  </ol>
</section>
<section class="section faq">
  <h2>Codes FAQ</h2>
  <details open>
    <summary>Are there any Eleons codes right now?</summary>
    <p>No — checked {UPDATED}. Use quests and chests instead.</p>
  </details>
  <details>
    <summary>Can codes give Robux?</summary>
    <p>Unknown. Never enter account details on a third-party “claim” site.</p>
  </details>
</section>
{related([("/guides/eleons-free-rewards/", "Free rewards"), ("/discord/", "Discord"), ("/faq/", "FAQ"), ("/updates/", "Updates")])}
"""
    return page(
        path="/codes/",
        title="Eleons Codes (December 2026): Active List + Free Rewards",
        description="Eleons Roblox codes — none active yet. Free Petal Coins, chests, healing trees, and how to redeem when codes drop.",
        active_nav="/codes/",
        body=body,
        crumbs=[("/", "Home"), ("/codes/", "Codes")],
    )


def faq_page() -> str:
    body = f"""
<section class="hero" style="min-height:220px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>Eleons FAQ</h1>
    <p class="lede">Short answers to the questions Keepers ask on Google, Discord, and <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank" style="color:#7cdbb0">r/Eleons</a>.</p>
  </div>
</section>
{ad()}
<section class="section faq">
  <details open>
    <summary>Is Eleons out yet?</summary>
    <p>Yes. Public Beta since Dec 22, 2026 at 4:00 PM EST. <a href="/release/">Release times</a></p>
  </details>
  <details>
    <summary>Is Eleons the same as Eleon Adventures?</summary>
    <p>Yes — same project and studio after the 2026 rebuild. The short name is Eleons.</p>
  </details>
  <details>
    <summary>Which starter should I pick?</summary>
    <p>Scoraptor for the easiest first gym. Cascub is hardest into Marin. <a href="/starters/">Starter guide</a></p>
  </details>
  <details>
    <summary>What are the best early Eleons?</summary>
    <p>Freever → Brawlcicle and Leaftid’s line. <a href="/tier-list/">Tier list</a></p>
  </details>
  <details>
    <summary>Why won’t anything catch?</summary>
    <p>Lower HP, add Sleep or Para, then step up Plates. <a href="/guides/eleons-catching-guide/">Catching guide</a></p>
  </details>
  <details>
    <summary>What are shiny odds?</summary>
    <p>About 1 in 5,500 in normal grass; much better in Route Survival with charms. <a href="/guides/eleons-shiny-guide/">Shiny guide</a></p>
  </details>
  <details>
    <summary>Are there codes?</summary>
    <p>Not yet. Grab quest Petal Coins and chests instead. <a href="/codes/">Codes &amp; free rewards</a></p>
  </details>
  <details>
    <summary>Where is the official Discord / Reddit?</summary>
    <p><a href="{DISCORD}" rel="noopener noreferrer" target="_blank">discord.gg/eleons</a> · <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a> · <a href="/community/">full list</a></p>
  </details>
  <details>
    <summary>Can I trade?</summary>
    <p>Trading was off in Early Access and launch notes did not clearly enable it. Ignore middleman DMs.</p>
  </details>
  <details>
    <summary>Is this the official wiki?</summary>
    <p>No. {escape(BRAND)} on eleons-wiki.online is an unofficial fan site. <a href="/about/">About</a></p>
  </details>
</section>
{related([("/guides/eleons-beginner-guide/", "Beginner guide"), ("/codes/", "Codes"), ("/search/", "Search the wiki")])}
"""
    ld = (
        '{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['
        '{"@type":"Question","name":"Is Eleons out yet?","acceptedAnswer":{"@type":"Answer","text":"Yes. Public Beta since December 22, 2026 at 4:00 PM EST."}},'
        '{"@type":"Question","name":"Are there Eleons codes?","acceptedAnswer":{"@type":"Answer","text":"No confirmed codes as of the last check. Use daily quests and chests for free rewards."}},'
        '{"@type":"Question","name":"Which starter is best in Eleons?","acceptedAnswer":{"@type":"Answer","text":"Scoraptor is the easiest pick for the first Flora gym in Vinetune Town."}}'
        "]}"
    )
    return page(
        path="/faq/",
        title="Eleons FAQ: Release, Codes, Starters, Shinies",
        description="Eleons FAQ — is it out, best starter, codes, shiny odds, Discord, trading, and unofficial wiki note.",
        active_nav="/faq/",
        body=body,
        crumbs=[("/", "Home"), ("/faq/", "FAQ")],
        json_ld=ld,
    )


def search_page() -> str:
    body = f"""
<h1>Search Eleons Wiki</h1>
<p class="lede">Filter every guide and Eleon page on this site. Works offline in your browser after the index loads.</p>
{ad()}
<section class="section">
  <label class="filter-bar" for="site-search">
    <span>Search</span>
    <input id="site-search" type="search" placeholder="tier list, Freever, shiny, Marin…" data-site-search autocomplete="off" />
  </label>
  <p class="filter-meta" data-search-status>Loading index…</p>
  <div class="search-results" data-search-results></div>
</section>
<section class="section">
  <h2>Popular jumps</h2>
  <div class="grid grid-3">
    <a class="card" href="/tier-list/"><h3>Tier list</h3><p class="meta">Meta</p></a>
    <a class="card" href="/type-chart/"><h3>Type chart</h3><p class="meta">Matchups</p></a>
    <a class="card" href="/codes/"><h3>Codes</h3><p class="meta">Rewards</p></a>
    <a class="card" href="/guides/eleons-beginner-guide/"><h3>Beginner</h3><p class="meta">Start</p></a>
    <a class="card" href="/eleons/"><h3>All Eleons</h3><p class="meta">Pedia</p></a>
    <a class="card" href="/faq/"><h3>FAQ</h3><p class="meta">Answers</p></a>
  </div>
</section>
"""
    return page(
        path="/search/",
        title="Search Eleons Wiki",
        description="Search Eleons Wiki pages — guides, tier list, type chart, codes, and Eleon entries.",
        active_nav=None,
        body=body,
        crumbs=[("/", "Home"), ("/search/", "Search")],
    )


def community_page() -> str:
    body = f"""
<section class="hero" style="min-height:220px">
  <img class="hero-media" src="/images/shot-explore.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>Community &amp; official links</h1>
    <p class="lede">Where Keepers actually talk — Discord for patches, Reddit for raw takes, Roblox for the real client.</p>
  </div>
</section>
{ad()}
<section class="section">
  <h2>Official</h2>
  <div class="grid grid-2">
    <div class="panel"><h3>Roblox</h3><p><a href="{ROBLOX_GAME}" rel="noopener noreferrer" target="_blank">Play Eleons</a> — only join experiences linked from here or Discord.</p></div>
    <div class="panel"><h3>Discord</h3><p><a href="{DISCORD}" rel="noopener noreferrer" target="_blank">discord.gg/eleons</a> — <code>#update-log</code> and announcements.</p></div>
    <div class="panel"><h3>X</h3><p><a href="https://x.com/EleonsOnline" rel="noopener noreferrer" target="_blank">@EleonsOnline</a></p></div>
    <div class="panel"><h3>YouTube</h3><p><a href="https://www.youtube.com/watch?v=W-y4gMAmagc" rel="noopener noreferrer" target="_blank">Official trailer</a> (Dec 16, 2026).</p></div>
  </div>
</section>
<section class="section">
  <h2>Reddit</h2>
  <p>Main fan subreddit: <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a>. Older reveal posts also live under <a href="https://www.reddit.com/r/EleonAdventures/" rel="noopener noreferrer" target="_blank">r/EleonAdventures</a>.</p>
  <p>Launch-week themes we tracked while writing guides:</p>
  <ul>
    <li>Catch odds feel harsh until you add Sleep/Para and better Plates — see our <a href="/guides/eleons-catching-guide/">catching guide</a>.</li>
    <li>Shiny hunting in plain grass is slow; players ask about charms / Survival — <a href="/guides/eleons-shiny-guide/">shiny guide</a>.</li>
    <li>Early fights (Terry / gym path) feel unfair if you spread XP — keep a 1–2 Eleon core (<a href="/guides/eleons-beginner-guide/">beginner</a>).</li>
    <li>Pre-launch scam warnings: fake “Eleons” experiences selling skip-queue passes. Stick to the official Roblox link.</li>
  </ul>
  <p>Useful threads to skim (external):
  <a href="https://www.reddit.com/r/Eleons/comments/1yqve3j/my_2_cents_on_the_game_so_far/" rel="noopener noreferrer" target="_blank">My 2 cents on the game so far</a> ·
  <a href="https://www.reddit.com/r/Eleons/comments/1yrp4if/is_it_me_or_is_it_too_difficult_to_shiny_hunt/" rel="noopener noreferrer" target="_blank">Shiny hunt difficulty</a> ·
  <a href="https://www.reddit.com/r/Eleons/comments/1yreerz/grass_encounters/" rel="noopener noreferrer" target="_blank">Grass encounters</a> ·
  <a href="https://www.reddit.com/r/Eleons/comments/1rhocvn/warning_scam_games/" rel="noopener noreferrer" target="_blank">Scam games warning (archive)</a>.</p>
</section>
<section class="section">
  <h2>Other write-ups we cross-checked</h2>
  <p>Week-one tips also appear on Destructoid’s beginner article, Beebom’s starter take, and tool sites like BloxInformer / Keepers’ Hideout type chart. Our pages rewrite those ideas in original copy and keep a fan-wiki structure for <strong>eleons-wiki.online</strong>.</p>
</section>
{related([("/discord/", "Discord guide"), ("/guides/eleons-beginner-guide/", "Beginner guide"), ("/codes/", "Codes")])}
"""
    return page(
        path="/community/",
        title="Eleons Community: Reddit, Discord, Roblox Links",
        description="Eleons community hub — r/Eleons, official Discord, Roblox game link, socials, and launch-week discussion themes.",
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
            ("/guides/eleons-beginner-guide/", "Beginner guide", "Settings, grass, tiny team, route to Marin."),
            ("/guides/eleons-first-gym/", "First gym", "Flower maze and Dream Keeper Marin."),
            ("/guides/eleons-catching-guide/", "Catching & Plates", "Hold Back, status odds, plate ladder."),
            ("/guides/eleons-battles-guide/", "Battles & EXP", "Trainer forfeit farm, Speed, Apex."),
            ("/guides/eleons-shiny-guide/", "Shiny hunting", "1/5500, charms, Route Survival."),
            ("/guides/eleons-morfur-guide/", "Morfur forms", "Lv.38 stars and best first evo."),
            ("/guides/eleons-free-rewards/", "Free rewards", "Petal Coins, chests, shop freebies."),
            ("/guides/eleons-early-access/", "Early Access", "EA vs public Beta timeline."),
            ("/starters/", "Starters", "Scoraptor, Cascub, Vinuki."),
            ("/tier-list/", "Tier list", "Best Eleons right now."),
            ("/type-chart/", "Type chart", "17-type matchups."),
            ("/codes/", "Codes", "None yet + free reward table."),
            ("/faq/", "FAQ", "Short answers to common questions."),
            ("/community/", "Reddit & links", "r/Eleons and official channels."),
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
<p class="updated">Last updated {UPDATED}</p>
<p>This Privacy Policy explains how <strong>{escape(BRAND)}</strong> (<code>eleons-wiki.online</code>) handles information when you visit the site.</p>
<section class="section">
  <h2>Who we are</h2>
  <p>{escape(BRAND)} is an unofficial, static fan website about the Roblox experience Eleons. We are not Eleon Co., Roblox Corporation, or any advertising network by default.</p>
</section>
<section class="section">
  <h2>What we collect</h2>
  <ul>
    <li><strong>No accounts.</strong> We do not ask you to register, and we do not operate a member database.</li>
    <li><strong>Host / CDN logs.</strong> Like most sites, the hosting provider (for example Vercel) may automatically log IP address, user agent, referrer, timestamps, and requested URLs for security, debugging, and abuse prevention. Retention follows the host’s defaults.</li>
    <li><strong>No intentional personal profiles.</strong> We do not sell mailing lists or build marketing dossiers from wiki visits.</li>
  </ul>
</section>
<section class="section">
  <h2>Cookies and advertising</h2>
  <p>The core wiki pages do not require cookies to read guides. If we later enable third-party ads (for example Google AdSense) or analytics, those partners may set cookies or similar technologies to measure traffic and show ads under <em>their</em> policies. When that happens we will update this page with partner names and opt-out links.</p>
  <p>You can usually control cookies in your browser settings, and you can use industry tools such as the Network Advertising Initiative opt-out pages where available.</p>
</section>
<section class="section">
  <h2>External links</h2>
  <p>We link to Roblox, Discord, Reddit, YouTube, X, and other fan or news sites. Their privacy practices are their own. Leaving {escape(BRAND)} means their policies apply.</p>
</section>
<section class="section">
  <h2>Children</h2>
  <p>Eleons is a Roblox experience. This wiki is informational. We do not knowingly collect personal information from children. If you believe a child submitted personal data to us through a future contact form, contact the site operator so we can delete it.</p>
</section>
<section class="section">
  <h2>Changes</h2>
  <p>We may update this policy by posting a new version here with a revised “Last updated” date.</p>
</section>
<section class="section">
  <h2>Contact</h2>
  <p>For privacy questions, use the email listed on the domain WHOIS / hosting account for <code>eleons-wiki.online</code>, or open an issue on the public GitHub repository that hosts this site.</p>
</section>
"""
        return page(
            path="/privacy-policy/",
            title="Privacy Policy — Eleons Wiki",
            description="Privacy Policy for Eleons Wiki (eleons-wiki.online): logs, cookies, ads, children, and external links.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/privacy-policy/", "Privacy Policy")],
        )
    if kind == "terms":
        body = f"""
<h1>Terms of Service</h1>
<p class="updated">Last updated {UPDATED}</p>
<p>By browsing {escape(BRAND)}, you agree to these terms.</p>
<section class="section">
  <h2>Unofficial fan site</h2>
  <p>This site is an independent fan resource about Eleons on Roblox. It is <strong>not affiliated with, endorsed by, or sponsored by</strong> Eleon Co., Roblox Corporation, or their partners.</p>
</section>
<section class="section">
  <h2>No warranty</h2>
  <p>Guides, tier lists, type charts, codes, and odds are provided <strong>as-is</strong>. Eleons is in Beta; numbers and systems change. Always verify in the live game and official Discord. We are not liable for lost progress, spent Robux, or decisions you make from wiki pages.</p>
</section>
<section class="section">
  <h2>Acceptable use</h2>
  <p>Do not use this site to promote phishing, account theft, fake game links, paid “middleman” trades for disabled features, or other illegal activity. We may remove or refuse content that harms players.</p>
</section>
<section class="section">
  <h2>Changes</h2>
  <p>We may update these terms by posting a new version on this page.</p>
</section>
"""
        return page(
            path="/terms-of-service/",
            title="Terms of Service — Eleons Wiki",
            description="Terms of Service for Eleons Wiki — unofficial fan site disclaimer and acceptable use.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/terms-of-service/", "Terms of Service")],
        )
    if kind == "copyright":
        body = f"""
<h1>Copyright</h1>
<p class="updated">Last updated {UPDATED}</p>
<section class="section">
  <h2>Third-party rights</h2>
  <p><strong>Roblox</strong> and related marks belong to Roblox Corporation. <strong>Eleons</strong>, Eleon Adventures, Eleon names, logos, and official art belong to <strong>Eleon Co.</strong> and their rights holders. This site is not affiliated with them.</p>
</section>
<section class="section">
  <h2>Our material</h2>
  <p>Original guide text, layout, and illustrative images created for {escape(BRAND)} are produced for this fan resource. Community discussion summaries paraphrase publicly available posts; linked Reddit / news URLs remain owned by their publishers.</p>
</section>
<section class="section">
  <h2>Takedown</h2>
  <p>If you believe something here infringes your copyright, email the site operator with the URL, a description of the work, and proof of ownership. We will review and remove or replace material where appropriate.</p>
</section>
"""
        return page(
            path="/copyright/",
            title="Copyright — Eleons Wiki",
            description="Copyright and trademark notice for Eleons Wiki, including Roblox and Eleon Co. disclaimers.",
            active_nav=None,
            body=body,
            crumbs=[("/", "Home"), ("/copyright/", "Copyright")],
        )
    body = f"""
<section class="hero" style="min-height:220px">
  <img class="hero-media" src="/images/hero.jpg" width="1280" height="720" alt="" />
  <div class="hero-copy">
    <h1>About Eleons Wiki</h1>
    <p class="lede">An unofficial Keepers’ notebook for Eleons on Roblox — built for the searches that spiked at Beta launch.</p>
  </div>
</section>
<section class="section">
  <h2>What this site is</h2>
  <p><strong>{escape(BRAND)}</strong> lives at <code>eleons-wiki.online</code>. It is a static fan wiki: All Eleons, tier list, type chart, starters, catching / shiny / Morfur / gym guides, Discord and Reddit pointers, and the Dec 22 · 4:00 PM EST release notes people kept Googling.</p>
  <p>It is <strong>not</strong> an official Eleon Co. or Roblox product. When the game patches, trust your client and <a href="/discord/">official Discord</a> first.</p>
</section>
<section class="section">
  <h2>How we write guides</h2>
  <ul>
    <li>Cross-check launch-week player guides and tool sites (Destructoid, community wikis, type-chart tools).</li>
    <li>Watch <a href="https://www.reddit.com/r/Eleons/" rel="noopener noreferrer" target="_blank">r/Eleons</a> for pain points (catch odds, shiny grind, early walls).</li>
    <li>Rewrite in original copy — we do not paste other sites verbatim.</li>
    <li>Mark Beta uncertainty instead of inventing base stats.</li>
  </ul>
</section>
<section class="section">
  <h2>Illustrations</h2>
  <p>Hero and section images on this site are original illustrative art for atmosphere. They are not official Eleon Co. key art or in-game screenshots.</p>
  <div class="shot-strip">
    <figure class="shot-frame"><img src="/images/icon.png" width="96" height="96" alt="Wiki mascot icon" loading="lazy" style="aspect-ratio:1/1;object-fit:cover;margin:1rem auto" /><figcaption>Site icon / favicon</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-catch.jpg" width="1280" height="720" alt="" loading="lazy" /><figcaption>Catch mood art</figcaption></figure>
    <figure class="shot-frame"><img src="/images/shot-battle.jpg" width="1280" height="720" alt="" loading="lazy" /><figcaption>Battle mood art</figcaption></figure>
  </div>
</section>
<section class="section">
  <h2>Legal</h2>
  <p><a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms-of-service/">Terms of Service</a> · <a href="/copyright/">Copyright</a></p>
</section>
"""
    return page(
        path="/about/",
        title="About Eleons Wiki — Unofficial Roblox Fan Site",
        description="About Eleons Wiki on eleons-wiki.online — how we research guides, use Reddit/Discord, and stay unofficial.",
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


def build_search_index(urls: list[str], arts: dict) -> list[dict]:
    items: list[dict] = [
        {"title": "Eleons Wiki Home", "url": "/", "blurb": "All Eleons, tier list, type chart, codes, FAQ"},
        {"title": "All Eleons", "url": "/eleons/", "blurb": "Filterable Pedia seed list"},
        {"title": "Tier List", "url": "/tier-list/", "blurb": "Best Eleons ranked for Beta"},
        {"title": "Type Chart", "url": "/type-chart/", "blurb": "17 types and matchups"},
        {"title": "Starters", "url": "/starters/", "blurb": "Scoraptor Cascub Vinuki"},
        {"title": "Codes", "url": "/codes/", "blurb": "Promo codes and free Petal Coins"},
        {"title": "FAQ", "url": "/faq/", "blurb": "Release codes starters shiny Discord"},
        {"title": "Discord", "url": "/discord/", "blurb": "Official discord.gg/eleons"},
        {"title": "Release Date", "url": "/release/", "blurb": "4 PM EST Beta launch times"},
        {"title": "Community", "url": "/community/", "blurb": "Reddit r/Eleons and official links"},
        {"title": "Updates", "url": "/updates/", "blurb": "Beta timeline"},
        {"title": "Guides hub", "url": "/guides/", "blurb": "Beginner catching shiny gym Morfur"},
        {"title": "Search", "url": "/search/", "blurb": "Search this wiki"},
        {"title": "About", "url": "/about/", "blurb": "Unofficial fan wiki"},
    ]
    for path, meta in arts.items():
        items.append(
            {
                "title": meta["h1"],
                "url": path,
                "blurb": meta["description"][:140],
            }
        )
    for name, types, rarity, note, slug in ELEONS_SEED:
        if not slug:
            continue
        items.append(
            {
                "title": name,
                "url": f"/eleons/{slug}/",
                "blurb": f"{types} · {rarity} · {note}",
            }
        )
    # de-dupe by url keeping first
    seen = set()
    out = []
    for it in items:
        if it["url"] in seen:
            continue
        seen.add(it["url"])
        out.append(it)
    return out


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
        ("/faq/", faq_page),
        ("/search/", search_page),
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

    index = build_search_index(urls, arts)
    (ROOT / "search-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("wrote search-index.json", len(index), "entries")

    (ROOT / "robots.txt").write_text(
        "\n".join(
            [
                "User-agent: *",
                "Allow: /",
                "",
                "# AI search / answer crawlers (explicit allow)",
                "User-agent: OAI-SearchBot",
                "Allow: /",
                "",
                "User-agent: GPTBot",
                "Allow: /",
                "",
                "User-agent: ChatGPT-User",
                "Allow: /",
                "",
                "User-agent: PerplexityBot",
                "Allow: /",
                "",
                "User-agent: ClaudeBot",
                "Allow: /",
                "",
                "User-agent: anthropic-ai",
                "Allow: /",
                "",
                "User-agent: Google-Extended",
                "Allow: /",
                "",
                "User-agent: Bingbot",
                "Allow: /",
                "",
                "User-agent: Googlebot",
                "Allow: /",
                "",
                f"Sitemap: {SITE}/sitemap.xml",
                "",
            ]
        ),
        encoding="utf-8",
    )
    (ROOT / "llms.txt").write_text(
        "\n".join(
            [
                "# Eleons Wiki",
                "",
                "> Unofficial Roblox fan wiki for Eleons (formerly Eleon Adventures): all Eleons, tier list, type chart, codes, starters, and Beta guides.",
                "",
                "Eleons is a turn-based creature collector by Eleon Co. on Roblox. This site is not affiliated with Eleon Co. or Roblox.",
                "",
                "## Core pages",
                f"- [Home]({SITE}/): Eleons Roblox Wiki — All Eleons, tier list and type chart",
                f"- [All Eleons]({SITE}/eleons/): Filterable Pedia seed list",
                f"- [Tier list]({SITE}/tier-list/): Best Eleons for Beta progression",
                f"- [Type chart]({SITE}/type-chart/): All 17 types and matchups",
                f"- [Starters]({SITE}/starters/): Scoraptor, Cascub, Vinuki",
                f"- [Codes]({SITE}/codes/): Promo codes status and free Petal Coin rewards",
                f"- [FAQ]({SITE}/faq/): Short answers on release, shinies, Discord, trading",
                "",
                "## Guides",
                f"- [Beginner guide]({SITE}/guides/eleons-beginner-guide/): First hours and route order",
                f"- [First gym]({SITE}/guides/eleons-first-gym/): Dream Keeper Marin",
                f"- [Catching]({SITE}/guides/eleons-catching-guide/): Plates, Hold Back, status odds",
                f"- [Shiny]({SITE}/guides/eleons-shiny-guide/): Odds, charms, Route Survival",
                f"- [Morfur]({SITE}/guides/eleons-morfur-guide/): Evolution stars and best forms",
                f"- [Free rewards]({SITE}/guides/eleons-free-rewards/): Quests and chests without codes",
                "",
                "## Community",
                f"- [Discord]({SITE}/discord/): Official discord.gg/eleons",
                f"- [Community links]({SITE}/community/): Reddit r/Eleons and official socials",
                f"- [Release date]({SITE}/release/): Beta launch at 4:00 PM EST",
                "",
                "## Optional",
                f"- [Sitemap]({SITE}/sitemap.xml)",
                f"- [About]({SITE}/about/)",
                f"- [Privacy]({SITE}/privacy-policy/)",
                "",
            ]
        ),
        encoding="utf-8",
    )
    sitemap(urls)
    print(f"done · {len(urls)} urls · site={SITE}")


if __name__ == "__main__":
    main()
