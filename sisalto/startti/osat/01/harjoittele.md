## Tarkista käsitteet

```task
{
  "type": "match",
  "title": "Yhdistä käsite ja kuvaus",
  "intro": "Etsi jokaiselle käsitteelle sitä parhaiten vastaava kuvaus.",
  "pairs": [
    {"a": "Tekoäly", "b": "Yleisnimitys älykkäänä pidettyjä tehtäviä tekeville järjestelmille", "explain": "Tekoäly on laaja yleisnimitys."},
    {"a": "Koneoppiminen", "b": "Malli oppii aineiston esimerkeistä", "explain": "Kaikkia sääntöjä ei kirjoiteta käsin."},
    {"a": "Generatiivinen tekoäly", "b": "Tuottaa uutta sisältöä opittujen mallien pohjalta", "explain": "Sisältö voi olla esimerkiksi tekstiä, kuvaa tai ääntä."},
    {"a": "Kielimalli", "b": "Käsittelee ja tuottaa kieltä", "explain": "Sujuva kieli ei takaa tiedon paikkansapitävyyttä."},
    {"a": "Chatbot", "b": "Keskusteluun rakennettu käyttöliittymä", "explain": "Chatbot ei ole sama asia kuin sen taustalla oleva malli."},
    {"a": "Agentti", "b": "Tässä rajauksessa kielimallin ja ohjauskehyksen muodostama järjestelmä", "explain": "Määritelmä on tämän kurssin rajaus, ei yleispätevä määritelmä."}
  ],
  "summary": "Käsitteet liittyvät toisiinsa, mutta eivät tarkoita samaa asiaa."
}
```
```task
{
  "type": "quiz",
  "title": "Mikä vastauksessa vaatii huomiota?",
  "intro": "Valitse kuhunkin tilanteeseen paras toimintatapa.",
  "items": [
    {
      "q": "Tekoäly antaa täsmällisen luvun ilman lähdettä. Mitä teet?",
      "options": [
        {"text": "Tarkistan luvun alkuperäisestä ja ajantasaisesta lähteestä", "correct": true, "explain": "Täsmällinenkin luku voi olla keksitty tai vanhentunut."},
        {"text": "Luotan lukuun, koska vastaus kuulostaa varmalta", "correct": false, "explain": "Varma tyyli ei todista väitettä oikeaksi."},
        {"text": "Pyydän saman vastauksen pidempänä", "correct": false, "explain": "Pituus ei korvaa lähdettä."}
      ]
    },
    {
      "q": "Haluat kokeilla tekstin tiivistämistä. Mikä aineisto sopii turvalliseen ensimmäiseen kokeiluun?",
      "options": [
        {"text": "Kurssin keksitty harjoitusaineisto", "correct": true, "explain": "Harjoitusaineisto ei sisällä henkilötietoja tai luottamuksellista tietoa."},
        {"text": "Toisen henkilön terveystiedot", "correct": false, "explain": "Arkaluonteisia henkilötietoja ei käytetä harjoitteluun."},
        {"text": "Työpaikan salainen sopimus", "correct": false, "explain": "Luottamuksellista aineistoa ei syötetä palveluun ilman nimenomaista lupaa ja soveltuvaa ratkaisua."}
      ]
    }
  ],
  "summary": "Turvallinen aineisto ja tärkeiden väitteiden tarkistus kuuluvat tekoälyn peruskäyttöön."
}
```
