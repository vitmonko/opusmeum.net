---
title: "Claude Code įmonių administratoriams: valdomų nustatymų pataisymai ir užrakinamas pastangų lygis"
summary: Claude Code versijos 2.1.339–2.1.341, išleistos 2026 m. gruodžio 7–9 d., ištaiso atvejus, kai įrenginiams taikomi valdomi nustatymai galėjo būti ignoruojami, leidžia administratoriams užrakinti pastangų lygį ir taiko organizacijos sprendimą išjungti automatinį režimą jau veikiančioms sesijoms. Microsoft Foundry modelių sąraše taip pat atsirado Haiku 5.5.
image: /news/images/claude-code-managed-settings-december.svg
image_alt: Iliustracija: terminalo langas su komandine eilute, stora linija sujungtas su skydeliu, kuriame yra trys horizontalūs slankikliai, o virš vidurinio slankiklio juodos rankenėlės yra spyna.
---
2026 m. gruodžio 7–9 d. Anthropic išleido Claude Code versijas 2.1.339, 2.1.340 ir 2.1.341. Dauguma pakeitimų įprasti, tačiau keli svarbūs IT komandoms, kurios Claude Code diegia įmonės įrenginiuose su valdomais nustatymais, pavyzdžiui, per Microsoft Intune, ir naudoja jį su Microsoft Foundry.

## Kas naujo

- **Įrenginiams taikomos taisyklės nebepraleidžiamos (2.1.341).** Anthropic ištaisė klaidą, dėl kurios MDM ir managed-settings.json taisyklės buvo ignoruojamos, kai serverio valdomuose nustatymuose nebuvo nieko galiojančio. Susijęs pataisymas užtikrina, kad macOS valdomos nuostatos po Settings raktu būtų taikomos.
- **Sesijos paiso rankinio numatytojo režimo (2.1.341).** Sesijos nebepradedamos automatiniu režimu, kai valdomų ar naudotojo nustatymų viršutiniame lygyje nurodyta "defaultMode": "default".
- **Automatinio režimo išjungimas pasiekia veikiančias sesijas (2.1.341).** Kai organizacija valdomuose nustatymuose išjungia automatinį režimą, tai dabar taikoma ir jau veikiančioms sesijoms, netrukus po to, kai jos vėl pereina į automatinį režimą.
- **Užrakinamas pastangų lygis (2.1.340).** Naujas valdomas nustatymas lockedEffortLevel leidžia administratoriams nustatyti pastangų lygį visai organizacijai. Claude Code dabar taip pat įspėja apie klaidingai įrašytus maxEffortLevel ar forceLoginMethod, o ne tyliai juos ignoruoja.
- **Pasibaigęs įmonės prisijungimas sustabdo sesiją (2.1.340).** Kai baigiasi Team ar Enterprise prisijungimo galiojimas, Claude Code paprastai sustoja, o ne tęsia darbą su išsaugotu Console prisijungimu.
- **Foundry pakeitimai (2.1.339 ir 2.1.340).** Haiku 5.5 įtrauktas į /model sąrašą Bedrock, Vertex ir Foundry platformose, pagerintas atsigavimas Vertex ir Foundry platformose, kai serverio klaida nutraukia atsakymą, o /logout veikia Foundry organizacijose, valdomose per Anthropic Enterprise Admin Console. Microsoft Learn nurodo, kad Claude Haiku 5.5 Foundry platformoje yra visuotinai prieinamas (generally available).

## Kodėl tai svarbu

Valdomi nustatymai yra būdas, kuriuo įmonė savo Claude Code taisykles paverčia tuo, ką įrenginiai iš tikrųjų vykdo. Jei kai kuriose konfigūracijose šios taisyklės gali būti praleistos, Intune teisingai atrodanti politika nešiojamajame kompiuteryje gali neveikti. Šios versijos pašalina tokias spragas ir prideda išlaidų bei savarankiškumo valdiklių, kuriuos dauguma organizacijų nori sutvarkyti prieš plečiant bandomąjį projektą.

## Ką daryti dabar

1. **Atnaujinkite iki 2.1.341 ar naujesnės versijos.** Užfiksuokite versiją diegimo pakete ir pirmiausia ją įdiekite bandomajai grupei.
2. **Patikrinkite politiką valdomame įrenginyje.** Įsitikinkite, kad leidimų taisyklės, defaultMode ir automatinio režimo nustatymai tikrai taikomi, įskaitant macOS įrenginius su valdomomis nuostatomis.
3. **Nuspręskite dėl pastangų lygio ir automatinio režimo.** Nustatykite lockedEffortLevel, jei norite nuspėjamų išlaidų, ir susitarkite, ar automatinis režimas lieka įjungtas.
4. **Peržiūrėkite Foundry diegimus.** Jei lengvesnėms užduotims norite naudoti Haiku 5.5, patikrinkite, ar jis įdiegtas jūsų Foundry ištekliuje. Mūsų įraše apie [Claude Code numatytuosius nustatymus Microsoft Foundry](/lt/news/claude-code-foundry-sonnet-5-5-default/) aptariami modelių nustatymai, o įraše apie [Intune ir Entra valdiklius vietiniams agentams](/lt/news/local-agents-intune-entra-controls/) – įrenginių pusė.

Šaltiniai: [Claude Code changelog](https://code.claude.com/docs/en/changelog), versijos 2.1.339 (2026 m. gruodžio 7 d.), 2.1.340 (2026 m. gruodžio 8 d.) ir 2.1.341 (2026 m. gruodžio 9 d.), Anthropic; [Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models), Microsoft Learn.
