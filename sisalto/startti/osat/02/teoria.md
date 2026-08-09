## Yksi toimiva promptiperiaate

Et tarvitse pitkää promptikaavaa. Aloita tästä:

<div class="startti-prompt-formula" role="group" aria-label="Kolmiosainen promptiperiaate">
  <span><strong>1</strong>Kerro, mitä haluat</span>
  <span aria-hidden="true">+</span>
  <span><strong>2</strong>Anna tarvittava tausta</span>
  <span aria-hidden="true">+</span>
  <span><strong>3</strong>Kerro, millaisen lopputuloksen haluat</span>
</div>

**Mitä haluat** kertoo tehtävän. **Tausta** antaa vastaukselle tarpeelliset rajat ja lähtötiedot. **Lopputuloksen muoto** kertoo esimerkiksi pituuden, rakenteen, sävyn tai arviointikriteerit.

Esimerkki:

> Tee oheisista keksityn tapahtuman muistiinpanoista tiivistelmä. Tiivistelmä tulee henkilölle, joka ei ollut paikalla. Kirjoita enintään viisi luetelmakohtaa ja erottele päätökset avoimista kysymyksistä.

Promptia ei tarvitse saada kerralla täydelliseksi. Katso ensimmäistä vastausta, nimeä puute ja pyydä täsmällinen korjaus.

## Kokeilu 1 — Kysy ja täsmennä

Kysy tekoälyltä asia, jonka tunnet jo riittävän hyvin vastauksen arvioimiseen. Pyydä esimerkiksi selittämään jokin arkinen käsite. Täsmennä sitten yhdellä jatkopyynnöllä:

> Selitä sama ilman erikoistermejä ja lisää yksi konkreettinen esimerkki.

Arvioi, muuttuiko vastaus oikeaan suuntaan. Jos et käytä palvelua, vertaa kahta keksittyä vastausta:

<details class="startti-example"><summary>Näytä kaksi esimerkkivastausta</summary>
  <div class="startti-example-body">
    <p><strong>Ensimmäinen vastaus:</strong> Pilvitallennus tarkoittaa, että tiedosto abstrahoidaan hajautettuun infrastruktuuriin ja synkronoidaan asiakasohjelmiston kautta.</p>
    <p><strong>Täsmennetty vastaus:</strong> Pilvitallennuksessa tiedosto säilytetään palveluntarjoajan tietokoneilla, joihin olet yhteydessä internetin kautta. Esimerkiksi puhelimella tallennettu kuva voi näkyä myös tietokoneellasi, kun molemmat käyttävät samaa tallennuspalvelua.</p>
    <p>Toinen vastaus toteuttaa pyynnön paremmin, mutta sekään ei kerro palvelun tietosuojaehdoista tai siitä, missä tiedosto fyysisesti sijaitsee.</p>
  </div>
</details>

## Kokeilu 2 — Paranna tekstiä merkitystä muuttamatta

Kirjoita itse 2–4 virkkeen turvallinen teksti. Pyydä tekoälyä parantamaan sen selkeyttä:

> Muokkaa alla oleva teksti selkeämmäksi. Säilytä kaikki väitteet ja merkitys. Älä lisää uutta tietoa. Näytä ensin muokattu versio ja listaa sitten tekemäsi muutokset.

Vertaa tekstejä rinnakkain. Tarkista erityisesti, lisäsikö vastaus väitteen, poisti varauksen tai muutti varman asian epävarmaksi. Hyvältä kuulostava muutos ei ole hyvä, jos merkitys siirtyy.

Jos et käytä tekoälypalvelua, arvioi tätä keksittyä muokkausta:

<details class="startti-example"><summary>Näytä alkuperäinen ja muokattu teksti</summary>
  <div class="startti-example-body">
    <p><strong>Alkuperäinen:</strong> Kokeiluun osallistui 18 ihmistä. Palautteen perusteella osa piti ohjetta helppona seurata. Seuraavalla kerralla aloitukseen varataan enemmän aikaa.</p>
    <p><strong>Muokattu vastaus:</strong> Kokeiluun osallistui 18 ihmistä, ja osallistujat pitivät ohjetta helppona seurata. Seuraavalla kerralla onnistunutta aloitusta pidennetään.</p>
    <p>Muokkaus kuulostaa sujuvalta, mutta “osa” muuttui kaikkia osallistujia koskevaksi väitteeksi. Lisäksi alkuperäinen ei sano, että aloitus onnistui. Merkitys siirtyi kahdessa kohdassa.</p>
  </div>
</details>

## Kokeilu 3 — Anna turvallinen tiedosto

[Lataa keksityn tapahtuman harjoitusaineisto](/downloads/ai-startti-harjoitusaineisto.txt). Se ei sisällä henkilötietoja eikä luottamuksellista sisältöä.

Jos käyttämäsi palvelu sallii tiedoston lisäämisen, anna tiedosto ja käytä tätä promptia:

> Tiivistä tiedosto enintään viideksi luetelmakohdaksi. Erottele omien otsikoiden alle 1) sovitut asiat, 2) avoimet kysymykset ja 3) seuraavat tehtävät. Älä päättele vastuuhenkilöitä tai määräaikoja, joita aineistossa ei mainita.

Tarkista tiivistelmä alkuperäistä tiedostoa vasten. Luokittele jokainen kohta yhteen kolmesta ryhmästä:

- **havainto** löytyy suoraan aineistosta
- **perusteltu tulkinta** on päätelmä, jonka aineiston tiedot tukevat ja joka kerrotaan tulkintana
- **perusteeton lisäys** ei löydy aineistosta eikä seuraa sen tiedoista.

Jos et voi lisätä tiedostoa, avaa se itse ja arvioi tämä keksitty vastaus:

<details class="startti-example"><summary>Näytä keksitty tiedostotiivistelmä</summary>
  <div class="startti-example-body">
    <p><strong>Sovittu:</strong> Tapahtuman teemaksi valittiin “Löytämisen päivä”. Ohjelmaan tulee kolme työpajaa. Saavutettavuusohje tarkistetaan ennen julkaisua.</p>
    <p><strong>Avoinna:</strong> Sateen varapaikka ja osallistujamäärä ovat vielä avoimia.</p>
    <p><strong>Tulkinta:</strong> Tapahtuman ohjelma kestää neljä tuntia.</p>
    <p><strong>Seuraavat tehtävät:</strong> Veera varaa tilan maanantaihin mennessä. Oskari tekee ilmoittautumislomakkeen.</p>
    <p>Teema, työpajojen määrä ja avoimet kysymykset ovat havaintoja. Neljän tunnin kesto on perusteltu tulkinta kello 13:n aloituksesta ja kello 17:n lopetuksesta. Vastuuhenkilöt ja maanantain määräaika ovat perusteettomia lisäyksiä.</p>
  </div>
</details>

## Kokeilu 4 — Tee, arvioi ja korjaa

Anna hieman monivaiheisempi tehtävä. Esimerkiksi:

> Suunnittele 45 minuutin perehdytys aiheesta “turvallinen tekoälyn käyttö”. Kohderyhmä ei tunne aihetta. Tee ensin kolmen kohdan runko, sitten minuuttiaikataulu ja lopuksi kaksi kysymystä, joilla ymmärtäminen tarkistetaan. Varaa vähintään 15 minuuttia harjoitteluun.

Älä hyväksy ensimmäistä vastausta suoraan. Tarkista vähintään:

- onko kokonaisaika täsmälleen 45 minuuttia
- onko harjoitteluun varattu vähintään 15 minuuttia
- mittaavatko loppukysymykset oikeasti tavoiteltua osaamista.

Pyydä korjaamaan yksi puute ja säilyttämään toimivat osat. Tämä on tekoälyn käytön olennainen taito: tulosta verrataan etukäteen annettuihin kriteereihin ja keskustelua jatketaan havaintojen perusteella.

Jos et käytä tekoälypalvelua, arvioi tätä keksittyä suunnitelmaa:

<details class="startti-example"><summary>Näytä esimerkkisuunnitelma</summary>
  <div class="startti-example-body">
    <table>
      <thead><tr><th>Vaihe</th><th>Aika</th></tr></thead>
      <tbody>
        <tr><td>Aiheen esittely</td><td>10 min</td></tr>
        <tr><td>Kolme turvallisuussääntöä</td><td>15 min</td></tr>
        <tr><td>Harjoittelu pareittain</td><td>10 min</td></tr>
        <tr><td>Yhteinen purku</td><td>10 min</td></tr>
      </tbody>
    </table>
    <p><strong>Loppukysymykset:</strong> “Piditkö perehdytyksestä?” ja “Haluaisitko oppia lisää?”</p>
    <p>Ajat summautuvat 45 minuuttiin, mutta harjoittelua on vain 10 minuuttia vaaditun 15 minuutin sijasta. Loppukysymykset mittaavat kokemusta ja kiinnostusta, eivät turvallisen käytön osaamista. Korjauspyynnössä nämä kaksi kriteeriä kannattaa nimetä ja pyytää säilyttämään 45 minuutin kokonaisaika.</p>
  </div>
</details>

## Kolme asiaa, jotka pitää muistaa

<div class="startti-three">
  <div><strong>Älä syötä arkaluonteisia tietoja.</strong><span>Käytä vain aineistoa, jonka käsittelyyn sinulla on lupa ja joka sopii palvelun ehtoihin.</span></div>
  <div><strong>Tekoäly voi keksiä asioita.</strong><span>Tarkista tärkeät väitteet ajantasaisista alkuperäislähteistä.</span></div>
  <div><strong>Ihminen vastaa lopputuloksesta.</strong><span>Sinä päätät, käytetäänkö, korjataanko vai hylätäänkö tulos.</span></div>
</div>

## Mitä osaat nyt?

AI-startin jälkeen osaat käyttää chat-pohjaista tekoälyä turvalliseen arkiseen tehtävään, rakentaa promptin kolmesta osasta, käsitellä harjoitustiedostoa, jatkaa keskustelua ja tunnistaa tarkistamista vaativan väitteen.

Kun haluat ymmärtää, miksi tulokset syntyvät ja miten tekoälyn käyttöä arvioidaan perusteellisemmin, jatka maksuttomalle 3 osp:n kurssille.

<div class="startti-course-bridge"><strong>Seuraava askel: AI · Perusteet</strong><span>27 oppituntia · noin 35–50 tuntia · teoria, käyttö ja agentit</span><a class="btn btn-primary" href="/kurssi/">Tutustu verkkokurssiin →</a></div>

## Jatka syvemmälle

- [Konteksti muuttaa vastausta — osa 4](/kurssi/tunti-04/)
- [Kuvat, ääni ja teksti — osa 6](/kurssi/tunti-06/)
- [Luotettavuus ja keksityt väitteet — osa 7](/kurssi/tunti-07/)
- [Työkalujen vertailu — osa 10](/kurssi/tunti-10/)
- [Tietosuoja — osa 11](/kurssi/tunti-11/)
- [Uudelleen käytettävä promptikortti — osa 12](/kurssi/tunti-12/)
