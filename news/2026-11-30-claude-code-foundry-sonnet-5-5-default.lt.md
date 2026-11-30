---
title: "Claude Code per Microsoft Foundry dabar pagal numatytuosius nustatymus naudoja Sonnet 5.5 ir startuoja automatiniu režimu"
summary: 2026 m. lapkričio 25 d. išleista Anthropic Claude Code 2.1.332 versija Microsoft Foundry aplinkoje numatytuoju modeliu nustato Sonnet 5.5, senesnius Claude modelius laiko nebenaudojamais ir daugelį sesijų paleidžia automatiniu režimu. Komandoms, naudojančioms Claude Code per Azure, verta patikrinti diegimus ir nustatymus.
image: /news/images/claude-code-foundry-sonnet-5-5-default.svg
image_alt: Iliustracija: terminalo langas su komandine eilute ir žymekliu, stora linija sujungtas su viršutiniu iš trijų diegimo blokų: viršutinis blokas juodas, apatinis – punktyriniu kontūru, o šalia – įjungtas jungiklis.
---
2026 m. lapkričio 25 d. Anthropic išleido Claude Code 2.1.332 versiją. Organizacijoms, kurios naudoja Claude Code per Microsoft Foundry Azure aplinkoje, ji keičia, kokį modelį sesijos naudoja pagal numatytuosius nustatymus ir kaip dažnai prieš veiksmą klausiama patvirtinimo. Jūsų Azure prenumeratoje niekas nesikeičia, tačiau atnaujinus Claude Code programuotojų kompiuteriuose jis veiks kitaip.

## Kas naujo

- **Numatytasis modelis Foundry aplinkoje – Sonnet 5.5.** Anthropic nurodo įdiegti claude-sonnet-5-5 arba numatytojo Sonnet modelio nustatyme nurodyti jau įdiegtą modelį.
- **Nauji pseudonimai.** Microsoft Foundry aplinkoje pseudonimas sonnet dabar reiškia Sonnet 5.5, o opus – Opus 5.5.
- **Senesni modeliai laikomi nebenaudojamais.** Claude Sonnet 4, Opus 4 ir Opus 4.1 Foundry aplinkoje laikomi pasenusiais (retired). Jei nustatymuose prisegtas vienas iš jų, rodomas įspėjimas.
- **Automatinis režimas pagal numatytuosius nustatymus.** Terminalo ir VS Code sesijos, kurios Foundry aplinkoje pereina prie Sonnet 5 ar 5.5, startuoja automatiniu režimu (auto mode), jei leidimų režimas nenustatytas. Tai galima išjungti parametrui disableAutoMode nustatę reikšmę disable.
- **Švelnesnės klaidos.** Jei numatytasis modelis nepasiekiamas, --model default dabar pereina prie senesnio modelio, užuot sustojęs su klaida. Kai administratoriaus leidžiamų modelių sąrašas blokuoja versiją, į kurią rodo pseudonimas, Foundry sesijos naudoja naujausią leidžiamą tos modelių šeimos versiją.

## Kodėl tai svarbu

Claude Code dokumentacijoje apie Microsoft Foundry jau dabar įspėjama, kad pseudonimai nukreipia į įtaisytąjį numatytąjį modelį, kurio jūsų paskyroje gali nebūti, ir kad tokiu atveju užklausos nepavyksta. Pasikeitus numatytajam modeliui, dalis programuotojų gali susidurti su klaidomis arba nepastebimai grįžti prie senesnio modelio.

Automatinis režimas – svarbesnis valdymo klausimas. Jis keičia, kaip dažnai Claude Code prieš veikdamas klausia programuotojo. Jei jūsų saugumo komanda Claude Code patvirtino remdamasi tuo, kad kiekviena komanda patvirtinama, ši prielaida nebegalioja, kol režimo nenustatote aiškiai.

## Ką daryti dabar

1. **Patikrinkite Foundry diegimus.** Įdiekite claude-sonnet-5-5, jei norite naujojo numatytojo modelio, arba patvirtintus modelius prisekite Claude Code numatytųjų Opus, Sonnet ir Haiku modelių kintamaisiais, kaip aprašyta Foundry diegimo vadove.
2. **Pakeiskite nebenaudojamus modelius.** Atnaujinkite konfigūracijas, kuriose vis dar nurodyti Sonnet 4, Opus 4 ar Opus 4.1.
3. **Nuspręskite dėl automatinio režimo.** Arba jį priimkite, arba valdomuose nustatymuose (managed settings) nustatykite leidimų režimą ar disableAutoMode, kad visi programuotojai gautų vienodą elgseną.
4. **Valdykite diegimą.** Prieš pasiekiant visus naudotojus, naują versiją išbandykite su nedidele grupe.

Šaltiniai: [Claude Code release v2.1.332](https://github.com/anthropics/claude-code/releases/tag/v2.1.332), Anthropic, 2026 m. lapkričio 25 d.; [Claude Code on Microsoft Foundry](https://code.claude.com/docs/en/microsoft-foundry), Claude Code dokumentacija.
