# Poznámky pro správce skillu „rodokmen“

Sem Claude průběžně zapisuje, co by se mělo ve skillu zlepšit: chyby nástrojů, nové archivy a postupy, nápady.
Jen technické věci, žádné údaje o rodině. Nic se neposílá automaticky – když budete chtít, Claude poznámky vypíše
a vy je zkopírujete do e-mailu na sarsonj@gmail.com. Klidně připište i vlastní zkušenosti – užitečné změny autor rád
zapracuje do skillu, aby je měli i ostatní. Děkujeme!


- Cloudové sezení (claude.ai, bez prohlížeče): obrázky, které uživatel pošle do chatu během běžícího kroku (jako „zprávu během práce“), se neuloží jako soubor do složky images – Claude je vidí, ale nemůže z nich udělat výřez (`vyrez.py`). Obrázky poslané jako samostatná zpráva se uloží. Obchvat: požádat uživatele, ať posílá snímky až po dokončení odpovědi, nebo zápis zapsat bez výřezu a výřez doplnit později.
- Archivy (MZA, ZA Opava) i OpenStreetMap jsou v cloudovém prostředí claude.ai zablokované síťovou politikou; fungovala cesta „uživatel posílá snímky obrazovky z Acta Publica, Claude čte“. Souřadnice míst pak jen ručně (`mista.py --souradnice`).

- kontrola.py: falešné upozornění „doplněk za místem bez čárky“ u víceslovných zahraničních obcí s malou předložkou („Vigo di Ton“, „San … del …“) – „di“ chápe jako doplněk. Pomohlo by brát v úvahu názvy z mista.json nebo i italské/německé předložky (di, del, della, am, an der, bei).

- MZA Acta Publica: adresa /actapublica/matrika/detail/<číslo> NEPOUŽÍVÁ inventární číslo knihy (8117), ale interní ID – odhad adresy podle čísla knihy otevřel úplně jinou knihu (narození 1864). Přímý odkaz si vždy nechat poslat od uživatele z otevřené knihy; v svazky.json ukládat jen ověřené adresy.

## Chyba: místo v okrajové poznámce odhadnuto podle okolí (13. 12. 2026)
Poznámku u křtu („far. úřad v Ostravici“) jsem z malého snímku přečetl jako „Chvalčov“, pak „Bystřice“ – podle obcí v okolí, ne podle písma – a poslal uživatele hledat do tří špatných knih. Při zvětšení (PIL, crop + resize ×4) bylo „Ostravici“ čitelné. Návrh do skillu: než pošleš uživatele hledat podle místa přečteného z obrázku, sám si úsek zvětši; když je místo nejisté, řekni to uživateli a nehádej podle okolních obcí.

## Nápad: místo narození ve vějíři (13. 12. 2026)
Uživatel chtěl ve vějíři i místa narození. Do tools/fan_chart.py přidána funkce misto(p) – bere obec z faktu „* datum Obec čp. N, doplněk“ (bez čp. a doplňku); v prstencích 1–4 jako třetí řádek kurzívou, v dalších připojena k rokům („* 1813 · Loukov“). Stálo by za to dát do skillu jako volbu.

- 2026-12-20: fan_chart.py – uživatel chtěl ve vějíři celé datum narození, ne jen rok. Doplněno datum(p)/s_datem(): je-li ve faktech „* D. M. RRRR …“, vějíř ukáže „* D. M. RRRR“ (příp. „– RRRR“ úmrtí); odhady „asi“ zůstávají jen rokem s ≈. Pozor také: misto() nenajde obec, když za rokem následuje „(?)“ („* 18. 9. 1863 (?) Radotín“ → prázdné) – psát „(?)“ až za obec.

- Netlify v cloudovém prostředí claude.ai: `npm run nasadit` padá (ENOTFOUND api.netlify.com) – @netlify/build nepoužívá proxy. Pomohlo NODE_USE_ENV_PROXY=1 + NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt a povolit hosty api.netlify.com, api.netlifysdk.com, edge.netlify.com, dl.deno.land. overit.mjs potřebuje i <web>.netlify.app.

- Web podporuje jen jeden příběh (pribeh.md). Doplnil jsem obecně: data/pribeh_<slug>.md → /pribehy/<slug>/ (export_web.py → config.dalsiPribehy, stránka web/src/pages/pribehy/[slug].astro, menu v Base.astro, kontrola odkazů). Návrh: převzít do šablony.

- Pozor: souřadnice zadané „ručně“ odhadem byly 3× špatně (Libosváry 7 km vedle). Ruční souřadnice jen z mapy, ne z paměti. V cloudu je potřeba povolit nominatim.openstreetmap.org.
- Nový nástroj tools/strom_tisk.py: čitelný rodokmen k tisku (přehled + 1 strana A4 na šířku za každého prarodiče), Playwright → PDF. Kandidát do skillu.
