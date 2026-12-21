---
title: "Power Pages: Git integracija visuotinai prieinama, o Dataverse pakeitimai svetainėse matomi per kelias sekundes"
summary: Microsoft paskelbė, kad Power Platform Git integracija Power Pages svetainėms yra visuotinai prieinama, tačiau tik su Azure DevOps saugyklomis. Be to, Power Pages svetainės dabar per kelias sekundes, o ne per 15 minučių, gali parodyti už svetainės ribų Dataverse atliktus pakeitimus, jei įjungtas pakeitimų sekimas.
image: /news/images/power-pages-git-integration-near-real-time-refresh.svg
image_alt: Iliustracija: baltas tinklalapio langas, stora linija sujungtas su išsišakojančia versijų valdymo schema iš juodų ir baltų apskritimų, ir mažas juodas duomenų bazės cilindras su lenkta rodykle atgal į langą.
---
Šią savaitę Microsoft Power Platform tinklaraštyje paskelbė du Power Pages atnaujinimus. 2026 m. gruodžio 17 d. pristatytas beveik realaus laiko duomenų atnaujinimas, o 2026 m. gruodžio 18 d. paskelbta, kad Power Platform Git integracija Power Pages yra visuotinai prieinama (GA). Abu pakeitimai svarbūs komandoms, kurios Dataverse pagrindu valdo klientų ar partnerių portalus.

## Kas naujo

- **Git integracija visuotinai prieinama.** Kūrimo aplinkoje esančią Power Pages svetainę galite prijungti prie Git saugyklos per **Solutions**, **Connect to Git** ir laikyti svetainės kodą versijų valdymo sistemoje.
- **Tik Azure DevOps.** Microsoft nurodo, kad palaikomos tik Azure DevOps Git saugyklos. GitHub kol kas nepalaikomas.
- **Reikalavimai.** Svetainė turi naudoti patobulintą duomenų modelį (standartinio duomenų modelio svetainės nepalaikomos) ir būti pasirinktiniame nevaldomame sprendime, o ne numatytajame. Kūrimo aplinkos turi būti valdomos (Managed Environments), kiekvienam naudotojui jose reikia System Administrator vaidmens ir Azure DevOps licencijos su teise įrašyti pakeitimus. Vieno puslapio programų (SPA) kodo svetainėms dar reikia 9.7.4.x ar naujesnės svetainės versijos, leidžiamų JavaScript įkėlimų ir Power Platform CLI 1.44.x ar naujesnės versijos.
- **Tik kūrimui.** Microsoft nurodo, kad Git integracija skirta kūrimo etapui. Į testavimo ir gamybos aplinkas valdomi sprendimai perkeliami per vamzdynus (pipelines).
- **Greitesnis duomenų atnaujinimas.** Iki šiol už svetainės ribų Dataverse atlikti pakeitimai galėjo likti nematomi, kol baigdavosi talpyklos galiojimas, o talpyklos atnaujinimo SLA buvo 15 minučių. Dabar tokie pakeitimai paleidžia talpyklos atnaujinimą, paprastai per 15–20 sekundžių po jų įrašymo.
- **Reikia pakeitimų sekimo.** Greitesnis atnaujinimas veikia tik lentelėms, kuriose įjungtas Dataverse pakeitimų sekimas (change tracking). Microsoft pažymi, kad nurodytas laikas yra įprastas, o ne garantuotas maksimalus, ir kad naršyklėje jau atidarytas puslapis savaime neatsinaujina.

## Kodėl tai svarbu

Portalai dažnai būna vienintelė Power Platform sistemų dalis be tinkamo versijų valdymo, todėl pakeitimus sunku peržiūrėti ir atšaukti. Git integracija šią spragą užpildo, bet tik patobulinto duomenų modelio svetainėms ir tik su Azure DevOps. Valdomų aplinkų reikalavimas taip pat siejasi su [nevaldomų kūrėjų aplinkų nutraukimu](/lt/news/power-platform-developer-environments-retirement/).

Greitesnis atnaujinimas naudingas visoms svetainėms, kurių duomenis keičia srautai, vidinės programos ar integracijos. Klientai atnaujintą užsakymo ar užklausos būseną pamato per kelias sekundes ir nebesvarsto, kodėl portalas atsilieka.

## Ką daryti dabar

1. **Patikrinkite kiekvienos svetainės duomenų modelį** komanda **pac pages list -v** ir suplanuokite standartinį modelį dar naudojančių svetainių perkėlimą į patobulintą.
2. **Paruoškite kūrimo aplinką.** Įjunkite Managed Environments, perkelkite svetainę į pasirinktinį nevaldomą sprendimą ir suteikite kūrėjams System Administrator vaidmenį bei prieigą prie Azure DevOps.
3. **Sutvarkykite išleidimo kelią.** Prie Git junkite tik kūrimo aplinkas, į testavimo ir gamybos aplinkas diekite per vamzdynus ir jose blokuokite nevaldomus pritaikymus.
4. **Įjunkite pakeitimų sekimą** toms Dataverse lentelėms, kurias rodo jūsų svetainės ir kurių duomenų aktualumas svarbus, tada patikrinkite, kaip greitai atsiranda pakeitimai.
5. **Informuokite pagalbos komandas**, kad naudotojams, kurių puslapis jau atidarytas, naujiems duomenims pamatyti reikia jį perkrauti.

Šaltiniai: [Power Platform Git integration support for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/power-platform-git-integration-support-for-power-pages/), Microsoft Power Platform Blog, 2026 m. gruodžio 18 d.; [Introducing near real-time data refresh for Power Pages](https://www.microsoft.com/en-us/power-platform/blog/power-pages/introducing-near-real-time-data-refresh-for-power-pages/), Microsoft Power Platform Blog, 2026 m. gruodžio 17 d.
