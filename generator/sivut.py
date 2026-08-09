"""Sivupohjat: yhteinen kehys + valintasivu, yleiskuva, moduulit, tunnit, sanasto,
lopputyöt ja opettajanäkymä. HTML rakennetaan f-stringeillä; per-sivu-data (CI, ptasks)
serialisoidaan json.dumps:lla, joten f-string-aaltosulkeita ei tarvitse tuplata.
"""

import json
from html import escape
from . import nakymat as N
from . import sisalto as S

DOMAIN = 'https://aiperusteet.fi'
OG_IMAGE_DEFAULT = '/assets/og/aiperusteet-og.png'
OG_IMAGE_STARTTI = '/assets/og/aiperusteet-og-startti.png'
OG_IMAGE_BY_VIEW = {
    'kurssi': '/assets/og/aiperusteet-og-kurssi.png',
    'luokka': '/assets/og/aiperusteet-og-luokka.png',
    'opettaja': '/assets/og/aiperusteet-og-opettaja.png',
}

FAVICON = ("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22"
           "%20viewBox%3D%220%200%2024%2024%22%3E%3Ccircle%20cx%3D%2212%22%20cy%3D%2212%22"
           "%20r%3D%2212%22%20fill%3D%22%23FFFFFF%22%2F%3E%3Cg%20transform%3D%22translate"
           "%281.8%2C1.8%29%20scale%280.85%29%22%3E%3Cpath%20d%3D%22M12%2012%20V4.6%20M12"
           "%2012%20L5.6%2017.6%20M12%2012%20L18.4%2017.6%22%20stroke%3D%22%230B0F1A%22"
           "%20stroke-width%3D%221.5%22%20fill%3D%22none%22%2F%3E%3Ccircle%20cx%3D%2212%22"
           "%20cy%3D%2212%22%20r%3D%222.7%22%20fill%3D%22%230B0F1A%22%2F%3E%3Ccircle%20cx"
           "%3D%2212%22%20cy%3D%224.6%22%20r%3D%222.05%22%20fill%3D%22%230B0F1A%22%2F%3E"
           "%3Ccircle%20cx%3D%225.6%22%20cy%3D%2217.6%22%20r%3D%222.05%22%20fill%3D%22"
           "%230B0F1A%22%2F%3E%3Ccircle%20cx%3D%2218.4%22%20cy%3D%2217.6%22%20r%3D%222.05"
           "%22%20fill%3D%22%230B0F1A%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E")

FONTS_URL = ('https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;'
             '0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&family=Hanken+Grotesk:wght@400;500;600;700&'
             'family=JetBrains+Mono:wght@400;500&display=swap')

# Kirjasimet ladataan render-blocking-tilan ohi: preload + media="print"-kikka vapauttaa
# ensimmäisen maalauksen odottamasta Google Fontsin vastausta (LCP-parannus). URL:ssä on jo
# display=swap, joten teksti näkyy heti fallback-fontilla ja vaihtuu ilman layout-hyppyä.
FONTS = (f'<link rel="preconnect" href="https://fonts.googleapis.com">'
         f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         f'<link rel="preload" as="style" href="{FONTS_URL}">'
         f'<link rel="stylesheet" href="{FONTS_URL}" media="print" onload="this.media=\'all\'">'
         f'<noscript><link rel="stylesheet" href="{FONTS_URL}"></noscript>')

LOGO_SVG = ('<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">'
            '<path d="M12 12 V4.6 M12 12 L5.6 17.6 M12 12 L18.4 17.6" stroke="currentColor" stroke-width="1.5"/>'
            '<circle cx="12" cy="12" r="2.7" fill="currentColor"/><circle cx="12" cy="4.6" r="2.05" fill="currentColor"/>'
            '<circle cx="5.6" cy="17.6" r="2.05" fill="currentColor"/><circle cx="18.4" cy="17.6" r="2.05" fill="currentColor"/></svg>')

VIEW_META = {
    'kurssi':  {'home': '/kurssi/',  'label': 'Verkkokurssi'},
    'luokka':  {'home': '/luokka/',  'label': 'Luokkaversio'},
    'opettaja': {'home': '/opettaja/', 'label': 'Opettajan opas'},
}

TOTAL = len(N.ALL_IDS)
COURSE = N.KURSSI['kurssi']
AUDIENCE_PROMISE = COURSE['yleisolupaus']
# Meta-kuvaus on tarkoituksella eri teksti kuin yleisolupaus: jälkimmäinen on sivulla
# luettavaa leipätekstiä (414 merkkiä), joka meta-kuvauksena katkeaisi hakutuloksissa
# (~155) ja somekorteissa (~125). Fallback pitää generaattorin toimivana, jos kenttä
# puuttuu vanhemmasta kurssi.yaml-versiosta.
META_DESCRIPTION = COURSE.get('meta_kuvaus') or AUDIENCE_PROMISE
PREREQUISITES = COURSE['esitiedot']
SCOPE_DESCRIPTION = COURSE['laajuuskuvaus']
EDUCATIONAL_LEVEL = COURSE['educational_level']

# Lookup id -> lesson dict (järjestyksessä)
_BY_ID = {l['id']: l for l in N.ALL_LESSONS}


def _topbar(show_progress=True, context_label=None):
    right = (
        '<div class="topbar-right">'
        '<div class="progress-bar"><div class="progress-fill" id="pb"></div></div>'
        f'<div class="progress-text" id="pt">0/{TOTAL}</div>'
        '</div>'
    ) if show_progress else (
        f'<div class="startti-topbar-label">{escape(context_label or "AI-startti · noin 2 h")}</div>'
    )
    return (
        '<nav class="topbar">'
        '<a class="logo-group" href="/" style="text-decoration:none">'
        f'<span class="brand-mark">{LOGO_SVG}</span>'
        '<div class="logo-text"><span class="logo-main">Tekoälyn <b>perusteet</b></span></div>'
        '</a>'
        f'{right}</nav>'
    )


CONSENT = (
    '<div id="consent-banner" role="dialog" aria-label="Evästeasetukset" aria-live="polite">'
    '<span>Sivusto käyttää Google Analyticsia kävijätilastointiin. '
    'Analytiikkaevästeet otetaan käyttöön vain hyväksynnälläsi.</span>'
    '<div class="consent-actions">'
    '<button class="consent-accept" onclick="consentChoice(\'granted\')">Hyväksy</button>'
    '<button class="consent-decline" onclick="consentChoice(\'denied\')">Vain välttämättömät</button>'
    '</div></div>'
)

FOOTER = ('<footer class="site-footer">© Matti Seise · Avoin kurssi — saa käyttää ja muokata · '
          'Tekoälykoulutukset organisaatioille: '
          '<a href="https://seise.org/?utm_source=ai-perusteet&utm_medium=referral&utm_campaign=kurssi" '
          'target="_blank" rel="noopener">seise.org</a></footer>')


SITE_NAME = 'AI · Perusteet'
LICENSE_URL = 'https://creativecommons.org/licenses/by-sa/4.0/'

# Tekijäentiteetti (GEO/SEO): sitoo kurssin tunnistettavaan henkilöön ja hänen muihin
# profiileihinsa. sameAs on se signaali, jolla hakukoneet ja kielimallit yhdistävät
# kurssin, seise.orgin ja LinkedIn-profiilin samaksi toimijaksi.
AUTHOR = {
    '@type': 'Person',
    'name': 'Matti Seise',
    'url': 'https://seise.org/',
    'sameAs': [
        'https://seise.org/',
        'https://www.linkedin.com/in/mattiseise',
    ],
}
PROVIDER = {'@type': 'Organization', 'name': SITE_NAME, 'url': DOMAIN,
            'founder': AUTHOR, 'sameAs': ['https://seise.org/']}


def _jsonld_html(json_ld):
    if not json_ld:
        return ''
    blocks = json_ld if isinstance(json_ld, list) else [json_ld]
    out = []
    for obj in blocks:
        j = json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')
        out.append(f'<script type="application/ld+json">{j}</script>')
    return '\n'.join(out)


def page_shell(title, description, canonical_path, body, ci=None, include_practice=False,
               extra_head='', pre_body_script='', og_type='website', json_ld=None, og_image=None,
               canonical_override=None, lang='fi', alternates=None, show_progress=True,
               topbar_context=None, og_alt=None):
    """Rakentaa täyden HTML-dokumentin. ci = dict → window.CI inline-config.

    canonical_override: kanoninen polku, jos sivu on tietoinen duplikaatti toisesta
        näkymästä (luokka/tunti-NN → kurssi/tunti-NN). Vaikuttaa sekä rel=canonicaliin,
        og:url:iin että sitemapin koostamiseen (generate_site.py lukee canonicalin HTML:stä).
    alternates: [(hreflang, polku)] → rel=alternate-linkit kieliversioille.
    """
    ci = ci or {}
    if show_progress:
        ci.setdefault('allIds', N.ALL_IDS)
    ci_json = json.dumps(ci, ensure_ascii=False).replace('</', '<\\/')
    canonical = DOMAIN + (canonical_override or canonical_path)
    desc = S.esc_attr(description)
    title_a = S.esc_attr(title)
    og_img = DOMAIN + (og_image or OG_IMAGE_DEFAULT)
    og_alt_text = og_alt or f'{SITE_NAME} — tekoälyn perusteet -verkkokurssi'
    social = '\n'.join((
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:site_name" content="{S.esc_attr(SITE_NAME)}">',
        '<meta property="og:locale" content="fi_FI">',
        f'<meta property="og:title" content="{title_a}">',
        f'<meta property="og:description" content="{desc}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:image" content="{og_img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{S.esc_attr(og_alt_text)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title_a}">',
        f'<meta name="twitter:description" content="{desc}">',
        f'<meta name="twitter:image" content="{og_img}">',
    ))
    ld_html = _jsonld_html(json_ld)
    alt_html = '\n'.join(
        f'<link rel="alternate" hreflang="{hl}" href="{DOMAIN}{p}">' for hl, p in (alternates or []))
    scripts = []
    # Mermaid ladataan vain jos sivulla on oikeasti kaavio. Kirjasto on ~1 MB CDN:stä, ja
    # se haettiin aiemmin joka sivulle vaikka yhdelläkään ei ole mermaid-lohkoa.
    if 'class="mermaid"' in body:
        scripts.append('<script defer src="https://cdn.jsdelivr.net/npm/mermaid@11.12.0/dist/mermaid.min.js"></script>')
    if include_practice:
        scripts.append('<script src="/assets/practice.js"></script>')
    scripts.append(f'<script>window.CI={ci_json};</script>')
    scripts.append('<script src="/assets/site.js"></script>')
    scripts_html = '\n'.join(scripts)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="google-site-verification" content="40PEbUdB2o-sX8ibIU6TqrFwksYDFy5XrP465BNnVDw">
<title>{title_a}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{alt_html}
{social}
{ld_html}
<link rel="icon" type="image/svg+xml" href="{FAVICON}">
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
{extra_head}
</head>
<body>
{pre_body_script}
{_topbar(show_progress=show_progress, context_label=topbar_context)}
{body}
{FOOTER}
{CONSENT}
{scripts_html}
</body>
</html>'''


# ==================== TUNTISIVUT ====================

def _view_switch(view, kansio):
    if view == 'opettaja':
        opts = [('kurssi', 'Verkkokurssi'), ('luokka', 'Luokkaversio'), ('opettaja', 'Opettajan opas')]
    else:
        opts = [('kurssi', 'Verkkokurssi'), ('luokka', 'Luokkaversio')]
    parts = ['<div class="view-switch"><span class="vs-lab">Näkymä</span>']
    for v, lbl in opts:
        on = ' on' if v == view else ''
        href = f'/{v}/tunti-{kansio}/'
        parts.append(f'<a class="vw{on}" href="{href}" data-view="{v}">{lbl}</a>')
    parts.append('</div>')
    return ''.join(parts)


def _duration_badge(lesson, view):
    is_a = lesson['tyyppi'] == 'assessment'
    if is_a:
        if view == 'kurssi':
            return ('<span class="badge badge-assess">★ Arviointi · ohjeet n. 10 min '
                    '· työskentely n. 80 min · yhteensä n. 90 min</span>')
        return '<span class="badge badge-assess">★ Arviointi · 90 min oppitunti</span>'
    if view == 'kurssi':
        ldir = N.lesson_dir(lesson['kansio'])
        teoria = S.read_file(N.os.path.join(ldir, 'teoria.md'))
        sanasto = S.read_file(N.os.path.join(ldir, 'sanasto.md'))
        harjoittele = S.read_file(N.os.path.join(ldir, 'harjoittele.md'))

        # Itsenäisen opiskelun lukuaika on tarkoituksella rauhallisempi kuin
        # pelkkä tekstin silmäily. Harjoittelun arvio perustuu tehtävämäärään,
        # ja lopputyön askel näytetään omana työvaiheenaan. Näin pitkä tunti
        # ei enää näytä harhaanjohtavasti 5–10 minuutin kokonaisuudelta.
        reading_mins = S.reading_time_min(teoria, sanasto, wpm=160)
        task_count = len(S.TASK_BLOCK_RE.findall(harjoittele))
        practice_mins = max(15, task_count * 4) if task_count else 0
        output_mins = 25 if lesson.get('lopputyon_askel') else 0
        total_mins = reading_mins + practice_mins + output_mins

        parts = [f'Teoria n. {reading_mins} min']
        if practice_mins:
            parts.append(f'harjoittelu n. {practice_mins} min')
        if output_mins:
            parts.append(f'lopputyön askel n. {output_mins} min')
        parts.append(f'yhteensä n. {total_mins} min')
        return f'<span class="badge badge-type">{" · ".join(parts)}</span>'
    return '<span class="badge badge-type">90 min oppitunti</span>'


def _tunti_label(view, num):
    if view == 'kurssi':
        return f'Osa {num}/{TOTAL}'
    return f'Oppitunti {num}'


def _breadcrumb(view, lesson, num):
    vm = VIEW_META[view]
    module_title = lesson['osp_title']
    if view == 'kurssi':
        mod_link = f'<a class="bc-link" href="/kurssi/{lesson["slug"]}/">{module_title}</a>'
    else:
        mod_link = f'<span>{module_title}</span>'
    return (
        '<div class="breadcrumb">'
        f'<a class="bc-link" href="{vm["home"]}">{vm["label"]}</a>'
        '<span>›</span>'
        f'{mod_link}'
        '<span>›</span>'
        f'<span>{_tunti_label(view, num)}</span>'
        '</div>'
    )


def _thinking_steps(details=None, active=None, labelled_by=None):
    """Renderöi kurssin viisi ajatteluliikettä yhteisestä manifestidatasta."""
    details = details or {}
    label_attr = f' aria-labelledby="{escape(labelled_by)}"' if labelled_by else ''
    items = []
    for move in N.AJATTELU['liikkeet']:
        mid = move['id']
        is_active = mid == active
        active_cls = ' is-active' if is_active else ''
        current = ' aria-current="step"' if is_active else ''
        description = details.get(mid, move['ohje'])
        items.append(
            f'<li class="thinking-step{active_cls}"{current}>'
            f'<span class="thinking-step__name">{escape(move["nimi"])}</span>'
            f'<span class="thinking-step__desc">{escape(description)}</span>'
            '</li>'
        )
    return (
        f'<div class="thinking-path__scroller" role="region" tabindex="0"{label_attr}>'
        f'<ol class="thinking-path__steps">{"".join(items)}</ol>'
        '</div>'
    )


def _course_thinking_path():
    title_id = 'course-thinking-title'
    demo_title_id = 'course-thinking-demo-title'
    demo_desc_id = 'course-thinking-demo-desc'
    nodes = []
    mobile_nodes = []
    for index, move in enumerate(N.AJATTELU['liikkeet'], start=1):
        delay = 0.5 + (index - 1) * 2.2
        color = ('#46C7CF', '#7FD0A8', '#FFD79A', '#F0A38C', '#C9B7F1')[index - 1]
        nodes.append(
            f'<div class="course-thinking-node course-thinking-node--{index}" '
            f'style="--ctg-delay:{delay:.1f}s;--ctg-accent:{color}">'
            f'<span class="course-thinking-node__index">{index:02d}</span>'
            f'<strong>{escape(move["nimi"])}</strong>'
            f'<span>{escape(move["ohje"])}</span>'
            '</div>'
        )
        mobile_nodes.append(
            f'<li class="ai-demo__mobile-node"><strong>{escape(move["nimi"])}</strong> — '
            f'{escape(move["ohje"])}</li>'
        )
    flow = []
    for index, node in enumerate(nodes):
        flow.append(node)
        if index < len(nodes) - 1:
            edge_delay = 1.8 + index * 2.2
            flow.append(
                f'<span class="course-thinking-edge" style="--ctg-delay:{edge_delay:.1f}s" '
                'aria-hidden="true"></span>'
            )
    return (
        '<section class="thinking-path thinking-path--course">'
        '<div class="thinking-path__eyebrow">Kurssin ajattelutapa</div>'
        f'<h2 id="{title_id}">Näin opit ajattelemaan</h2>'
        f'<p class="thinking-path__lead">{escape(N.AJATTELU["lupaus"])}</p>'
        '<figure class="ai-demo course-thinking-demo" data-demo-id="course-thinking-01" '
        'data-demo-kind="static">'
        f'<span class="ai-demo__tag ai-demo__title" id="{demo_title_id}">'
        '// havainto kulkee viiden työvaiheen läpi — ja palaa tarvittaessa</span>'
        '<div class="ai-demo__stage ai-demo__viewport" '
        'style="display:flex;align-items:center;justify-content:center;height:300px">'
        f'<div class="course-thinking-graph" data-once role="img" '
        f'aria-labelledby="{demo_title_id}" aria-describedby="{demo_desc_id}">'
        f'<span class="sr-only" id="{demo_desc_id}">Ajattelupolku etenee '
        f'{escape(N.AJATTELU["liikkeet"][0]["nimi"])}-vaiheesta '
        f'{escape(N.AJATTELU["liikkeet"][-1]["nimi"])}-vaiheeseen. Uusi havainto voi '
        'palauttaa sinut aiempaan vaiheeseen.</span>'
        f'<div class="course-thinking-flow" aria-hidden="true">{"".join(flow)}</div>'
        '<svg class="course-thinking-return" viewBox="0 0 900 94" aria-hidden="true">'
        '<defs><marker id="course-thinking-arrow" markerWidth="8" markerHeight="8" refX="7" '
        'refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#46C7CF"></path>'
        '</marker></defs>'
        '<path class="course-thinking-return__path" pathLength="1" '
        'd="M 824 9 C 805 78, 605 86, 454 24" '
        'marker-end="url(#course-thinking-arrow)"></path></svg>'
        '<span class="course-thinking-return__label" aria-hidden="true">'
        'uusi havainto → palaa tarvittaessa aiempaan vaiheeseen</span>'
        '</div>'
        '<div class="ai-demo__mobile-model ai-demo__mobile-model--loop course-thinking-mobile">'
        '<span class="ai-demo__mobile-kicker">AJATTELUPOLKU</span>'
        f'<ol class="ai-demo__mobile-steps">{"".join(mobile_nodes)}</ol></div>'
        '</div>'
        '<figcaption class="ai-demo__cap">Ajattelu etenee tunnistamisesta perusteluun, mutta '
        'polku ei ole yksisuuntainen. Jos testi tai arviointi paljastaa puutteen, palaa siihen '
        'vaiheeseen, jossa voit tarkentaa havaintoa tai ratkaisua.</figcaption>'
        '</figure>'
        '</section>'
    )


def _module_thinking_path(osp):
    title_id = f'module-{escape(osp["id"])}-thinking-title'
    return (
        '<section class="thinking-path thinking-path--module">'
        '<div class="thinking-path__eyebrow">Moduulin ajattelukaari</div>'
        f'<h2 id="{title_id}">Tunnistamisesta perusteltuun lopputuotokseen</h2>'
        f'{_thinking_steps(details=osp["ajattelukaari"], labelled_by=title_id)}'
        '</section>'
    )


def _module_notice(osp):
    notice = osp.get('huomio')
    if not notice:
        return ''
    return (
        '<aside class="module-notice" aria-labelledby="module-notice-title">'
        '<div class="module-notice__label" id="module-notice-title">Huomio ennen osiota</div>'
        f'<p>{escape(notice)}</p>'
        '</aside>'
    )


def _lesson_thinking_path(lesson):
    thought = lesson['ajattelu']
    items = []
    for index, move in enumerate(N.AJATTELU['liikkeet'], 1):
        is_active = move['id'] == thought['painotus']
        active_cls = ' is-active' if is_active else ''
        current = ' aria-current="step"' if is_active else ''
        items.append(
            f'<li class="lesson-thinking-step{active_cls}"{current}>'
            f'<span class="lesson-thinking-step__index" aria-hidden="true">{index}</span>'
            f'<span class="lesson-thinking-step__name">{escape(move["nimi"])}</span>'
            '</li>'
        )
    return (
        '<aside class="thinking-path thinking-path--lesson" aria-label="Ajattelun selkäranka">'
        '<div class="thinking-path__lesson-inner">'
        '<ol class="lesson-thinking-steps" aria-label="Ajattelun vaiheet">'
        f'{"".join(items)}</ol>'
        '<p class="thinking-path__question">'
        '<span class="thinking-path__question-label">Ajattelukysymys</span>'
        f'<span>{escape(thought["kysymys"])}</span></p>'
        '</div></aside>'
    )


def build_tunti_page(lesson, view):
    num = N.ALL_IDS.index(lesson['id']) + 1
    idx = num - 1
    kansio = lesson['kansio']
    is_a = lesson['tyyppi'] == 'assessment'
    blocks = N.build_lesson_blocks(lesson, view)

    # ptasks (harjoittele-lohkon tehtävät)
    ptasks = None
    for b in blocks:
        if b['block'] == 'harjoittele' and b['tasks']:
            ptasks = b['tasks']

    # --- Oppimispolun ohjaus (kurssi/luokka) -------------------------------
    # Ketju johdetaan näkymän OMASTA lohkojärjestyksestä (kurssi.yaml), koska
    # järjestys ja lohkot eroavat näkymittäin: kurssissa työlohkot ovat
    # harjoittele + lopputyon-askel, luokassa tehtavat-luokka + harjoittele
    # (luokan Tehtävät-välilehti sisältää saman osatuotoksen, jonka kurssi-
    # näkymä nostaa omaksi ★-välilehdekseen). Arviointitunneilla 18/27 luokka-
    # näkymän ainoa työlohko on Tehtävät — juuri ne ovat lopputyön palautus-
    # tunnit, joten ne tarvitsevat ohjauksen kaikkein eniten.
    # Pehmeä ohjaus: mitään ei estetä, vain visuaalinen hierarkia elää.
    WORK_BLOCKS = ('tehtavat-luokka', 'harjoittele', 'lopputyon-askel')
    work = ([b for b in blocks if b['block'] in WORK_BLOCKS]
            if view in ('kurssi', 'luokka') else [])
    guide = bool(work)
    next_url = ''
    if idx < TOTAL - 1:
        next_url = f'/{view}/tunti-{N.ALL_LESSONS[idx + 1]["kansio"]}/'

    def _next_card(target, gated):
        """Kortti, joka ohjaa ketjun seuraavaan työlohkoon."""
        blk = target['block']
        if blk == 'harjoittele':
            desc = f'<span data-flow-count>{len(ptasks or [])} tehtävää</span>'
            cta = 'Siirry harjoituksiin →'
        elif blk == 'lopputyon-askel':
            desc = '<span>Osatuotos, joka kerryttää lopputyötäsi</span>'
            cta = 'Avaa lopputyön askel →'
        else:
            desc = ('<span>Tunnin tehtävät — sisältää lopputyön askeleen</span>'
                    if lesson.get('lopputyon_askel')
                    else '<span>Tunnin tehtävät ja tuotokset</span>')
            cta = 'Siirry tehtäviin →'
        attrs = ' data-flow-gate="practice" hidden' if gated else ''
        return (f'<div class="practice-bridge"{attrs}>'
                f'<div class="pb-txt"><b>Seuraavaksi: {target["label"]}</b>{desc}</div>'
                '<button type="button" class="btn btn-primary" '
                f'onclick="showTab(\'{target["anchor"]}\')">{cta}</button></div>')

    def _complete_card(last_block, gated):
        """Ketjun päätekortti: merkintä + seuraava tunti."""
        if last_block == 'lopputyon-askel':
            head, txt = ('Tunnin lopputyöosuus valmis?',
                         'Tallenna osatuotos työkirjaasi — se on osa lopputyötäsi. '
                         'Merkitse tunti sitten suoritetuksi.')
        elif last_block == 'tehtavat-luokka':
            head, txt = ('Tunnin tehtävät tehty?',
                         'Tallenna tuotoksesi työkirjaasi ja merkitse tunti suoritetuksi.')
        else:
            head, txt = ('Kaikki tehtävät tehty ✓',
                         'Hieno työ. Palaa vielä tunnin ajattelukysymykseen ja merkitse '
                         'tunti sitten suoritetuksi.')
        next_a = (f'<a class="btn btn-primary" href="{next_url}">Seuraava tunti →</a>'
                  if next_url else '')
        attrs = ' data-flow-gate="practice" hidden' if gated else ''
        return (f'<div class="practice-complete"{attrs}>'
                f'<b>{head}</b><span>{txt}</span><div class="pc-actions">'
                f'<button type="button" class="done-btn" onclick="toggleDone(\'{lesson["id"]}\')">'
                f'Merkitse suoritetuksi</button>{next_a}</div></div>')

    # Kortti kunkin lohkon loppuun: teoria → 1. työlohko → … → päätekortti.
    # Navigointikortit ovat AINA näkyvissä — lopputyön askel on kurssin
    # suorittamisen kannalta liian tärkeä piilotettavaksi harjoitusten taakse.
    # Portitus koskee vain päätekorttia harjoittelun jälkeen, koska sen väite
    # ("Kaikki tehtävät tehty ✓") on tosi vasta silloin.
    extras = {}
    if guide:
        extras['teoria'] = _next_card(work[0], gated=False)
        for i, b in enumerate(work):
            last = i + 1 >= len(work)
            extras[b['block']] = (_next_card(work[i + 1], gated=False)
                                  if not last
                                  else _complete_card(b['block'],
                                                      gated=b['block'] == 'harjoittele'))

    # Tabit + panelit
    tab_btns, panels = [], []
    for i, b in enumerate(blocks):
        act = ' active' if i == 0 else ''
        selected = 'true' if i == 0 else 'false'
        tabindex = '0' if i == 0 else '-1'
        tab_id = f'tab-{lesson["id"]}-{b["anchor"]}'
        panel_id = f'panel-{lesson["id"]}-{b["anchor"]}'
        count = (' <span class="tab-count" data-practice-tabcount hidden></span>'
                 if guide and b['block'] == 'harjoittele' else '')
        tab_btns.append(
            f'<button id="{tab_id}" class="tab-btn{act}" role="tab" '
            f'aria-selected="{selected}" aria-controls="{panel_id}" tabindex="{tabindex}" '
            f'data-tab="{b["anchor"]}" onclick="showTab(\'{b["anchor"]}\')">'
            f'{b["icon"]}<span>{b["label"]}</span>{count}</button>')
        hidden = '' if i == 0 else ' hidden'
        extra = extras.get(b['block'], '')
        panels.append(
            f'<div id="{panel_id}" class="panel{act}" role="tabpanel" '
            f'aria-labelledby="{tab_id}" data-tab="{b["anchor"]}"{hidden}>{b["html"]}{extra}</div>')

    header = (
        '<div id="lesson-header" class="lesson-header">'
        f'{_breadcrumb(view, lesson, num)}'
        f'<div class="lesson-title">{lesson["otsikko"]}</div>'
        '<div class="lesson-badges">'
        f'<span class="badge badge-osp">{lesson["osp_title"]}</span>'
        f'{_duration_badge(lesson, view)}'
        '</div>'
        f'{_view_switch(view, kansio)}'
        '</div>'
    )

    # Opettajan jakostrippi
    strip = ''
    if view == 'opettaja':
        luokka_url = f'/luokka/tunti-{kansio}/'
        strip = (
            '<div class="lesson-strip"><div class="share-box">'
            '<div class="sb-txt"><b>Jaa tämä tunti opiskelijoille</b>'
            '<span>Opiskelijat näkevät luokkaversion: teoria, tehtävät, harjoittele, sanasto ja diat.</span></div>'
            f'<a class="sb-go" href="{luokka_url}" data-view="luokka">Avaa luokkaversio →</a>'
            f'<button type="button" onclick="copyShare(this)" data-url="{luokka_url}">Kopioi linkki</button>'
            '</div></div>'
        )

    # Footer: nav + (kurssi/luokka) merkitse suoritetuksi
    prev_html = '<button class="btn" disabled>← Edellinen</button>'
    next_html = '<button class="btn btn-primary" disabled>Seuraava →</button>'
    if idx > 0:
        p = N.ALL_LESSONS[idx - 1]
        prev_html = f'<a class="btn" href="/{view}/tunti-{p["kansio"]}/">← Edellinen</a>'
    if idx < TOTAL - 1:
        nx = N.ALL_LESSONS[idx + 1]
        next_html = f'<a class="btn btn-primary" href="/{view}/tunti-{nx["kansio"]}/">Seuraava →</a>'
    done_html = ''
    if view in ('kurssi', 'luokka'):
        done_html = (f'<button class="done-btn" onclick="toggleDone(\'{lesson["id"]}\')">'
                     'Merkitse suoritetuksi</button>')
    chip_html = ''
    if guide and ptasks:  # chip näyttää mitattavan Harjoittele-tilan
        chip_html = ('<button type="button" class="practice-chip" data-practice-chip hidden '
                     'onclick="showTab(\'harjoittele\')">Harjoittele · '
                     '<span data-practice-chip-count></span></button>')
    footer = (
        '<div id="lesson-footer" class="lesson-footer">'
        f'<div class="nav-buttons">{prev_html}{next_html}</div>'
        f'{chip_html}{done_html}'
        '</div>'
    )

    body = (
        '<div id="lesson" class="lesson-view active">'
        f'{header}{_lesson_thinking_path(lesson)}{strip}'
        f'<div id="lesson-tabs" class="lesson-tabs" role="tablist" aria-label="Oppitunnin sisältö">{"".join(tab_btns)}</div>'
        f'<div id="lesson-panels" class="lesson-panels rv-tech">{"".join(panels)}</div>'
        f'{footer}</div>'
    )

    ci = {'view': view, 'lid': lesson['id'], 'num': num, 'title': lesson['otsikko']}
    if ptasks is not None:
        ci['ptasks'] = ptasks
    vm = VIEW_META[view]
    title = f'{lesson["otsikko"]} — {vm["label"]} — AI · Perusteet'
    # Meta description: teorian ensimmäinen leipätekstikappale (SEO); jos puuttuu, geneerinen.
    variant = N.NAKYMAT[view]['lopputyo_variantti']
    teoria_raw = S.read_file(N.os.path.join(N.lesson_dir(kansio), 'teoria.md'))
    teoria_txt = S.filter_variants(teoria_raw, variant, source=f'tunnit/{kansio}/teoria.md')
    desc = S.excerpt(teoria_txt, 160) or (
        f'{lesson["otsikko"]}. {vm["label"]}, AI · Perusteet -verkkokurssi tekoälyn perusteista.')
    canonical = f'/{view}/tunti-{kansio}/'
    # Luokkaversion tuntisivu on 89-99 % samaa tekstiä kuin kurssiversion: teoria on jaettu,
    # erona vain luokkatehtävät ja diat. Kaksi lähes identtistä URLia kilpailisi samoista
    # hauista, joten luokkasivu kanonisoidaan kurssiversioon. Luokkaversioon tullaan
    # opettajan linkistä eikä haussa, joten orgaanista näkyvyyttä ei menetetä.
    canon_override = f'/kurssi/tunti-{kansio}/' if view == 'luokka' else None
    json_ld = _tunti_jsonld(lesson, view, num, canon_override or canonical, desc)
    return page_shell(title, desc, canonical, body, ci=ci, include_practice=(ptasks is not None),
                      og_type='article', json_ld=json_ld, og_image=OG_IMAGE_BY_VIEW.get(view),
                      canonical_override=canon_override)


def _tunti_jsonld(lesson, view, num, canonical, desc):
    """LearningResource + BreadcrumbList tuntisivulle."""
    vm = VIEW_META[view]
    learning = {
        '@context': 'https://schema.org',
        '@type': 'LearningResource',
        'name': lesson['otsikko'],
        'description': desc,
        'url': DOMAIN + canonical,
        'isPartOf': {'@type': 'Course', 'name': SITE_NAME, 'url': f'{DOMAIN}/kurssi/'},
        'author': AUTHOR,
        'inLanguage': 'fi',
        'license': LICENSE_URL,
        'isAccessibleForFree': True,
        'educationalLevel': EDUCATIONAL_LEVEL,
        'learningResourceType': ('Arviointitehtävä' if lesson['tyyppi'] == 'assessment' else 'Oppitunti'),
    }
    crumbs = [{'@type': 'ListItem', 'position': 1, 'name': vm['label'], 'item': DOMAIN + vm['home']}]
    if view == 'kurssi':
        crumbs.append({'@type': 'ListItem', 'position': 2, 'name': lesson['osp_title'],
                       'item': f'{DOMAIN}/kurssi/{lesson["slug"]}/'})
    else:
        crumbs.append({'@type': 'ListItem', 'position': 2, 'name': lesson['osp_title']})
    crumbs.append({'@type': 'ListItem', 'position': 3, 'name': _tunti_label(view, num)})
    breadcrumb = {'@context': 'https://schema.org', '@type': 'BreadcrumbList',
                  'itemListElement': crumbs}
    return [learning, breadcrumb]


# ==================== VALINTASIVU (etusivu) ====================

def build_redirect_map():
    """Vanha hash → uusi URL, generoituna kurssi.yaml:n NN-silmukasta (redirectit.md)."""
    m = {
        'brief-osp1': '/kurssi/teoria/lopputyo/',
        'brief-osp2': '/kurssi/kaytto/lopputyo/',
        'brief-osp3': '/kurssi/agentit/lopputyo/',
    }
    for l in N.ALL_LESSONS:
        nn = l['kansio']
        lid = l['id']
        is_a = l['tyyppi'] == 'assessment'
        m[lid] = f'/kurssi/tunti-{nn}/'
        m[f'{lid}/selfstudy'] = f'/kurssi/tunti-{nn}/'
        m[f'{lid}/stasks'] = f'/luokka/tunti-{nn}/#tehtavat'
        m[f'{lid}/slides'] = f'/luokka/tunti-{nn}/#diat'
        m[f'{lid}/tmats'] = f'/opettaja/tunti-{nn}/'
        if is_a:
            # arviointitunneilta ei ole koskaan syntynyt näitä — kuten tuntematon tab
            m[f'{lid}/practice'] = f'/kurssi/tunti-{nn}/'
            m[f'{lid}/vocab'] = f'/kurssi/tunti-{nn}/'
            m[f'{lid}/tltasks'] = f'/kurssi/tunti-{nn}/'
        else:
            m[f'{lid}/practice'] = f'/kurssi/tunti-{nn}/#harjoittele'
            m[f'{lid}/vocab'] = f'/kurssi/tunti-{nn}/#sanasto'
            m[f'{lid}/tltasks'] = f'/opettaja/tunti-{nn}/'
    return m


def build_index_page():
    redir = build_redirect_map()
    redir_json = json.dumps(redir, ensure_ascii=False)
    # Hash-ohjaus ENNEN sisällön renderöintiä (ja ennen GA-latausta).
    pre = (
        '<script>(function(){'
        f'var R={redir_json};'
        'var h=location.hash.replace(/^#/,"");'
        'if(!h)return;'
        'if(R[h]){location.replace(R[h]);return;}'
        'var m=h.match(/^(lesson-\\d{2})\\//);'
        'if(m&&R[m[1]]){location.replace(R[m[1]]);return;}'
        '})();</script>'
    )
    doors = (
        '<div class="doors">'
        '<a class="door door--primary" href="/kurssi/" data-view="kurssi">'
        '<span class="door-ic">📘</span>'
        '<span class="door-title">Opiskele itsenäisesti</span>'
        '<span class="door-desc">Verkkokurssi omaan tahtiin: teoria, itsetarkistuvat harjoitukset ja sanasto. '
        'Etenemisesi tallentuu selaimeesi.</span>'
        '<span class="door-cta">Aloita kurssi →</span></a>'
        '<a class="door" href="/luokka/" data-view="luokka">'
        '<span class="door-ic">👥</span>'
        '<span class="door-title">Opiskele oppitunnilla</span>'
        '<span class="door-desc">Oppitunnin opiskelijaversio: teoria, luokkatehtävät, harjoittele, sanasto ja diat.</span>'
        '<span class="door-cta">Avaa luokkaversio →</span></a>'
        '<a class="door" href="/opettaja/" data-view="opettaja">'
        '<span class="door-ic">🎓</span>'
        '<span class="door-title">Avaa opettajan aineistot</span>'
        '<span class="door-desc">Kurssiopas ja tuntikohtaiset ohjeet: tuntisuunnitelmat, opettajavetoiset tehtävät, '
        'diat esitystilassa ja arviointi.</span>'
        '<span class="door-cta">Avaa opettajan opas →</span></a>'
        '</div>'
    )
    made_note = (
        '<div class="made-note">'
        '<div class="made-note-kn">Miten tämä kurssi on tehty</div>'
        '<p>Koko kurssi on tuotettu tekoälyn avulla. Ensisijaisena kielimallina on käytetty '
        'Clauden eri malleja, mutta työn aikana on hyödynnetty myös ChatGPT:tä sekä avoimia '
        'kielimalleja.</p>'
        '<p>Claude Coworkin ja Hermes-agenttijärjestelmän muodostama agenttiputki käsitteli '
        'jokaisen oppitunnin monivaiheisesti. Se suunnitteli oppitunnin, tuotti sisällön, '
        'arvioi sitä pedagogisesta näkökulmasta ja teki suomen kielenhuollon.</p>'
        '<p>Kurssin tekijä vastasi kokonaisuuden suunnittelusta, ohjasi agenttiprosessia, '
        'teki tarvittavat muutokset ja hyväksyi jokaisen oppitunnin ennen sen julkaisemista. '
        'Myös tämä verkkosivusto on rakennettu tekoälyn avulla.</p>'
        '<p>Materiaali tarkistetaan ennen julkaisemista, mutta myös tarkistettuun aineistoon '
        'kannattaa suhtautua kriittisesti. Ilmoita havaitsemastasi virheestä tekijälle ja varmista '
        'ajankohtaiset tiedot alkuperäislähteestä. <strong><em>Kriittinen tekoälyn lukutaito on yksi '
        'kurssin keskeisistä tavoitteista.</em></strong></p>'
        '</div>'
    )
    lic_footer = (
        '<footer class="license-footer">'
        '<p>Sisältö on lisensoitu <a href="' + LICENSE_URL + 'deed.fi" '
        'rel="license noopener" target="_blank">Creative Commons Nimeä-JaaSamoin 4.0 '
        '(CC BY-SA 4.0)</a> -lisenssillä — saat käyttää, jakaa ja muokata materiaalia, '
        'kunhan mainitset tekijän ja jaat johdannaiset samalla lisenssillä.</p>'
        '</footer>'
    )
    body = (
        # --intro: kahden palstan hero (ks. site.css) — vain etusivulla
        '<section class="page-hero page-hero--intro"><div class="page-hero-inner">'
        '<div class="eyebrow">AI · Perusteet</div>'
        '<h1>Uusi tekoälyn käyttäjä? Aloita tästä.</h1>'
        '<p>AI-startti vie sinut turvallisesti ensimmäisestä kokeilusta peruskäsitteisiin '
        'ja järkevään käyttöön noin kahdessa tunnissa.</p>'
        '<p>Kun haluat ymmärtää tekoälyä perusteellisemmin, jatka 3 osp:n AI · Perusteet '
        '-kurssille: 27 oppituntia teoriasta agentteihin.</p>'
        '</div></section>'
        '<div class="valinta">'
        '<a class="startti-home-card" href="/startti/">'
        '<span class="startti-home-card__eyebrow">Suositeltu aloitus aivan uudelle käyttäjälle</span>'
        '<span class="startti-home-card__title">AI-startti</span>'
        '<span class="startti-home-card__desc">Tekoäly haltuun kahdessa tunnissa — neljä ydinkäsitettä, '
        'neljä turvallista kokeilua ja yksi toimiva promptiperiaate.</span>'
        '<span class="startti-home-card__cta">Aloita AI-startti →</span></a>'
        '<div class="course-path-label"><span>Seuraava taso</span>'
        '<h2>AI · Perusteet · 35–50 h / 3 osp</h2></div>'
        '<div class="valinta-lead"><p>Varsinainen kurssi on käytettävissä kolmella tavalla: itsenäiseen '
        'opiskeluun, oppitunnille ja opetuksen suunnitteluun. Valitse sinulle sopiva vaihtoehto. '
        'Voit vaihtaa näkymää myöhemmin.</p></div>'
        f'{doors}'
        f'{made_note}'
        '</div>'
        f'{lic_footer}'
    )
    return page_shell(
        'AI-startti ja AI · Perusteet — aloita tekoälyn käytöstä',
        'Aloita tekoälyn käyttö turvallisesti kahdessa tunnissa. Jatka maksuttomalle 3 osp:n AI · Perusteet -verkkokurssille, kun haluat oppia lisää.',
        '/', body, pre_body_script=pre,
        alternates=ALTERNATES,
        og_alt='AI-startti ja AI · Perusteet — maksuttomat tekoälyn oppimateriaalit',
        json_ld=[_startti_jsonld(f'{DOMAIN}/startti/'), _course_jsonld(f'{DOMAIN}/kurssi/')])


def _course_jsonld(url):
    """schema.org Course etusivulle ja /kurssi/-yleiskuvalle."""
    return {
        '@context': 'https://schema.org',
        '@type': 'Course',
        'name': SITE_NAME,
        'description': AUDIENCE_PROMISE,
        'url': url,
        'provider': PROVIDER,
        'author': AUTHOR,
        'creator': AUTHOR,
        'inLanguage': 'fi',
        'isAccessibleForFree': True,
        'license': LICENSE_URL,
        'educationalLevel': EDUCATIONAL_LEVEL,
        'coursePrerequisites': PREREQUISITES,
        'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'online',
                              'courseWorkload': 'PT40H', 'inLanguage': 'fi'},
    }


# ==================== AI-STARTTI: 2 H SISÄÄNTULO ====================

STARTTI = N.STARTTI
STARTTI_DESCRIPTION = STARTTI['kuvaus']


def _startti_switch(view):
    routes = STARTTI['reitit']
    options = [
        ('verkko', 'Itsenäinen', routes['verkko']),
        ('luokka', 'Osallistuja', routes['luokka']),
        ('opettaja', 'Ohjaajan paketti', routes['opettaja']),
    ]
    links = []
    for key, label, href in options:
        on = ' on' if key == view else ''
        links.append(f'<a class="vw{on}" href="{href}">{label}</a>')
    return ('<nav class="view-switch startti-switch" aria-label="AI-startin näkymä">'
            '<span class="vs-lab">Näkymä</span>' + ''.join(links) + '</nav>')


def _startti_course_bridge(label='Haluatko jatkaa perusteellisemmin?', href='/startti/',
                           cta='Aloita AI-startti →'):
    return (
        '<aside class="startti-inline-cta">'
        '<div><span class="startti-inline-cta__eyebrow">Uusi tekoälyn käyttäjä?</span>'
        '<strong>AI-startti — tekoäly haltuun kahdessa tunnissa</strong>'
        f'<span>{escape(label)} Aloita turvallisesta kokeilusta ja neljästä ydinkäsitteestä.</span></div>'
        f'<a class="btn btn-primary" href="{escape(href)}">{escape(cta)}</a>'
        '</aside>'
    )


def _startti_jsonld(url):
    parts = [
        {
            '@type': 'LearningResource',
            'name': part['otsikko'],
            'position': i,
            'timeRequired': 'PT1H',
            'inLanguage': 'fi',
        }
        for i, part in enumerate(N.STARTTI_OSAT, 1)
    ]
    return {
        '@context': 'https://schema.org',
        '@type': 'Course',
        'name': f'{STARTTI["nimi"]} — {STARTTI["alaotsikko"]}',
        'description': STARTTI_DESCRIPTION,
        'url': url,
        'provider': PROVIDER,
        'author': AUTHOR,
        'creator': AUTHOR,
        'inLanguage': 'fi',
        'isAccessibleForFree': True,
        'license': LICENSE_URL,
        'educationalLevel': 'Aivan uusi käyttäjä / aloittelija',
        'coursePrerequisites': 'Ei esitietovaatimuksia.',
        'hasCourseInstance': {
            '@type': 'CourseInstance',
            'courseMode': 'online',
            'courseWorkload': 'PT2H',
            'inLanguage': 'fi',
        },
        'hasPart': parts,
    }


def build_startti_page(view='verkko'):
    """AI-startin itsenäinen tai osallistujanäkymä yhtenä kaksiosaisena sivuna."""
    if view not in ('verkko', 'luokka'):
        raise ValueError(f'Tuntematon AI-startti-näkymä: {view}')
    sections = []
    task_sets = []
    for index, part in enumerate(N.STARTTI_OSAT, 1):
        block_html = []
        for block in N.build_startti_part(part, view):
            if block['block'] == 'teoria':
                block_html.append(
                    '<div class="startti-block startti-block--theory reading">'
                    f'{block["html"]}</div>')
            elif block['block'] == 'tehtavat-luokka':
                block_html.append(
                    '<section class="startti-block startti-block--class" '
                    'aria-label="Luokkatehtävät"><div class="startti-block-kicker">'
                    'Työskennelkää yhdessä</div>' + block['html'] + '</section>')
            elif block['block'] == 'harjoittele':
                task_sets.append({'lid': part['id'], 'tasks': block['tasks'] or []})
                practice_kicker = ('Lisäharjoitukset · tee jos aikaa jää'
                                   if view == 'luokka' else 'Tarkista ymmärryksesi')
                practice_note = (
                    '<p class="startti-extra-note">Nämä interaktiiviset tehtävät ovat '
                    'lisäharjoituksia eivätkä kuulu 60 minuutin peruspolkuun.</p>'
                    if view == 'luokka' else '')
                block_html.append(
                    f'<section class="startti-block startti-block--practice" '
                    f'data-practice-lid="{part["id"]}" aria-label="Lisäharjoitukset">'
                    f'<div class="startti-block-kicker">{practice_kicker}</div>{practice_note}'
                    f'{block["html"]}</section>')
        next_link = ''
        if index < len(N.STARTTI_OSAT):
            next_link = (f'<a class="startti-next" href="#osa-{index + 1}">'
                         f'Seuraavaksi: {escape(N.STARTTI_OSAT[index]["otsikko"])} →</a>')
        sections.append(
            f'<section id="osa-{index}" class="startti-part" aria-labelledby="osa-{index}-title">'
            '<header class="startti-part-header">'
            f'<div class="startti-part-index">Osa {index}/2 · {escape(part["kesto"])}</div>'
            f'<h2 id="osa-{index}-title">{escape(part["otsikko"])}</h2>'
            '</header>'
            f'{"".join(block_html)}{next_link}</section>'
        )
    deck = ''
    if view == 'luokka':
        deck = (
            '<section id="diat" class="startti-part startti-slides" aria-labelledby="startti-slides-title">'
            '<header class="startti-part-header"><div class="startti-part-index">Yhteinen esitys</div>'
            '<h2 id="startti-slides-title">AI-startin diat</h2></header>'
            f'{N.startti_deck_html()}</section>')
    mode_note = (
        'Etene omaan tahtiin. Voit tehdä tehtävät käytössäsi olevalla tekoälypalvelulla '
        'tai arvioida valmiita esimerkkivastauksia ilman kirjautumista.'
        if view == 'verkko' else
        'Tämä on AI-startin osallistujaversio. Seuraa ohjaajan aikataulua ja käytä '
        'harjoituksissa vain keksittyä tai muuten turvalliseksi varmistettua aineistoa.'
    )
    body = (
        '<main class="startti-page">'
        '<section class="page-hero startti-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">AI-startti · noin 2 h</div>'
        '<h1>Tekoäly haltuun kahdessa tunnissa</h1>'
        f'<p>{escape(STARTTI_DESCRIPTION)}</p>{_startti_switch(view)}'
        '</div></section>'
        '<div class="startti-shell">'
        '<nav class="startti-timeline" aria-label="AI-startin osat">'
        '<a href="#osa-1"><span>01</span>Mikä ihmeen tekoäly?<small>60 min</small></a>'
        '<a href="#osa-2"><span>02</span>Näin käytät tekoälyä järkevästi<small>60 min</small></a>'
        '</nav>'
        f'<p class="startti-mode-note">{escape(mode_note)}</p>'
        f'{"".join(sections)}{deck}'
        '</div></main>'
    )
    path = STARTTI['reitit'][view]
    canonical_override = STARTTI['reitit']['verkko'] if view == 'luokka' else None
    title_suffix = 'osallistujaversio' if view == 'luokka' else 'itsenäinen perehdytys'
    ci = {'view': f'startti-{view}', 'starttiTaskSets': task_sets}
    return page_shell(
        f'AI-startti — {title_suffix} tekoälyn käyttöön',
        STARTTI_DESCRIPTION,
        path,
        body,
        ci=ci,
        include_practice=True,
        json_ld=_startti_jsonld(DOMAIN + (canonical_override or path)),
        og_image=OG_IMAGE_STARTTI,
        og_alt='AI-startti — tekoäly haltuun kahdessa tunnissa',
        canonical_override=canonical_override,
        show_progress=False,
        topbar_context='AI-startti · noin 2 h',
    )


def build_startti_teacher_page():
    plan_path = N.os.path.join(N.STARTTI_DIR, 'opettaja', 'tuntisuunnitelma.md')
    tasks_path = N.os.path.join(N.STARTTI_DIR, 'opettaja', 'tehtavat-ohjatut.md')
    plan = S.to_html_with_cards(S.read_file(plan_path), include_h3=True)
    tasks = S.to_html_with_cards(S.read_file(tasks_path), include_h3=False)
    share_url = STARTTI['reitit']['luokka']
    share = (
        '<div class="share-box startti-share"><div class="sb-txt">'
        '<b>Jaa osallistujaversio ryhmälle</b>'
        '<span>Teoria, luokkatehtävät, itsenäiset harjoitukset ja diat samalla sivulla.</span></div>'
        f'<a class="sb-go" href="{share_url}">Avaa osallistujaversio →</a>'
        f'<button type="button" onclick="copyShare(this)" data-url="{share_url}">Kopioi linkki</button>'
        '</div>'
    )
    body = (
        '<main class="startti-page startti-page--teacher">'
        '<section class="page-hero startti-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">AI-startti · ohjaajan paketti</div>'
        '<h1>Valmis 120 minuutin tekoälyperehdytys</h1>'
        '<p>Toteutussuunnitelma, ohjatut tehtävät, turvallinen harjoitusaineisto ja '
        f'diat aivan uusille tekoälyn käyttäjille.</p>{_startti_switch("opettaja")}'
        '</div></section>'
        '<div class="startti-shell">'
        f'{share}'
        '<section class="startti-part" aria-labelledby="teacher-plan-title">'
        '<header class="startti-part-header"><div class="startti-part-index">Ohjaajan suunnitelma</div>'
        '<h2 id="teacher-plan-title">Toteuta AI-startti</h2></header>'
        f'<div class="startti-block reading">{plan}</div></section>'
        '<section class="startti-part" aria-labelledby="teacher-tasks-title">'
        '<header class="startti-part-header"><div class="startti-part-index">Valmiit harjoitukset</div>'
        '<h2 id="teacher-tasks-title">Opettajavetoiset tehtävät</h2></header>'
        f'<div class="startti-block startti-block--class">{tasks}</div></section>'
        '<section class="startti-part startti-slides" aria-labelledby="teacher-slides-title">'
        '<header class="startti-part-header"><div class="startti-part-index">11 diaa</div>'
        '<h2 id="teacher-slides-title">AI-startin diat</h2></header>'
        f'{N.startti_deck_html()}</section>'
        '</div></main>'
    )
    path = STARTTI['reitit']['opettaja']
    teacher_ld = {
        '@context': 'https://schema.org', '@type': 'LearningResource',
        'name': 'AI-startti — ohjaajan paketti',
        'description': 'Valmis 120 minuutin toteutussuunnitelma ja materiaalit tekoälyn ensiperehdytykseen.',
        'url': DOMAIN + path, 'author': AUTHOR, 'inLanguage': 'fi',
        'isAccessibleForFree': True, 'license': LICENSE_URL,
        'learningResourceType': 'Opettajan opas', 'timeRequired': 'PT2H',
    }
    return page_shell(
        'AI-startti — ohjaajan 120 minuutin toteutuspaketti',
        'Valmis kahden tunnin AI-startti ohjaajalle: toteutussuunnitelma, tehtävät, diat ja turvallinen harjoitusaineisto.',
        path, body, ci={'view': 'startti-opettaja'}, json_ld=teacher_ld,
        og_image=OG_IMAGE_STARTTI,
        og_alt='AI-startti — ohjaajan 120 minuutin toteutuspaketti',
        show_progress=False, topbar_context='AI-startti · ohjaajan paketti',
    )


# ==================== KURSSI: YLEISKUVA + MODUULIT ====================

def build_kurssi_overview():
    cards = []
    for osp in N.OSP_BLOCKS:
        ids = ','.join(lid for lid, _, _, _ in osp['lessons'])
        n = len(osp['lessons'])
        cards.append(
            f'<a class="mod-card" href="/kurssi/{osp["slug"]}/" style="--osp-color:{osp["color"]}">'
            f'<div class="mod-kn">{osp["ikoni_kn"]}</div>'
            f'<div class="mod-title">{osp["title"]}</div>'
            f'<div class="mod-sub">{osp["subtitle"]}</div>'
            '<div class="mod-foot">'
            f'<div class="prog-bar"><div class="prog-fill" data-ospfill="{osp["id"]}" '
            f'data-ids="{ids}" style="background:{osp["color"]}"></div></div>'
            f'<span class="mod-count"><span data-osptxt="{osp["id"]}">0 / {n}</span></span>'
            '</div></a>'
        )
    intro_path = N.os.path.join(N.SISALTO, 'aloitus.md')
    intro = S.to_html(S.read_file(intro_path))
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">Verkkokurssi</div>'
        '<h1>AI · Perusteet</h1>'
        f'<p>{AUDIENCE_PROMISE}</p>'
        '</div></section>'
        '<div class="page-body">'
        f'{_startti_course_bridge("Voit tehdä sen ensin tai siirtyä suoraan laajalle kurssille.")}'
        f'{_course_thinking_path()}'
        f'<div class="reading panel active course-start">{intro}</div>'
        f'<div class="mod-grid">{"".join(cards)}</div>'
        '</div>'
    )
    return page_shell('AI · Perusteet — verkkokurssi',
                      META_DESCRIPTION,
                      '/kurssi/', body,
                      json_ld=_course_jsonld(f'{DOMAIN}/kurssi/'),
                      og_image=OG_IMAGE_BY_VIEW['kurssi'])


def build_kurssi_module(osp):
    rows = []
    for lid, title, btype, kansio in osp['lessons']:
        num = N.ALL_IDS.index(lid) + 1
        star = '★' if btype == 'assessment' else num
        rows.append(
            f'<a class="ll-row" href="/kurssi/tunti-{kansio}/" style="--osp-color:{osp["color"]}">'
            f'<span class="ll-num">{star}</span>'
            f'<span class="ll-title">{title}</span>'
            f'<span class="ll-done" data-doneid="{lid}"></span>'
            '</a>'
        )
    final = ''
    if osp.get('lopputyo'):
        final = (
            f'<a class="final-cta" href="/kurssi/{osp["slug"]}/lopputyo/">'
            '<span class="fc-star">★</span>'
            '<span class="fc-txt"><b>Osion lopputyö</b>'
            '<span>Kokoa oppimasi — itsearvioitava lopputyö tähän kokonaisuuteen.</span></span>'
            '</a>'
        )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        f'<div class="eyebrow"><a class="bc-link" href="/kurssi/" style="color:var(--blue)">Verkkokurssi</a> · {osp["ikoni_kn"]}</div>'
        f'<h1>{osp["title"]}</h1>'
        f'<p>{osp["subtitle"]}</p>'
        '</div></section>'
        '<div class="page-body">'
        f'{_module_notice(osp)}'
        f'{_module_thinking_path(osp)}'
        f'<div class="lesson-list" style="--osp-color:{osp["color"]}">{"".join(rows)}</div>'
        f'{final}'
        '</div>'
    )
    return page_shell(f'{osp["title"]} — AI · Perusteet',
                      f'{osp["title"]}: {osp["subtitle"]}. Tekoälyn perusteet -verkkokurssin osa.',
                      f'/kurssi/{osp["slug"]}/', body,
                      og_image=OG_IMAGE_BY_VIEW['kurssi'])


# ==================== LUOKKA: INDEKSI ====================

def build_luokka_index():
    groups = []
    for osp in N.OSP_BLOCKS:
        rows = []
        for lid, title, btype, kansio in osp['lessons']:
            num = N.ALL_IDS.index(lid) + 1
            star = '★' if btype == 'assessment' else num
            rows.append(
                f'<a class="ll-row" href="/luokka/tunti-{kansio}/" style="--osp-color:{osp["color"]}">'
                f'<span class="ll-num">{star}</span>'
                f'<span class="ll-title">{title}</span>'
                f'<span class="ll-done" data-doneid="{lid}"></span></a>'
            )
        final = ''
        if osp.get('lopputyo'):
            final = (f'<a class="final-cta" href="/luokka/{osp["slug"]}/lopputyo/">'
                     '<span class="fc-star">★</span>'
                     '<span class="fc-txt"><b>Osion lopputyö</b>'
                     '<span>Lopputyön tehtävänanto ja palautus.</span></span></a>')
        groups.append(
            f'<div class="ll-group-title">{osp["ikoni_kn"]} · {osp["title"]}</div>'
            f'<div class="lesson-list" style="--osp-color:{osp["color"]}">{"".join(rows)}</div>'
            f'{final}'
        )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">Luokkaversio</div>'
        '<h1>Oppituntien opiskelijaversio</h1>'
        '<p>Valitse oppitunti. Jokainen tunti sisältää teorian, luokkatehtävät, harjoittelun, '
        'sanaston ja diat.</p>'
        '</div></section>'
        f'<div class="page-body">{_startti_course_bridge("Luokkaversio on valmis kahden tunnin perehdytys.", "/luokka/startti/", "Avaa osallistujaversio →")}'
        f'{"".join(groups)}</div>'
    )
    return page_shell('AI · Perusteet — luokkaversio',
                      'Tekoälyn perusteet -kurssin luokkaversio: 27 oppitunnin opiskelijamateriaalit.',
                      '/luokka/', body, og_image=OG_IMAGE_BY_VIEW['luokka'])


# ==================== LOPPUTYÖSIVUT ====================

def build_lopputyo_page(osp, view):
    html = N.lopputyo_html(osp, view)
    vm = VIEW_META[view]
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        f'<div class="eyebrow"><a class="bc-link" href="{vm["home"]}" style="color:var(--blue)">{vm["label"]}</a> · '
        f'{osp["title"]}</div>'
        '<h1>★ Osion lopputyö</h1>'
        f'<p>{osp["title"]} — {osp["subtitle"]}.</p>'
        '</div></section>'
        '<div class="page-body"><div class="reading panel active">'
        f'{html}'
        '</div></div>'
    )
    # Sama duplikaattilogiikka kuin tuntisivuilla: luokkaversion lopputyösivu on 98-99 %
    # samaa tekstiä kuin kurssiversion, joten se kanonisoidaan kurssiversioon.
    canon_override = f'/kurssi/{osp["slug"]}/lopputyo/' if view == 'luokka' else None
    return page_shell(f'Lopputyö — {osp["title"]} — {vm["label"]}',
                      f'{osp["title"]}-osion lopputyön tehtävänanto. {vm["label"]}.',
                      f'/{view}/{osp["slug"]}/lopputyo/', body,
                      og_image=OG_IMAGE_BY_VIEW.get(view),
                      canonical_override=canon_override)


# ==================== ENGLANNINKIELINEN TIIVISTELMÄ ====================

# Kieliversiot ristiinlinkitetään hreflangilla. x-default osoittaa suomenkieliseen
# etusivuun, koska kurssi on suomenkielinen — /en/ on vain tiivistelmä, ei käännös.
ALTERNATES = [('fi', '/'), ('en', '/en/'), ('x-default', '/')]

EN_DESCRIPTION = (
    'AI · Perusteet is a free, openly licensed introductory course on artificial '
    'intelligence, taught in Finnish. 27 lessons across three modules cover how AI '
    'systems work, how to use generative AI tools, and how AI agents operate. '
    'No prior technical background required. Licensed CC BY-SA 4.0.')

# Lyhennetty versio meta-kuvaukseen; EN_DESCRIPTION jää sivun leipätekstiksi.
EN_META_DESCRIPTION = (
    'A free, open introduction to AI — 27 lessons on theory, generative AI tools '
    'and agents. Taught in Finnish, licensed CC BY-SA 4.0.')

EN_MODULES = [
    ('Theory', 'How AI systems actually work',
     'What machine intelligence is and is not, how models are trained, how generative '
     'models produce text, why context changes the answer, the limits of memory, '
     'multimodality, hallucinations and error types, ethics and responsibility.'),
    ('Using AI tools', 'Working with generative AI in practice',
     'Comparing and choosing tools, data protection and local versus cloud execution, '
     'building reusable prompt patterns, using AI as a working partner, and designing, '
     'building and shipping your own assistant bot.'),
    ('Agents', 'AI agents and automation',
     'What separates an agent from a chatbot, ready-made agents, the harness that lets '
     'an agent act, tool use and the Model Context Protocol, and the limits and risks '
     'of delegating work to autonomous systems.'),
]


def build_en_page():
    """/en/ — englanninkielinen tiivistelmä kansainvälistä löydettävyyttä varten.

    Kurssia ei käännetä: suomenkielisyys on sen erottautumistekijä ja käännös
    kaksinkertaistaisi ylläpidon. Tämä sivu kertoo englanniksi mitä kurssi on, kenelle
    se on ja millä lisenssillä sitä saa käyttää — sen verran, että kansainvälinen
    lukija ja kielimalli osaavat sijoittaa sen oikeaan kontekstiin.
    """
    mods = ''.join(
        f'<div class="mod-card" style="--osp-color:{osp["color"]}">'
        f'<div class="mod-title">{escape(title)}</div>'
        f'<div class="mod-sub">{escape(sub)}</div>'
        f'<p style="margin:.75rem 0 0;color:var(--text-muted);font-size:.95rem">{escape(desc)}</p>'
        f'<p style="margin:.6rem 0 0;font-size:.9rem"><a href="/kurssi/{osp["slug"]}/">'
        f'{len(osp["lessons"])} lessons (in Finnish) →</a></p>'
        '</div>'
        for (title, sub, desc), osp in zip(EN_MODULES, N.OSP_BLOCKS)
    )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">In English</div>'
        '<h1>Foundations of AI — an open course in Finnish</h1>'
        f'<p>{escape(EN_DESCRIPTION)}</p>'
        '</div></section>'
        '<div class="page-body">'
        '<div class="reading panel active">'
        '<div class="info-note"><p><strong>Note:</strong> the course itself is written in '
        'Finnish. This page is an English summary, not a translation. If you read Finnish, '
        'start at <a href="/">aiperusteet.fi</a>.</p></div>'
        '<h2>What it is</h2>'
        '<p>A complete, classroom-ready introduction to artificial intelligence for learners '
        'with no technical background. The course teaches both how to use AI tools and how to '
        'recognise, explain, test, evaluate and justify claims made about them — critical AI '
        'literacy is an explicit goal, not a footnote.</p>'
        '<p>The scope is designed as three competence points (osaamispiste) in the Finnish '
        'vocational education system, roughly 40 hours of work. The site does not award '
        'credit; that decision belongs to the educational institution.</p>'
        '<h2>Three modules, 27 lessons</h2>'
        f'<div class="mod-grid">{mods}</div>'
        '<h2>Three ways to use it</h2>'
        '<ul>'
        '<li><strong><a href="/kurssi/">Self-study</a></strong> — work through it at your own '
        'pace: theory, self-checking exercises and a glossary. Progress is stored in your browser.</li>'
        '<li><strong><a href="/luokka/">Classroom</a></strong> — the student-facing version for '
        'taught lessons, with classroom tasks and slides.</li>'
        '<li><strong><a href="/opettaja/">Teacher materials</a></strong> — lesson plans, '
        'teacher-led activities, slides and assessment guidance.</li>'
        '</ul>'
        '<h2>Licence and reuse</h2>'
        '<p>All content is licensed under '
        '<a href="https://creativecommons.org/licenses/by-sa/4.0/" rel="license noopener" '
        'target="_blank">Creative Commons Attribution-ShareAlike 4.0</a>. You may use, share, '
        'adapt and translate the material — including commercially — as long as you credit the '
        'author and license derivatives under the same terms. Educational institutions are '
        'welcome to copy it into their own environments.</p>'
        '<h2>Who made it</h2>'
        '<p>The course was created by <a href="https://seise.org/?utm_source=ai-perusteet&'
        'utm_medium=referral&utm_campaign=en" target="_blank" rel="noopener">Matti Seise</a>, '
        'who designed the whole, directed the agent pipeline that drafted and reviewed each '
        'lesson, made the edits and approved every lesson before publication. The production '
        'process itself used AI extensively — which is described openly on the Finnish front page.</p>'
        '</div></div>'
    )
    json_ld = {
        '@context': 'https://schema.org',
        '@type': 'Course',
        'name': 'AI · Perusteet — Foundations of AI',
        'description': EN_DESCRIPTION,
        'url': f'{DOMAIN}/en/',
        'provider': PROVIDER,
        'author': AUTHOR,
        'inLanguage': 'fi',
        'isAccessibleForFree': True,
        'license': LICENSE_URL,
        'educationalLevel': 'Beginner',
        'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'online',
                              'courseWorkload': 'PT40H', 'inLanguage': 'fi'},
    }
    return page_shell('Foundations of AI — free open course in Finnish | AI · Perusteet',
                      EN_META_DESCRIPTION, '/en/', body, lang='en',
                      alternates=ALTERNATES, json_ld=json_ld)


# ==================== SANASTO ====================

import re as _re

# Yksikirjaimiset (tai numero-)väliotsikot ovat aakkosjaottimia, eivät termejä.
# Ne esiintyvät arviointituntien (18, 27) yhteenvetosanastoissa, joiden termit ovat
# jo teoriatunneilla — koottu sanasto rakennetaan vain kanonisesta '## Termi' -muodosta.
_SANASTO_DIVIDER = _re.compile(r'^[A-ZÅÄÖ0-9]$')


def _parse_sanasto(kansio):
    raw = S.read_file(N.os.path.join(N.lesson_dir(kansio), 'sanasto.md'))
    terms = []
    cur_term = None
    cur_body = []

    def flush():
        if cur_term is not None:
            terms.append((cur_term, '\n'.join(cur_body).strip()))

    for line in raw.split('\n'):
        st = line.strip()
        if st.startswith('## '):
            flush()
            name = st[3:].strip()
            if _SANASTO_DIVIDER.match(name):
                cur_term = None   # aakkosjaotin — ohitetaan
            else:
                cur_term = name
            cur_body = []
        elif st == '---' or st.startswith('# '):
            continue
        else:
            if cur_term is not None:
                cur_body.append(line)
    flush()
    return terms


def build_sanasto_page():
    entries = []
    seen = set()
    # Teoriatunnit ensin, arviointitunnit viimeisenä → linkki osoittaa opetustuntiin.
    ordered = ([l for l in N.ALL_LESSONS if l['tyyppi'] != 'assessment'] +
               [l for l in N.ALL_LESSONS if l['tyyppi'] == 'assessment'])
    for l in ordered:
        num = N.ALL_IDS.index(l['id']) + 1
        for term, definition in _parse_sanasto(l['kansio']):
            key = term.lower()
            if key in seen:
                continue
            seen.add(key)
            entries.append((term, definition, l['kansio'], num))
    entries.sort(key=lambda e: e[0].lower())
    items = []
    for term, definition, kansio, num in entries:
        dhtml = S.to_html(definition)
        items.append(
            '<div class="sanasto-term">'
            f'<h2>{term}</h2>'
            f'{dhtml}'
            f'<a class="st-src" href="/kurssi/tunti-{kansio}/#sanasto">Osa {num}/{TOTAL}</a>'
            '</div>'
        )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">Sanasto</div>'
        '<h1>Tekoälyn perusteet — sanasto</h1>'
        f'<p>Koko kurssin käsitteet aakkosjärjestyksessä ({len(entries)} termiä). '
        'Jokainen termi linkittää siihen tuntiin, jossa se opitaan.</p>'
        '</div></section>'
        f'<div class="page-body"><div class="reading">{"".join(items)}</div></div>'
    )
    terms_ld = [
        {'@type': 'DefinedTerm', 'name': term, 'description': S.excerpt(definition, 200),
         'inLanguage': 'fi'}
        for term, definition, _kansio, _num in entries
    ]
    dts = {
        '@context': 'https://schema.org',
        '@type': 'DefinedTermSet',
        'name': 'Tekoälyn perusteet — sanasto',
        'url': f'{DOMAIN}/sanasto/',
        'inLanguage': 'fi',
        'license': LICENSE_URL,
        'hasDefinedTerm': terms_ld,
    }
    return page_shell('Tekoälyn sanasto — AI · Perusteet',
                      'Tekoälyn perusteet -kurssin koottu sanasto: kaikki keskeiset käsitteet '
                      'aakkosjärjestyksessä ja linkit oppitunteihin.',
                      '/sanasto/', body, json_ld=dts)


# ==================== OPETTAJA: KURSSIOPAS + ARVIOINTI ====================

def build_opettaja_index():
    import os as _os
    guide_path = N.os.path.join(N.SISALTO, 'opettaja', 'kurssiopas.md')
    if _os.path.exists(guide_path) and S.read_file(guide_path).strip():
        content = S.to_html(S.filter_variants(S.read_file(guide_path), 'opettaja', source='opettaja/kurssiopas.md'))

        # Kurssioppaan jälkeen: opettajan tuntimateriaalit moduuleittain.
        mat_groups = []
        for osp in N.OSP_BLOCKS:
            rows = []
            for lid, title, btype, kansio in osp['lessons']:
                num = N.ALL_IDS.index(lid) + 1
                star = '★' if btype == 'assessment' else num
                label = f'Oppitunti {num}: {title}'
                rows.append(
                    f'<a class="ll-row" href="/opettaja/tunti-{kansio}/" style="--osp-color:{osp["color"]}">'
                    f'<span class="ll-num">{star}</span>'
                    f'<span class="ll-title">{label}</span></a>'
                )
            mat_groups.append(
                f'<div class="ll-group-title">{osp["ikoni_kn"]} · {osp["title"]} — {osp["subtitle"]}</div>'
                f'<div class="lesson-list" style="--osp-color:{osp["color"]}">{"".join(rows)}</div>'
            )
        materials = (
            '<h2 style="font-family:var(--font-serif);font-size:26px;margin:36px 0 8px">'
            'Opettajan materiaalit tunneittain</h2>'
            '<p>Kunkin tunnin opettajan tuntisivu sisältää tuntisuunnitelman, '
            'väärinkäsityslistat ja opettajavetoiset tehtävät.</p>'
            f'{"".join(mat_groups)}'
            '<a class="final-cta" href="/opettaja/arviointi/">'
            '<span class="fc-star">★</span><span class="fc-txt"><b>Arviointi</b>'
            '<span>Lopputöiden arviointiohjeet koottuna.</span></span></a>'
        )

        body = (
            '<section class="page-hero"><div class="page-hero-inner">'
            '<div class="eyebrow">Opettajan opas</div>'
            '<h1>Kurssiopas</h1>'
            '</div></section>'
            f'<div class="page-body">{_startti_course_bridge("Ohjaajan paketissa ovat 120 minuutin suunnitelma ja diat.", "/opettaja/startti/", "Avaa ohjaajan paketti →")}'
            f'<div class="reading panel active">{content}</div>'
            f'{materials}</div>'
        )
        return page_shell('Opettajan opas — AI · Perusteet',
                          'Tekoälyn perusteet -kurssin opettajan kurssiopas: toteutus, arviointi ja materiaalit.',
                          '/opettaja/', body, og_image=OG_IMAGE_BY_VIEW['opettaja'])

    # Siisti runko (vaihe 4 tuo varsinaisen sisällön)
    mod_lists = []
    for osp in N.OSP_BLOCKS:
        rows = []
        for lid, title, btype, kansio in osp['lessons']:
            num = N.ALL_IDS.index(lid) + 1
            star = '★' if btype == 'assessment' else num
            rows.append(
                f'<a class="ll-row" href="/opettaja/tunti-{kansio}/" style="--osp-color:{osp["color"]}">'
                f'<span class="ll-num">{star}</span>'
                f'<span class="ll-title">{title}</span></a>'
            )
        mod_lists.append(
            f'<div class="ll-group-title">{osp["ikoni_kn"]} · {osp["title"]} — {osp["subtitle"]}</div>'
            f'<div class="lesson-list" style="--osp-color:{osp["color"]}">{"".join(rows)}</div>'
        )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow">Opettajan opas</div>'
        '<h1>Kurssiopas</h1>'
        f'<p>{AUDIENCE_PROMISE}</p><p>{SCOPE_DESCRIPTION}</p>'
        '</div></section>'
        '<div class="page-body">'
        f'{_startti_course_bridge("Ohjaajan paketissa ovat 120 minuutin suunnitelma ja diat.", "/opettaja/startti/", "Avaa ohjaajan paketti →")}'
        '<div class="info-note"><b>Kurssiopas täydentyy.</b> Toteutusmallit, jaksotus, '
        'Itslearning-vienti ja lataamo (pptx-kannet, tulosteet) lisätään tähän myöhemmin. '
        'Alta pääset jo tuntikohtaisiin opettajan materiaaleihin ja arviointiohjeisiin.</div>'
        '<a class="final-cta" href="/opettaja/arviointi/">'
        '<span class="fc-star">★</span><span class="fc-txt"><b>Arviointi</b>'
        '<span>Lopputöiden arviointiohjeet koottuna.</span></span></a>'
        '<h2 style="font-family:var(--font-serif);font-size:26px;margin:16px 0 4px">Kurssirakenne</h2>'
        f'{"".join(mod_lists)}'
        '</div>'
    )
    return page_shell('Opettajan opas — AI · Perusteet',
                      'Tekoälyn perusteet -kurssin opettajan opas: kurssirakenne, tuntikohtaiset '
                      'materiaalit ja lopputöiden arviointiohjeet.',
                      '/opettaja/', body, og_image=OG_IMAGE_BY_VIEW['opettaja'])


def build_opettaja_arviointi():
    sections = []
    for osp in N.OSP_BLOCKS:
        html = N.lopputyo_html(osp, 'opettaja')
        if not html:
            continue
        sections.append(
            f'<h2 style="font-family:var(--font-serif);font-size:26px;margin:36px 0 8px">'
            f'{osp["ikoni_kn"]} · {osp["title"]} — lopputyö</h2>'
            f'<div class="reading panel active">{html}</div>'
        )
    # Tunnin 18 arviointiohje
    ao_path = N.os.path.join(N.lesson_dir('18'), 'opettaja', 'arviointiohje.md')
    ao_raw = S.read_file(ao_path)
    if ao_raw.strip():
        sections.append(
            '<h2 style="font-family:var(--font-serif);font-size:26px;margin:36px 0 8px">'
            'Tunnin 18 arviointiohje</h2>'
            f'<div class="reading panel active">{S.to_html(ao_raw)}</div>'
        )
    body = (
        '<section class="page-hero"><div class="page-hero-inner">'
        '<div class="eyebrow"><a class="bc-link" href="/opettaja/" style="color:var(--blue)">Opettajan opas</a> · Arviointi</div>'
        '<h1>Lopputöiden arviointi</h1>'
        '<p>Kolmen osion lopputyöt ja niiden arviointiohjeet koottuna.</p>'
        '</div></section>'
        f'<div class="page-body">{"".join(sections)}</div>'
    )
    return page_shell('Lopputöiden arviointi — Opettajan opas — AI · Perusteet',
                      'Tekoälyn perusteet -kurssin lopputöiden arviointiohjeet opettajalle.',
                      '/opettaja/arviointi/', body, og_image=OG_IMAGE_BY_VIEW['opettaja'])
