---
title: "Claude Code ir GitHub Copilot CLI įmonės įrenginiuose: nauji Intune ir Entra valdikliai"
summary: Gruodžio mėnesio Microsoft saugumo apžvalgoje pristatytos peržiūros versijos leidžia Intune nepatvirtintus vietinius DI agentus vertinti kaip atitikties problemą, suteikti tokiems agentams kaip Claude Code atskirą Entra Agent ID ir riboti, kuriuos MCP serverius agentai gali pasiekti.
image: /news/images/local-agents-intune-entra-controls.svg
image_alt: Iliustracija: nešiojamasis kompiuteris su komandine eilute ekrane, storomis linijomis sujungtas su tapatybės kortele su apvaliu avataru, o per juodą užtvarą – su vienu juodu kvadratu, kai antras, punktyrinis pilkas kvadratas lieka atskirtas.
---
2026 m. gruodžio 3 d. Microsoft paskelbė gruodžio mėnesio saugumo naujienų apžvalgą. Didžioji jos dalis remiasi Ignite pranešimais, tačiau keli punktai atsako į klausimą, su kuriuo dabar susiduria daug IT komandų: ką daryti su DI agentais, kuriuos programuotojai ir kiti darbuotojai paleidžia savo įrenginiuose, pavyzdžiui, Claude Code ir GitHub Copilot CLI. Dauguma naujų valdiklių yra peržiūros (preview) etape.

## Kas naujo

- **Nepatvirtinti vietiniai agentai tampa atitikties klausimu (vieša peržiūra).** Microsoft Intune gali naudoti programų inventorių ir Microsoft Agent 365 vietiniams agentams aptikti. Programinės įrangos atitikties politika gali pažymėti įrenginius, kuriuose veikia konkretūs nepatvirtinti agentai, kaip neatitinkančius reikalavimų, o Microsoft Entra sąlyginė prieiga (Conditional Access) tada gali riboti jų prieigą prie įmonės duomenų.
- **Vietiniai agentai gauna savo tapatybę (peržiūra).** Microsoft Entra Agent ID galima priskirti aptiktiems vietiniams agentams, pradedant GitHub Copilot CLI ir Claude Code. Agento tapatybė atskirta nuo naudotojo, todėl tapatybių komandos mato, kuris agentas prašo prieigos, o ne priskiria kiekvieną veiksmą žmogui.
- **MCP ugniasienė (peržiūra).** Microsoft Entra Global Secure Access papildoma MCP ugniasiene, kuri valdo prieigą prie Model Context Protocol serverių, įrankių, išteklių, raginimų, protokolų ir transporto.
- **Apsauga vykdymo metu jau visuotinai prieinama.** Microsoft Defender vietinių DI agentų apsauga vykdymo metu Windows sistemoje yra visuotinai prieinama (generally available) palaikomiems agentams, su stebėsenos (Audit) ir blokavimo (Block) režimais. Palaikomų agentų sąrašo, regionų ir licencijavimo Microsoft siūlo ieškoti produkto dokumentacijoje.

## Kodėl tai svarbu

Programavimo agentai veikia su programuotojo prieiga prie failų, saugyklų ir įrankių. Iki šiol daug organizacijų galėjo juos tik visiškai leisti arba visiškai uždrausti. Nauji valdikliai leidžia rinktis vidurio kelią: patvirtinti konkrečius agentus, suteikti jiems tapatybę, kuri matoma prisijungimų žurnaluose, ir nuspręsti, kokius įrankius jie gali naudoti. Dauguma dalių vis dar yra peržiūros etape, todėl jos tinka bandomiesiems projektams, o ne gamybinei politikai.

## Kaip pasiruošti

1. **Sudarykite naudojamų vietinių agentų sąrašą.** Patikrinkite, kokius programavimo ir darbalaukio agentus jūsų komandos jau naudoja ir kuriuos patvirtinate.
2. **Išbandykite Intune aptikimą su nedidele grupe.** Sąlyginės prieigos politiką pirmiausia paleiskite tik ataskaitų (report-only) režimu, prieš ką nors blokuodami.
3. **Suplanuokite agentų tapatybes.** Jei Claude Code naudojate per Microsoft Foundry, nuspręskite, kas bus atsakingas už jo Entra Agent ID ir kaip bus peržiūrima jo prieiga. Mūsų įraše apie [Claude Code numatytuosius nustatymus Microsoft Foundry](/lt/news/claude-code-foundry-sonnet-5-5-default/) aprašyta, kuriuos nustatymus suvienodinti pirmiausia.
4. **Parenkite leidžiamų MCP serverių sąrašą.** Prieš bandydami ugniasienę, nuspręskite, kuriuos MCP serverius ir įrankius agentai gali pasiekti.
5. **Patikrinkite licencijavimą.** Microsoft įraše šių funkcijų licencijavimas nenurodytas, todėl reikalavimus pasitikrinkite produkto dokumentacijoje. Platesnį Agent 365 vaizdą rasite mūsų [įraše apie Agent 365 per Ignite 2026](/lt/news/ignite-2026-agent-365-governance/).

Šaltinis: [What's new in Microsoft Security: December 2026](https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026/), Microsoft Security Blog, 2026 m. gruodžio 3 d.
