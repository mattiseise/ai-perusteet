# Tekoäly vai tavallinen sääntö? — mistä eron tunnistaa

## Sata sämpylää maanantaiksi

Pieni ruokakauppa paistaa joka aamu sämpylöitä. Kauppiaan pitää päättää jo edellisenä iltana, montako niitä huomiseksi varataan. Jos sämpylöitä on liian vähän, hylly on tyhjä ennen iltapäivää. Jos niitä on liikaa, osa jää myymättä.

Helpointa on antaa tietokoneelle valmis ohje:

> Jos huomenna on maanantai, varaa 100 sämpylää. Muina päivinä varaa 140.

Tällainen ohje on **jos–niin-sääntö**. Ohjelmaa, joka toimii valmiiksi kirjoitettujen sääntöjen mukaan, kutsutaan **sääntöpohjaiseksi järjestelmäksi**. Se tekee täsmälleen sen, mitä sääntöön on kirjoitettu. Se ei tiedä, että ensi maanantai osuu hiihtolomalle tai että ulkona sataa kaatamalla. Maanantaiksi tulee sata sämpylää.

Sääntö ei silti ole huono ratkaisu. Kun tilanne on selkeä ja ohjelman pitää toimia ennustettavasti, sääntö on usein juuri oikea työkalu. Kulkukortilla aukeava ovi toimii näin: jos kortti on sallittujen korttien listalla, ovi aukeaa. Kukaan ei halua ovea, joka arvailee.

## ”Se teki sen itse” ei vielä tarkoita tekoälyä

Kaupan ohjelma voi katsoa viikonpäivän, valita säännöstä oikean määrän ja lähettää tilauksen itse. Tämä on **automaatiota**: tietokone hoitaa työvaiheen, eikä ihmisen tarvitse tehdä jokaista kohtaa käsin.

Automaatio on kätevää, mutta se ei yksin kerro, onko mukana tekoälyä. Sämpylätilaus lähti itsestään, ja silti sen takana oli vain yksi jos–niin-sääntö. Automaation takana voi olla myös esimerkeillä koulutettu malli tai sääntö ja malli yhdessä. Niistä lisää seuraavaksi. Kun joku siis kertoo, että ohjelma ”teki sen itse”, kysy aina, minkä perusteella se toimi.

## Toinen tapa: malli koulutetaan esimerkeillä

Sääntö ei enää riitä, kun lopputulokseen vaikuttaa monta asiaa yhtä aikaa. Sämpylöiden menekki eli se, montako sämpylää päivässä myydään, riippuu viikonpäivästä, säästä, juhlapyhistä ja siitä, onko torilla tapahtuma. Jokaiselle yhdistelmälle olisi liian työlästä kirjoittaa oma sääntö.

Kauppiaalla on kuitenkin tallessa tiedot aiemmista myyntipäivistä: mikä viikonpäivä oli, millainen sää ja montako sämpylää myytiin. Jokainen päivä on yksi esimerkki. Yhdessä esimerkit ovat kaupan **dataa**. Kun data annetaan tietokoneelle, tietokone etsii siitä yhteyksiä. Se voi huomata, että perjantaisin myydään usein enemmän, sateella asiakkaita käy vähemmän ja toritapahtuma lisää myyntiä. Tätä kutsutaan kouluttamiseksi. Lopputulos on **koneoppimismalli**, eli malli, joka on koulutettu aiemmilla esimerkeillä ja antaa uudesta päivästä arvion.

Jos huomenna on lämmin perjantai ja torilla on tapahtuma, malli arvioi, että sämpylöitä tarvitaan tavallista enemmän.

Arvio on kuitenkin vain arvio. Malli ei tiedä, mitä huomenna tapahtuu. Se päättelee aiempien päivien perusteella, ja huominen voi olla erilainen kuin yksikään niistä. Siksi kannattaa katsoa, sopiiko arvio siihen, mitä huomisesta jo tiedetään, ennen kuin tilaus tehdään.

<figure class="ai-demo"><span class="ai-demo__tag" id="l01a-t"><i aria-hidden="true">// </i>kolme tapaa päättää sämpylätilaus</span>
<div class="ai-demo__stage" style="display:flex;align-items:center;justify-content:center;height:320px">
  <div class="l01a-wrap" data-once role="img" aria-labelledby="l01a-t" aria-describedby="l01a-d">
    <span class="sr-only" id="l01a-d">Leipomo päättää sämpylöiden määrän kolmella tavalla. Valmis sääntö antaa maanantaille aina 100 sämpylää riippumatta siitä, että hiihtolomaviikolla meni vain 40. Koulutettu malli laskee aiemmista maanantaista (92, 78 ja 85 kappaletta) arvion 96 sämpylää. Yhdistelmässä mallin arvio 96 kulkee säännön tarkistuksen läpi: tilaus ei saa ylittää 120:tä, joten tilaus on 96.</span>
    <div class="l01a-c c1"><strong class="l01a-h" style="color:#7FD0A8">VALMIS SÄÄNTÖ</strong>
      <span class="l01a-rule">jos maanantai → 100 kpl</span>
      <span class="l01a-row r1">ma 6.4. <b>100</b> <i class="ok">meni 96</i></span>
      <span class="l01a-row r2">ma 13.4. <b>100</b> <i class="ok">meni 92</i></span>
      <span class="l01a-row r3">ma 20.4. <b>100</b> <i class="bad">meni 40 · hiihtoloma</i></span>
      <em class="l01a-note n1">Sääntö ei tiedä lomaviikosta.</em></div>
    <div class="l01a-c c2"><strong class="l01a-h" style="color:#C9B7F1">KOULUTETTU MALLI</strong>
      <span class="l01a-rule">aiemmat maanantait → arvio</span>
      <span class="l01a-row r4">ma 6.4. <b>96</b></span>
      <span class="l01a-row r5">ma 13.4. <b>92</b></span>
      <span class="l01a-row r6">ma 20.4. <b>40</b> <i class="dim">loma</i></span>
      <em class="l01a-note n2">→ ensi maanantai: <b>96 kpl</b></em></div>
    <div class="l01a-c c3"><strong class="l01a-h" style="color:#7FD0A8">YHDISTELMÄ</strong>
      <span class="l01a-rule">mallin arvio + säännön tarkistus</span>
      <span class="l01a-row r7">malli ehdottaa <b>96</b></span>
      <span class="l01a-row r8">sääntö: ei yli <b>120</b></span>
      <span class="l01a-row r9">sääntö: ei alle <b>30</b></span>
      <em class="l01a-note n3">→ tilaus <b>96 kpl</b> <i class="ok">hyväksytty</i></em></div>
  </div>
</div>
<figcaption class="ai-demo__cap">Valmis sääntö antaa saman vastauksen tilanteesta riippumatta. Koulutettu malli painottaa aiempia havaintoja. Yhdistelmässä mallin arvio kulkee säännön tarkistuksen läpi — samassa järjestelmässä voidaan käyttää molempia.</figcaption></figure>
<style>
.l01a-wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;width:700px;font-family:var(--font-mono);animation:l01aw 15s 1 forwards}
@keyframes l01aw{0%,100%{opacity:1}}
.l01a-c{position:relative;padding:16px 16px 14px;border:1px solid #34415F;border-radius:14px;background:#172038;color:#EAEEF8;opacity:0;transform:translateY(10px)}
.l01a-c.c1{animation:l01a1 15s 1 forwards}
.l01a-c.c2{animation:l01a2 15s 1 forwards}
.l01a-c.c3{border-color:#2F9E69;animation:l01a3 15s 1 forwards}
@keyframes l01a1{0%,2%{opacity:0;transform:translateY(10px)}10%,100%{opacity:1;transform:none}}
@keyframes l01a2{0%,30%{opacity:0;transform:translateY(10px)}38%,100%{opacity:1;transform:none}}
@keyframes l01a3{0%,58%{opacity:0;transform:translateY(10px)}
  66%{opacity:1;transform:none;box-shadow:0 0 0 0 rgba(47,158,105,0)}
  80%{opacity:1;transform:none;box-shadow:0 0 0 6px rgba(47,158,105,.22)}
  90%,100%{opacity:1;transform:none;box-shadow:0 0 0 0 rgba(47,158,105,0)}}
.l01a-h{display:block;font-size:12px;font-weight:700;letter-spacing:.06em;margin-bottom:8px}
.l01a-rule{display:block;font-size:11.5px;line-height:1.35;color:#B9C2DA;border-bottom:1px dashed #34415F;padding-bottom:8px;margin-bottom:8px}
.l01a-row{display:flex;align-items:baseline;gap:6px;font-size:12px;line-height:1.9;color:#EAEEF8;opacity:0}
.l01a-row b{font-weight:700}
.l01a-row i{font-style:normal;font-size:11px}
.l01a-row i.ok{color:#7FD0A8}
.l01a-row i.bad{color:#FFB4A2}
.l01a-row i.dim{color:#9AA6BD}
.l01a-note{display:block;margin-top:10px;font-style:normal;font-size:11.5px;line-height:1.4;color:#C9B7F1;opacity:0}
.l01a-note i.ok{font-style:normal;color:#7FD0A8}
/* Rivit ilmestyvät yksi kerrallaan, jotta lukija ehtii verrata lukuja. */
.l01a-row.r1{animation:l01ar 15s 1 forwards;animation-delay:1.8s}
.l01a-row.r2{animation:l01ar 15s 1 forwards;animation-delay:2.4s}
.l01a-row.r3{animation:l01ar 15s 1 forwards;animation-delay:3.0s}
.l01a-note.n1{animation:l01ar 15s 1 forwards;animation-delay:3.8s}
.l01a-row.r4{animation:l01ar 15s 1 forwards;animation-delay:6.4s}
.l01a-row.r5{animation:l01ar 15s 1 forwards;animation-delay:6.9s}
.l01a-row.r6{animation:l01ar 15s 1 forwards;animation-delay:7.4s}
.l01a-note.n2{animation:l01ar 15s 1 forwards;animation-delay:8.2s}
.l01a-row.r7{animation:l01ar 15s 1 forwards;animation-delay:10.4s}
.l01a-row.r8{animation:l01ar 15s 1 forwards;animation-delay:10.9s}
.l01a-row.r9{animation:l01ar 15s 1 forwards;animation-delay:11.4s}
.l01a-note.n3{animation:l01ar 15s 1 forwards;animation-delay:12.2s}
@keyframes l01ar{0%{opacity:0}4%,100%{opacity:1}}
@media (max-width:680px){.l01a-wrap{width:100%;grid-template-columns:1fr}}
</style>

**Tekoäly** on yleisnimi (kattotermi) menetelmille, joilla kone voi esimerkiksi tunnistaa, ennustaa, suositella tai tuottaa sisältöä. Koneoppiminen on yksi tapa toteuttaa sitä, ja suuri osa arjen tekoälystä on tehty juuri näin. Puhelimen kuvahaku löytää kuvat hakusanalla ”koira”, sähköposti siirtää roskapostin sivuun, ja ChatGPT ja Claude kirjoittavat tekstiä. Yksikään niistä ei toimi pelkän ihmisen kirjoittaman sääntölistan varassa.

## Malli ei opi uutta joka käyttökerralla

Tässä kohdassa moni erehtyy. Mallilla on kaksi eri vaihetta. **Kouluttaminen** tarkoittaa, että malli rakennetaan aiemmista esimerkeistä. **Käyttäminen** tarkoittaa, että valmiilta mallilta pyydetään arvio uudesta tapauksesta.

Kaupan malli ei yleensä muutu siitä, että siltä pyydetään arvio huomisesta. Jos kauppias haluaa, että malli ottaa huomioon myös tämän syksyn myynnin, jonkun pitää kerätä uutta dataa ja kouluttaa malli uudelleen. Se on erillinen työvaihe. Pelkkä mallin käyttäminen ei kouluta sitä.

## Usein käytössä on sekä malli että sääntö

Aina ei tarvitse valita mallin ja säännön väliltä. Kaupan malli voi ehdottaa huomiseksi 220 sämpylää. Kauppias on kuitenkin kirjoittanut säännön: jos tilaus on yli 200 sämpylää, se näytetään ihmiselle ennen lähettämistä. Järjestelmässä on silloin kolme osaa:

1. Malli arvioi, montako sämpylää tarvitaan.
2. Sääntö tarkistaa, onko tilaus tavallista suurempi.
3. Ihminen hyväksyy suuren tilauksen.

Tällainen yhdistelmä on tavallinen. Malli auttaa silloin, kun huomioon pitää ottaa monta asiaa yhtä aikaa. Sääntö pitää huolen siitä, että toiminta pysyy sovituissa rajoissa.

## Kumpi on parempi, sääntö vai malli?

Kumpikaan ei ole toista parempi. Ne sopivat eri tehtäviin.

Sääntö sopii, kun ehdot ovat selvät, ne muuttuvat harvoin ja lopputuloksen pitää olla ennustettava. Esimerkiksi kulkukorttiovi ja muistutus, joka tulee aina samaan kellonaikaan, toimivat hyvin säännöllä.

Mallista on hyötyä, kun aiempia esimerkkejä on paljon ja tilanteeseen vaikuttaa niin moni asia, ettei sitä saa kuvattua yhdellä säännöllä. Sämpylöiden menekin arvioiminen on tällainen tehtävä.

Malli ei ole säännön hienompi versio. Jos tehtävä hoituu yhdellä varmalla ehdolla, malli voi tehdä ratkaisusta turhan monimutkaisen. Jos taas mallin arvion perusteella tehdään jotain kallista, vaarallista tai vaikeasti peruttavaa, ihmisen voi olla syytä tarkistaa arvio ensin.

## Mistä tiedät, kumpaa järjestelmä käyttää?

Et ainakaan nimestä etkä siitä, että järjestelmä vaikuttaa älykkäältä. Sama tehtävä voidaan toteuttaa kummalla tavalla tahansa. Kysy näitä:

- Onko toiminta kirjoitettu valmiiksi jos–niin-sääntöinä?
- Onko mukana malli, joka on koulutettu aiemmilla esimerkeillä?
- Käytetäänkö molempia?
- Kertooko kuvaus tarpeeksi siitä, miten järjestelmä on tehty, vai pitääkö kysyä lisää?

Kokeile kysymyksiä näihin kolmeen kuvaukseen. ”Ohjelma valitsee sopivan määrän” ei vielä kerro mitään siitä, miten ohjelma on tehty. ”Määrä katsotaan aina samasta taulukosta” tarkoittaa valmista sääntöä. ”Malli on koulutettu aiempien päivien tiedoilla” tarkoittaa, että mukana on koneoppimista.

## Yhteenveto

Tietokone voi toimia valmiin säännön mukaan tai käyttää mallia, joka on koulutettu aiemmilla esimerkeillä. Usein samassa järjestelmässä on molempia, ja ihminen voi tarkistaa tärkeät päätökset. Se, että jokin tapahtuu automaattisesti, ei vielä kerro, kummasta on kyse.

Malli antaa arvion, ei varmaa tietoa. Se ei yleensä opi uutta silloin, kun sitä käytetään. Älä siis päättele järjestelmän toimintaa sen nimestä tai siitä, että se vaikuttaa älykkäältä. Kysy, miten se on tehty.

---

## Lähteet ja tarkistuspäivä

- [OECD: Updated definition of an AI system](https://oecd.ai/en/wonk/definition)
- [Google for Developers: Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/)

Tarkistettu 21.7.2026.
