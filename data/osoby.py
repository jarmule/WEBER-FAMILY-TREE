# Přímí předci podle Kekulého čísel: 1 = výchozí osoba (ten, pro koho rodokmen děláme),
# otec osoby n má číslo 2n, matka 2n+1. Tedy 2 = otec, 3 = matka, 4–7 prarodiče, 8–15 pradědečci a prababičky…
#
# Každá osoba:  číslo: dict(n="Jméno Příjmení", y="1850–1910", st="doc", f=[...], r=[...], note="...")
#   n    jméno; ženy rodným příjmením („Anna Dvořáková“), u nejistého čtení otazník („Marie Špalková (?)“)
#   y    roky života pro přehledy: "* 1931" (žije / úmrtí neznámé), "1850–1910", "asi 1720–1785", "1680 – před 1740"
#   st   stav doložení:  doc  = doloženo matrikou (čteno přímo ze snímku)
#                        prob = pravděpodobné (shoda údajů, ale ne přímý doklad)
#                        fam  = údaj od rodiny / z rodinného dokumentu
#                        mh   = jen z cizího rodokmenu na internetu (MyHeritage, Geni…) – neověřeno
#                        unk  = neznámé (jen místo v rodokmenu)
#   f    fakta jako krátké věty: "* 12. 3. 1873 Hořice čp. 477", "kovář", "× 28. 1. 1897 Hořice, Anna Stejskalová", "† 14. 5. 1902"
#        (* narození, × sňatek, † úmrtí – podle těchto značek web pozná sňatky a místa pro mapu;
#        doplněk za místem vždy za čárkou: "× datum místo, partner", "† datum místo, příčina: cholera")
#   r    klíče zápisů z data/zaznamy.json, které osobu dokládají
#   note poznámka: proč je údaj nejistý, rozpory, odkud se vzal
#   sex  jen u osoby 1: "M" nebo "F" (u ostatních plyne z čísla)
# Žijící lidé: jen jméno a rok narození (soukromí), note="Žijící – údaje jen základní."
# Neznámý otec nemanželského dítěte: dict(n="otec neuveden", st="unk", f=[], note="…")

P = {
    1: dict(n="Jaroslav Pecháček", y="* 1980", st="fam", sex="M", f=[], note="Žijící – údaje jen základní."),
    2: dict(n="Jaroslav Pecháček", y="* 1951", st="fam", f=[], note="Žijící – údaje jen základní. (Místo narození v udaje_od_rodiny.md.)"),
    3: dict(n="Hana Weberová", y="* 1955", st="fam", f=[], note="Žijící – údaje jen základní. Provdaná Pecháčková. (Místo narození v udaje_od_rodiny.md.)"),
    4: dict(n="Josef Pecháček", y="1909–1976", st="fam", f=["* 31. 12. 1909 Loukov", "† 11. 5. 1976"], note="Údaje od vnuka Jaroslava (13. 12. 2026): „všechno Loukov“ (Loukov u Bystřice pod Hostýnem). Místo úmrtí – upřesnit."),
    5: dict(n="Anežka", y="1921–1999", st="fam", f=["* 6. 10. 1921 Loukov", "† 13. 3. 1999"], note="Údaje od vnuka Jaroslava (13. 12. 2026): „všechno Loukov“. Provdaná Pecháčková; rodné příjmení zatím neznámé. Místo úmrtí – upřesnit."),
    6: dict(n="Oldřich Weber", y="1928–2014", st="fam", f=["* 18. 7. 1928 Loukov", "† 8. 7. 2014"], note="Narození podle rodného listu (duplikát MNV Loukov z 30. 11. 1952; matrika ř.-k. farnosti Loukov, sv. VII, 1928, str. 36, č. 9). Úmrtí od vnuka Jaroslava. Loukov = Loukov u Bystřice pod Hostýnem (dříve okres Holešov). Místo úmrtí – doplnit."),
    7: dict(n="Bedřiška Ručková", y="1931–1996", st="fam", f=["* 28. 4. 1931 Loukov", "† 8. 6. 1996"], note="Údaje od vnuka Jaroslava. Provdaná Weberová. Loukov = Loukov u Bystřice pod Hostýnem (dříve okres Holešov). Místo úmrtí – doplnit."),
    12: dict(n="Alois Weber", y="1900–1982", st="doc", f=["* 9. 9. 1900 Loukov čp. 23", "× 25. ? 1926 Loukov, Anděla Jakubcová (poznámka na okraji křtu)", "dělník na dráze v Loukově (1928)", "† 1982"], r=["loukov_krest_alois_weber_1900"], note="Křest v matrice Loukov (MZA, kniha 8117, snímek 45): pokřtěn 11. 9. 1900. Povolání podle rodného listu syna Oldřicha (1928). Úmrtí od pravnuka Jaroslava. Měsíc sňatku na okraji nečitelný. Místo úmrtí – upřesnit."),
    13: dict(n="Anděla Jakubcová", y="1905–1976", st="fam", f=["* 5. 3. 1905 Loukov", "† 1976"], note="Datum narození a rodiče podle rodného listu syna Oldřicha (1928): dcera Josefa Jakubce, domkaře v Loukově. Provdaná Weberová. Rok úmrtí a místo od pravnuka Jaroslava. Místo úmrtí – upřesnit."),
    24: dict(n="Roman Weber", y="* 1863", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891", "vigo_index_roman_weber_1863", "vigo_krest_roman_weber_1863_fs"], f=["* 23. 10. 1863 Vigo di Ton, farnost S. Maria Assunta, obec Ton, údolí Val di Non u Trenta, Tyrolsko (dnes Itálie)", "celým jménem Jan Dionys Roman (italsky Dionigio Romano)", "domovská obec Vigo, okres Trento", "předdělník (?) při železné dráze, toho času v Šitbořicích (?) (1891)", "× 10. 11. 1891 Loukov, Kristina Jančíková", "dělník v Loukově čp. 23 (1900)", "rolník (Bauer, contadino)", "odveden 1883, voják c. k. tyrolského mysliveckého pluku (Tiroler Jäger-Regiment), naposledy zemský střelec 3. pluku (Landesschützen)", "propuštěn z armády 31. 12. 1895, domobrana do 31. 12. 1905", "v Loukově hlášen při kontrolních shromážděních 24. 10. 1896, 25. 10. 1897 a 24. 10. 1898", "domkař v Loukově (1928)"], note="Ve vojenské knížce (Landsturm-Pass, německo-italská, pro Tyrolsko a Vorarlbersko; vydalo c. k. okresní velitelství domobrany č. VII v Mezzolombardu (?) 31. 12. 1895) zapsán jako Dionigio Romano Vebber (str. 6 jasně „Vebber“), katolík, kmenový list (Grundbuchblatt) č. 372. Na Moravě pracoval na železnici nejpozději 1891 (sňatek v Loukově 10. 11. 1891, ohlášky i v Šitbořicích (?) a ve Vigu, povolení ke sňatku od okresního hejtmanství v Trentu z 1. 10. 1891); v Loukově jako domobranec hlášen od října 1896. Datum narození a rodiče (Mikuláš Weber, sedlák/rolník ve Vigo d'Anaunia, a Voršila roz. Marinelli) podle křtu syna Aloise 1900 a sňatku 1891 – Vigo d'Anaunia = Vigo v údolí Val di Non (Anaunia) = Vigo di Ton u Mezzolombarda – potvrzeno rejstříkem Nati in Trentino (křest „Dionysius Romanus“, otec Nicholas, matka Ursula Marinelli). Povolání v italské části čteno „contadino“ (?). Délka služby čtena nejistě (myslivci asi 1 rok a několik měsíců, zemští střelci 2 nebo 9 let (?)). Domkař v Loukově a jméno manželky podle rodného listu vnuka Oldřicha (1928)."),
    25: dict(n="Kristina Jančíková", y="* 1867", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891"], f=["* 18. 7. 1867 Radotín, okres Hranice", "× 10. 11. 1891 Loukov, Roman Weber"], note="Narození podle sňatku 1891 (MZA, kniha 8131, str. 14; křestní list z fary Soběchleby) a křtu syna Aloise 1900 (MZA, kniha 8117, snímek 45; tam „nar. 18/7 1867 odd. 10/11 1891“). Dcera Františka Jančíka, domkaře v Loukově, a Veroniky roz. Podmolové ze Soběchleb."),
    48: dict(n="Mikuláš Weber", y="", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891", "vigo_index_roman_weber_1863", "vigo_krest_roman_weber_1863_fs"], f=["sedlák (rolník) ve Vigo d'Anaunia u Trenta, Tyrolsko"], note="Podle sňatku syna Romana (Loukov 1891) a křtu vnuka Aloise (Loukov 1900)."),
    49: dict(n="Voršila Marinelli", y="", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891", "vigo_index_roman_weber_1863", "vigo_index_ursula_marinelli_1835", "vigo_krest_roman_weber_1863_fs"], f=["* 31. 10. 1835 Vigo di Ton, pravděpodobně – podle rejstříku (Ursula Lucia)"], note="Narození pravděpodobné: rejstřík Nati in Trentino zná ve farnosti Vigo di Ton jedinou Voršilu (Ursula Lucia) Marinelli s otcem Františkem – nar. 31. 10. 1835, matka Domenica Bonadiman; originál zápisu zatím neviděn. Podle sňatku syna Romana (Loukov 1891: „Voršily rodem Marinelli“) a křtu vnuka Aloise (1900: „z rodu Františka Marinnelliho, sedláka ve Vigo“). Otec František Marinelli, sedlák ve Vigu. Voršila = italsky Orsola."),
    98: dict(n="František Marinelli", y="", st="doc", r=["loukov_snatek_roman_weber_kristina_jancikova_1891", "loukov_krest_alois_weber_1900", "vigo_index_ursula_marinelli_1835"], f=["sedlák v obci Vigo di Ton, Val di Non, Tyrolsko"], note="Jako otec Voršily a sedlák ve Vigu jmenován v křtu pravnuka Aloise (Loukov 1900). V italském rejstříku (anglicky „Francis“) otec dcer Voršily Lucie 1835, Marie Luigie 1837 a Barbory 1842."),
    99: dict(n="Domenica Bonadiman", y="", st="prob", r=["vigo_index_ursula_marinelli_1835"], f=[], note="Pravděpodobně: matka Voršily Lucie Marinelli (* 1835) podle rejstříku Nati in Trentino, který italské jméno Domenica (česky Dominika) doslova přeložil do angličtiny jako „Sunday“ (neděle). Platí, jen pokud Voršila z rejstříku je opravdu Romanova matka."),
    50: dict(n="František Jančík", y="", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891"], f=["domkař v Loukově"], note="Podle sňatku dcery Kristiny (1891) a křtu vnuka Aloise (1900)."),
    51: dict(n="Veronika Podmolová", y="", st="doc", r=["loukov_krest_alois_weber_1900", "loukov_snatek_roman_weber_kristina_jancikova_1891"], f=[], note="Podle sňatku dcery Kristiny (1891: „rodem Podmolovy ze Soběchleb“) a křtu vnuka Aloise (1900: „z rodu Jana Podmola, podsedníka ze Soběchleb“). Otec Jan Podmol, podsedník v Soběchlebech."),
    26: dict(n="Josef Jakubec", y="", st="fam", f=["domkař v Loukově"], note="Podle rodného listu vnuka Oldřicha (1928): otec Anděly, domkař v Loukově."),
    27: dict(n="Františka Mikulíčková", y="", st="fam", f=[], note="Podle rodného listu vnuka Oldřicha (1928): manželka Josefa Jakubce, matka Anděly."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
    12: ("Weberové", "Rod z Viga v tyrolském údolí Val di Non; Roman Weber (* 1863 ve Vigu di Ton) přišel s železnicí na Moravu a nejpozději roku 1890 se usadil v Loukově u Bystřice pod Hostýnem."),
    13: ("Jakubcovi", "Domkaři v Loukově u Bystřice pod Hostýnem."),
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
    dict(k=12, n="Marie Weberová (* 1890)", t="Nejstarší sestra Aloise, narozena 24. 9. 1890 v Loukově čp. 25 (v domě dědečka Jančíka), rok před svatbou rodičů; sňatkem 10. 11. 1891 byla uzákoněna (legitimována) a otec Roman Weber dopsán do matriky.", r=["loukov_krest_marie_weber_1890"]),
    dict(k=12, n="Františka Weberová (* 1892)", t="Starší sestra Aloise, narozena na Boží hod vánoční 25. 12. 1892 v Loukově čp. 25. Vdala se 9. 8. (?) 1921 za Františka Pavelu (?).", r=["loukov_krest_frantiska_weber_1892"]),
    dict(k=12, n="Jindřich Weber (1895–1923)", t="Starší bratr Aloise, narozen 20. 1. 1895 v Loukově čp. 77. Oženil se 11. 11. 1914 (?) v Loukově s Hedvikou Pecháčkovou z Libosvár, zemřel 7. 5. 1923 ve 28 letech.", r=["loukov_krest_jindrich_weber_1895"]),
    dict(k=12, n="František Weber (* 1896)", t="Starší bratr Aloise, narozen 29. 10. 1896 v Loukově čp. 77. Oženil se 24. 5. 1919 v Rohrbachu na Slovensku (dnes asi Rohožník) s Marií Chamrazovou (?).", r=["loukov_krest_frantisek_weber_1896"]),
    dict(k=12, n="Josef Weber (1898–1951)", t="Starší bratr Aloise, narozen 25. 8. 1898 v Loukově čp. 47. Oženil se 2. 6. (?) 1924 v Loukově s Magdalenou Chamrazovou (?), zemřel 9. 2. 1951 v Gottwaldově (Zlín). Kmotry mu byli Josef a Marie Podmolovi z Loukova – asi příbuzní babičky Veroniky.", r=["loukov_krest_josef_weber_1898"]),
    dict(k=12, n="Arnošt Vincenc Weber (1904–1920)", t="Mladší bratr Aloise, narozen 13. 9. 1904 v Loukově čp. 23, zemřel 25. 6. 1920 v necelých šestnácti letech. Druhé jméno Vincenc dostal po kmotrovi, domkaři Vincenci Buďaříkovi (?).", r=["loukov_krest_arnost_weber_1904"]),
    dict(k=12, n="Adéla Weberová (1906)", t="Mladší sestra Aloise, dvojče Kristiny, narozena 30. 9. 1906 v Loukově čp. 23, zemřela asi 3. 11. 1906, v pěti týdnech. Jméno dostala po kmotře Adéle Bělíkové (?), manželce loukovského obchodníka.", r=["loukov_krest_adela_weber_1906"]),
    dict(k=12, n="Kristina Weberová (* 1906)", t="Mladší sestra Aloise, dvojče Adély, narozena 30. 9. 1906 v Loukově čp. 23, pojmenovaná po mamince. Biřmována 18. 5. 1921.", r=["loukov_krest_kristina_weber_1906"]),
    dict(k=12, n="Vladimír Roman Weber (* 1908)", t="Nejmladší známý bratr Aloise, narozen 10. 8. 1908 v Loukově čp. 23. Oženil se 15. 5. (?) 1937 v Bystřici pod Hostýnem s Jaroslavou (?) Kotasovou.", r=["loukov_krest_vladimir_weber_1908"]),
    dict(k=49, n="Marie Luigie Marinelli (* 1837)", t="Pravděpodobně mladší sestra Voršily: narozena 2. 10. 1837 ve Vigu di Ton, rodiče František Marinelli a Domenica Bonadiman (rejstřík Nati in Trentino).", r=["vigo_index_ursula_marinelli_1835"]),
    dict(k=49, n="Barbora Marinelli (* 1842)", t="Pravděpodobně mladší sestra Voršily: narozena 2. 12. 1842 ve Vigu di Ton, rodiče František Marinelli a Domenica Bonadiman (rejstřík Nati in Trentino).", r=["vigo_index_ursula_marinelli_1835"]),
    dict(k=24, n="chlapec Weber (1859)", t="Nejstarší sourozenec Romana: chlapec narozený 19. 6. 1859 ve Vigu di Ton, rodiče Mikuláš Weber a Voršila Marinelli. V rejstříku bez jména („Newborn“ – novorozenec), nejspíš zemřel hned po porodu.", r=["vigo_index_weber_vsichni"]),
    dict(k=24, n="Josef Ferdinand Weber (* 1861)", t="Starší bratr Romana, narozen a pokřtěn 9. 7. 1861 ve Vigu di Ton (italsky Giuseppe Ferdinando), rodiče Mikuláš Weber a Voršila Marinelli. V matrice psán „Webber“ – proto chybí v rejstříku Nati in Trentino při hledání „weber“.", r=["vigo_krest_giuseppe_webber_1861_fs"]),
    dict(k=24, n="Adéla Kateřina Weberová (* 1865)", t="Mladší sestra Romana, narozena 7. 7. 1865 ve Vigu di Ton (italsky Adele Cattarina), rodiče Mikuláš Weber a Voršila Marinelli. Roman pojmenoval Adélou i svou dceru, narozenou v Loukově roku 1906.", r=["vigo_index_weber_vsichni"]),
    dict(k=24, n="Hyacint Mikuláš Weber (* 1875)", t="Nejmladší známý bratr Romana: narozen 19. 9. 1875 ve Vigu di Ton (italsky Giacinto Nicolò), rodiče Mikuláš Weber a Voršila Marinelli – shodně v rejstříku Nati in Trentino i FamilySearch. Jen sedm měsíců před ním se narodilo dítě Jana Webera a jiné Voršily Marinelli (viz otázky).", r=["vigo_index_weber_vsichni"]),
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
    ("Který Mikuláš Weber byl otcem Romana?", "Otevřené: ve Vigu di Ton žilo v letech 1854–1870 současně několik mužů jménem Mikuláš Weber (manželky Paternoster, Dallatorre a Marinelli). Rejstřík Nati in Trentino zná ve farnosti tři Mikuláše narozené před 1840: Mikuláš Gervasius (* 6. 12. 1815, rodiče Jan Weber a Markéta Minol), Petr Mikuláš (* 6. 5. 1821, rodiče Petr Weber a Kateřina Coletti) a Mikuláš Jindřich (* 6. 3. 1827, rodiče Antonín Weber a Kateřina Marcolla). Věkem by nejlépe seděl Mikuláš Jindřich (při svatbě kolem 1858 asi 31 let), ale rozhodne až zápis o sňatku Mikuláše a Voršily Marinelli (FamilySearch, Diecéze Trento)."),
    ("Žily ve Vigu di Ton dvě rodiny Weber × Marinelli?", "Hypotéza: rejstřík Nati in Trentino uvádí u dětí Voršily Marinelli dva otce – Mikuláše (1859, 1863, 1865, 1875) a Jana (1869, 1871, 1876, 1877, 1879). Děti z 19. 9. 1875 a 11. 4. 1876 dělí necelých sedm měsíců, takže to nejspíš nejsou děti jedné matky: asi dva Weberové (bratři?) a dvě Voršily Marinelli – ve Vigu se narodily Voršila Lucie 1835 (otec František – Romanova matka) a Voršila Kateřina 1843 (otec Bortolo). Druhá možnost: chyba rejstříku. Rozhodnou originální zápisy (FamilySearch) a sňatky obou párů."),
    ("Jak se jmenovala matka Romana Webera – Voršila, nebo Františka?", "Vyřešeno: Voršila (latinsky Ursula) roz. Marinelli – potvrzuje to rejstřík křtů farnosti Vigo di Ton (Nati in Trentino, křest Romana 23. 10. 1863). Dříve: tak i ve sňatku 1891 a v křtech Františka 1896, Josefa 1898 a Aloise 1900; v křtech Arnošta 1904 a dvojčat 1906 „Františka z rodu Františka Marinelliho“ (u Adély nejdřív omylem „Apollonie z rodu Valentina Olivy“) a u Vladimíra 1908 „Apolonie Františka“ – od roku 1904 tedy zmatek – omyl loukovského faráře, asi záměna se jménem jejího otce a s jinou trentinskou rodinou."),
    ("Ve kterém Vigu se narodil Roman (Dionigio Romano) Weber, * 1863?", "Vyřešeno: Vigo di Ton (obec Ton, Val di Non, u Mezzolombarda) – rejstřík Nati in Trentino uvádí křest „Weber Dionysius Romanus“, * 23. 10. 1863, otec Nicholas (Mikuláš), matka Ursula Marinelli, farnost Vigo di Ton – S. Maria Assunta. Sedí i s „Vigo d'Anaunia“ v křtu Aloise 1900 (Anaunia = Val di Non). Dříve: vojenská knížka uvádí Vigo, okres Trento, Tyrolsko. Jaroslav nejdřív odhadl Vigo di Fassa u Moena (podle dnešní provincie Trento, ne z rodinného vyprávění); to ale za monarchie patřilo nejspíš k okresu Cavalese, ne Trento – možnost zůstává, ale méně pravděpodobná. V okrese Trento leží např. Vigo di Ton (u Mezzolombarda, odkud je asi razítko domobrany), Vigo Meano nebo Vigo Cavedine. Rozhodne svatební zápis s Kristinou Jančíkovou (Loukov) nebo kmenový list č. 372."),
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
