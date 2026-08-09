## Kokeile valintoja

```task
{
  "type": "classify",
  "title": "Valitse tarpeeseen sopiva työkalutyyppi",
  "intro": "Luokittele tarve ensisijaisen työkalutyypin mukaan. Yksi palvelu voi silti sisältää useita toimintoja.",
  "categories": ["Keskustelu ja tekstityö", "Haku ja tutkiminen", "Median tuottaminen", "Kuvien ja tiedostojen käsittely", "Koodausavustaja"],
  "items": [
    {"text": "Haluan muokata oman tekstini selkeämmäksi.", "answer": 0, "explain": "Tekstin muokkaus on keskustelu- ja tekstityökalun tavallinen tehtävä."},
    {"text": "Haluan etsiä ajankohtaiselle väitteelle alkuperäislähteen.", "answer": 1, "explain": "Lähteiden etsiminen kuuluu hakuun ja tutkimiseen."},
    {"text": "Haluan tehdä ideasta kuvitusluonnoksen.", "answer": 2, "explain": "Uuden kuvan luominen kuuluu median tuottamiseen."},
    {"text": "Haluan poimia taulukon turvallisesta kuvasta.", "answer": 3, "explain": "Sisällön poimiminen kuvasta kuuluu kuvien ja tiedostojen käsittelyyn."},
    {"text": "Haluan selityksen ohjelmakoodin virheeseen.", "answer": 4, "explain": "Koodausavustaja on tehtävään suunniteltu työkalutyyppi."}
  ],
  "summary": "Valitse työkalu tehtävän, turvallisuuden ja tarkistettavuuden perusteella — ei vain tutun tuotenimen mukaan."
}
```

```task
{
  "type": "quiz",
  "title": "Tarkista turvallisuus ja ehdot",
  "intro": "Valitse tilanteeseen paras toimintatapa.",
  "items": [
    {
      "q": "Ruokalistassa yksi ruoka kestää 45 minuuttia, vaikka rajana oli 30 minuuttia. Mitä teet?",
      "options": [
        {"text": "Pyydän korjaamaan kyseisen ruoan ja säilyttämään muut ehdot", "correct": true, "explain": "Tunnistit rikkoutuneen ehdon ja pyydät rajatun korjauksen."},
        {"text": "Käytän vastausta sellaisenaan, koska taulukko näyttää hyvältä", "correct": false, "explain": "Esitystapa ei korvaa ehtojen tarkistamista."},
        {"text": "Pyydän saman vastauksen pidempänä", "correct": false, "explain": "Pituus ei korjaa rikkoutunutta ehtoa."}
      ]
    },
    {
      "q": "Mikä sopii turvalliseen ensimmäiseen tiedostokokeiluun?",
      "options": [
        {"text": "Kurssin keksitty harjoitusaineisto", "correct": true, "explain": "Harjoitusaineisto ei sisällä henkilötietoja tai luottamuksellista tietoa."},
        {"text": "Asiakkaan tunnistetietoja sisältävä asiakirja", "correct": false, "explain": "Asiakasasiakirjaa ei syötetä julkiseen palveluun."},
        {"text": "Työpaikan salainen sopimus", "correct": false, "explain": "Luottamuksellista aineistoa ei käytetä ilman lupaa ja soveltuvaa ratkaisua."}
      ]
    }
  ],
  "summary": "Turvallinen aineisto ja vastauksen vertaaminen ehtoihin kuuluvat tekoälyn peruskäyttöön."
}
```
