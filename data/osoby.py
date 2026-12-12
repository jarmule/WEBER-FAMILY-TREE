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
    6: dict(n="Oldřich Weber", y="1928–2014", st="fam", f=["* 18. 7. 1928 Loukov", "† 8. 7. 2014"], note="Narození podle rodného listu (duplikát MNV Loukov z 30. 11. 1952; matrika ř.-k. farnosti Loukov, sv. VII, 1928, str. 36, č. 9). Úmrtí od vnuka Jaroslava. Loukov = Loukov u Bystřice pod Hostýnem (dříve okres Holešov). Místo úmrtí – doplnit."),
    7: dict(n="Bedřiška Ručková", y="1931–1996", st="fam", f=["* 28. 4. 1931 Loukov", "† 8. 6. 1996"], note="Údaje od vnuka Jaroslava. Provdaná Weberová. Loukov = Loukov u Bystřice pod Hostýnem (dříve okres Holešov). Místo úmrtí – doplnit."),
    12: dict(n="Alois Weber", y="1900–1982", st="fam", f=["* 9. 9. 1900 Loukov", "dělník na dráze v Loukově (1928)", "† 1982"], note="Datum narození, povolání a rodiče podle rodného listu syna Oldřicha (1928). Místo narození a úmrtí od pravnuka Jaroslava (\"všechno Loukov\"). Místo úmrtí – upřesnit."),
    13: dict(n="Anděla Jakubcová", y="1905–1976", st="fam", f=["* 5. 3. 1905 Loukov", "† 1976"], note="Datum narození a rodiče podle rodného listu syna Oldřicha (1928): dcera Josefa Jakubce, domkaře v Loukově. Provdaná Weberová. Rok úmrtí a místo od pravnuka Jaroslava. Místo úmrtí – upřesnit."),
    24: dict(n="Roman Weber", y="* 1863", st="fam", f=["* 1863 Vigo, okres Trento (Tyrolsko, dnes Itálie)", "domovská obec Vigo, okres Trento", "rolník (Bauer, contadino)", "odveden 1883, voják c. k. tyrolského mysliveckého pluku (Tiroler Jäger-Regiment), naposledy zemský střelec 3. pluku (Landesschützen)", "propuštěn z armády 31. 12. 1895, domobrana do 31. 12. 1905", "v Loukově hlášen při kontrolních shromážděních 24. 10. 1896, 25. 10. 1897 a 24. 10. 1898", "domkař v Loukově (1928)"], note="Ve vojenské knížce (Landsturm-Pass, německo-italská, pro Tyrolsko a Vorarlbersko; vydalo c. k. okresní velitelství domobrany č. VII v Mezzolombardu (?) 31. 12. 1895) zapsán jako Dionigio Romano Vebber (str. 6 jasně „Vebber“), katolík, kmenový list (Grundbuchblatt) č. 372. V Loukově (obecní úřad Loukov, okr. Bystřice p. Host.) už v říjnu 1896 – přišel tedy z Tyrolska nejpozději v roce 1896. Které Vigo: v okrese Trento je jich víc – nejblíž Mezzolombardu je Vigo di Ton (hypotéza, ověřit v matrice). Povolání v italské části čteno „contadino“ (?). Délka služby čtena nejistě (myslivci asi 1 rok a několik měsíců, zemští střelci 2 nebo 9 let (?)). Domkař v Loukově a jméno manželky podle rodného listu vnuka Oldřicha (1928)."),
    25: dict(n="Kristina Jančíková", y="", st="fam", f=[], note="Podle rodného listu vnuka Oldřicha (1928): manželka Romana Webera, matka Aloise."),
    26: dict(n="Josef Jakubec", y="", st="fam", f=["domkař v Loukově"], note="Podle rodného listu vnuka Oldřicha (1928): otec Anděly, domkař v Loukově."),
    27: dict(n="Františka Mikulíčková", y="", st="fam", f=[], note="Podle rodného listu vnuka Oldřicha (1928): manželka Josefa Jakubce, matka Anděly."),
}

# Rody = osm větví podle pradědečků a prababiček (čísla 8–15). Doplňte, jakmile je znáte:
# 8: ("Novákové", "Jedna věta, kdo to byli a odkud – ukáže se na webu u rodu."),
LINES = {
}

# Příbuzní mimo přímou linii (sourozenci, strýcové…): k = číslo předka, ke kterému patří.
# dict(k=16, n="Josef Novák (1865–1920)", t="Bratr Jana. Kovář v …", r=["klic_zapisu"])
SIDE = [
]

# Rozpory a otevřené otázky (na web do „Co hledáme“) jako dvojice (otázka, odpověď). Odpověď začněte
# „Vyřešeno: …“ (na webu se skryje), „Hypotéza: …“ nebo „Otevřené: …“. Jde na web – nic citlivého.
# ("Kdy se narodil Jan Novák?", "Otevřené: rodina říká 1850, v Holicích 1848–1852 nenalezen.")
ISSUES = [
    ("Ve kterém Vigu se narodil Roman (Dionigio Romano) Weber, * 1863?", "Otevřené: vojenská knížka uvádí Vigo, okres Trento, Tyrolsko. Jaroslav nejdřív odhadl Vigo di Fassa u Moena (podle dnešní provincie Trento, ne z rodinného vyprávění); to ale za monarchie patřilo nejspíš k okresu Cavalese, ne Trento – možnost zůstává, ale méně pravděpodobná. V okrese Trento leží např. Vigo di Ton (u Mezzolombarda, odkud je asi razítko domobrany), Vigo Meano nebo Vigo Cavedine. Rozhodne svatební zápis s Kristinou Jančíkovou (Loukov) nebo kmenový list č. 372."),
]

# Hypotézy o původu rodu nad rámec doložené linie (zobrazí se na stránce rodu):
# dict(rod=8, nadpis="Hypotéza: Novákové z Lhoty", text="…", polozky=[("Jan Novák", "kmotr 1681…")], zaznamy=["klic"])
HYPOTEZY = [
]

# Předek v rodokmenu vícekrát (příbuzní rodiče): {alias: hlavní číslo}, např. {350: 140}
SAME = {}
