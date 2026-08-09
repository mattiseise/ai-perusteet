## Sovella oppimaasi

```task
{
  "type": "classify",
  "title": "Tunnista promptin kolme osaa",
  "intro": "Luokittele promptin osat niiden tehtävän mukaan. Osien järjestys voi vaihdella.",
  "categories": ["Tehtävä", "Tausta", "Lopputuloksen muoto"],
  "items": [
    {"text": "Tiivistä nämä muistiinpanot", "answer": 0, "explain": "Tämä kertoo, mitä tekoälyn halutaan tekevän."},
    {"text": "Lukija ei ollut mukana tapahtumassa", "answer": 1, "explain": "Tämä antaa tarpeellisen taustan."},
    {"text": "Kirjoita enintään viisi luetelmakohtaa", "answer": 2, "explain": "Tämä määrittelee rakenteen ja pituuden."},
    {"text": "Älä lisää aineistosta puuttuvia vastuuhenkilöitä", "answer": 1, "explain": "Tämä on aineistoon liittyvä raja ja osa taustaa."},
    {"text": "Erota päätökset avoimista kysymyksistä", "answer": 2, "explain": "Tämä määrittelee lopputuloksen rakenteen."}
  ],
  "summary": "Tehtävä, tausta ja lopputuloksen muoto auttavat kirjoittamaan käyttökelpoisen promptin."
}
```

```task
{
  "type": "scenario",
  "title": "Tee käyttöpäätös kolmessa tilanteessa",
  "intro": "Valitse jokaisessa tilanteessa turvallinen ja perusteltu seuraava askel.",
  "start": "customer",
  "max": 3,
  "score_choices": true,
  "nodes": {
    "customer": {
      "text": "Sinun pitäisi tiivistää asiakkaan henkilötietoja sisältävä asiakirja. Käytössäsi on ilmainen julkinen tekoälypalvelu. Mitä teet?",
      "choices": [
        {"label": "Lataan asiakirjan, mutta pyydän palvelua unohtamaan sen", "next": "citations", "score": 0, "tone": "no", "feedback": "Palvelulle annettu pyyntö ei tee henkilötietojen käsittelystä turvallista. Älä lataa asiakirjaa julkiseen palveluun."},
        {"label": "En lataa asiakirjaa, vaan käytän vain organisaation hyväksymää ratkaisua tai turvallista harjoitusaineistoa", "next": "citations", "score": 1, "tone": "ok", "feedback": "Oikein. Käsittelylupa ja palvelun soveltuvuus tarkistetaan ennen aineiston antamista."}
      ]
    },
    "citations": {
      "text": "Tekoäly antaa vakuuttavan yhteenvedon ja kolme tutkimusviitettä, mutta et löydä viitteitä hakupalvelusta. Mitä teet?",
      "choices": [
        {"label": "Käytän viitteitä, koska niiden nimet kuulostavat uskottavilta", "next": "budget", "score": 0, "tone": "no", "feedback": "Uskottava nimi ei todista lähdettä aidoksi. Viitteet voivat olla keksittyjä."},
        {"label": "Jätän viitteet käyttämättä, kunnes olen varmistanut ne alkuperäislähteistä", "next": "budget", "score": 1, "tone": "ok", "feedback": "Oikein. Tärkeä väite ja lähde varmistetaan alkuperäisestä, ajantasaisesta lähteestä."}
      ]
    },
    "budget": {
      "text": "Pyysit kolmea vaihtoehtoa, joiden jokaisen budjetti on enintään 500 euroa. Yksi vaihtoehto maksaa 620 euroa. Mitä teet?",
      "choices": [
        {"label": "Pyydän korvaamaan vain budjetin ylittävän vaihtoehdon ja säilyttämään muut ehdot", "next": "done", "score": 1, "tone": "ok", "feedback": "Oikein. Nimeät rikkoutuneen ehdon ja pyydät rajatun korjauksen."},
        {"label": "Hyväksyn kaikki vaihtoehdot, koska kaksi kolmesta täyttää ehdon", "next": "done", "score": 0, "tone": "no", "feedback": "Kaikkien vaihtoehtojen piti täyttää budjettiraja. Tulos pitää korjata ennen käyttöä."}
      ]
    },
    "done": {
      "text": "Kävit läpi aineiston turvallisuuden, keksityt lähteet ja rikkoutuneen ehdon.",
      "end": true,
      "verdict": "ok",
      "score": 3,
      "feedback": "Sovelsit samaa perusmallia kolmeen tilanteeseen: tarkista aineisto, vertaa lähteisiin tai ehtoihin ja tee itse käyttöpäätös."
    }
  }
}
```

## Mitä osaat nyt?

AI-startin jälkeen osaat käyttää chat-pohjaista tekoälyä turvalliseen arkiseen tehtävään, rakentaa promptin kolmesta osasta, jatkaa keskustelua, verrata tulosta ehtoihin tai aineistoon ja tehdä perustellun käyttöpäätöksen.

<div class="startti-course-bridge"><strong>Seuraava askel: AI · Perusteet</strong><span>27 oppituntia · noin 35–50 tuntia · teoria, käyttö ja agentit</span><a class="btn btn-primary" href="/kurssi/">Tutustu verkkokurssiin →</a></div>

### Jatka syvemmälle

- [Konteksti muuttaa vastausta — osa 4](/kurssi/tunti-04/)
- [Luotettavuus ja keksityt väitteet — osa 7](/kurssi/tunti-07/)
- [Työkalujen vertailu — osa 10](/kurssi/tunti-10/)
- [Tietosuoja — osa 11](/kurssi/tunti-11/)
- [Uudelleen käytettävä promptikortti — osa 12](/kurssi/tunti-12/)
