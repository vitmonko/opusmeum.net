---
title: "Copilot jungtys dabar gali keisti duomenis kitose programose, gavusios naudotojo patvirtinimą"
summary: Federuotos Copilot jungtys dabar iš Copilot Chat gali kurti, atnaujinti ir šalinti duomenis prijungtose trečiųjų šalių sistemose. Kiekvienam pakeitimui reikia naudotojo patvirtinimo, o administratoriai sprendžia, kurios jungtys prieinamos.
image: /news/images/copilot-connectors-write-actions.svg
image_alt: Iliustracija: baltas pokalbio burbulas stora linija sujungtas su juodu kvadratu, ant kurio yra balta kortelė, o tarp jų apskritime didelė varnelė.
---
Microsoft 365 Copilot leidimo pastabose, skyriuje apie atnaujinimus, išleistus nuo 2026 m. lapkričio 17 d. iki gruodžio 1 d., Microsoft nurodo federuotų Copilot jungčių pakeitimą: jos dabar gali ne tik skaityti, bet ir rašyti, atnaujinti bei šalinti duomenis. Federuotos jungtys naudoja Model Context Protocol (MCP), kad realiuoju laiku pasiektų duomenis trečiųjų šalių paslaugose, pavyzdžiui, ServiceNow, Asana, HubSpot ar Box, jų neindeksuodamos į Microsoft 365.

## Kas naujo

- **Veiksmai, ne tik atsakymai.** Jei jungtis suteikia tokius įrankius, Copilot naudotojo vardu gali kurti, atnaujinti ar šalinti duomenis prijungtoje sistemoje. Microsoft pavyzdžiai: paversti eskalavimo el. laišką užduotimi projektų valdymo įrankyje arba atnaujinti CRM įrašą.
- **Naudotojo teisės.** Veiksmai atliekami prisijungusio naudotojo tapatybe ir apsiriboja tuo, ką tas naudotojas jau gali keisti šaltinio sistemoje.
- **Pirmiausia patvirtinimas.** Kiekvienam kūrimo, atnaujinimo ar šalinimo veiksmui iš pradžių reikia aiškaus naudotojo patvirtinimo. Naudotojas gali leisti vieną kartą, leisti visam pokalbiui, leisti visada arba atšaukti. Kol veiksmas laukia patvirtinimo, į prijungtą sistemą nieko nesiunčiama.
- **Kur tai veikia.** Copilot Chat, agentai, Cowork ir Copilot programose Word, Excel, PowerPoint bei Outlook. Researcher agentas lieka tik skaitymo režimu.
- **Administratorių priežiūra.** Administratoriai valdo jungtis Microsoft 365 administravimo centre, gali blokuoti įrankius, apriboti jungtis konkretiems naudotojams ar grupėms ir audituoti veiklą Microsoft Purview.

## Kodėl tai svarbu

Taip Copilot iš verslo sistemų skaitymo pereina prie darbo jose. Aptarnavimo, pardavimų ir projektų komandoms tai sutaupo daug laiko, tačiau kartu reiškia, kad klaidinga užklausa dabar gali pakeisti užklausos bilietą ar kliento įrašą. Microsoft nurodo, kad rašymo ir šalinimo įrankiai yra jungties dalis ir atskirai neįjungiami, o leidėjai laikui bėgant gali pridėti ar keisti įrankius. Naudotojai taip pat gali pasirinkti „visada leisti“ kiekvienam įrankiui. Todėl pagrindinis valdymo taškas yra tai, kurias jungtis leidžiate ir kam. Tai dera su platesniu [Copilot valdymo priemonių](/lt/news/copilot-governance-controls/) stiprinimu.

## Ką daryti dabar

1. **Peržiūrėkite įjungtas jungtis** Microsoft 365 administravimo centre, skiltyje Copilot connectors, Your connections, ir patikrinkite, kurios gali rašyti ar šalinti duomenis.
2. **Peržiūrėkite leidėjų nustatymus** skiltyje Agents, Settings, Agent and plugin access. Išjungus parinktį, blokuojamos ir būsimos tokio tipo jungtys.
3. **Pradėkite nuo bandomosios grupės.** Naudodami etapinį diegimą, iš pradžių rašyti galinčias jungtis suteikite tik vienai Entra ID grupei.
4. **Susitarkite dėl „visada leisti“.** Paaiškinkite naudotojams, kada saugiau patvirtinti vieną kartą, ypač šalinimo veiksmams.
5. **Patikrinkite auditą** Microsoft Purview, kad galėtumėte atsekti, ką Copilot pakeitė prijungtose sistemose.

Šaltiniai: [Release notes for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes), Microsoft Learn, 2026 m. gruodžio 1 d. skyrius; [Federated Copilot connectors overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/federated-connectors-overview), Microsoft Learn, atnaujinta 2026 m. lapkričio 16 d.
