#!/usr/bin/env python3
"""Sisältö- ja sopimustestit generaattorin ympärille."""

from pathlib import Path
import json
import re
import struct
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / 'sisalto' / 'tunnit'


def fail(message, errors):
    errors.append(message)


def main():
    errors = []
    manifest = yaml.safe_load((ROOT / 'sisalto' / 'kurssi.yaml').read_text(encoding='utf-8'))
    thinking = manifest.get('ajattelu', {})
    moves = thinking.get('liikkeet', [])
    move_ids = [move.get('id') for move in moves]
    expected_moves = ['tunnista', 'selita', 'testaa', 'arvioi', 'perustele']
    if move_ids != expected_moves or len(set(move_ids)) != 5:
        fail(f'Ajatteluliikkeet {move_ids}, odotettiin {expected_moves}', errors)
    if not thinking.get('lupaus', '').strip():
        fail('Ajattelumallin lupaus puuttuu', errors)

    lesson_thoughts = []
    for module in manifest.get('moduulit', []):
        arc = module.get('ajattelukaari', {})
        if set(arc) != set(expected_moves) or any(not str(arc.get(mid, '')).strip() for mid in expected_moves):
            fail(f'{module.get("id")}: ajattelukaari on puutteellinen', errors)
        for lesson in module.get('tunnit', []):
            thought = lesson.get('ajattelu', {})
            lesson_thoughts.append((lesson.get('id'), thought))
            if thought.get('painotus') not in expected_moves:
                fail(f'{lesson.get("id")}: virheellinen ajattelupainotus {thought.get("painotus")!r}', errors)
            if not thought.get('kysymys', '').strip():
                fail(f'{lesson.get("id")}: ajattelukysymys puuttuu', errors)
    if len(lesson_thoughts) != 27:
        fail(f'Ajattelukysymyksiä {len(lesson_thoughts)}, odotettiin 27', errors)

    task_count = 0
    task_types = set()
    for path in sorted(LESSONS.glob('*/harjoittele.md')):
        for raw in re.findall(r'```task\s*\n(.*?)\n```', path.read_text(encoding='utf-8'), re.S):
            task = json.loads(raw)
            task_count += 1
            task_types.add(task['type'])
    if task_count != 113:
        fail(f'Harjoittele-tehtäviä {task_count}, odotettiin 113', errors)
    expected_types = {'match', 'order', 'classify', 'quiz', 'scenario', 'spot', 'reflect'}
    if task_types != expected_types:
        fail(f'Tehtävätyypit {sorted(task_types)}', errors)

    source_demos = sum(p.read_text(encoding='utf-8').count('<figure class="ai-demo">')
                       for p in LESSONS.glob('*/teoria.md'))
    if source_demos != 27:
        fail(f'Lähteissä {source_demos} ai-demoa, odotettiin 27', errors)

    for nn in range(1, 28):
        teoria = LESSONS / f'{nn:02d}' / 'teoria.md'
        text = teoria.read_text(encoding='utf-8')
        if len(re.findall(r'^# ', text, re.M)) != 1:
            fail(f'{teoria.relative_to(ROOT)}: H1-otsikoita pitää olla yksi', errors)
        if ('## Lähteet ja tarkistuspäivä' not in text
                or not re.search(r'Tarkistettu \d{1,2}\.\d{1,2}\.2026\.', text)):
            fail(f'{teoria.relative_to(ROOT)}: lähdeosio puuttuu', errors)
        plan = LESSONS / f'{nn:02d}' / 'opettaja' / 'tuntisuunnitelma.md'
        if '## 90 minuutin toteutus ja eriyttäminen' not in plan.read_text(encoding='utf-8'):
            fail(f'{plan.relative_to(ROOT)}: 90 minuutin reitit puuttuvat', errors)

    forbidden_claims = {
        'generator/sivut.py': ['Materiaaliin on kuitenkin jätetty tarkoituksella pieniä virheitä'],
        'sisalto/tunnit/19/teoria.md': ['Jokainen agentti, olipa se yksinkertainen tai monimutkainen, rakentuu kuudesta'],
        'sisalto/tunnit/23/teoria.md': ['[AJATTELU]', 'raaka chain-of-thought'],
        'sisalto/tunnit/24/teoria.md': ['käsky tuhotaan', 'käskyltä näyttävä rivi pysäytetään ja tuhotaan'],
    }
    for rel, phrases in forbidden_claims.items():
        body = (ROOT / rel).read_text(encoding='utf-8')
        for phrase in phrases:
            if phrase in body:
                fail(f'{rel}: vanha ongelmaväite {phrase!r}', errors)

    for name in ('teoria', 'kaytto', 'agentit'):
        body = (ROOT / 'sisalto' / 'lopputyot' / f'{name}.md').read_text(encoding='utf-8')
        for level in ('Erinomainen', 'Hyvä', 'Tyydyttävä', 'Välttävä', 'Ei vielä hyväksyttävä'):
            if level not in body:
                fail(f'lopputyot/{name}.md: taso {level} puuttuu', errors)

    for view in ('kurssi', 'luokka'):
        generated = list((ROOT / view).glob('tunti-*/index.html'))
        demos = sum(p.read_text(encoding='utf-8').count('data-demo-id=') for p in generated)
        if demos != 27:
            fail(f'{view}: generoituja demoja {demos}, odotettiin 27', errors)
    course_demos = ''.join(p.read_text(encoding='utf-8') for p in (ROOT / 'kurssi').glob('tunti-*/index.html'))
    if course_demos.count('data-demo-kind="static"') != 25:
        fail('Staattisten demojen määrä ei ole 25', errors)
    if course_demos.count('<div class="ai-demo__mobile-model ') != 25:
        fail('Jokaiselta staattiselta demolta pitää löytyä yksilöllinen reflow-malli', errors)
    for view in ('kurssi', 'luokka', 'opettaja'):
        generated = list((ROOT / view).glob('tunti-*/index.html'))
        thinking_paths = sum(
            p.read_text(encoding='utf-8').count('thinking-path thinking-path--lesson')
            for p in generated
        )
        if thinking_paths != 27:
            fail(f'{view}: tuntien ajattelupolkuja {thinking_paths}, odotettiin 27', errors)
    overview = (ROOT / 'kurssi' / 'index.html').read_text(encoding='utf-8')
    if overview.count('thinking-path thinking-path--course') != 1:
        fail('Verkkokurssin ajattelulupaus puuttuu tai toistuu', errors)
    if overview.count('data-demo-id="course-thinking-01"') != 1:
        fail('Verkkokurssin animoitu ajattelugraafi puuttuu tai toistuu', errors)
    if 'class="course-thinking-graph" data-once' not in overview:
        fail('Verkkokurssin ajattelugraafin kertatoisto puuttuu', errors)
    if 'course-thinking-mobile' not in overview:
        fail('Verkkokurssin ajattelugraafin mobiiliesitys puuttuu', errors)
    thinking_pos = overview.find('thinking-path thinking-path--course')
    intro_pos = overview.find('reading panel active course-start')
    if thinking_pos < 0 or intro_pos < 0 or thinking_pos > intro_pos:
        fail('Verkkokurssin ajattelulupauksen pitää edeltää aloitustekstiä', errors)
    intro_html = overview[intro_pos:overview.find('<div class="mod-grid">', intro_pos)]
    if 'Näin työskentelet kurssilla' in intro_html or '<li>tunnista</li>' in intro_html:
        fail('Kurssin ajattelutapa toistuu aloitustekstissä', errors)
    for slug in ('teoria', 'kaytto', 'agentit'):
        module_page = (ROOT / 'kurssi' / slug / 'index.html').read_text(encoding='utf-8')
        if module_page.count('thinking-path thinking-path--module') != 1:
            fail(f'{slug}: moduulin ajattelukaari puuttuu tai toistuu', errors)
    agent_module = (ROOT / 'kurssi' / 'agentit' / 'index.html').read_text(encoding='utf-8')
    if agent_module.count('class="module-notice"') != 1:
        fail('Agentit-moduulin syventävän osion huomio puuttuu tai toistuu', errors)
    for page in (ROOT / 'kurssi' / 'index.html', ROOT / 'kurssi' / 'tunti-19' / 'index.html'):
        if 'Et tarvitse aiempaa ohjelmointiosaamista' not in page.read_text(encoding='utf-8'):
            fail(f'{page.relative_to(ROOT)}: Agentit-osion rauhoittava huomio puuttuu', errors)

    og_images = {
        'default': 'aiperusteet-og.png',
        'startti': 'aiperusteet-og-startti.png',
        'kurssi': 'aiperusteet-og-kurssi.png',
        'luokka': 'aiperusteet-og-luokka.png',
        'opettaja': 'aiperusteet-og-opettaja.png',
    }
    for filename in og_images.values():
        image_path = ROOT / 'assets' / 'og' / filename
        if not image_path.exists():
            fail(f'OG-kuva puuttuu: {image_path.relative_to(ROOT)}', errors)
            continue
        data = image_path.read_bytes()
        if not data.startswith(b'\x89PNG\r\n\x1a\n') or len(data) < 24:
            fail(f'{image_path.relative_to(ROOT)} ei ole kelvollinen PNG', errors)
            continue
        width, height = struct.unpack('>II', data[16:24])
        if (width, height) != (1200, 630):
            fail(f'{image_path.relative_to(ROOT)}: koko {width}×{height}, odotettiin 1200×630', errors)
        if len(data) >= 300_000:
            fail(f'{image_path.relative_to(ROOT)}: tiedostokoko {len(data)} tavua ylittää 300 kB', errors)

    public_pages = [ROOT / 'index.html', ROOT / 'startti' / 'index.html',
                    ROOT / 'sanasto' / 'index.html']
    for view in ('kurssi', 'luokka', 'opettaja'):
        public_pages.extend((ROOT / view).rglob('index.html'))
    for page in public_pages:
        rel = page.relative_to(ROOT)
        view = ('startti' if 'startti' in rel.parts else
                rel.parts[0] if rel.parts[0] in ('kurssi', 'luokka', 'opettaja') else 'default')
        image_url = f'https://aiperusteet.fi/assets/og/{og_images[view]}'
        body = page.read_text(encoding='utf-8')
        if f'<meta property="og:image" content="{image_url}">' not in body:
            fail(f'{rel}: väärä tai puuttuva og:image', errors)
        if f'<meta name="twitter:image" content="{image_url}">' not in body:
            fail(f'{rel}: väärä tai puuttuva twitter:image', errors)
        for tag in (
                '<meta property="og:image:width" content="1200">',
                '<meta property="og:image:height" content="630">',
                '<meta property="og:image:alt"',
                '<meta name="twitter:card" content="summary_large_image">'):
            if tag not in body:
                fail(f'{rel}: sosiaalisen kortin metatieto puuttuu: {tag}', errors)
        if '<meta name="twitter:card" content="summary">' in body:
            fail(f'{rel}: vanha pieni Twitter-kortti on yhä käytössä', errors)
    # ARIA-viitteet: aria-labelledby/-describedby -kohteiden pitää löytyä samasta figuresta
    for page in (ROOT / 'kurssi').glob('tunti-*/index.html'):
        body = page.read_text(encoding='utf-8')
        for fig_html in re.findall(r'<figure class="ai-demo"[^>]*>.*?</figure>', body, re.S):
            ids = set(re.findall(r'id="([^"]+)"', fig_html))
            for attr in ('aria-labelledby', 'aria-describedby'):
                for ref in re.findall(rf'{attr}="([^"]+)"', fig_html):
                    for token in ref.split():
                        if token not in ids:
                            fail(f'{page.relative_to(ROOT)}: {attr}="{token}" ei löydy samasta figuurista', errors)

    css = (ROOT / 'assets' / 'site.css').read_text(encoding='utf-8')
    if re.search(r'\.ai-demo[^\{]*\.ai-demo__stage\s*\{[^}]*display\s*:\s*none', css, re.S):
        fail('ai-demo-stagea ei saa piilottaa mobiilissa', errors)

    # AI-startti on oma 2 h sisältöperheensä: se ei saa muuttaa 27 tunnin
    # lesson-id-sopimusta eikä näyttää kurssin edistymispalkkia.
    startti = manifest.get('startti', {})
    if [p.get('id') for p in startti.get('osat', [])] != ['startti-01', 'startti-02']:
        fail('AI-startin osat tai tunnisteet puuttuvat manifestista', errors)
    if startti.get('reitit') != {
            'verkko': '/startti/',
            'luokka': '/luokka/startti/',
            'opettaja': '/opettaja/startti/'}:
        fail('AI-startin kolme reittiä ovat virheelliset', errors)
    startti_source = ROOT / 'sisalto' / 'startti'
    required_startti_files = [
        startti_source / 'osat' / nn / name
        for nn in ('01', '02')
        for name in ('teoria.md', 'harjoittele.md', 'tehtavat-luokka.md')
    ] + [
        startti_source / 'diat.html',
        startti_source / 'harjoitusaineisto.txt',
        startti_source / 'opettaja' / 'tuntisuunnitelma.md',
        startti_source / 'opettaja' / 'tehtavat-ohjatut.md',
    ]
    for path in required_startti_files:
        if not path.exists() or not path.read_text(encoding='utf-8').strip():
            fail(f'AI-startin lähdetiedosto puuttuu tai on tyhjä: {path.relative_to(ROOT)}', errors)
    startti_corpus = '\n'.join(
        path.read_text(encoding='utf-8') for path in required_startti_files if path.exists())
    startti_lower = startti_corpus.lower()
    for forbidden in ('kehote', 'pitkäaikainen muisti', 'eskalaatio', 'eskalatio',
                      'claude', 'gemini'):
        if forbidden in startti_lower:
            fail(f'AI-startin termi- tai tuotenimilukko rikkoutui: {forbidden!r}', errors)
    if 'agentin ohjauskehyksestä (harness)' not in startti_corpus:
        fail('AI-startin rajattu agentin määritelmä ja harness-termi puuttuvat', errors)
    if startti_corpus.count('## Kokeilu ') != 4:
        fail('AI-startissa pitää olla täsmälleen neljä nimettyä käytännön kokeilua', errors)
    for phrase in ('Kerro, mitä haluat', 'Anna tarvittava tausta',
                   'Kerro, millaisen lopputuloksen haluat'):
        if phrase not in startti_corpus:
            fail(f'AI-startin promptiperiaatteesta puuttuu {phrase!r}', errors)
    startti_tasks = []
    for path in sorted(startti_source.glob('osat/*/harjoittele.md')):
        for raw in re.findall(r'```task\s*\n(.*?)\n```', path.read_text(encoding='utf-8'), re.S):
            startti_tasks.append(json.loads(raw))
    if len(startti_tasks) != 4:
        fail(f'AI-startin Harjoittele-tehtäviä {len(startti_tasks)}, odotettiin 4', errors)
    prompt_task = next((task for task in startti_tasks
                        if task.get('title') == 'Tunnista promptin kolme osaa'), None)
    if (not prompt_task or prompt_task.get('type') != 'classify'
            or prompt_task.get('categories') != ['Tehtävä', 'Tausta', 'Lopputuloksen muoto']):
        fail('AI-startin promptitehtävän pitää tunnistaa kolme osaa ilman pakollista järjestystä', errors)
    tool_task = next((task for task in startti_tasks
                      if task.get('title') == 'Valitse tarpeeseen sopiva työkalutyyppi'), None)
    if not tool_task or tool_task.get('type') != 'classify' or len(tool_task.get('categories', [])) != 5:
        fail('AI-startin tarvelähtöinen työkalutyyppitehtävä puuttuu', errors)
    final_task = next((task for task in startti_tasks
                       if task.get('title') == 'Tee käyttöpäätös kolmessa tilanteessa'), None)
    final_raw = json.dumps(final_task or {}, ensure_ascii=False).lower()
    if (not final_task or final_task.get('type') != 'scenario'
            or final_task.get('score_choices') is not True
            or not all(word in final_raw for word in ('asiakkaan', 'tutkimusviit', 'budjet'))):
        fail('AI-startin soveltavasta lopputehtävästä puuttuu jokin kolmesta tilanteesta', errors)
    for role in ('Yleisnimitys', 'Sisältöä tuottava järjestelmä', 'Malli', 'Käyttöliittymä'):
        if role not in startti_corpus:
            fail(f'AI-startin neljän ydinkäsitteen kartasta puuttuu rooli {role!r}', errors)
    first_theory = (startti_source / 'osat' / '01' / 'teoria.md').read_text(encoding='utf-8')
    chat_assets = {
        'chatgpt-aloitus.png': (1280, 720),
        'copilot-aloitus.png': (1280, 720),
    }
    for filename, expected_size in chat_assets.items():
        image_path = ROOT / 'assets' / 'startti' / filename
        if not image_path.exists():
            fail(f'AI-startin chat-palvelun kuva puuttuu: {image_path.relative_to(ROOT)}', errors)
            continue
        data = image_path.read_bytes()
        if not data.startswith(b'\x89PNG\r\n\x1a\n') or len(data) < 24:
            fail(f'{image_path.relative_to(ROOT)} ei ole kelvollinen PNG', errors)
            continue
        size = struct.unpack('>II', data[16:24])
        if size != expected_size:
            fail(f'{image_path.relative_to(ROOT)}: koko {size[0]}×{size[1]}, odotettiin {expected_size[0]}×{expected_size[1]}', errors)
    chat_guide_requirements = (
        'Chat-palvelu on verkkopalvelu',
        'class="startti-chat-guide"',
        'class="startti-chat-card"',
        'src="/assets/startti/chatgpt-aloitus.png" width="1280" height="720" loading="lazy"',
        'src="/assets/startti/copilot-aloitus.png" width="1280" height="720" loading="lazy"',
        'ChatGPT:n aloitusnäkymä: kirjautumispainikkeet ylhäällä ja Kysy mitä tahansa -viestikenttä keskellä.',
        'Microsoft Copilotin kirjautumisnäkymä: Microsoft-tilin sähköpostiosoitekenttä ja Seuraava-painike.',
        'ChatGPT:n aloitusnäkymä elokuussa 2026. Kirjautumisen jälkeen kirjoita pyyntö viestikenttään. Näkymä voi muuttua.',
        'Henkilökohtaisen Microsoft Copilotin kirjautumisnäkymä elokuussa 2026. Näkymä voi muuttua.',
        'https://help.openai.com/en/articles/9125172-the-chatgpt-home-page',
        'https://support.microsoft.com/en-US/microsoft-copilot/getting-started-with-microsoft-copilot',
        'Tiedot tarkistettu elokuussa 2026.',
        'Kirjautuminen ei muuta turvallisuusrajaa.',
        'Jos kirjautuminen ei onnistu heti, siirry esimerkkivastaukseen.',
    )
    for requirement in chat_guide_requirements:
        if requirement not in first_theory:
            fail(f'AI-startin chat-palveluohjeesta puuttuu {requirement!r}', errors)
    if first_theory.count('class="startti-chat-card"') != 2:
        fail('AI-startin chat-palveluohjeessa pitää olla kaksi rinnakkaista korttia', errors)
    if first_theory.count('Avaa kuva suurempana') != 2:
        fail('AI-startin chat-palvelukuvista puuttuu suuremman kuvan linkki', errors)
    if not all(phrase in first_theory for phrase in (
            'Kirjautuminen mahdollistaa keskusteluhistorian. Tarkista tallennusasetukset palvelusta.',
            'Microsoft-, Apple- tai Google-tiliä',
            'Organisaation Microsoft 365 Copilot on eri palvelu',
            'Käytä työ- tai koulutiliä vain tilin tarjoavan organisaation ohjeiden mukaan')):
        fail('AI-startin kirjautumisohjeista puuttuu historia, henkilökohtainen tili tai organisaatiorajaus', errors)
    for stale_claim in ('Kirjautuneena keskustelut tallentuvat',
                        'Microsoft Copilotin aloitussivu:',
                        'width="1265" height="712"'):
        if stale_claim in startti_corpus:
            fail(f'AI-startin vanhentunut chat-palveluohje jäi lähteisiin: {stale_claim!r}', errors)
    task_assets = {
        'tehtava-chatgpt-viestikentta.png': (1280, 720),
        'tehtava-chatgpt-lahetys.png': (1280, 720),
        'tehtava-copilot-kirjautuminen.png': (1280, 720),
    }
    for filename, expected_size in task_assets.items():
        image_path = ROOT / 'assets' / 'startti' / filename
        if not image_path.exists():
            fail(f'AI-startin täydentävän tehtävän kuva puuttuu: {image_path.relative_to(ROOT)}', errors)
            continue
        data = image_path.read_bytes()
        if not data.startswith(b'\x89PNG\r\n\x1a\n') or len(data) < 24:
            fail(f'{image_path.relative_to(ROOT)} ei ole kelvollinen PNG', errors)
            continue
        size = struct.unpack('>II', data[16:24])
        if size != expected_size:
            fail(f'{image_path.relative_to(ROOT)}: koko {size[0]}×{size[1]}, odotettiin {expected_size[0]}×{expected_size[1]}', errors)
    extra_task_requirements = (
        '## Syvenny halutessasi: kaksi täydentävää tehtävää',
        'eivätkä ne kuulu 120 minuutin ydinpolkuun',
        'class="startti-task"',
        'class="startti-shot"',
        'id="startti-tehtava-pyynto"',
        'id="startti-tehtava-korjaus"',
        'data-copy-target="#startti-tehtava-pyynto"',
        'data-copy-target="#startti-tehtava-korjaus"',
        'src="/assets/startti/tehtava-chatgpt-viestikentta.png" width="1280" height="720" loading="lazy"',
        'src="/assets/startti/tehtava-chatgpt-lahetys.png" width="1280" height="720" loading="lazy"',
        'src="/assets/startti/tehtava-copilot-kirjautuminen.png" width="1280" height="720" loading="lazy"',
        'Tiivistä selitys kolmeen virkkeeseen ja säilytä esimerkki ennallaan.',
    )
    for requirement in extra_task_requirements:
        if requirement not in first_theory:
            fail(f'AI-startin täydentävistä tehtävistä puuttuu {requirement!r}', errors)
    if first_theory.count('class="startti-task"') != 2:
        fail('AI-startin täydentäviä tehtäviä pitää olla kaksi', errors)
    if first_theory.count('class="startti-copy"') != 3:
        fail('AI-startin täydentävissä tehtävissä pitää olla kolme kopiointinappia', errors)
    if first_theory.find('## Syvenny halutessasi') > first_theory.find('startti-more'):
        fail('AI-startin täydentävien tehtävien pitää olla ennen käsitesyvennystä', errors)
    positions = [first_theory.find(label) for label in (
        '## Ennen kuin avaat tekoälypalvelun', '## Kokeilu 1', '## Neljä ydinkäsitettä',
        '## Valitse ensin tarpeen perusteella', 'startti-tool-grid')]
    if positions != sorted(positions) or any(pos < 0 for pos in positions):
        fail('AI-startin järjestyksen pitää olla turvallisuus → kokeilu → käsitteet → tarve → työkalukartta', errors)
    tool_grid = re.search(r'<div class="startti-tool-grid">(.*?)</div>\s*\n\s*Yksi palvelu',
                          first_theory, re.S)
    if (not tool_grid or tool_grid.group(1).count('<div') != 6
            or 'Agentit ja monivaiheiset tehtävät' not in tool_grid.group(1)
            or 'Vapaaehtoinen jatko' not in tool_grid.group(1)):
        fail('AI-startin työkalukartassa pitää olla viisi ydinkorttia ja vapaaehtoinen agenttikortti', errors)
    for phrase in ('Löytyy aineistosta', 'Voidaan päätellä aineistosta', 'Tekoäly lisäsi itse'):
        if phrase not in startti_corpus:
            fail(f'AI-startin arkikielinen tiedostoluokka puuttuu: {phrase!r}', errors)
    for phrase in ('100 minuuttiin', '20 minuuttia hajautettua puskuria',
                   'vähintään 15 minuuttia yhteiseen keskusteluun',
                   'täsmälleen 5 minuuttia taukoon'):
        if phrase not in startti_corpus:
            fail(f'AI-startin mitoitus- tai vaihtoehtoehto puuttuu: {phrase!r}', errors)
    for phrase in ('valitse etukäteen käyttövalmis palvelu tai esimerkkivastaus (2 min)',
                   'lähetä valmis pyyntö tai lue esimerkki ja vastaus (6 min)',
                   'vertaa ehtoihin ja pyydä rajattu korjaus (4 min)',
                   'Uuden tilin rekisteröinti ei kuulu ydinpolkuun',
                   'Jos kirjautuminen ei onnistu heti'):
        if phrase not in startti_corpus:
            fail(f'AI-startin 2+6+4-minuuttisesta toteutuksesta puuttuu {phrase!r}', errors)
    deck_source = (startti_source / 'diat.html').read_text(encoding='utf-8')
    if (deck_source.count('viewBox="0 0 960 540"') != 11
            or 'NELJÄ YDINKÄSITETTÄ' not in deck_source
            or 'Kokeile ensin' not in deck_source
            or 'chatgpt.com' not in deck_source
            or 'copilot.com' not in deck_source
            or 'Kirjautuminen ei muuta turvallisuusrajaa.' not in deck_source):
        fail('AI-startin 11 dian järjestys tai 960×540-rakenne on virheellinen', errors)

    startti_pages = {
        'verkko': ROOT / 'startti' / 'index.html',
        'luokka': ROOT / 'luokka' / 'startti' / 'index.html',
        'opettaja': ROOT / 'opettaja' / 'startti' / 'index.html',
    }
    for view, page in startti_pages.items():
        if not page.exists():
            fail(f'AI-startin generoitu {view}-sivu puuttuu', errors)
            continue
        body = page.read_text(encoding='utf-8')
        if ('<div class="progress-bar">' in body or '>0/27<' in body
                or '"allIds"' in body):
            fail(f'{page.relative_to(ROOT)}: kurssin edistymispalkki ei kuulu AI-starttiin', errors)
        if body.count('<h1>') != 1:
            fail(f'{page.relative_to(ROOT)}: H1-otsikoita pitää olla yksi', errors)
        if 'AI-startti' not in body or 'application/ld+json' not in body:
            fail(f'{page.relative_to(ROOT)}: AI-startin sisältö tai JSON-LD puuttuu', errors)
    verkko_startti = startti_pages['verkko'].read_text(encoding='utf-8')
    if verkko_startti.count('data-practice-lid="startti-') != 2:
        fail('AI-startin itsenäisen näkymän kaksi harjoitustunnistetta puuttuvat', errors)
    if verkko_startti.count('data-startti-viz=') != 4:
        fail('AI-startin neljä käyttäjän ohjaamaa havainnollistusta puuttuvat', errors)
    if (verkko_startti.count('class="startti-chat-card"') != 2
            or verkko_startti.count('loading="lazy"') < 2):
        fail('AI-startin generoituun verkkonäkymään eivät välittyneet kaksi kuvallista chat-palvelukorttia', errors)
    for trigger in ('data-viz-next', 'data-viz-check', 'data-viz-view', 'data-viz-claim'):
        if trigger not in verkko_startti:
            fail(f'AI-startin havainnollistuksesta puuttuu ohjaus {trigger!r}', errors)
    luokka_startti = startti_pages['luokka'].read_text(encoding='utf-8')
    if ('<link rel="canonical" href="https://aiperusteet.fi/startti/">' not in luokka_startti
            or luokka_startti.count('class="deck-slide"') != 11):
        fail('AI-startin osallistujaversion canonical tai 11 dian deck on virheellinen', errors)
    if luokka_startti.count('Nämä interaktiiviset tehtävät ovat lisäharjoituksia') != 2:
        fail('AI-startin osallistujasivun interaktiivisia tehtäviä ei ole rajattu lisäharjoituksiksi', errors)
    for details in re.findall(r'<details class="startti-example">.*?</details>',
                              startti_pages['verkko'].read_text(encoding='utf-8'), re.S):
        if '**' in details or re.search(r'\|\s*:?-{3,}', details):
            fail('AI-startin details-elementtiin jäi raakaa markdownia', errors)
    teacher_startti = startti_pages['opettaja'].read_text(encoding='utf-8')
    if (teacher_startti.count('class="deck-slide"') != 11
            or '/luokka/startti/' not in teacher_startti):
        fail('AI-startin ohjaajan paketista puuttuvat diat tai osallistujalinkki', errors)
    download = ROOT / 'downloads' / 'ai-startti-harjoitusaineisto.txt'
    if (not download.exists()
            or download.read_text(encoding='utf-8') !=
            (startti_source / 'harjoitusaineisto.txt').read_text(encoding='utf-8')):
        fail('AI-startin turvallinen lataustiedosto puuttuu tai poikkeaa lähteestä', errors)
    home = (ROOT / 'index.html').read_text(encoding='utf-8')
    if not (0 <= home.find('class="startti-home-card"') < home.find('class="doors"')):
        fail('Etusivun AI-startti ei ole ensisijainen sisääntulo ennen 3 osp:n näkymiä', errors)
    sitemap = (ROOT / 'sitemap.xml').read_text(encoding='utf-8')
    if ('https://aiperusteet.fi/startti/' not in sitemap
            or 'https://aiperusteet.fi/opettaja/startti/' not in sitemap
            or 'https://aiperusteet.fi/luokka/startti/' in sitemap):
        fail('AI-startin sitemap-canonicalit ovat virheelliset', errors)

    if errors:
        print(*errors, sep='\n')
        return 1
    print('OK: 113 tehtävää, 27 demoa, 27 lähdeosiota, arvioinnit ja sisältösopimukset')
    return 0


if __name__ == '__main__':
    sys.exit(main())
