## AI-startin tavoite ja rajaus

AI-startti on valmis 120 minuutin perehdytys ihmiselle, jolle tekoäly on vielä vieras. Ydinpolku on mitoitettu 100 minuuttiin. Sen ympärillä on yhteensä 20 minuuttia hajautettua puskuria kysymyksille, kirjautumiselle, hitaammalle etenemiselle ja yhteiselle purulle.

Kahden tunnin jälkeen osallistuja osaa:

- tehdä turvallisen ensimmäisen kokeilun ennen teoriaan syventymistä
- selittää omin sanoin, mitä tekoäly, generatiivinen tekoäly, kielimalli ja chatbot tarkoittavat
- valita tavalliseen tarpeeseen sopivan työkalutyypin
- muodostaa promptin tehtävästä, taustasta ja lopputuloksen muodosta
- verrata vastausta ehtoihin tai alkuperäiseen aineistoon
- jatkaa keskustelua ja pyytää rajatun korjauksen
- nimetä tietosuojan, epäluotettavuuden ja ihmisen vastuun perusrajat.

Koneoppiminen ja agentti mainitaan vain vapaaehtoisena jatkona. Tässä materiaalissa agentti rajataan kielimallista ja sitä ohjaavasta **agentin ohjauskehyksestä (harness)** muodostuvaksi järjestelmäksi. Rajaus ei ole yleispätevä agentin määritelmä.

## Ennen toteutusta

Varmista etukäteen:

- mitä tekoälypalvelua voidaan käyttää ja edellyttääkö se käyttäjätiliä
- että valittu ChatGPT-palvelu tai henkilökohtainen Microsoft Copilot on käyttövalmis ennen ydinaikaa; organisaation Microsoft 365 Copilot on eri palvelu, ja työ- tai koulutilejä käytetään vain organisaation ohjeiden mukaan
- saavatko osallistujat lisätä tiedoston palveluun
- että osallistujalinkki `/luokka/startti/` ja harjoitusaineiston lataus toimivat
- että jokaisella on vaihtoehto osallistua ilman kirjautumista.

Älä pyydä oikeita henkilötietoja, työasiakirjoja tai luottamuksellista aineistoa. Näytä turvallisuusraja ennen palvelun avaamista ja uudelleen ennen tiedostovaihtoehtoa.

## 120 minuutin toteutus: 100 min ydintä + 20 min puskuria

| Aika | Ydinpolku | Hajautettu puskuri |
|---:|---|---|
| 0–8 min | Tavoite ja turvallisuusraja | — |
| 8–20 min | Ensimmäinen turvallinen kokeilu: valitse etukäteen käyttövalmis palvelu tai esimerkkivastaus (2 min) + lähetä valmis pyyntö tai lue esimerkki ja vastaus (6 min) + vertaa ehtoihin ja pyydä rajattu korjaus (4 min) | — |
| 20–35 min | Kokemuksen selitys neljällä käsitteellä, 10 min | 5 min käsitteiden sanoittamiseen |
| 35–45 min | Tarve ennen työkalutyyppiä, 8 min | 2 min vertailuun |
| 45–60 min | Vastauksen arviointi ja ehtotarkistin, 12 min | 3 min yhteiseen purkuun |
| 60–70 min | Kolmiosainen prompti, 8 min | 2 min kirjoittamiseen |
| 70–82 min | Kysy, arvioi ja täsmennä, 10 min | 2 min palvelun käyttöön |
| 82–95 min | Tekstin muokkaus ja merkitysvertailu, 11 min | 2 min keskusteluun |
| 95–110 min | Tiedosto tai tiimipalaveri, 13 min | 2 min vaihtoehdon viimeistelyyn |
| 110–120 min | Viiden vaiheen malli, kolme muistettavaa ja soveltava lopputesti, 8 min | 2 min jatkopolkuun |

Ydinpolkua on 50 minuuttia kummassakin osassa. Puskuria on 10 minuuttia kummassakin osassa. Puskuri ei ole erillinen tauko, vaan se käytetään siellä, missä ryhmä sitä tarvitsee.

### Chat-palvelun käyttöönoton ohjaus

Näytä osallistujille osan 1 kaksi kuvallista ohjetta. Chat-palvelu tarkoittaa tässä verkkopalvelua, jossa käyttäjä kirjoittaa viestin keskustelun viestikenttään ja saa tekoälyn tuottaman vastauksen.

- **ChatGPT:** avaa `chatgpt.com`. Osallistuja kirjautuu tai rekisteröityy ennen ajoitettua kokeilua, jos palvelu edellyttää sitä. Kun keskustelunäkymä on käytössä, pyyntö kirjoitetaan viestikenttään. Kirjautuminen mahdollistaa keskusteluhistorian. Tarkista tallennusasetukset palvelusta.
- **Henkilökohtainen Microsoft Copilot:** avaa `copilot.com`, valitse **Kirjaudu sisään** ja käytä Microsoft-, Apple- tai Google-tiliä. Viestikenttä avautuu kirjautumisen jälkeen.
- **Organisaation Microsoft 365 Copilot:** käsittele eri palveluna. Ohjaa osallistuja käyttämään työ- tai koulutiliä vain organisaation ohjeiden mukaan.

Varmista ennakkoon, että osallistujat pääsevät käyttämään palvelua. Älä käytä ydinpolun aikaa uuden tilin rekisteröintiin. Jos kirjautuminen ei onnistu heti, ohjaa osallistuja materiaalin esimerkkivastaukseen. Älä lupaa, että ChatGPT toimii Suomessa ilman kirjautumista. Muistuta, ettei kirjautuminen muuta turvallisuusrajaa.

Viralliset ohjeet: [OpenAI — The ChatGPT home page](https://help.openai.com/en/articles/9125172-the-chatgpt-home-page) ja [Microsoft — Getting started with Microsoft Copilot](https://support.microsoft.com/en-US/microsoft-copilot/getting-started-with-microsoft-copilot). Tiedot tarkistettu elokuussa 2026.

## Eriyttäminen

**Ilman käyttäjätiliä:** käytä avattavia esimerkkivastauksia. Oppimistavoite on vastauksen arviointi, ei palveluun kirjautuminen.

**Nopeasti etenevä osallistuja:** tekee sekä tiedosto- että tiimipalaverivaihtoehdon ja perustelee, miten aineisto- ja ehtopohjaisen tehtävän tarkistukset eroavat toisistaan. Osan 1 lopun kaksi täydentävää tehtävää — kuvalliset vaiheet ja kopioitavat pyynnöt ChatGPT:lle ja henkilökohtaiselle Microsoft Copilotille — sopivat samalle osallistujalle myös jälkitehtäviksi.

**Tukea tarvitseva osallistuja:** saa valmiin promptin ja täydentää vain yhden ehdon. Tiedostotehtävässä käytetään ensin arkikielisiä luokkia ja vasta sitten muodollisia termejä.

Interaktiiviset Harjoittele-tehtävät sopivat lisäharjoitteluun tai jälkitehtäviksi. Ohjaaja voi käyttää soveltavaa skenaariota lopetuksessa yhteisesti.

## Arviointi ilman koetta

Seuraa neljää näyttöä:

1. Osallistuja käyttää turvallista aineistoa.
2. Osallistuja nimeää promptista tehtävän, taustan ja lopputuloksen muodon.
3. Osallistuja vertaa vastausta ehtoon tai alkuperäiseen aineistoon.
4. Osallistuja perustelee, käytetäänkö, korjataanko vai hylätäänkö tulos.

AI-startista ei synny osaamispisteitä eikä sivusto myönnä suoritusta.

## Yleiset väärinkäsitykset

### “Kaikki tekoäly on chatbotteja”

Chatbot on käyttöliittymä. Tekoäly on laaja yleisnimitys, ja kielimalli on kieltä käsittelevä malli.

### “Hyvä prompti takaa oikean vastauksen”

Hyvä prompti auttaa tavoitteen toteutumisessa, mutta ei tee mallista tietolähdettä eikä poista tarkistamisen tarvetta.

### “Vastaus näyttää valmiilta, joten se on valmis”

Palauta näkyviin viiden vaiheen malli: tehtävä, tarkastelu, vertailu, korjaus ja ihmisen käyttöpäätös.

## Materiaalit

- [Osallistujan luokkaversio](/luokka/startti/)
- [Itsenäinen AI-startti](/startti/)
- [Turvallinen harjoitusaineisto](/downloads/ai-startti-harjoitusaineisto.txt)
- [AI · Perusteet -verkkokurssi](/kurssi/)
