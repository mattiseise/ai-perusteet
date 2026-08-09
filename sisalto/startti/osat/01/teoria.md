## Ennen kuin aloitat

Tässä AI-startissa saat kokeilla tekoälyä turvallisesti ja ilman teknisiä esitietoja. Voit käyttää mitä tahansa käytössäsi olevaa chat-pohjaista tekoälypalvelua. Jos et halua kirjautua palveluun, voit tehdä arviointitehtävät valmiiden esimerkkivastausten avulla.

> **Pidä tämä raja koko ajan:** älä kirjoita palveluun henkilötietoja, salasanoja, terveystietoja, luottamuksellisia asiakirjoja tai muuta aineistoa, jonka käsittelyyn sinulla ei ole lupaa. Käytä kokeiluissa keksittyä tai muuten turvalliseksi varmistettua aineistoa.

Tämän osan jälkeen osaat erottaa kuusi peruskäsitettä, tunnistaa tavallisimmat tekoälypalveluiden tyypit ja arvioida ensimmäistä tekoälyvastaustasi.

## Kuusi käsitettä kartalla

<figure class="startti-concept-map" aria-labelledby="concept-map-title concept-map-caption">
  <div id="concept-map-title" class="startti-figure-title">Kuusi käsitettä kuvaa tekoälykentän eri rooleja</div>
  <div class="concept-role-grid">
    <div class="concept-node"><small>Yleisnimitys</small><strong>Tekoäly</strong><span>järjestelmät, jotka tekevät älykkäänä pidettyjä tehtäviä</span></div>
    <div class="concept-node"><small>Rakentamistapa</small><strong>Koneoppiminen</strong><span>malli oppii aineiston esimerkeistä</span></div>
    <div class="concept-node"><small>Sisältöä tuottava järjestelmä</small><strong>Generatiivinen tekoäly</strong><span>tuottaa uutta tekstiä, kuvaa, ääntä tai muuta sisältöä</span></div>
    <div class="concept-node"><small>Malli</small><strong>Kielimalli</strong><span>käsittelee ja tuottaa kieltä</span></div>
    <div class="concept-node concept-node--interface"><small>Käyttöliittymä</small><strong>Chatbot</strong><span>mahdollistaa keskustelun järjestelmän kanssa</span></div>
    <div class="concept-node concept-node--system"><small>Tämän kurssin rajattu agenttijärjestelmä</small><strong>Agentti</strong><span>kielimalli ja agentin ohjauskehys</span></div>
  </div>
  <figcaption id="concept-map-caption">Kortit eivät kuvaa tekoälyn rinnakkaisia alaluokkia eivätkä muodosta yhtä etenemisketjua. Ne nimeävät yleisnimityksen, rakentamistavan, järjestelmän, mallin ja käyttöliittymän sekä tämän kurssin rajatun agenttijärjestelmän.</figcaption>
</figure>

**Tekoäly** on laaja yleisnimitys tietokonejärjestelmille, jotka tekevät tehtäviä, joita on totuttu pitämään älykkäinä. Kaikki tekoäly ei tuota tekstiä eikä kaikki tekoäly toimi chatissa.

**Koneoppiminen** on tapa rakentaa järjestelmä niin, että se oppii aineiston esimerkeistä sen sijaan, että jokainen sääntö kirjoitettaisiin valmiiksi. Oppiminen ei tarkoita ihmisen kaltaista ymmärtämistä.

**Generatiivinen tekoäly** tuottaa uutta sisältöä, kuten tekstiä, kuvia, ääntä, videota tai koodia. Tulos perustuu koulutusaineistosta opittuihin malleihin.

**Kielimalli** on malli, joka käsittelee ja tuottaa kieltä. Se voi kirjoittaa sujuvasti, mutta sujuvuus ei todista, että väite on tosi.

**Chatbot** on keskusteluun rakennettu käyttöliittymä. Sen taustalla voi olla kielimalli, sääntöjä, hakutoimintoja tai niiden yhdistelmä.

**Agentti** tarkoittaa tässä materiaalissa rajattua järjestelmää, joka muodostuu kielimallista ja sitä ohjaavasta **agentin ohjauskehyksestä (harness)**. Ohjauskehys voi esimerkiksi hallita tehtävän vaiheita ja työkalujen käyttöä. Tämä on AI · Perusteet -kurssin rajaus, ei yleispätevä agentin määritelmä.

## Kuusi työkalutyyppiä

Tuotenimiä tärkeämpää on tunnistaa, millaiseen tehtävään palvelu on tarkoitettu.

<div class="startti-tool-grid">
  <div><strong>Keskustelu ja tekstityö</strong><span>Kysymykset, luonnokset, tiivistykset ja tekstin muokkaus.</span></div>
  <div><strong>Haku ja tutkiminen</strong><span>Verkkolähteiden etsiminen, kokoaminen ja vertailu.</span></div>
  <div><strong>Kuvan, äänen ja videon tuottaminen</strong><span>Uuden media-aineiston luominen kuvauksesta.</span></div>
  <div><strong>Kuvien ja tiedostojen käsittely</strong><span>Sisällön kuvaileminen, poimiminen, tiivistäminen ja muuntaminen.</span></div>
  <div><strong>Koodausavustajat</strong><span>Koodin luonnostelu, selittäminen, testaaminen ja korjaaminen.</span></div>
  <div><strong>Agentit ja monivaiheiset tehtävät</strong><span>Rajattujen työvaiheiden suunnittelu ja toteuttaminen työkalujen avulla.</span></div>
</div>

Yksi palvelu voi kuulua useaan tyyppiin. Työkalun valinnassa ratkaisee tehtävä, käsiteltävän aineiston turvallisuus ja se, miten tulos voidaan tarkistaa.

## Ensimmäinen turvallinen kokeilu

Valitse yksi oikea mutta turvallinen asia, johon haluat apua. Se voi olla esimerkiksi viikko-ohjelman luonnostelu, uuden käsitteen selitys tai kolmen illallisidean keksiminen. Älä käytä oikeita nimiä tai luottamuksellisia tietoja.

Kokeile tätä rakennetta:

> Auta minua suunnittelemaan kolmen arki-illan ruokalista. Ruokien pitää valmistua enintään 30 minuutissa ja ainesten löytyä tavallisesta ruokakaupasta. Anna tulos taulukkona, jossa ovat ruoka, pääraaka-aineet ja valmistusaika.

Lue vastaus hitaasti. Kysy sitten yksi täsmennys, esimerkiksi: “Vaihda yksi ruoka kasvisruoaksi ja pidä muut ehdot ennallaan.” Keskustelu ei ole yhden täydellisen lauseen suoritus — ensimmäistä vastausta saa ja kannattaa korjata.

Jos et käytä tekoälypalvelua, arvioi tämä keksitty esimerkkivastaus:

<details class="startti-example"><summary>Näytä esimerkkivastaus arvioitavaksi</summary>
  <div class="startti-example-body">
    <table>
      <thead><tr><th>Ruoka</th><th>Pääraaka-aineet</th><th>Valmistusaika</th></tr></thead>
      <tbody>
        <tr><td>Sitruunapasta</td><td>pasta, sitruuna, kerma, juusto</td><td>25 min</td></tr>
        <tr><td>Paputortillat</td><td>tortillat, pavut, maissi, salaatti</td><td>20 min</td></tr>
        <tr><td>Uunijuurekset</td><td>juurekset, kikherneet, jogurtti</td><td>45 min</td></tr>
      </tbody>
    </table>
    <p>Vastaus näyttää siistiltä, mutta kolmas ehdotus rikkoo 30 minuutin ehdon. Se on helppo havainto siitä, miksi tulosta pitää verrata alkuperäiseen pyyntöön.</p>
  </div>
</details>

## Arvioi ennen kuin käytät

Kysy vastauksesta kolme kysymystä:

1. **Vastasiko se siihen, mitä pyysin?** Tarkista jokainen ehtosi.
2. **Onko siinä väitteitä, jotka vaativat lähteen?** Tärkeä tai yllättävä tieto pitää varmistaa alkuperäislähteestä.
3. **Voiko virheestä aiheutua haittaa?** Mitä vakavampi seuraus, sitä vahvempi tarkistus tarvitaan.

Tekoäly voi keksiä uskottavalta kuulostavia nimiä, lukuja, lähteitä ja tapahtumia. Tätä ei aina näe tekstin tyylistä. Siksi tekoälyn vastaus on luonnos tai ehdotus, ei automaattisesti todiste.

## Jatka syvemmälle

- [Tekoälyn ja koneoppimisen ero — osa 1](/kurssi/tunti-01/)
- [Mitä nykytekoäly osaa — osa 2](/kurssi/tunti-02/)
- [Miten generatiivinen tekoäly tuottaa tekstiä — osa 3](/kurssi/tunti-03/)
- [Chatbotista agenttiin — osa 19](/kurssi/tunti-19/)
