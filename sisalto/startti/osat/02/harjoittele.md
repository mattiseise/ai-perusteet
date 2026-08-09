## Tarkista toimintatapasi

```task
{
  "type": "classify",
  "title": "Tunnista promptin kolme osaa",
  "intro": "Luokittele promptin osat niiden tehtävän mukaan. Osien järjestys voi vaihdella, kunhan tarvittavat tiedot ovat mukana.",
  "categories": ["Tehtävä", "Tausta", "Lopputuloksen muoto"],
  "items": [
    {"text": "Tiivistä nämä muistiinpanot", "answer": 0, "explain": "Tämä kertoo, mitä tekoälyn halutaan tekevän."},
    {"text": "Lukija ei ollut mukana tapahtumassa", "answer": 1, "explain": "Tämä antaa tehtävän kannalta tarpeellisen taustan."},
    {"text": "Kirjoita enintään viisi luetelmakohtaa", "answer": 2, "explain": "Tämä määrittelee vastauksen rakenteen ja pituuden."},
    {"text": "Älä lisää aineistosta puuttuvia vastuuhenkilöitä", "answer": 1, "explain": "Tämä on aineistoon liittyvä raja ja osa taustaa."},
    {"text": "Erota päätökset avoimista kysymyksistä", "answer": 2, "explain": "Tämä määrittelee lopputuloksen rakenteen."}
  ],
  "summary": "Tehtävä, tausta ja lopputuloksen muoto auttavat kirjoittamaan käyttökelpoisen promptin. Niiden ei tarvitse olla yhdessä pakollisessa järjestyksessä."
}
```

```task
{
  "type": "classify",
  "title": "Havainto, tulkinta vai lisäys?",
  "intro": "Luokittele tekoälyn tiivistelmän kohdat suhteessa alkuperäiseen harjoitusaineistoon.",
  "categories": ["Havainto", "Perusteltu tulkinta", "Perusteeton lisäys"],
  "items": [
    {"text": "Tapahtuman teemaksi valittiin Löytämisen päivä.", "answer": 0, "explain": "Päätös löytyy aineistosta suoraan."},
    {"text": "Ohjelmaan tulee kolme työpajaa.", "answer": 0, "explain": "Työpajojen määrä löytyy aineistosta suoraan."},
    {"text": "Tapahtuman ohjelma kestää neljä tuntia.", "answer": 1, "explain": "Kesto voidaan päätellä kello 13:n aloituksesta ja kello 17:n lopetuksesta, kun kohta kerrotaan tulkintana."},
    {"text": "Veera varaa tilan maanantaihin mennessä.", "answer": 2, "explain": "Aineistossa ei nimetä Veeraa eikä maanantain määräaikaa."},
    {"text": "Sateen varapaikka on vielä avoin.", "answer": 0, "explain": "Varapaikka mainitaan aineistossa avoimena kysymyksenä."},
    {"text": "Tapahtumaan odotetaan tarkalleen 240 osallistujaa.", "answer": 2, "explain": "Osallistujamäärä on aineistossa vielä avoin."}
  ],
  "summary": "Vertaa tulosta alkuperäiseen aineistoon. Erota suora havainto, aineiston tukema perusteltu tulkinta ja perusteeton lisäys."
}
```

```task
{
  "type": "reflect",
  "title": "Oma tarkistuslista",
  "prompt": "Kirjoita omin sanoin, mitä tarkistat seuraavan kerran ennen tekoälyvastauksen käyttöä.",
  "min_chars": 60,
  "expert": "Hyvä tarkistuslista kattaa ainakin aineiston turvallisuuden, pyynnön ehtojen toteutumisen, tärkeiden väitteiden lähteet ja sen, kuka vastaa lopullisesta käytöstä.",
  "checklist": [
    "Mainitsin aineiston turvallisuuden tai käyttöluvan",
    "Mainitsin vastauksen vertaamisen pyyntöön tai alkuperäiseen aineistoon",
    "Mainitsin tärkeiden väitteiden lähdetarkistuksen",
    "Mainitsin ihmisen vastuun"
  ]
}
```
