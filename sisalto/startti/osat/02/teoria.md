## Yksi toimiva promptiperiaate

Et tarvitse pitkää promptikaavaa. Aloita tästä:

<div class="startti-prompt-formula" role="group" aria-label="Kolmiosainen promptiperiaate">
  <span><strong>1</strong>Kerro, mitä haluat</span>
  <span aria-hidden="true">+</span>
  <span><strong>2</strong>Anna tarvittava tausta</span>
  <span aria-hidden="true">+</span>
  <span><strong>3</strong>Kerro, millaisen lopputuloksen haluat</span>
</div>

**Mitä haluat** kertoo tehtävän. **Tausta** antaa tarpeelliset lähtötiedot ja rajat. **Lopputuloksen muoto** kertoo esimerkiksi pituuden, rakenteen, sävyn tai kriteerit.

> Tee oheisista keksityn tapahtuman muistiinpanoista tiivistelmä. Tiivistelmä tulee henkilölle, joka ei ollut paikalla. Kirjoita enintään viisi luetelmakohtaa ja erottele päätökset avoimista kysymyksistä.

Promptia ei tarvitse saada kerralla täydelliseksi. Katso vastausta, nimeä puute ja pyydä täsmällinen korjaus.

## Kokeilu 2 — Kysy, arvioi ja täsmennä

Kysy asia, jonka tunnet riittävän hyvin vastauksen arvioimiseen. Pyydä esimerkiksi selittämään arkinen käsite. Täsmennä sitten:

> Selitä sama ilman erikoistermejä ja lisää yksi konkreettinen esimerkki.

Arvioi, muuttuiko vastaus oikeaan suuntaan. Jos et käytä palvelua, vertaa kahta keksittyä vastausta:

<details class="startti-example"><summary>Näytä kaksi esimerkkivastausta</summary>
  <div class="startti-example-body">
    <p><strong>Ensimmäinen vastaus:</strong> Pilvitallennus tarkoittaa, että tiedosto abstrahoidaan hajautettuun infrastruktuuriin ja synkronoidaan asiakasohjelmiston kautta.</p>
    <p><strong>Täsmennetty vastaus:</strong> Pilvitallennuksessa tiedosto säilytetään palveluntarjoajan tietokoneilla, joihin olet yhteydessä internetin kautta. Esimerkiksi puhelimella tallennettu kuva voi näkyä myös tietokoneellasi, kun molemmat käyttävät samaa tallennuspalvelua.</p>
    <p>Toinen vastaus toteuttaa pyynnön paremmin. Sekään ei silti kerro palvelun tietosuojaehdoista tai tiedoston fyysisestä sijainnista.</p>
  </div>
</details>

## Kokeilu 3 — Paranna tekstiä merkitystä muuttamatta

Kirjoita itse 2–4 virkkeen turvallinen teksti. Pyydä:

> Muokkaa alla oleva teksti selkeämmäksi. Säilytä kaikki väitteet ja merkitys. Älä lisää uutta tietoa. Näytä ensin muokattu versio ja listaa sitten tekemäsi muutokset.

Vertaa tekstejä rinnakkain. Tarkista erityisesti, lisäsikö vastaus väitteen, poisti varauksen tai muutti varman asian epävarmaksi.

<div class="startti-viz" data-startti-viz="compare" aria-labelledby="compare-title">
  <div id="compare-title" class="startti-viz__title">Säilyikö merkitys?</div>
  <div class="startti-viz__actions" role="group" aria-label="Valitse vertailunäkymä">
    <button type="button" class="startti-viz__button is-active" data-viz-view="original" aria-pressed="true">Alkuperäinen</button>
    <button type="button" class="startti-viz__button" data-viz-view="edited" aria-pressed="false">Muokattu</button>
    <button type="button" class="startti-viz__button" data-viz-view="diff" aria-pressed="false">Näytä muutokset</button>
  </div>
  <div class="startti-compare-panel" data-viz-panel="original"><strong>Alkuperäinen</strong><p>Kokeiluun osallistui 18 ihmistä. Palautteen perusteella <mark>osa</mark> piti ohjetta helppona seurata. Seuraavalla kerralla aloitukseen varataan enemmän aikaa.</p></div>
  <div class="startti-compare-panel" data-viz-panel="edited" hidden><strong>Muokattu</strong><p>Kokeiluun osallistui 18 ihmistä, ja <mark>osallistujat</mark> pitivät ohjetta helppona seurata. Seuraavalla kerralla <mark>onnistunutta</mark> aloitusta pidennetään.</p></div>
  <div class="startti-compare-panel startti-compare-panel--alert" data-viz-panel="diff" hidden><strong>Kaksi merkitysmuutosta</strong><p>“Osa” muuttui kaikkia koskevaksi väitteeksi. Lisäksi alkuperäinen ei sano, että aloitus onnistui.</p></div>
  <p class="startti-viz__status" data-viz-status role="status" aria-live="polite">Näytetään alkuperäinen teksti.</p>
</div>

## Kokeilu 4 — Valitse yksi käytännön tehtävä

Tee joko tiedostotehtävä tai tiimipalaveritehtävä. Jos etenet nopeasti, tee molemmat. Molemmissa tavoite on sama: vertaa tulosta aineistoon tai ennalta annettuihin ehtoihin ja pyydä yksi rajattu korjaus.

<div class="startti-choice-grid">
  <section>
    <h3>Vaihtoehto A — turvallinen tiedosto</h3>
    <p><a href="/downloads/ai-startti-harjoitusaineisto.txt">Lataa keksityn tapahtuman harjoitusaineisto</a>. Se ei sisällä henkilötietoja eikä luottamuksellista sisältöä.</p>
    <p>Jos palvelu sallii tiedoston lisäämisen, anna tiedosto ja pyydä:</p>
    <blockquote>Tiivistä tiedosto enintään viideksi luetelmakohdaksi. Erottele 1) sovitut asiat, 2) avoimet kysymykset ja 3) seuraavat tehtävät. Älä päättele vastuuhenkilöitä tai määräaikoja, joita aineistossa ei mainita.</blockquote>
  </section>
  <section>
    <h3>Vaihtoehto B — tiimipalaveri</h3>
    <p>Pyydä tekoälyä suunnittelemaan 45 minuutin tiimipalaveri. Ehdot ovat:</p>
    <ul><li>vähintään 15 minuuttia yhteiseen keskusteluun</li><li>täsmälleen 5 minuuttia taukoon</li><li>viimeiset 10 minuuttia päätösten kirjaamiseen.</li></ul>
    <p>Pyydä ensin minuuttiaikataulu. Laske sitten ajat, tarkista jokainen ehto ja pyydä korjaamaan vain rikkoutuneet ehdot.</p>
  </section>
</div>

### Jos valitsit tiedoston: seuraa väitettä lähteeseen

Käytä ensin arkikielisiä luokkia. Muodolliset termit tulevat niiden alle:

- **Löytyy aineistosta** — havainto
- **Voidaan päätellä aineistosta** — perusteltu tulkinta, joka kerrotaan tulkintana
- **Tekoäly lisäsi itse** — perusteeton lisäys.

<div class="startti-viz" data-startti-viz="evidence" aria-labelledby="evidence-title">
  <div id="evidence-title" class="startti-viz__title">Jäljitä väite alkuperäiseen aineistoon</div>
  <div class="startti-evidence-source"><strong>Aineistossa:</strong> Tapahtuma alkaa kello 13 ja päättyy kello 17. Vastuuhenkilöitä ei ole vielä nimetty.</div>
  <div class="startti-viz__actions" role="group" aria-label="Valitse tarkistettava väite">
    <button type="button" class="startti-viz__button" data-viz-claim="direct" aria-pressed="false">“Tapahtuma alkaa kello 13.”</button>
    <button type="button" class="startti-viz__button" data-viz-claim="infer" aria-pressed="false">“Tapahtuma kestää neljä tuntia.”</button>
    <button type="button" class="startti-viz__button" data-viz-claim="added" aria-pressed="false">“Veera vastaa tilasta.”</button>
  </div>
  <div class="startti-evidence-result" data-viz-result hidden></div>
  <p class="startti-viz__status" data-viz-status role="status" aria-live="polite">Valitse väite ja vertaa sitä aineistoon.</p>
</div>

Jos et voi lisätä tiedostoa, arvioi valmis tiivistelmä:

<details class="startti-example"><summary>Näytä keksitty tiedostotiivistelmä</summary>
  <div class="startti-example-body">
    <p><strong>Sovittu:</strong> Tapahtuman teemaksi valittiin “Löytämisen päivä”. Ohjelmaan tulee kolme työpajaa.</p>
    <p><strong>Avoinna:</strong> Sateen varapaikka ja osallistujamäärä ovat avoimia.</p>
    <p><strong>Tulkinta:</strong> Tapahtuman ohjelma kestää neljä tuntia.</p>
    <p><strong>Seuraavat tehtävät:</strong> Veera varaa tilan maanantaihin mennessä.</p>
    <p>Teema, työpajojen määrä ja avoimet kysymykset löytyvät aineistosta. Neljän tunnin kesto voidaan päätellä ajoista. Veera ja maanantain määräaika ovat tekoälyn lisäämiä.</p>
  </div>
</details>

### Jos valitsit tiimipalaverin: tarkista kaksi rikottua ehtoa

<details class="startti-example"><summary>Näytä arvioitava esimerkkiaikataulu</summary>
  <div class="startti-example-body">
    <table><thead><tr><th>Vaihe</th><th>Aika</th></tr></thead><tbody>
      <tr><td>Avaus</td><td>6 min</td></tr>
      <tr><td>Tilannekatsaus</td><td>10 min</td></tr>
      <tr><td>Yhteinen keskustelu</td><td>12 min</td></tr>
      <tr><td>Tauko</td><td>7 min</td></tr>
      <tr><td>Päätösten kirjaaminen</td><td>10 min</td></tr>
    </tbody></table>
    <p>Kokonaisaika on 45 minuuttia ja viimeiset 10 minuuttia käytetään päätöksiin. Vastaus rikkoo kahta ehtoa: keskustelua on vain 12 minuuttia ja tauko kestää 7 minuuttia.</p>
  </div>
</details>

## Käytä samaa mallia joka kerta

<ol class="startti-use-loop" aria-label="Tekoälyn käytön viisi vaihetta">
  <li><strong>1. Tehtävä</strong><span>Kerro tavoite, tausta ja haluttu tulos.</span></li>
  <li><strong>2. Tarkastele</strong><span>Lue vastaus rauhassa.</span></li>
  <li><strong>3. Vertaa</strong><span>Tarkista ehdot, lähteet ja alkuperäinen aineisto.</span></li>
  <li><strong>4. Korjaa</strong><span>Täsmennä pyyntöä tai hylkää virheellinen kohta.</span></li>
  <li><strong>5. Päätä</strong><span>Ihminen päättää, voiko tulosta käyttää.</span></li>
</ol>

## Kolme asiaa, jotka pitää muistaa

<div class="startti-three">
  <div><strong>Älä syötä arkaluonteisia tietoja.</strong><span>Käytä vain aineistoa, jonka käsittelyyn sinulla on lupa ja joka sopii palvelun ehtoihin.</span></div>
  <div><strong>Tekoäly voi keksiä asioita.</strong><span>Tarkista tärkeät väitteet ajantasaisista alkuperäislähteistä.</span></div>
  <div><strong>Ihminen vastaa lopputuloksesta.</strong><span>Sinä päätät, käytetäänkö, korjataanko vai hylätäänkö tulos.</span></div>
</div>
