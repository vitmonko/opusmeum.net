---
title: "Claude Opus 5.6 ir Sonnet 5.6 jau Microsoft Foundry: kur veikia kiekvienas modelis"
summary: 2026 m. gruodžio 21 d. Anthropic išleido Claude Opus 5.6 ir Claude Sonnet 5.6, ir abu modeliai visuotinai prieinami Microsoft Foundry. Sonnet 5.6 veikia Azure, o Opus 5.6 talpinamas tik Anthropic infrastruktūroje, todėl tai svarbu sprendžiant dėl duomenų vietos ir saugojimo.
image: /news/images/claude-opus-sonnet-5-6-microsoft-foundry.svg
image_alt: Iliustracija: balta sritis storu punktyriniu kontūru, kurioje pilkas tinklelio skydelis sujungtas su juodu šešiakampiu, o taškinė linija veda už kontūro prie balto šešiakampio su juodu tašku; šalia – išjungtas jungiklis ir rodyklė į viršų.
---
2026 m. gruodžio 21 d. Anthropic išleido du naujus modelius – Claude Opus 5.6 ir Claude Sonnet 5.6 – ir nurodė, kad abu prieinami AWS, Google Cloud ir Microsoft Foundry. Microsoft Foundry modelių kataloge abu pažymėti kaip visuotinai prieinami (generally available). Tačiau jie veikia skirtingose vietose, ir būtent į tai Azure klientams verta atkreipti dėmesį prieš pereinant prie naujų versijų.

## Kas naujo

- **Du nauji modeliai, tos pačios žetonų kainos.** API modelių identifikatoriai – claude-opus-5-6 ir claude-sonnet-5-6. Anthropic teigia, kad įvesties ir išvesties žetono kaina tokia pati kaip 5.5 modelių.
- **Sonnet 5.6 talpinamas Azure.** Foundry kataloge jis nurodytas kaip visuotinai prieinamas ir talpinamas Azure, palaikomi Global Standard ir US Data Zone diegimai.
- **Opus 5.6 talpinamas tik Anthropic.** Anthropic Foundry dokumentacijoje rašoma: jei reikia talpinimo Azure arba US Data Zone diegimo, rinkitės Azure talpinamą modelį.
- **Opus 5.6 duomenų saugojimo taisyklės.** Anthropic Opus 5.6 priskiria modeliams, kuriems taikomas 30 dienų duomenų saugojimas, nebent atitinkate sąlygas naudoti jį be duomenų saugojimo (zero data retention).
- **Pokyčiai programuotojams.** Sonnet 5.6 mąstymas (thinking) visada įjungtas, mąstymo santraukos nebėra transliuojamos srautu, o struktūrizuoti atsakymai nebegarantuoja atitikties schemai.
- **Claude Enterprise – išjungti pagal numatytuosius nustatymus.** Claude programose ir Claude Code su Enterprise planais abu modeliai iš pradžių išjungti, o savininkas gali juos įjungti skiltyje Organization settings, Models. Anthropic nurodo, kad sausio 5 d. Enterprise prieiga ir numatytieji nustatymai bus atnaujinti pagal esamus nustatymus, nebent savininkas to atsisakys anksčiau.

## Kodėl tai svarbu

Daug organizacijų rinkosi Claude per Foundry todėl, kad apdorojimas gali likti Azure. Su šiuo leidimu tai galioja Sonnet 5.6, bet ne Opus 5.6. Komanda, kuri tiesiog pakeis Opus diegimą naujausia versija, gali nepastebimai perkelti duomenų apdorojimą už Azure ribų ir pereiti prie 30 dienų saugojimo.

Pokyčiai programuotojams taip pat gali sugadinti esamus DI agentus ir integracijas, ypač kodą, kuris remiasi tikslia JSON schema arba išjungia mąstymą.

Anthropic pranešime neminimi Microsoft 365 Copilot ar Copilot Studio, todėl šis leidimas nekeičia ten matomų Claude modelių.

## Ką daryti dabar

1. **Spręskite pagal kiekvieną darbo krūvį.** Naudokite Sonnet 5.6 ten, kur duomenys turi likti Azure arba US Data Zone. Opus 5.6 tvirtinkite tik ten, kur Anthropic talpinimas ir jo saugojimo sąlygos priimtinos.
2. **Išbandykite prieš pereidami.** Esamus raginimus, įrankius ir struktūrizuotų atsakymų patikras paleiskite su naujais modeliais atskirame Foundry diegime.
3. **Peržiūrėkite Claude Enterprise nustatymus** iki sausio 5 d., kad modelių prieiga keistųsi jūsų sąlygomis.
4. **Patikrinkite programuotojų įrankius.** Jei komandos naudoja Claude Code su Foundry, patikrinkite, kurie modeliai įdiegti ir prisegti, kaip ir [ankstesnio perėjimo prie Sonnet 5.5](/lt/news/claude-code-foundry-sonnet-5-5-default/) atveju.

Šaltiniai: [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), Anthropic, 2026 m. gruodžio 21 d.; [Claude Opus 5.6 and Claude Sonnet 5.6](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6), Claude pakeitimų žurnalas, 2026 m. gruodžio 21 d.; [Claude in Microsoft Foundry](https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry), Claude Platform dokumentacija; Microsoft Foundry modelių katalogas: [claude-opus-5-6](https://ai.azure.com/catalog/models/claude-opus-5-6) ir [claude-sonnet-5-6](https://ai.azure.com/catalog/models/claude-sonnet-5-6).
