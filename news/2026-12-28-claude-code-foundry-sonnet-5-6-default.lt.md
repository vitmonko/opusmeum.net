---
title: "Claude Code per Microsoft Foundry pereina prie Sonnet 5.6: ką turėtų patikrinti administratoriai"
summary: 2026 m. gruodžio 21 d. išleista Claude Code 2.1.354 versija Microsoft Foundry aplinkoje numatytuoju modeliu nustato Sonnet 5.6 ir keičia, kaip prieiga prie modelių veikia Enterprise planuose bei Claude apps gateway. Vienas pakeitimas gali sugadinti esamas konfigūracijas, todėl Azure naudojančioms komandoms verta peržiūrėti diegimus ir nustatymus.
image: /news/images/claude-code-foundry-sonnet-5-6-default.svg
image_alt: Iliustracija: terminalo langas su komandine eilute, sujungtas stora linija, kuri išsišakoja į du kelius. Viršutinis kelias veda į vientisą juodą bloką, apatinis – į punktyriniu kontūru pažymėtą bloką su spyna.
---
2026 m. gruodžio 21 d., tą pačią dieną, kai pristatė Claude Opus 5.6 ir Sonnet 5.6 modelius, Anthropic išleido Claude Code 2.1.354 versiją. Organizacijoms, kurios naudoja Claude Code per Microsoft Foundry Azure aplinkoje, ši versija keičia numatytąjį modelį ir atneša kelis administratoriams svarbius pakeitimus. Programuotojų kompiuterius ji pasieks su kitu Claude Code atnaujinimu, nesvarbu, ar jūsų Foundry diegimai tam pasiruošę.

## Kas naujo

- **Numatytasis modelis Foundry aplinkoje – Sonnet 5.6.** Anthropic nurodo įdiegti claude-sonnet-5-6 arba ANTHROPIC_DEFAULT_SONNET_MODEL nustatyme nurodyti jau įdiegtą modelį.
- **Numatytajam Opus modeliui dabar taikomas duomenų saugojimas.** Daugumoje planų ir pas daugumą tiekėjų numatytuoju Opus modeliu tampa Opus 5.6. Anthropic nurodo, kad šiam modeliui taikomas duomenų saugojimas, nebent jūsų organizacijai patvirtintas nulinis duomenų saugojimas (zero data retention). Norėdami likti prie Opus 5.5, nustatykite ANTHROPIC_DEFAULT_OPUS_MODEL.
- **Enterprise planuose nauji modeliai iš pradžių išjungti.** Administratorius gali įjungti Opus 5.6 ir Sonnet 5.6. Numatytasis modelis kol kas lieka Opus 5.5.
- **Claude apps gateway lieka prie 5.5 versijos.** Opus 5.6 ir Sonnet 5.6 ten atmetami, kol administratorius neįrašo jų į models sąrašą.
- **Leidžiamų modelių sąrašai veikia nuspėjamiau.** Jei enforceAvailableModels leidžia ankstesnį numatytąjį modelį, bet ne naująjį, Claude Code lieka prie ankstesnio, užuot pasirinkęs pirmą sąrašo įrašą.
- **Vienas nesuderinamas pakeitimas.** Sonnet 5.6 grąžina klaidą, jei CLAUDE_CODE_EXTRA_BODY nustato thinking reikšmę disabled arba between_tools. Pašalinkite šį nustatymą arba fiksuokite Sonnet 5.5.
- **Kiti pakeitimai.** 5.6 modeliuose pastangų lygis (effort) prasideda nuo medium, todėl išsaugoti lygiai neperkeliami. Valdomi PostToolUse hook'ai nebegali nepavykusio įrankio iškvietimo paversti sėkmingu.

## Kodėl tai svarbu

Komandos dažniausiai renkasi Claude Code per Foundry tam, kad modelių naudojimas eitų per jų Azure prenumeratą ir patvirtintus diegimus. Neįdiegtas naujas numatytasis modelis reiškia nepavykusias užklausas arba netikėtą modelio naudojimą. Opus pakeitimas svarbus duomenų apsaugai: kaip rašėme įraše apie [Claude Opus 5.6 ir Sonnet 5.6 Microsoft Foundry aplinkoje](/lt/news/claude-opus-sonnet-5-6-microsoft-foundry/), Opus 5.6 veikia Anthropic infrastruktūroje ir jam taikomos kitos saugojimo sąlygos.

## Ką daryti dabar

1. **Patikrinkite Foundry diegimus.** Įdiekite claude-sonnet-5-6, jei norite naujojo numatytojo modelio, arba valdomuose nustatymuose fiksuokite patvirtintus modelius su ANTHROPIC_DEFAULT_SONNET_MODEL ir ANTHROPIC_DEFAULT_OPUS_MODEL, kaip ir [ankstesnio perėjimo prie Sonnet 5.5](/lt/news/claude-code-foundry-sonnet-5-5-default/) atveju.
2. **Suraskite nesuderinamą nustatymą.** Prieš programuotojams pereinant prie Sonnet 5.6, patikrinkite, ar kur nors CLAUDE_CODE_EXTRA_BODY neišjungia thinking.
3. **Nuspręskite dėl Opus 5.6.** Leiskite jį naudoti tik ten, kur Anthropic infrastruktūra ir jos saugojimo sąlygos yra priimtinos.
4. **Peržiūrėkite gateway ir Enterprise modelių sąrašus.** 5.6 modelius įtraukite tik tada, kai būsite pasiruošę.
5. **Išbandykite su nedidele grupe**, kol nauja versija nepasiekė visų.

Šaltinis: [Claude Code pakeitimų žurnalas, 2.1.354 versija](https://code.claude.com/docs/en/changelog), Anthropic, 2026 m. gruodžio 21 d.
