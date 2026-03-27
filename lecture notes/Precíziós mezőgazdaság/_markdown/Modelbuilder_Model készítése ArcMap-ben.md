# Model készítése ArcMap-ben

> Source: `Modelbuilder\Model készítése ArcMap-ben.pdf`

---

<!-- Page 1 -->
Model készítése ArcMap-ben
ModelBuilder - linear


<!-- Page 2 -->
Feladat
Készítsünk egy olyan modelt, amely egy bizonyos területen belül 
(investigation area) meghatározza a szélerőművek telepítésére 
alkalmatlan helyeket.
A telepítésnél a következő tényezőket kell figyelembe venni.
A szélerőművek:
legalább 500m távolságra legyenek a településektől (villages.shp),
legalább 500m távolságra a magasfeszültségű vezetékektől 
(power_supply_lines.shp),
legalább 200m távolságra az alacsonyfeszültségű vezetékektől 
(power_supply_lines.shp),
a természetvédelmi területeken kívül helyezkedjenek el (nature_reserve.shp).


<!-- Page 3 -->
Cél
A szélerőművek telepítési 
szabályai idővel változhatnak.
Emiatt célszerű olyan model
elkészítése, amellyel a 
távolságok dinamikusan 
módosíthatóak a térképen.
Mindez hagyományosan, papír 
alapon nem kivitelezhető.


<!-- Page 4 -->
Cél
A szélerőművek telepítési 
szabályai idővel változhatnak.
Emiatt célszerű olyan model
elkészítése, amellyel a 
távolságok dinamikusan 
módosíthatóak a térképen.
Mindez hagyományosan, papír 
alapon nem kivitelezhető.


<!-- Page 5 -->
Megoldás
1. Az ArcCatalog segítségével 
behívjuk a ToC-ba a villages.shp, 
powe_supply_line.shp és a 
Nature_reserv.shp fájlokat 
(Drag&Drop).
2. File - Save as… 
model_builder.mxd
3. ArcMap segítségével 
megnyitjuk a
ToolBox-ot
ModelBuilder-t


<!-- Page 6 -->
4.
A ToolBox-ban új 
tools-t hozunk létre: JK 
ArcToolbox-ra/Add 
ToolBox.
Mivel még nem létezik 
ez az új tools, előtte 
NewToolBox ikonra 
kattintva létre hozzuk 
azt,
majd hozzáadjuk az 
ArcToolBox listába.
Most már ebben 
készítjük a saját 
modellünket: 
JK/New/Model.


<!-- Page 7 -->
4.
A ToolBox-ban új 
tools-t hozunk létre: JK 
ArcToolbox-ra/Add 
ToolBox.
Mivel még nem létezik 
ez az új tools, előtte 
NewToolBox ikonra 
kattintva létre hozzuk 
azt,
majd hozzáadjuk az 
ArcToolBox listába.
Most már ebben 
készítjük a saját 
modellünket: 
JK/New/Model.


<!-- Page 8 -->
5.
A létrehozott modellt a JK/Edit paranccsal szerkeszthetjük, amely megnyit 
egy szerkesztő ablakot.
A szerkesztő ablakban egy úgynevezett folyamatábrát hozhatunk létre.
A modellhez szükséges műveleteket a Toolbox parancsok közül húzhatjuk 
be (Drag&Drop).
Minden művelet rendelkezik legalább egy bemenettel és egy kimenettel.
Bemenet lehet egy shape fájl vagy akár egy másik művelet kimenete is.
A bemeneteket és a műveleteket az Add connection paranccsal 
kapcsolhatjuk egymáshoz (vezérlő gombsor). 


<!-- Page 9 -->
5.
A létrehozott modellt a JK/Edit paranccsal szerkeszthetjük, amely megnyit 
egy szerkesztő ablakot.
A szerkesztő ablakban egy úgynevezett folyamatábrát hozhatunk létre.
A modellhez szükséges műveleteket a Toolbox parancsok közül húzhatjuk 
be (Drag&Drop).
Minden művelet rendelkezik legalább egy bemenettel és egy kimenettel.
Bemenet lehet egy shape fájl vagy akár egy másik művelet kimenete is.
A bemeneteket és a műveleteket az Add connection paranccsal 
kapcsolhatjuk egymáshoz (vezérlő gombsor). 


<!-- Page 10 -->
6.
A Connect ikon 
segítségével relációba 
hozhatóak a táblák és 
a műveletek
(Add Connection).
7. 
Dupla kattintással 
szerkeszthetővé válik 
a művelet.


<!-- Page 11 -->
Feladat
Készítsünk egy olyan modelt, amely egy bizonyos területen belül 
(investigation area) meghatározza a szélerőművek telepítésére 
alkalmatlan helyeket.
A telepítésnél a következő tényezőket kell figyelembe venni. A 
szélerőművek:
legalább 500m távolságra legyenek a településektől (villages.shp),
legalább 500m távolságra a magasfeszültségű vezetékektől 
(power_supply_lines.shp),
legalább 200m távolságra az alacsonyfeszültségű vezetékektől 
(power_supply_lines.shp),
a természetvédelmi területeken kívül helyezkedjenek el (nature_reserve.shp).


<!-- Page 12 -->
1.
SQL exp.: "Typ" = 'high-voltage power line’
2.
SQL exp.: "Typ" = 'low-voltage power line'


<!-- Page 13 -->
8.
A következő lépésben 
húzzuk be az 
ArcToolbox/Analysis
Tools/Proximity-ből
háromszor a Buffer
parancsot (a két 
Select-t művelet 
kimenete és a 
village.shp mellé).
Ezt követően kössük 
össze ezekkel (majd 
Auto Layout).


<!-- Page 14 -->
9.
Most már az 
alkalmatlan területek 
különálló kimenetekben 
rendelkezésre állnak, 
ezeket egyesíteni 
szükséges.
Ezt az 
ArcToolbox/Analysis
Tools/Overlay-ben az 
Union paranccsal 
tehetjük meg. Ezt 
követően kössük össze 
ezekkel (majd Auto
Layout).
Az output layert
nevezzük el 
alkalmatlan_union-nak.


<!-- Page 17 -->
Az alkalmatlan területek kijelölésre kerültek, viszont vizuálisan ennél letisztultabb 
térképre van szükségünk. !!!


<!-- Page 18 -->
10. 
Ezért a következő lépésben egy a térkép méretével megegyező méretű poligonból 
(bounding_box.shp) kimetszük az alkalmatlan_union.shp-t, így egy egységes poligont kapunk.
Az ArcToolbox/Analysis Tools/Extract-ból húzzuk be a Clip művelet az utolsó Union művelet mellé.
Ezen felül a „bounding_box.shp”-t is húzzuk be, a képen látható helyre.


<!-- Page 19 -->
11.
A Clip művelet kimentét nevezzük át „alkalmatlan_kesz.shp”-re.
Elméletileg az alkalmatlan terület meghatározásával kész vagyunk, viszont a 
dinamikus módosítás feltételét még nem teljesítettük.
Nem említve a műveletek során képződő átmeneti fájlokat, ezek törlését 
célszerű lenne automatikusan megoldani.


<!-- Page 20 -->
12.
Az ArcToolbox/Data Managent Tools/General-ból a Delete művelet alkalmas az 
átmeneti fájlok automatikus törlésére.
Átmeneti fájl minden részeredmény (itt 6 db, a zöld ellipszisek).


<!-- Page 21 -->
13.
A Delete művelet beállításaiban szükséges a törlés idejét megadni, célszerű ezt az 
„alkalmatlan_kesz.shp” fájl elkészüléshez állítani.
Ezt pedig a Delete műveletre JK/Properties/Preconditions menüpont alatt tehetjük 
meg, ott pedig az „alkalmatlan_kesz.shp”-t pipáljuk be.
Ezeket a beállításokat minden egyes Delete műveletnél végre kell hajtani. Az 
előfeltétel egy pontozott vonal jelzi, ami a Delete művelethez csatlakozik.


<!-- Page 22 -->
A következő lépésben a Buffer művelethez egy változót adunk, amit a JK/Make
Variable/From Parameter/Distance paranccsal tehetünk meg.
A parancs hatására megjelenik egy változó ami a Buffer művelethez kapcsolódik.
Minden Buffer művelethez adjunk változót. Nevezzük át őket egyenként.
14.


<!-- Page 23 -->
15.
A változóinkat paraméterré kell állítanunk: JK a változóra és „Model Parameter”.
Tegyük paraméterré a Clip művelet kimenetét is. A paraméter állapotot „P” betű 
jelzi a változó jobb felső sarkánál. 


<!-- Page 24 -->
16.
Ha eddig nem is tettük, most mindenképp mentsünk.


<!-- Page 25 -->
17.
JK/Open… párbeszédablakban állíthatóak a paraméterek és a mértékegységek, 
valamint a céltérkép neve, helye is módosítható.


<!-- Page 26 -->
18.
Ha magát a modelt szeretnék látni és szerkeszteni: JK/Edit…


<!-- Page 27 -->
19.
Hívjuk be a topo
rasztert,
majd állítsunk az 
alkalmatlan_kesz.shp
áttetszőségén: 
JK/Porperties…/
Display – Transparent


<!-- Page 28 -->
Hasonló feladatok:
Biomassza erőmű telepítése
Hulladékelhelyező telep létesítése
Víztisztító-üzem telepítése


<!-- Page 29 -->
Köszönöm a figyelmet!
Dinamikusan állítható, lineáris modelt
hoztunk létre.
