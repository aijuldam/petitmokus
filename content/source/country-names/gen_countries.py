# Generates the per-country baby-name Journal articles (16 countries x 7 languages)
# from the official lists published on Petit Mokus BabyNaming.
#   python3 gen_countries.py <names.json> <journal dir>
import json, re, sys

DATA = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2]
NB = "\u00a0"
LANGS = ["en", "fr", "hu", "de", "it", "es", "pt"]
ORDER = ["at", "be", "cz", "dk", "gb", "fr", "de", "hu", "is", "ie", "it", "nl", "si", "es", "se", "us"]
PUBLISHED = "2026-12-30"

# name, locative ("in X"), slug part
C = {
 "en": {"at": ("Austria", "in Austria", "austria"), "be": ("Belgium", "in Belgium", "belgium"), "cz": ("Czechia", "in Czechia", "czechia"), "dk": ("Denmark", "in Denmark", "denmark"), "gb": ("England and Wales", "in England and Wales", "england-wales"), "fr": ("France", "in France", "france"), "de": ("Germany", "in Germany", "germany"), "hu": ("Hungary", "in Hungary", "hungary"), "is": ("Iceland", "in Iceland", "iceland"), "ie": ("Ireland", "in Ireland", "ireland"), "it": ("Italy", "in Italy", "italy"), "nl": ("the Netherlands", "in the Netherlands", "netherlands"), "si": ("Slovenia", "in Slovenia", "slovenia"), "es": ("Spain", "in Spain", "spain"), "se": ("Sweden", "in Sweden", "sweden"), "us": ("the United States", "in the United States", "united-states")},
 "fr": {"at": ("Autriche", "en Autriche", "autriche"), "be": ("Belgique", "en Belgique", "belgique"), "cz": ("Tchéquie", "en Tchéquie", "tchequie"), "dk": ("Danemark", "au Danemark", "danemark"), "gb": ("Angleterre et pays de Galles", "en Angleterre et au pays de Galles", "angleterre-pays-de-galles"), "fr": ("France", "en France", "france"), "de": ("Allemagne", "en Allemagne", "allemagne"), "hu": ("Hongrie", "en Hongrie", "hongrie"), "is": ("Islande", "en Islande", "islande"), "ie": ("Irlande", "en Irlande", "irlande"), "it": ("Italie", "en Italie", "italie"), "nl": ("Pays-Bas", "aux Pays-Bas", "pays-bas"), "si": ("Slovénie", "en Slovénie", "slovenie"), "es": ("Espagne", "en Espagne", "espagne"), "se": ("Suède", "en Suède", "suede"), "us": ("États-Unis", "aux États-Unis", "etats-unis")},
 "hu": {"at": ("Ausztria", "Ausztriában", "ausztria"), "be": ("Belgium", "Belgiumban", "belgium"), "cz": ("Csehország", "Csehországban", "csehorszag"), "dk": ("Dánia", "Dániában", "dania"), "gb": ("Anglia és Wales", "Angliában és Walesben", "anglia-wales"), "fr": ("Franciaország", "Franciaországban", "franciaorszag"), "de": ("Németország", "Németországban", "nemetorszag"), "hu": ("Magyarország", "Magyarországon", "magyarorszag"), "is": ("Izland", "Izlandon", "izland"), "ie": ("Írország", "Írországban", "irorszag"), "it": ("Olaszország", "Olaszországban", "olaszorszag"), "nl": ("Hollandia", "Hollandiában", "hollandia"), "si": ("Szlovénia", "Szlovéniában", "szlovenia"), "es": ("Spanyolország", "Spanyolországban", "spanyolorszag"), "se": ("Svédország", "Svédországban", "svedorszag"), "us": ("Egyesült Államok", "az Egyesült Államokban", "egyesult-allamok")},
 "de": {"at": ("Österreich", "in Österreich", "oesterreich"), "be": ("Belgien", "in Belgien", "belgien"), "cz": ("Tschechien", "in Tschechien", "tschechien"), "dk": ("Dänemark", "in Dänemark", "daenemark"), "gb": ("England und Wales", "in England und Wales", "england-wales"), "fr": ("Frankreich", "in Frankreich", "frankreich"), "de": ("Deutschland", "in Deutschland", "deutschland"), "hu": ("Ungarn", "in Ungarn", "ungarn"), "is": ("Island", "in Island", "island"), "ie": ("Irland", "in Irland", "irland"), "it": ("Italien", "in Italien", "italien"), "nl": ("Niederlande", "in den Niederlanden", "niederlande"), "si": ("Slowenien", "in Slowenien", "slowenien"), "es": ("Spanien", "in Spanien", "spanien"), "se": ("Schweden", "in Schweden", "schweden"), "us": ("USA", "in den USA", "usa")},
 "it": {"at": ("Austria", "in Austria", "austria"), "be": ("Belgio", "in Belgio", "belgio"), "cz": ("Cechia", "in Cechia", "cechia"), "dk": ("Danimarca", "in Danimarca", "danimarca"), "gb": ("Inghilterra e Galles", "in Inghilterra e Galles", "inghilterra-galles"), "fr": ("Francia", "in Francia", "francia"), "de": ("Germania", "in Germania", "germania"), "hu": ("Ungheria", "in Ungheria", "ungheria"), "is": ("Islanda", "in Islanda", "islanda"), "ie": ("Irlanda", "in Irlanda", "irlanda"), "it": ("Italia", "in Italia", "italia"), "nl": ("Paesi Bassi", "nei Paesi Bassi", "paesi-bassi"), "si": ("Slovenia", "in Slovenia", "slovenia"), "es": ("Spagna", "in Spagna", "spagna"), "se": ("Svezia", "in Svezia", "svezia"), "us": ("Stati Uniti", "negli Stati Uniti", "stati-uniti")},
 "es": {"at": ("Austria", "en Austria", "austria"), "be": ("Bélgica", "en Bélgica", "belgica"), "cz": ("Chequia", "en Chequia", "chequia"), "dk": ("Dinamarca", "en Dinamarca", "dinamarca"), "gb": ("Inglaterra y Gales", "en Inglaterra y Gales", "inglaterra-gales"), "fr": ("Francia", "en Francia", "francia"), "de": ("Alemania", "en Alemania", "alemania"), "hu": ("Hungría", "en Hungría", "hungria"), "is": ("Islandia", "en Islandia", "islandia"), "ie": ("Irlanda", "en Irlanda", "irlanda"), "it": ("Italia", "en Italia", "italia"), "nl": ("Países Bajos", "en los Países Bajos", "paises-bajos"), "si": ("Eslovenia", "en Eslovenia", "eslovenia"), "es": ("España", "en España", "espana"), "se": ("Suecia", "en Suecia", "suecia"), "us": ("Estados Unidos", "en Estados Unidos", "estados-unidos")},
 "pt": {"at": ("Áustria", "na Áustria", "austria"), "be": ("Bélgica", "na Bélgica", "belgica"), "cz": ("Chéquia", "na Chéquia", "chequia"), "dk": ("Dinamarca", "na Dinamarca", "dinamarca"), "gb": ("Inglaterra e País de Gales", "em Inglaterra e no País de Gales", "inglaterra-pais-de-gales"), "fr": ("França", "em França", "franca"), "de": ("Alemanha", "na Alemanha", "alemanha"), "hu": ("Hungria", "na Hungria", "hungria"), "is": ("Islândia", "na Islândia", "islandia"), "ie": ("Irlanda", "na Irlanda", "irlanda"), "it": ("Itália", "em Itália", "italia"), "nl": ("Países Baixos", "nos Países Baixos", "paises-baixos"), "si": ("Eslovénia", "na Eslovénia", "eslovenia"), "es": ("Espanha", "em Espanha", "espanha"), "se": ("Suécia", "na Suécia", "suecia"), "us": ("Estados Unidos", "nos Estados Unidos", "estados-unidos")},
}
SLUG = {"en": "most-popular-baby-names-{c}-{y}", "fr": "prenoms-les-plus-donnes-{c}-{y}", "hu": "legnepszerubb-babanevek-{c}-{y}", "de": "beliebteste-vornamen-{c}-{y}", "it": "nomi-piu-diffusi-{c}-{y}", "es": "nombres-mas-populares-{c}-{y}", "pt": "nomes-mais-populares-{c}-{y}"}
OVERVIEW = {"en": "most-popular-baby-names-2025", "fr": "prenoms-les-plus-donnes-2025", "hu": "legnepszerubb-babanevek-2025", "de": "beliebteste-vornamen-2025", "it": "nomi-piu-diffusi-2025", "es": "nombres-mas-populares-2025", "pt": "nomes-mais-populares-2025"}

T = {
 "en": dict(
  title="The most popular baby names {loc} in {y}: top 10 for girls and boys",
  html=["Most Popular Baby Names {loc} {y} | Petit Mokus", "Top Baby Names {y}: {name} | Petit Mokus"],
  desc="{g1} and {b1} were the most popular baby names {loc} in {y}. The top 10 for girls and boys, {measure}. Source: {src}.",
  desc_short="{g1} and {b1} were the most popular baby names {loc} in {y}. The top 10 for girls and boys, {measure}.",
  measure="with the number of babies", measure_share="with each name's share of all first names",
  tags=["baby names", "most popular baby names {y}", "baby names {name}", "top 10 baby names", "baby name statistics"],
  cta="Open BabyNaming",
  brief="**In brief:** {Loc}, **{g1}** was the most popular girls' name of {y} ({g1n}) and **{b1}** the most popular boys' name ({b1n}), according to {srcphrase}. Below are the top 10 for girls and for boys, how close the race for first place was, and which of these names are also in the top 10 of the other countries we follow.",
  h_girls="Top 10 girls' names {loc}, {y}", h_boys="Top 10 boys' names {loc}, {y}",
  th=("Rank", "Name", "Babies"), th_share="Share of first names",
  full="Full list: [the top {n} {kind} {loc}]({url}) on Petit Mokus BabyNaming.",
  girls="girls' names", boys="boys' names",
  h_stand="What stands out",
  gap="**{Kind}:** {d} between first and second place ({a} {an}, {b} {bn}).",
  gap_unit=("baby", "babies"), gap_share="{d} of a percentage point",
  gap_tie="**{Kind}:** {a} and {b} share first place ({an} each).",
  shared_intro="Names from this top 10 that are also in the top 10 elsewhere (same spelling, among the 16 lists on BabyNaming):",
  shared="**{n}** ({kind}): {list}.",
  local="In no other country's top 10: {list}.",
  local_none="Every name in this top 10 is also in the top 10 of at least one other country.",
  h_read="How to read these figures",
  n_source="**Source.** {srclink}.",
  n_born="**\"{y}\" means babies born in {y}.** Ranks are shown as the publisher gives them, so names with the same number of babies share a place.",
  n_ie="**\"{y}\" means births registered in Ireland in {y}.** Ranks are shown as the CSO gives them, so names with the same number of babies share a place.",
  n_sep="**Spellings are counted separately.** Two spellings of the same name are two entries in the list.",
  n_dk="**Spellings are counted together.** Danmarks Statistik adds the spellings of the same name into one entry.",
  n_fr="**Rounded counts.** INSEE rounds French counts to the nearest 5.",
  n_de="**Not an official list.** Germany has no official national list. These are the GfdS top 10, shown as each name's share of all first names given, not as birth counts.",
  n_top="**Top {n} only.** The publisher gives the top {n} for each sex, so the full list on BabyNaming stops there.",
  n_it="**Top 77 for now.** ISTAT's name service currently returns the 2025 list up to the 77th name for each sex.",
  n_es="**2024 is the latest year.** Spain's 2025 list is not in BabyNaming yet, so this page shows 2024.",
  n_cmp="**Comparisons.** \"Elsewhere\" means the 16 lists on BabyNaming, which are for 2025 except Spain (2024).",
  h_close="From a list to one name, together",
  close="Popularity is one clue among many. Some parents want a name nobody else at nursery will have, others love a classic. [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/en/names) shows how often a name is given in each country, right next to the shortlist you build with your partner: each of you picks names, you swipe on each other's choices, and your matches go through to a final podium.",
  h_other="Other countries", other_intro="The same top 10, country by country:", overview="All 16 countries on one page: [the most popular baby names of 2025](/en/journal/{o}/).",
  q_g="What was the most popular girls' name {loc} in {y}?", q_b="What was the most popular boys' name {loc} in {y}?",
  a_1="{a}, {an}, ahead of {b} ({bn}) and {c} ({cn}). Source: {src}.",
  an_count="given to {n} babies", an_share="with {n} of first names", bn_count="{n} babies", bn_share="{n} of first names",
  q_src="Where do these figures come from?", a_src="From {srcplain}. {note}",
  a_note="They count babies born in {y}, and ranks are shown as published.", a_note_ie="They count births registered in Ireland in {y}, and ranks are shown as published.",
  a_note_de="Germany has no official national list: these are the GfdS top 10, given as shares of all first names, not birth counts.", a_note_es="2024 is the latest year in BabyNaming for Spain.",
  q_full="Where can I see the full list?", a_full="On [Petit Mokus BabyNaming]({url}): the top {ng} girls' names and the top {nb} boys' names {loc}, with a link to the official source.",
 ),
 "fr": dict(
  title="Les prénoms les plus donnés {loc} en {y}" + NB + ": le top 10 filles et garçons",
  html=["Prénoms les plus donnés {loc} en {y} | Petit Mokus", "Top prénoms {y}" + NB + ": {name} | Petit Mokus"],
  desc="{g1} et {b1} sont les prénoms les plus donnés {loc} en {y}. Le top 10 des filles et des garçons, {measure}. Source" + NB + ": {src}.",
  desc_short="{g1} et {b1} sont les prénoms les plus donnés {loc} en {y}. Le top 10 des filles et des garçons, {measure}.",
  measure="avec le nombre de bébés", measure_share="avec la part de chaque prénom",
  tags=["prénoms", "prénoms les plus donnés {y}", "prénoms {name}", "top 10 prénoms", "statistiques des prénoms"],
  cta="Ouvrir BabyNaming",
  brief="**En bref" + NB + ":** {loc}, **{g1}** est le prénom de fille le plus donné en {y} ({g1n}) et **{b1}** le prénom de garçon le plus donné ({b1n}). Source" + NB + ": {srclink}. Voici le top 10 des filles et celui des garçons, l’écart entre les deux premiers, et les prénoms qui figurent aussi dans le top 10 des autres pays que nous suivons.",
  h_girls="Top 10 des prénoms de filles {loc}, {y}", h_boys="Top 10 des prénoms de garçons {loc}, {y}",
  th=("Rang", "Prénom", "Bébés"), th_share="Part des prénoms",
  full="Liste complète" + NB + ": [le top {n} des {kind} {loc}]({url}) sur Petit Mokus BabyNaming.",
  girls="prénoms de filles", boys="prénoms de garçons",
  h_stand="Ce qu’il faut retenir",
  gap="**{Kind}" + NB + ":** {d} entre la première et la deuxième place ({a} {an}, {b} {bn}).",
  gap_unit=("bébé", "bébés"), gap_share="{d} point de pourcentage",
  gap_tie="**{Kind}" + NB + ":** {a} et {b} partagent la première place ({an} chacun).",
  shared_intro="Les prénoms de ce top 10 qui sont aussi dans le top 10 ailleurs (même orthographe, parmi les 16 listes de BabyNaming)" + NB + ":",
  shared="**{n}** ({kind})" + NB + ": {list}.",
  local="Dans le top 10 d’aucun autre pays" + NB + ": {list}.",
  local_none="Tous les prénoms de ce top 10 figurent aussi dans le top 10 d’au moins un autre pays.",
  h_read="Comment lire ces chiffres",
  n_source="**Source.** {srclink}.",
  n_born="**«" + NB + "{y}" + NB + "» désigne les bébés nés en {y}.** Les rangs sont ceux de l’organisme" + NB + ": les prénoms avec le même nombre de bébés partagent la même place.",
  n_ie="**«" + NB + "{y}" + NB + "» désigne les naissances enregistrées en Irlande en {y}.** Les rangs sont ceux du CSO" + NB + ": les prénoms avec le même nombre de bébés partagent la même place.",
  n_sep="**Chaque orthographe est comptée à part.** Deux orthographes d’un même prénom sont deux lignes de la liste.",
  n_dk="**Les orthographes sont regroupées.** Danmarks Statistik additionne les orthographes d’un même prénom.",
  n_fr="**Effectifs arrondis.** L’Insee arrondit les effectifs français au multiple de 5 le plus proche.",
  n_de="**Ce n’est pas une liste officielle.** L’Allemagne n’a pas de liste nationale officielle. Il s’agit du top 10 de la GfdS, exprimé en part de l’ensemble des prénoms donnés, et non en nombre de naissances.",
  n_top="**Top {n} seulement.** L’organisme publie le top {n} de chaque sexe" + NB + ": la liste complète de BabyNaming s’arrête là.",
  n_it="**Top 77 pour l’instant.** Le service de l’ISTAT ne renvoie pour l’instant la liste 2025 que jusqu’au 77e prénom de chaque sexe.",
  n_es="**2024 est la dernière année disponible.** La liste espagnole 2025 n’est pas encore dans BabyNaming" + NB + ": cette page montre donc 2024.",
  n_cmp="**Comparaisons.** «" + NB + "Ailleurs" + NB + "» désigne les 16 listes de BabyNaming, qui portent sur 2025, sauf l’Espagne (2024).",
  h_close="D’une liste à un prénom, à deux",
  close="La popularité n’est qu’un indice parmi d’autres. Certains parents veulent un prénom que personne d’autre n’aura à la crèche, d’autres adorent les classiques. [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/fr/names) affiche la fréquence d’un prénom dans chaque pays, juste à côté de la liste que vous construisez à deux" + NB + ": chacun choisit ses prénoms, vous swipez sur les choix de l’autre, et vos coups de cœur communs vont jusqu’au podium final.",
  h_other="Les autres pays", other_intro="Le même top 10, pays par pays" + NB + ":", overview="Les 16 pays sur une seule page" + NB + ": [les prénoms les plus donnés en 2025](/fr/journal/{o}/).",
  q_g="Quel est le prénom de fille le plus donné {loc} en {y}" + NB + "?", q_b="Quel est le prénom de garçon le plus donné {loc} en {y}" + NB + "?",
  a_1="{a}, {an}, devant {b} ({bn}) et {c} ({cn}). Source" + NB + ": {src}.",
  an_count="donné à {n} bébés", an_share="avec {n} des prénoms",
  q_src="D’où viennent ces chiffres" + NB + "?", a_src="Source" + NB + ": {src}. {note}",
  a_note="Ils comptent les bébés nés en {y}, et les rangs sont ceux de l’organisme.", a_note_ie="Ils comptent les naissances enregistrées en Irlande en {y}, et les rangs sont ceux de l’organisme.",
  a_note_de="L’Allemagne n’a pas de liste nationale officielle" + NB + ": il s’agit du top 10 de la GfdS, en part de l’ensemble des prénoms et non en nombre de naissances.", a_note_es="2024 est la dernière année disponible dans BabyNaming pour l’Espagne.",
  q_full="Où voir la liste complète" + NB + "?", a_full="Sur [Petit Mokus BabyNaming]({url})" + NB + ": le top {ng} des prénoms de filles et le top {nb} des prénoms de garçons {loc}, avec un lien vers la source officielle.",
 ),
 "hu": dict(
  title="A legnépszerűbb babanevek {loc} {y}-ben: a 10 leggyakoribb lány- és fiúnév",
  html=["Legnépszerűbb babanevek {loc}, {y} | Petit Mokus", "Babanevek {y}: {name} | Petit Mokus"],
  desc="{y}-ben {loc} {g1} és {b1} volt a legnépszerűbb babanév. A 10 leggyakoribb lány- és fiúnév, {measure}. Forrás: {src}.",
  desc_short="{y}-ben {loc} {g1} és {b1} volt a legnépszerűbb babanév. A 10 leggyakoribb lány- és fiúnév, {measure}.",
  measure="a babák számával", measure_share="az egyes nevek arányával",
  tags=["babanevek", "legnépszerűbb babanevek {y}", "babanevek {name}", "névtoplista", "névstatisztika"],
  cta="BabyNaming megnyitása",
  brief="**Röviden:** {y}-ben {loc} a legnépszerűbb lánynév **{g1}** ({g1n}), a legnépszerűbb fiúnév **{b1}** ({b1n}) volt. Forrás: {srclink}. Alább a 10 leggyakoribb lány- és fiúnév, az első két hely közötti különbség, és azok a nevek, amelyek a többi általunk követett ország első tízében is szerepelnek.",
  h_girls="A 10 leggyakoribb lánynév {loc}, {y}", h_boys="A 10 leggyakoribb fiúnév {loc}, {y}",
  th=("Helyezés", "Név", "Babák"), th_share="A nevek aránya",
  full="A teljes lista: [az első {n} {kind} {loc}]({url}) a Petit Mokus BabyNamingben.",
  girls="lánynév", boys="fiúnév",
  h_stand="Ami feltűnik",
  gap="**{Kind}:** {d} a különbség az első és a második hely között ({a} {an}, {b} {bn}).",
  gap_unit=("baba", "baba"), gap_share="{d} százalékpont",
  gap_tie="**{Kind}:** {a} és {b} osztozik az első helyen (mindkettő {an}).",
  shared_intro="A top 10 azon nevei, amelyek máshol is az első tízben vannak (azonos írásmóddal, a BabyNaming 16 listája közül):",
  shared="**{n}** ({kind}): {list}.",
  local="Egyetlen más ország első tízében sem szerepel: {list}.",
  local_none="A top 10 minden neve legalább egy másik ország első tízében is szerepel.",
  h_read="Hogyan olvassuk a számokat?",
  n_source="**Forrás.** {srclink}.",
  n_born="**A „{y}” a {y}-ben született babákat jelenti.** A helyezések a közzétevőtől származnak, ezért az azonos számú babával rendelkező nevek osztoznak a helyen.",
  n_ie="**A „{y}” az Írországban {y}-ben anyakönyvezett születéseket jelenti.** A helyezések a CSO-tól származnak, ezért az azonos számú babával rendelkező nevek osztoznak a helyen.",
  n_sep="**Minden írásmód külön számít.** Ugyanannak a névnek két írásmódja két külön sor a listán.",
  n_dk="**Az írásmódok összevonva szerepelnek.** A Danmarks Statistik egy sorba számolja ugyanannak a névnek az írásmódjait.",
  n_fr="**Kerekített számok.** Az INSEE a francia számokat 5-re kerekíti.",
  n_de="**Nem hivatalos lista.** Németországban nincs hivatalos országos lista. Ez a GfdS első 10 neve, az összes adott név arányában kifejezve, nem születésszámmal.",
  n_top="**Csak az első {n}.** A közzétevő nemenként az első {n} nevet adja meg, ezért a BabyNaming teljes listája is eddig tart.",
  n_it="**Egyelőre az első 77.** Az ISTAT névszolgáltatása a 2025-ös listát jelenleg nemenként a 77. névig adja vissza.",
  n_es="**2024 a legfrissebb év.** Spanyolország 2025-ös listája még nincs a BabyNamingben, ezért ez az oldal 2024-et mutat.",
  n_cmp="**Összehasonlítás.** A „máshol” a BabyNaming 16 listáját jelenti, amelyek 2025-re vonatkoznak, kivéve Spanyolországot (2024).",
  h_close="Listából egy név, együtt",
  close="A népszerűség csak egy szempont a sok közül. Van, aki olyan nevet szeretne, amilyen senki másnak nincs a bölcsődében, más a klasszikusokat szereti. A [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/hu/names) megmutatja, milyen gyakori egy név az egyes országokban, közvetlenül a közösen épített listátok mellett: mindketten kiválasztjátok a kedvenceiteket, swipeoltok egymás választásain, és a közös találatok egészen a dobogóig jutnak.",
  h_other="További országok", other_intro="Ugyanez a top 10, országonként:", overview="Mind a 16 ország egy oldalon: [a legnépszerűbb babanevek 2025-ben](/hu/journal/{o}/).",
  q_g="Mi volt a legnépszerűbb lánynév {loc} {y}-ben?", q_b="Mi volt a legnépszerűbb fiúnév {loc} {y}-ben?",
  a_1="{a} ({an}), utána {b} ({bn}) és {c} ({cn}) következik. Forrás: {src}.",
  an_count="{n} baba", an_share="a nevek {n}-a",
  q_src="Honnan származnak a számok?", a_src="Forrás: {src}. {note}",
  a_note="A {y}-ben született babákat számolják, a helyezések a közzétevőtől származnak.", a_note_ie="Az Írországban {y}-ben anyakönyvezett születéseket számolják, a helyezések a közzétevőtől származnak.",
  a_note_de="Németországban nincs hivatalos országos lista: ez a GfdS első 10 neve, az összes név arányában, nem születésszámmal.", a_note_es="Spanyolországnál 2024 a legfrissebb év a BabyNamingben.",
  q_full="Hol látható a teljes lista?", a_full="A [Petit Mokus BabyNamingben]({url}): az első {ng} lánynév és az első {nb} fiúnév {loc}, a hivatalos forrás linkjével.",
 ),
 "de": dict(
  title="Die beliebtesten Vornamen {loc} {y}: die Top 10 für Mädchen und Jungen",
  html=["Beliebteste Vornamen {loc} {y} | Petit Mokus", "Vornamen {y}: {name} | Petit Mokus"],
  desc="{g1} und {b1} waren {y} die beliebtesten Vornamen {loc}. Die Top 10 für Mädchen und Jungen, {measure}. Quelle: {src}.",
  desc_short="{g1} und {b1} waren {y} die beliebtesten Vornamen {loc}. Die Top 10 für Mädchen und Jungen, {measure}.",
  measure="mit der Zahl der Babys", measure_share="mit dem Anteil jedes Namens",
  tags=["Vornamen", "beliebteste Vornamen {y}", "Vornamen {name}", "Top 10 Vornamen", "Vornamenstatistik"],
  cta="BabyNaming öffnen",
  brief="**Kurz gesagt:** {Loc} war **{g1}** {y} der beliebteste Mädchenname ({g1n}) und **{b1}** der beliebteste Jungenname ({b1n}). Quelle: {srclink}. Unten stehen die Top 10 für Mädchen und für Jungen, der Abstand zwischen Platz 1 und Platz 2 und die Namen, die auch in den Top 10 der anderen Länder stehen, die wir verfolgen.",
  h_girls="Top 10 der Mädchennamen {loc}, {y}", h_boys="Top 10 der Jungennamen {loc}, {y}",
  th=("Platz", "Name", "Babys"), th_share="Anteil an den Vornamen",
  full="Vollständige Liste: [die Top {n} der {kind} {loc}]({url}) in Petit Mokus BabyNaming.",
  girls="Mädchennamen", boys="Jungennamen",
  h_stand="Was auffällt",
  gap="**{Kind}:** {d} zwischen Platz 1 und Platz 2 ({a} {an}, {b} {bn}).",
  gap_unit=("Baby", "Babys"), gap_share="{d} Prozentpunkte",
  gap_tie="**{Kind}:** {a} und {b} teilen sich Platz 1 (je {an}).",
  shared_intro="Namen aus diesen Top 10, die auch anderswo in den Top 10 stehen (gleiche Schreibweise, unter den 16 Listen in BabyNaming):",
  shared="**{n}** ({kind}): {list}.",
  local="In keinem anderen Land in den Top 10: {list}.",
  local_none="Jeder Name aus diesen Top 10 steht auch in den Top 10 mindestens eines anderen Landes.",
  h_read="So liest man diese Zahlen",
  n_source="**Quelle.** {srclink}.",
  n_born="**„{y}“ heißt: {y} geborene Babys.** Die Ränge stammen von der veröffentlichenden Stelle, Namen mit gleich vielen Babys teilen sich also einen Platz.",
  n_ie="**„{y}“ heißt: {y} in Irland registrierte Geburten.** Die Ränge stammen vom CSO, Namen mit gleich vielen Babys teilen sich also einen Platz.",
  n_sep="**Jede Schreibweise zählt einzeln.** Zwei Schreibweisen desselben Namens sind zwei Einträge in der Liste.",
  n_dk="**Schreibweisen werden zusammengezählt.** Danmarks Statistik fasst die Schreibweisen desselben Namens zu einem Eintrag zusammen.",
  n_fr="**Gerundete Zahlen.** INSEE rundet die französischen Zahlen auf das nächste Vielfache von 5.",
  n_de="**Keine amtliche Liste.** Deutschland hat keine amtliche bundesweite Liste. Dies sind die Top 10 der GfdS, angegeben als Anteil an allen vergebenen Vornamen, nicht als Geburtenzahl.",
  n_top="**Nur die Top {n}.** Die veröffentlichende Stelle nennt je Geschlecht die Top {n}, daher endet dort auch die vollständige Liste in BabyNaming.",
  n_it="**Vorerst Top 77.** Der Namensdienst des ISTAT liefert die Liste für 2025 derzeit nur bis zum 77. Namen je Geschlecht.",
  n_es="**2024 ist das neueste Jahr.** Spaniens Liste für 2025 ist noch nicht in BabyNaming, daher zeigt diese Seite 2024.",
  n_cmp="**Vergleiche.** „Anderswo“ meint die 16 Listen in BabyNaming, die für 2025 gelten, außer Spanien (2024).",
  h_close="Von der Liste zum Namen, gemeinsam",
  close="Beliebtheit ist nur ein Hinweis unter vielen. Manche Eltern wünschen sich einen Namen, den sonst niemand in der Kita trägt, andere lieben Klassiker. [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/de/names) zeigt, wie oft ein Name in jedem Land vergeben wird, direkt neben eurer gemeinsamen Liste: Jeder wählt seine Namen, ihr swipet durch die Vorschläge des anderen, und eure Treffer kommen bis aufs Siegertreppchen.",
  h_other="Weitere Länder", other_intro="Dieselben Top 10, Land für Land:", overview="Alle 16 Länder auf einer Seite: [die beliebtesten Vornamen 2025](/de/journal/{o}/).",
  q_g="Was war {y} der beliebteste Mädchenname {loc}?", q_b="Was war {y} der beliebteste Jungenname {loc}?",
  a_1="{a} ({an}), vor {b} ({bn}) und {c} ({cn}). Quelle: {src}.",
  an_count="{n} Babys", an_share="{n} der Vornamen",
  q_src="Woher stammen diese Zahlen?", a_src="Quelle: {src}. {note}",
  a_note="Gezählt werden {y} geborene Babys, die Ränge stammen von der veröffentlichenden Stelle.", a_note_ie="Gezählt werden {y} in Irland registrierte Geburten, die Ränge stammen von der veröffentlichenden Stelle.",
  a_note_de="Deutschland hat keine amtliche bundesweite Liste: Dies sind die Top 10 der GfdS, als Anteil an allen Vornamen, nicht als Geburtenzahl.", a_note_es="Für Spanien ist 2024 das neueste Jahr in BabyNaming.",
  q_full="Wo finde ich die vollständige Liste?", a_full="In [Petit Mokus BabyNaming]({url}): die Top {ng} der Mädchennamen und die Top {nb} der Jungennamen {loc}, mit Link zur amtlichen Quelle.",
 ),
 "it": dict(
  title="I nomi più diffusi {loc} nel {y}: i primi 10 femminili e maschili",
  html=["Nomi più diffusi {loc} nel {y} | Petit Mokus", "Nomi più diffusi {y}: {name} | Petit Mokus"],
  desc="{g1} e {b1} sono i nomi più diffusi {loc} nel {y}. I primi 10 nomi femminili e maschili, {measure}. Fonte: {src}.",
  desc_short="{g1} e {b1} sono i nomi più diffusi {loc} nel {y}. I primi 10 nomi femminili e maschili, {measure}.",
  measure="con il numero di nati", measure_share="con la quota di ciascun nome",
  tags=["nomi per bambini", "nomi più diffusi {y}", "nomi {name}", "classifica dei nomi", "statistiche dei nomi"],
  cta="Apri BabyNaming",
  brief="**In breve:** {loc}, nel {y} il nome femminile più diffuso è **{g1}** ({g1n}) e quello maschile **{b1}** ({b1n}). Fonte: {srclink}. Qui sotto trovate i primi 10 nomi femminili e maschili, il distacco tra il primo e il secondo posto e i nomi che sono tra i primi 10 anche negli altri Paesi che seguiamo.",
  h_girls="I primi 10 nomi femminili {loc}, {y}", h_boys="I primi 10 nomi maschili {loc}, {y}",
  th=("Posizione", "Nome", "Nati"), th_share="Quota dei nomi",
  full="Lista completa: [i primi {n} {kind} {loc}]({url}) su Petit Mokus BabyNaming.",
  girls="nomi femminili", boys="nomi maschili",
  h_stand="Che cosa si nota",
  gap="**{Kind}:** {d} tra il primo e il secondo posto ({a} {an}, {b} {bn}).",
  gap_unit=("nato", "nati"), gap_share="{d} punti percentuali",
  gap_tie="**{Kind}:** {a} e {b} condividono il primo posto ({an} ciascuno).",
  shared_intro="I nomi di questa top 10 che sono tra i primi 10 anche altrove (stessa grafia, tra le 16 liste di BabyNaming):",
  shared="**{n}** ({kind}): {list}.",
  local="Tra i primi 10 di nessun altro Paese: {list}.",
  local_none="Tutti i nomi di questa top 10 sono tra i primi 10 di almeno un altro Paese.",
  h_read="Come leggere questi numeri",
  n_source="**Fonte.** {srclink}.",
  n_born="**“{y}” significa bambini nati nel {y}.** Le posizioni sono quelle dell’ente: i nomi con lo stesso numero di nati condividono la posizione.",
  n_ie="**“{y}” significa nascite registrate in Irlanda nel {y}.** Le posizioni sono quelle del CSO: i nomi con lo stesso numero di nati condividono la posizione.",
  n_sep="**Ogni grafia è contata a parte.** Due grafie dello stesso nome sono due righe della lista.",
  n_dk="**Le grafie sono sommate.** Danmarks Statistik somma le grafie dello stesso nome in un’unica riga.",
  n_fr="**Dati arrotondati.** L’INSEE arrotonda i dati francesi al multiplo di 5 più vicino.",
  n_de="**Non è una lista ufficiale.** La Germania non ha una lista nazionale ufficiale. Questi sono i primi 10 della GfdS, espressi come quota di tutti i nomi dati e non come numero di nati.",
  n_top="**Solo i primi {n}.** L’ente pubblica i primi {n} per ciascun sesso, quindi anche la lista completa di BabyNaming si ferma lì.",
  n_it="**Per ora i primi 77.** Il servizio dell’ISTAT restituisce per ora la lista 2025 solo fino al 77º nome per ciascun sesso.",
  n_es="**Il 2024 è l’ultimo anno disponibile.** La lista spagnola del 2025 non è ancora su BabyNaming, quindi questa pagina mostra il 2024.",
  n_cmp="**Confronti.** “Altrove” indica le 16 liste di BabyNaming, che riguardano il 2025, tranne la Spagna (2024).",
  h_close="Da una lista a un nome, insieme",
  close="La popolarità è solo un indizio tra tanti. Alcuni genitori vogliono un nome che nessun altro avrà al nido, altri amano i classici. [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/it/names) mostra quanto è diffuso un nome in ogni Paese, proprio accanto alla lista che costruite insieme: ognuno sceglie i suoi nomi, fate swipe sulle scelte dell’altro e i nomi che piacciono a entrambi arrivano fino al podio finale.",
  h_other="Gli altri Paesi", other_intro="La stessa top 10, Paese per Paese:", overview="Tutti i 16 Paesi in una pagina: [i nomi più diffusi del 2025](/it/journal/{o}/).",
  q_g="Qual è il nome femminile più diffuso {loc} nel {y}?", q_b="Qual è il nome maschile più diffuso {loc} nel {y}?",
  a_1="{a} ({an}), davanti a {b} ({bn}) e {c} ({cn}). Fonte: {src}.",
  an_count="{n} nati", an_share="{n} dei nomi",
  q_src="Da dove vengono questi numeri?", a_src="Fonte: {src}. {note}",
  a_note="Contano i bambini nati nel {y} e le posizioni sono quelle dell’ente.", a_note_ie="Contano le nascite registrate in Irlanda nel {y} e le posizioni sono quelle dell’ente.",
  a_note_de="La Germania non ha una lista nazionale ufficiale: questi sono i primi 10 della GfdS, come quota di tutti i nomi e non come numero di nati.", a_note_es="Per la Spagna il 2024 è l’ultimo anno disponibile su BabyNaming.",
  q_full="Dove vedere la lista completa?", a_full="Su [Petit Mokus BabyNaming]({url}): i primi {ng} nomi femminili e i primi {nb} nomi maschili {loc}, con un link alla fonte ufficiale.",
 ),
 "es": dict(
  title="Los nombres de bebé más populares {loc} en {y}: los 10 primeros de niña y de niño",
  html=["Nombres más populares {loc} en {y} | Petit Mokus", "Nombres más populares {y}: {name} | Petit Mokus"],
  desc="{g1} y {b1} son los nombres de bebé más populares {loc} en {y}. Los 10 primeros de niña y de niño, {measure}. Fuente: {src}.",
  desc_short="{g1} y {b1} son los nombres de bebé más populares {loc} en {y}. Los 10 primeros de niña y de niño, {measure}.",
  measure="con el número de bebés", measure_share="con la cuota de cada nombre",
  tags=["nombres de bebé", "nombres más populares {y}", "nombres {name}", "ranking de nombres", "estadísticas de nombres"],
  cta="Abrir BabyNaming",
  brief="**En resumen:** {loc}, el nombre de niña más popular de {y} es **{g1}** ({g1n}) y el de niño, **{b1}** ({b1n}). Fuente: {srclink}. Abajo están los 10 primeros de niña y de niño, la distancia entre el primer y el segundo puesto y los nombres que también están entre los 10 primeros de los demás países que seguimos.",
  h_girls="Los 10 nombres de niña más populares {loc}, {y}", h_boys="Los 10 nombres de niño más populares {loc}, {y}",
  th=("Puesto", "Nombre", "Bebés"), th_share="Cuota de nombres",
  full="Lista completa: [los {n} primeros {kind} {loc}]({url}) en Petit Mokus BabyNaming.",
  girls="nombres de niña", boys="nombres de niño",
  h_stand="Lo que llama la atención",
  gap="**{Kind}:** {d} entre el primer y el segundo puesto ({a} {an}, {b} {bn}).",
  gap_unit=("bebé", "bebés"), gap_share="{d} puntos porcentuales",
  gap_tie="**{Kind}:** {a} y {b} comparten el primer puesto ({an} cada uno).",
  shared_intro="Los nombres de este top 10 que también están entre los 10 primeros en otros países (misma grafía, entre las 16 listas de BabyNaming):",
  shared="**{n}** ({kind}): {list}.",
  local="Entre los 10 primeros de ningún otro país: {list}.",
  local_none="Todos los nombres de este top 10 están también entre los 10 primeros de al menos otro país.",
  h_read="Cómo leer estas cifras",
  n_source="**Fuente.** {srclink}.",
  n_born="**«{y}» significa bebés nacidos en {y}.** Las posiciones son las del organismo: los nombres con el mismo número de bebés comparten puesto.",
  n_ie="**«{y}» significa nacimientos registrados en Irlanda en {y}.** Las posiciones son las del CSO: los nombres con el mismo número de bebés comparten puesto.",
  n_sep="**Cada grafía se cuenta por separado.** Dos grafías de un mismo nombre son dos líneas de la lista.",
  n_dk="**Las grafías se suman.** Danmarks Statistik suma las grafías de un mismo nombre en una sola línea.",
  n_fr="**Cifras redondeadas.** El INSEE redondea las cifras francesas al múltiplo de 5 más cercano.",
  n_de="**No es una lista oficial.** Alemania no tiene lista nacional oficial. Estos son los 10 primeros de la GfdS, expresados como cuota de todos los nombres puestos y no como número de nacimientos.",
  n_top="**Solo los {n} primeros.** El organismo publica los {n} primeros de cada sexo, así que la lista completa de BabyNaming termina ahí.",
  n_it="**Por ahora, los 77 primeros.** El servicio del ISTAT solo devuelve por ahora la lista de 2025 hasta el nombre 77 de cada sexo.",
  n_es="**2024 es el último año disponible.** La lista española de 2025 aún no está en BabyNaming, así que esta página muestra 2024.",
  n_cmp="**Comparaciones.** «En otros países» se refiere a las 16 listas de BabyNaming, que son de 2025, salvo España (2024).",
  h_close="De una lista a un nombre, en pareja",
  close="La popularidad es solo una pista entre muchas. Hay padres que quieren un nombre que nadie más lleve en la guardería y otros que adoran los clásicos. [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/es/names) muestra lo frecuente que es un nombre en cada país, justo al lado de la lista que construís juntos: cada uno elige sus nombres, hacéis swipe sobre las propuestas del otro y vuestras coincidencias llegan hasta el podio final.",
  h_other="Otros países", other_intro="El mismo top 10, país por país:", overview="Los 16 países en una sola página: [los nombres de bebé más populares de 2025](/es/journal/{o}/).",
  q_g="¿Cuál es el nombre de niña más popular {loc} en {y}?", q_b="¿Cuál es el nombre de niño más popular {loc} en {y}?",
  a_1="{a} ({an}), por delante de {b} ({bn}) y {c} ({cn}). Fuente: {src}.",
  an_count="{n} bebés", an_share="{n} de los nombres",
  q_src="¿De dónde salen estas cifras?", a_src="Fuente: {src}. {note}",
  a_note="Cuentan los bebés nacidos en {y} y las posiciones son las del organismo.", a_note_ie="Cuentan los nacimientos registrados en Irlanda en {y} y las posiciones son las del organismo.",
  a_note_de="Alemania no tiene lista nacional oficial: estos son los 10 primeros de la GfdS, como cuota de todos los nombres y no como número de nacimientos.", a_note_es="Para España, 2024 es el último año disponible en BabyNaming.",
  q_full="¿Dónde se ve la lista completa?", a_full="En [Petit Mokus BabyNaming]({url}): los {ng} primeros nombres de niña y los {nb} primeros nombres de niño {loc}, con un enlace a la fuente oficial.",
 ),
 "pt": dict(
  title="Os nomes de bebé mais populares {loc} em {y}: os 10 primeiros de menina e de menino",
  html=["Nomes mais populares {loc} em {y} | Petit Mokus", "Nomes mais populares {y}: {name} | Petit Mokus"],
  desc="{g1} e {b1} são os nomes de bebé mais populares {loc} em {y}. Os 10 primeiros de menina e de menino, {measure}. Fonte: {src}.",
  desc_short="{g1} e {b1} são os nomes de bebé mais populares {loc} em {y}. Os 10 primeiros de menina e de menino, {measure}.",
  measure="com o número de bebés", measure_share="com a quota de cada nome",
  tags=["nomes de bebé", "nomes mais populares {y}", "nomes {name}", "ranking de nomes", "estatísticas de nomes"],
  cta="Abrir o BabyNaming",
  brief="**Em resumo:** {loc}, o nome de menina mais popular de {y} é **{g1}** ({g1n}) e o de menino é **{b1}** ({b1n}). Fonte: {srclink}. Abaixo estão os 10 primeiros de menina e de menino, a distância entre o primeiro e o segundo lugar e os nomes que também estão entre os 10 primeiros dos outros países que seguimos.",
  h_girls="Os 10 nomes de menina mais populares {loc}, {y}", h_boys="Os 10 nomes de menino mais populares {loc}, {y}",
  th=("Posição", "Nome", "Bebés"), th_share="Quota de nomes",
  full="Lista completa: [os {n} primeiros {kind} {loc}]({url}) no Petit Mokus BabyNaming.",
  girls="nomes de menina", boys="nomes de menino",
  h_stand="O que se destaca",
  gap="**{Kind}:** {d} entre o primeiro e o segundo lugar ({a} {an}, {b} {bn}).",
  gap_unit=("bebé", "bebés"), gap_share="{d} pontos percentuais",
  gap_tie="**{Kind}:** {a} e {b} partilham o primeiro lugar ({an} cada).",
  shared_intro="Os nomes deste top 10 que também estão entre os 10 primeiros noutros países (mesma grafia, entre as 16 listas do BabyNaming):",
  shared="**{n}** ({kind}): {list}.",
  local="Entre os 10 primeiros de nenhum outro país: {list}.",
  local_none="Todos os nomes deste top 10 estão também entre os 10 primeiros de pelo menos outro país.",
  h_read="Como ler estes números",
  n_source="**Fonte.** {srclink}.",
  n_born="**“{y}” quer dizer bebés nascidos em {y}.** As posições são as do organismo: nomes com o mesmo número de bebés partilham a posição.",
  n_ie="**“{y}” quer dizer nascimentos registados na Irlanda em {y}.** As posições são as do CSO: nomes com o mesmo número de bebés partilham a posição.",
  n_sep="**Cada grafia é contada à parte.** Duas grafias do mesmo nome são duas linhas da lista.",
  n_dk="**As grafias são somadas.** O Danmarks Statistik soma as grafias do mesmo nome numa só linha.",
  n_fr="**Valores arredondados.** O INSEE arredonda os números franceses ao múltiplo de 5 mais próximo.",
  n_de="**Não é uma lista oficial.** A Alemanha não tem lista nacional oficial. Estes são os 10 primeiros da GfdS, expressos como quota de todos os nomes dados e não como número de nascimentos.",
  n_top="**Só os {n} primeiros.** O organismo publica os {n} primeiros de cada sexo, por isso a lista completa do BabyNaming termina aí.",
  n_it="**Por agora, os 77 primeiros.** O serviço do ISTAT devolve por agora a lista de 2025 apenas até ao 77.º nome de cada sexo.",
  n_es="**2024 é o último ano disponível.** A lista espanhola de 2025 ainda não está no BabyNaming, por isso esta página mostra 2024.",
  n_cmp="**Comparações.** “Noutros países” refere-se às 16 listas do BabyNaming, que são de 2025, exceto Espanha (2024).",
  h_close="De uma lista a um nome, a dois",
  close="A popularidade é só uma pista entre muitas. Há pais que querem um nome que mais ninguém tenha na creche, outros adoram os clássicos. O [Petit Mokus BabyNaming](https://babynaming.petitmokus.com/pt/names) mostra quão frequente é um nome em cada país, mesmo ao lado da lista que constroem juntos: cada um escolhe os seus nomes, fazem swipe nas escolhas do outro e os nomes de que ambos gostam seguem até ao pódio final.",
  h_other="Outros países", other_intro="O mesmo top 10, país a país:", overview="Os 16 países numa só página: [os nomes de bebé mais populares de 2025](/pt/journal/{o}/).",
  q_g="Qual é o nome de menina mais popular {loc} em {y}?", q_b="Qual é o nome de menino mais popular {loc} em {y}?",
  a_1="{a} ({an}), à frente de {b} ({bn}) e {c} ({cn}). Fonte: {src}.",
  an_count="{n} bebés", an_share="{n} dos nomes",
  q_src="De onde vêm estes números?", a_src="Fonte: {src}. {note}",
  a_note="Contam os bebés nascidos em {y} e as posições são as do organismo.", a_note_ie="Contam os nascimentos registados na Irlanda em {y} e as posições são as do organismo.",
  a_note_de="A Alemanha não tem lista nacional oficial: estes são os 10 primeiros da GfdS, como quota de todos os nomes e não como número de nascimentos.", a_note_es="Para Espanha, 2024 é o último ano disponível no BabyNaming.",
  q_full="Onde ver a lista completa?", a_full="No [Petit Mokus BabyNaming]({url}): os {ng} primeiros nomes de menina e os {nb} primeiros nomes de menino {loc}, com uma ligação à fonte oficial.",
 ),
}

SEP_COUNTRIES = {"se", "ie", "gb"}
EN_SRC = {"at": "Statistik Austria", "be": "Statbel", "cz": "the Czech Statistical Office (ČSÚ)", "dk": "Danmarks Statistik", "gb": "the Office for National Statistics (ONS)", "fr": "INSEE", "de": "the Gesellschaft für deutsche Sprache (GfdS)", "hu": "Hungary's Ministry of Interior (Belügyminisztérium)", "is": "Registers Iceland (Þjóðskrá)", "ie": "the Central Statistics Office (CSO)", "it": "ISTAT", "nl": "the Sociale Verzekeringsbank (SVB)", "si": "the Statistical Office of Slovenia (SURS)", "es": "the Instituto Nacional de Estadística (INE)", "se": "the Swedish Tax Agency (Skatteverket)", "us": "the Social Security Administration (SSA)"}
UNOFFICIAL = {"en": ("the official source", "the source"), "fr": ("la source officielle", "la source"), "hu": ("a hivatalos forrás", "a forrás"), "de": ("zur amtlichen Quelle", "zur Quelle"), "it": ("alla fonte ufficiale", "alla fonte"), "es": ("la fuente oficial", "la fuente"), "pt": ("à fonte oficial", "à fonte")}


def num(n, lang):
    s = str(n)
    if lang == "en":
        return f"{n:,}"
    if lang in ("de", "it"):
        return f"{n:,}".replace(",", ".")
    if lang == "es" and len(s) <= 4:
        return s
    return f"{n:,}".replace(",", NB)


def share(v, lang):  # v like "1.48"
    return f"{v}%" if lang == "en" else v.replace(".", ",") + NB + "%"


def src_name(c, lang):
    s = DATA[c]["girls"]["source"]
    if lang != "en":
        s = re.sub(r" \((Ministry of Interior|Swedish Tax Agency|Registers Iceland)\)", "", s)
    return s


def cap(s):
    return s[0].upper() + s[1:]


def top(c, sex):
    """Rows with a published rank of 10 or better: (rank, name, raw value)."""
    d = DATA[c][sex]
    names = d["names"]
    out = []
    for i, row in enumerate(d["rows"]):
        if int(row[0]) > 10:
            break
        out.append((int(row[0]), names[i], row[2]))
    return out


def is_share(c):
    return "%" in DATA[c]["girls"]["rows"][0][2]


def val(raw, lang):
    if "%" in raw:
        return share(raw.split("%")[0], lang)
    return num(int(raw.replace(",", "")), lang)


def slug(lang, c):
    return SLUG[lang].format(c=C[lang][c][2], y=DATA[c]["girls"]["year"])


def yaml(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


TOP = {c: {s: top(c, s) for s in ("girls", "boys")} for c in ORDER}


def elsewhere(c, sex, name):
    return [o for o in ORDER if o != c and any(n == name for _, n, _ in TOP[o][sex])]


def build(lang, c):
    t = T[lang]
    name, loc, _ = C[lang][c]
    y = DATA[c]["girls"]["year"]
    g, b = TOP[c]["girls"], TOP[c]["boys"]
    shr = is_share(c)
    src = src_name(c, lang)
    srclink = f"[{src}]({DATA[c]['girls']['sourceUrl']})"
    measure = t["measure_share"] if shr else t["measure"]

    def an(raw):
        return (t["an_share"] if shr else t["an_count"]).format(n=val(raw, lang))

    en = EN_SRC[c]
    the, rest = ("the ", en[4:]) if en.startswith("the ") else ("", en)
    srcphrase = f"{the}[{rest}]({DATA[c]['girls']['sourceUrl']})"
    base = dict(loc=loc, Loc=cap(loc), name=name, y=y, g1=g[0][1], b1=b[0][1], measure=measure, src=src, srclink=srclink, srcphrase=srcphrase)

    def bn(raw):
        k = "bn_share" if shr else "bn_count"
        return t[k].format(n=val(raw, lang)) if k in t else an(raw)
    title = t["title"].format(**base)
    html = next((h.format(**base) for h in t["html"] if len(h.format(**base)) <= 68), None)
    assert html, (lang, c)
    desc = t["desc"].format(**base)
    if len(desc) > 165:
        desc = t["desc_short"].format(**base)
    assert len(desc) <= 170, (lang, c, len(desc))
    brief = t["brief"].format(g1n=bn(g[0][2]), b1n=bn(b[0][2]), **base)
    if lang in ("fr", "it", "es", "pt"):
        brief = brief.replace(":** " + loc, ":** " + cap(loc), 1)

    def table(rows):
        h3 = t["th_share"] if shr else t["th"][2]
        out = [f"| {t['th'][0]} | {t['th'][1]} | {h3} |", "| --- | --- | --- |"]
        out += [f"| {r} | {n} | {val(v, lang)} |" for r, n, v in rows]
        return "\n".join(out)

    def full(sex):
        d = DATA[c][sex]
        return t["full"].format(n=d["n"], kind=t[sex], loc=loc, url=f"https://babynaming.petitmokus.com/{lang}/top-names/{c}/{sex}")

    def gap(sex, rows):
        (r1, a, av), (r2, bn, bv) = rows[0], rows[1]
        kind = cap(t[sex]) if lang != "hu" else cap({"girls": "lánynevek", "boys": "fiúnevek"}[sex])
        if r1 == r2 or av == bv:
            return t["gap_tie"].format(Kind=kind, a=a, b=bn, an=val(av, lang))
        if shr:
            diff = round(float(av.split("%")[0]) - float(bv.split("%")[0]), 2)
            ds = f"{diff:.2f}"
            d = t["gap_share"].format(d=ds if lang == "en" else ds.replace(".", ","))
        else:
            diff = int(av.replace(",", "")) - int(bv.replace(",", ""))
            d = f"{num(diff, lang)} {t['gap_unit'][0 if diff == 1 else 1]}"
        return t["gap"].format(Kind=kind, d=d, a=a, an=val(av, lang), b=bn, bn=val(bv, lang))

    kinds = {"girls": {"en": "girls", "fr": "filles", "hu": "lány", "de": "Mädchen", "it": "femminile", "es": "niña", "pt": "menina"}[lang],
             "boys": {"en": "boys", "fr": "garçons", "hu": "fiú", "de": "Jungen", "it": "maschile", "es": "niño", "pt": "menino"}[lang]}
    shared, local = [], []
    for sex, rows in (("girls", g), ("boys", b)):
        seen = set()
        ranked = []
        for _, n, _ in rows:
            if n in seen:
                continue
            seen.add(n)
            e = elsewhere(c, sex, n)
            if e:
                ranked.append((len(e), n, e))
            else:
                local.append(n)
        ranked.sort(key=lambda x: -x[0])
        for _, n, e in ranked[:3]:
            shared.append("- " + t["shared"].format(n=n, kind=kinds[sex], list=", ".join(cap(C[lang][o][0]) if lang != "en" else C[lang][o][0] for o in e)))
    stand = ["- " + gap("girls", g), "- " + gap("boys", b)]
    local_line = t["local"].format(list=", ".join(local)) if local else t["local_none"]

    notes = [t["n_source"].format(srclink=srclink)]
    if c == "de":
        notes.append(t["n_de"])
    else:
        notes.append((t["n_ie"] if c == "ie" else t["n_born"]).format(y=y))
    if c in SEP_COUNTRIES:
        notes.append(t["n_sep"])
    if c == "dk":
        notes.append(t["n_dk"])
    if c == "fr":
        notes.append(t["n_fr"])
    if c == "is":
        notes.append(t["n_top"].format(n=10))
    if c == "dk":
        notes.append(t["n_top"].format(n=50))
    if c == "it":
        notes.append(t["n_it"])
    if c == "es":
        notes.append(t["n_es"])
    notes.append(t["n_cmp"])

    others = " · ".join(f"[{cap(C[lang][o][0]) if lang != 'en' else cap(C[lang][o][0]).replace('The ', 'The ')}](/{lang}/journal/{slug(lang, o)}/)" for o in ORDER if o != c)

    def a1(rows):
        return t["a_1"].format(a=rows[0][1], an=an(rows[0][2]), b=rows[1][1], bn=val(rows[1][2], lang), c=rows[2][1], cn=val(rows[2][2], lang), src=src)

    note = t["a_note_de"] if c == "de" else (t["a_note_ie"] if c == "ie" else t["a_note"]).format(y=y)
    if c == "es":
        note += " " + t["a_note_es"]
    faq = [
        (t["q_g"].format(**base), a1(g)),
        (t["q_b"].format(**base), a1(b)),
        (t["q_src"], t["a_src"].format(src=src, srcplain=en, note=note)),
        (t["q_full"], t["a_full"].format(url=f"https://babynaming.petitmokus.com/{lang}/top-names/{c}/girls", ng=DATA[c]["girls"]["n"], nb=DATA[c]["boys"]["n"], loc=loc)),
    ]
    if c == "de":
        faq[3] = (faq[3][0], faq[3][1].replace(*UNOFFICIAL[lang]))
        assert UNOFFICIAL[lang][0] not in faq[3][1]
    alt = t["desc_short"].format(**base).split(". ")[0] + "."
    key = slug("en", c)
    fm = ["---", f"title: {yaml(title)}", f"htmlTitle: {yaml(html)}", f"description: {yaml(desc)}", f"publishedAt: {PUBLISHED}", "author: Petit Mokus", "category: guides",
          "tags: [" + ", ".join(yaml(x.format(y=y, name=cap(name) if lang != 'en' else name.replace('the ', ''))) for x in t["tags"]) + "]",
          "draft: false", f"locale: {lang}", "heroImage:", f"  src: /journal/names/{slug(lang, c)}.png", f"  alt: {yaml(alt)}", "relatedProduct: babynaming", f"translationKey: {key}", f"cta: {yaml(t['cta'])}", "faq:"]
    for q, a in faq:
        fm += [f"  - q: {yaml(q)}", f"    a: {yaml(a)}"]
    fm.append("---")
    body = [brief, "", f"## {t['h_girls'].format(**base)}", "", table(g), "", full("girls"), "", f"## {t['h_boys'].format(**base)}", "", table(b), "", full("boys"), "",
            f"## {t['h_stand']}", "", *stand, "", *([t["shared_intro"], "", *shared, ""] if shared else []), local_line, "",
            f"## {t['h_read']}", "", *("- " + n for n in notes), "",
            f"## {t['h_close']}", "", t["close"], "",
            f"## {t['h_other']}", "", t["other_intro"] + " " + others, "", t["overview"].format(o=OVERVIEW[lang]), ""]
    return slug(lang, c), "\n".join(fm) + "\n\n" + "\n".join(body)


def main():
    n = 0
    for lang in LANGS:
        for c in ORDER:
            s, text = build(lang, c)
            open(f"{OUT}/{s}.md", "w", encoding="utf-8").write(text)
            n += 1
    print("wrote", n)


if __name__ == "__main__":
    main()
