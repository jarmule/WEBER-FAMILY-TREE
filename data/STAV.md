# Stav rodokmenu a pravidla práce

Tento soubor je vstupní bod. Po každém restartu (nová konverzace, zkrácený kontext) ho Claude čte jako první,
pak konec `research_log.md` a sekci „Rozpracováno“.

## Pro koho
- Výchozí osoba (č. 1): sourozenci Hana (* 1978), Jaroslav (* 1980) a Jakub (* 1987) Pecháčkovi – od 21. 12. 2026 na přání Jaroslava (rodokmen jako dárek rodičům, bez přímé vazby na jednu osobu)
- Kdo s Claudem pracuje a jak chce komunikovat: Jaroslav sám, česky, stručně. Projekt se ukládá do soukromého repozitáře jarmule/WEBER-FAMILY-TREE na GitHubu (pracujeme v cloudu – po každém kroku uložit a odeslat).

## Kde co je
| Soubor | Obsah |
|---|---|
| `data/osoby.py` | Přímí předci podle Kekulého čísla + rody, boční příbuzní, otevřené otázky, hypotézy. |
| `data/zaznamy.json` | Každý použitý zápis z matriky (klíč = název obrázku). |
| `data/svazky.json` | Matriční svazky (archiv, signatura, odkaz). |
| `data/prepisy.json` | Přepis originálu a český překlad každého zápisu. |
| `data/zvyrazneni.json` | Rámečky – které místo výřezu čteme. |
| `data/research_log.md` | Deník VŠECH hledání, i neúspěšných. |
| `data/udaje_od_rodiny.md` | Co řekla rodina, rodinné dokumenty. |
| `data/zajimavosti.md`, `data/pribeh.md` | Texty na web. |
| `data/archivni_dotazy.md` | Co by šlo zjistit jen v archivu. |
| `data/mista.json`, `data/dokumenty.json`, `data/web.json` | Mapa, rodinné fotky a dokumenty, nastavení webu. |
| `vyrezy/`, `zdroje/` | Výřezy zápisů pro web (1800 px) a v plném rozlišení. |
| `dokumenty/` | Rodinné dokumenty a fotky od uživatele (originály). |
| `pracovni/` | Pracovní soubory (stažené stránky, kontrolní obrázky) – nejdou na web. |
| `web/` | Rodinný web. `cd web && npm run nahled` (data + sestavení + náhled); po změně dat stačí `npm run data && npm run build`. |

## Pravidla
1. Než něco ohlásím jako nové, prohledám `osoby.py`, `zaznamy.json` a `research_log.md` (jméno, místo, rok).
2. Údaj je „doloženo“ (doc) jen tehdy, když jsem ho přečetl přímo na snímku. Čtení od pomocníků ověřím sám.
3. Každé hledání (i neúspěšné) zapíšu do `research_log.md`.
4. Nejistá čtení označím (?) – nic nedomýšlím.
5. Ke každému novému zápisu: výřez (`tools/vyrez.py`), rámeček (`tools/ramecek.py`) a přepis s překladem.
6. Po změně dat spustím `python3 -I tools/kontrola.py`.

## Rozpracováno (aktualizovat průběžně)
- Fáze 1: uživatel chce zatím jen linii Weberů. Z rodného listu Oldřicha (1928) a vojenské knížky Romana Webera (* 1863 Vigo, Tyrolsko; v Loukově od r. 1896 nejpozději) máme Webery po pradědu Romana. Další krok v matrikách: sňatek Romana Webera a Kristiny Jančíkové (Loukov, asi 1896–1900) a křest Aloise 9. 9. 1900 (Loukov). Archiv nejspíš ZA Opava – jen prohlížeč; zvolena cesta: uživatel sám otevírá digi.archives.cz a posílá snímky obrazovky, Claude čte a zapisuje (z cloudu archiv nedostupný). Další rodinné dokumenty uživatel nemá.
- Mapa: Loukov, Vigo di Ton a Libosváry mají souřadnice zadané ručně odhadem (OpenStreetMap je v cloudu zablokovaný) – ověřit na mapy.cz.
- Matriky Loukova: MZA Brno (Acta Publica), uživatel posílá snímky obrazovky. Hotovo: křest Aloise 1900 (kniha 8117, snímek 45), sňatek Romana a Kristiny 10. 11. 1891 (kniha 8131, snímky 15–16). Dál (uživatel chce postupně všechny tři): sourozenci Aloise z knihy 8117 HOTOVO (František 1896, Josef 1898, Arnošt 1904, dvojčata Adéla a Kristina 1906, Vladimír 1908 – v SIDE). Kniha 8116 také hotová (Marie 1890 legitimována, Františka 1892, Jindřich 1895 – v SIDE). Celkem 10 dětí Romana a Kristiny. Stopa: Jindřich se 1914 (?) oženil s Hedvikou Pecháčkovou z Libosvár – souvislost s Pecháčky (otcův rod) prověřit. Itálie: křest Romana 23. 10. 1863 NALEZEN v rejstříku Nati in Trentino (farnost Vigo di Ton, otec Nicholas, matka Ursula Marinelli) – obě otázky (které Vigo, jméno matky) vyřešeny. Dál v Nati in Trentino: sourozenci Romana (Weber, Vigo di Ton, otec Nicholas, bez omezení roku), narození Ursuly Marinelli (asi 1825–1845) a Mikuláše Webera; pak FamilySearch (Diecéze Trento) pro originální snímky a sňatek rodičů.
- Itálie (12. 12. 2026): z domova vytěženo vše indexované – Nati in Trentino + FamilySearch (sourozenci Romana 1859, 1861, 1865, 1875; matka Voršila Lucie * 1835 pravděpodobně). Otec Mikuláš: 3 kandidáti (1815, 1821, 1827 – jmény nejlépe sedí 1827), nerozhodnuto. Sňatek ani úmrtí nezaindexovány, fulltext nic. Snímky jen v centru FamilySearch: mikrofilm 1388949 (Josef 1861 = snímek 169, str. 140; Roman str. 149). Další cesta: návštěva centra FamilySearch, nebo italský dopis do Archivio Diocesano Tridentino.
- Příběh Weberů (data/pribeh.md) napsán a schválen Jaroslavem 12. 12. 2026; web.json → pribeh.rod = 12 (hlavní příběh webu jsou Weberové). Úvod webu (uvod, nazev) zatím prázdný.
- Přerušeno 12. 12. 2026. Otevřené nabídky pro příště: (1) svatba Aloise a Anděly 1926 v MZA (oddací kniha Loukov, povolání a přesné datum), (2) Jaroslav se zeptá maminky na Aloise (práce na dráze, vojenská knížka, fotky), (3) žádost do VÚA o kmenové listy (pracovni/zadost_VUA_kmenove_listy.md – Jaroslav odešle sám), (4) rodinný web, (5) Jakubcovi (křest Anděly 1905), Jančíkovi, (6) Itálie – centrum FamilySearch (mikrofilm 1388949) nebo dopis do Trenta.
- Pecháčkové (13. 12. 2026): křest dědečka Josefa 1909 nalezen (8117, snímek 133). Babička Anežka = Bělíková (okraj křtu). Dál: sňatek Josefa a Boženy 12. 6. 1906 (oddací kniha Loukov po 1906), křest Josefa st. 18. 6. 1875 (kniha 8115), Božena 1885 (Libosváry, kniha 8116?), křest babičky Anežky 6. 10. 1921 (8117 ke konci). Stopa: Hedvika Pecháčková z Libosvár (× 1914 Jindřich Weber). Kniha 8117 má 241 snímků; str. 138 = sn. 151.
- Přerušeno 13. 12. 2026 (Pecháčkové): doloženo Vincenc → Antonín → Josef (* 26. 10. 1847, 8114 sn. 13) → Josef (* 1875, 8115 sn. 70) → Josef (* 1909, 8117 sn. 133), vše Loukov čp. 21. Babička Anežka Bělíková (8117 sn. 201). Příště: sňatek Antonína Pecháčka a Barbory Olivové (asi 1840, O Loukov 8129 nebo 8134), Příkazy – která obec?, zbytek knihy 8114 (sourozenci), Božena Bolanová (?) 1885 a Bělík/Olivová v 8116, sňatky 1906 v 8132.
- Pecháčkové – stav 13. 12. 2026 (večer): Antonín * 7. 4. 1813 Loukov čp. 48 (8113 sn. 30); bratr Jan * 1808 (sn. 24). Vincenc (* asi 1783) × 20. 11. 1803 Magdalena, vdova 26 let (8129 sn. 8) – rodné jméno spíš Zomečková (dcera Josefa Zomečka, sedláka; viz ISSUES), ne Zemánková. Kniha 8113: sn. 23 = 1808, sn. 30 = 1813, sn. 52 = 1827, sn. 77 = 1837, sn. 103 = 1842. Kniha 8129: sn. 7 = 1800–1803, sn. 8 = 1803, sn. 9 = 1807–8, sn. 12 = 1815, sn. 24–27 = asi 1833–1837.
  Čp. 21: 1827 sedlák Jan Sch… (?); 1832–33 podruzi (matka roz. Pecháčková); od 1837 Antonín Pecháček (dcera Anna 1837, matka první Barbora, dcera Josefa S…dunka z Mrlínku (?)). Čp. 48: 1831 Jan Pecháček (* 1808) × Barbora Olivová (syn Josef) – hypotéza: Barbora pak vdovou → 2. manželka Antonína. Čp. 56: jiná větev (Jan, syn Jana výměnkáře, × Anna Olivová, vdovec 1837).
  Příště: (1) kniha 8113 sn. 80–103 (1838–1842: děti na čp. 21/48), (2) kniha zemřelých – úmrtí Jana * 1808 a první Barbory, (3) 8129 asi 1838–1845 – sňatek Antonína s vdovou Barborou, (4) dotaz na gruntovní knihu Loukova (jak Antonín získal čp. 21), (5) Mrlínek – farnost nevěsty (sňatek 1833–37).
- Přerušeno 13. 12. 2026 večer. Příště chce Jaroslav začít s rodem **Ručkových** (Ruckovi) – zjistit, kam do rodokmenu patří (která babička/prababička) a jaké má rodina údaje.
- Ručkovi (13. 12. 2026 noc): Anna = Machačíková (* 10. 4. 1905 Loukov čp. 19, 8117 sn. 95). Sňatek 24. 2. 1930 podle přípisu far. úřadu „v Ostravici“ (Beskydy, ZA Opava). Bedřich není v Loukově, Chvalčově ani v O Bystřice 1930. Příště: oddací matrika Ostravice 1930 (ZA Opava – matriky.archives.cz / digi.archives.cz), nebo se zeptat maminky.
- ODLOŽENO NA POZDĚJI (Jaroslav, 13. 12. 2026): (1) křest Kristiny Jančíkové * 18. 7. 1867 Radotín – ZA Opava, digi.archives.cz, místo Radotín/Soběchleby, N 1860–1870 (fara Soběchleby); zjistit původ Františka Jančíka. (2) Ručkovi: křest Bedřicha Ručky * 3. 2. 1905 Bzenec (MZA Acta Publica, N Bzenec) → rodiče Antonín Ručka, krejčí, a Anežka Slavíková; jejich úmrtí před 1930 (Z Bzenec). Sňatek Ručka × Machačíková nalezen: Ostravice 24. 2. 1930 (ZA Opava, sign. M IX 21, list 36, snímek 45).
- Pořadí podle Jaroslava (20. 12. 2026): (1) Ručkovi – křest Bedřicha, Bzenec 1905 (MZA); (2) Bělíkovi – František * 26. 10. 1882 a Filomena Olivová * 6. 5. 1886, kniha 8116 (rejstřík); (3) Marinelli – Voršila * 1835 Vigo di Ton, rodiče František Marinelli a Domenica Bonadiman (Nati in Trentino, FamilySearch).
- Pauza 20. 12. 2026: Ručkovi – křest Bedřicha nalezen (Bzenec 5152, sn. 300). Volitelně později: sňatek Antonína Ručky a Anežky Slavíkové 13. 6. 1906 (O Bzenec 5161). DALŠÍ KROK: Bělíkovi – kniha 8116 (N Loukov 1880–1895, rejstřík): František Bělík * 26. 10. 1882 (Libosváry?), Filomena Olivová * 6. 5. 1886 Loukov. Pak Marinelli.


## Bělíkovi – 20. 12. 2026
- NALEZENO: křest Františka Bělíka * 26. 10. 1882 Libosváry čp. 2 (kniha 8121, oddíl Libosváry, sn. 35). Matka správně Petronila Vlasáková z Vitonic (ne Hasáková). Noví předci 40–43: František Bělík (zahradník Příkazy), Veronika Machů (?) z Hor. Újezda, Jan Vlasák (výměnkář Vitonice), Veronika Zamazalová.
- NALEZENO: křest Filomeny Olivové * 2. 5. 1886 Loukov čp. 43 (8116, sn. 36). Předci 44–47: František Oliva, Anna Mikulíková (?), Pavel Chytil (Radotín), Barbora Jarošová.
- DALŠÍ KROK: Marinelli (Voršila * 1835 Vigo di Ton). Možné: sňatek Bělík × Olivová 27. 11. 1906 (O Loukov).

## Marinelli – 20. 12. 2026
- Sňatek František Marinelli (* 6. 5. 1807 Vigo, pravděp.) × Domenica Bonadiman (* 8. 8. 1814 Casez, pravděp.) 30. 1. 1835. Rodiče: František Marinelli st. × Voršila Ossana; Alexandr Bonadiman × Aloisie Menapace.
- Rejstřík FamilySearch vyčerpán (sňatky a úmrtí nezaindexovány, křty před ~1790 chybí). Dál jen originály: centrum FamilySearch nebo Archivio Diocesano Tridentino.

## Machačíkovi – plán (Jaroslav, 20. 12. 2026)
- Cíl: uzavřít vějíř na úrovni Bělíků a Olivů. Předci 60–63 (Josef Machačík, Anna Tomečková, Martin Žela, Anna Němcová) zapsáni podle křtu Anny 1905.
- NALEZENO: sňatek 15. 11. 1887 (8131, sn. 5); křest Marie 7. 10. 1861 (8115, sn. 27). křest Františka 8. 1. 1865 Příkazy čp. 35 (8121, sn. 92). Machačíkovi HOTOVO na úrovni Bělíků/Olivů (předci 120–127).

## Web a bulletin – 20. 12. 2026
- Web postavený lokálně (web/), NEZVEŘEJNĚN – Jaroslav zatím nechce zveřejňovat. Až bude chtít: rodinná otázka + odpověď, účet Netlify.
- Bulletin „čtyři příběhy“ hotov: vystupy/buletin_ctyri_pribehy.pdf (7 stran A4), zdroj = Claude Doc https://claude.ai/artifact/JRTsAdV3HY5cUsCu9YSexd
- Web ZVEŘEJNĚN 20. 12. 2026 na https://rodokmen-pechacku-weberu.netlify.app (Netlify, tým jaroslav-pechacek). Prostředí WEBER-FAMILY-TREE (povoleno api.netlify.com, api.netlifysdk.com, edge.netlify.com, dl.deno.land). V cloudu nasazovat: NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt npx -y netlify-cli@latest deploy --prod --dir=dist (po npm run data -- --nasazeni && npm run build).
- 20. 12. 2026: ochrana týmu Netlify vypnuta (se souhlasem), overit.mjs OK, přihlášení odpovědí ověřeno v prohlížeči.
- 20. 12. 2026: přidán Příběh Pecháčků (data/pribeh_pechackove.md, /pribehy/pechackove/), nasazeno.
- 20. 12. 2026: souřadnice všech 16 míst ověřeny v Nominatim (dřív ruční odhady – Libosváry, Vítonice, Radotín byly špatně); přidáno 8 obcí. Rodinná kronika = vystupy/rodinna_kronika.pdf (7 str. text + 5 str. rodokmen z tools/strom_tisk.py).

## Kronika na webu – 21. 12. 2026
- Web graficky sladěn s rodinnou kronikou (EB Garamond, papírový podklad, hnědé linky; titulní list se znaky Loukova a obce Ton/Vigo, vodoznaky Morava a provincie Trento – obrázky web/public/erby/, z Wikimedia Commons).
- Nová stránka /kronika/ (text web/src/kronika.md = Claude Doc „Rodinná kronika“) + PDF web/public/rodinna-kronika.pdf (titulní list + 7 stran).
- Osoba 1 = sourozenci (fan_chart kreslí střed na tři řádky z faktů). Texty příběhů a popis webu přepsány na sourozence.
- Od 21. 12. 2026 se nápady na web sbírají v data/napady_na_web.md a nasazují najednou (další nasazení plánováno na 24. 12. 2026). Nasazení: netlify-cli login --request (odkaz pro Jaroslava) → deploy --prod --dir=dist --site rodokmen-pechacku-weberu.
