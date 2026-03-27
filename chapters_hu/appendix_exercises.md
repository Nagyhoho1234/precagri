# A függelék: Gyakorlati feladatok

Ez a függelék húsz gyakorlati feladatot tartalmaz, amelyek közül egy-egy a könyv minden fejezetéhez kapcsolódik. A feladatok a asztali GIS-elemzéstől és a statisztikai értelmezéstől a terepi adatgyűjtési protokollokon át a gazdasági megvalósíthatósági értékelésekig terjednek. Céljuk, hogy megerősítsék a főszövegben tárgyalt fogalmak megértését, és gyakorlati tapasztalatot adjanak a hallgatóknak azokkal az eszközökkel, adatokkal és munkafolyamatokkal kapcsolatban, amelyekre a modern precíziós mezőgazdaság épül.

Minden feladat meghatározza a célt, a szükséges eszközöket és adatokat, a lépésről lépésre követhető útmutatót, valamint az elvárt beadandókat. Számos feladat szabadon hozzáférhető szoftvereket használ (QGIS, R, Python, Google Earth Engine) és az nyílt adatforrásokat, amelyeket a C függelék sorol fel. Ahol a szöveg zárt forráskódú vagy kereskedelmi eszközökre hivatkozik, ott open-source alternatívákat is megjelöl.

## 1. gyakorlat: A precíziós mezőgazdaság indokoltságának feltérképezése

**Fejezethivatkozás:** 1. fejezet — Miért van szükség precíziós mezőgazdaságra?

**Cél:** A táblán belüli terméshozam-variabilitás számszerűsítése annak bemutatására, hogy az egységes kezelés nem optimális.

**Szükséges eszközök/adatok:**
- QGIS (ingyenes, nyílt forráskódú)
- Minta hozamadat-állomány (CSV szélességi és hosszúsági koordinátákkal, valamint hozamértékekkel — a kurzusplatformon elérhető, vagy más nyilvános kutatási vagy oktatási adatforrásból szerezhető be)
- Táblázatkezelő szoftver (Excel, LibreOffice Calc)

**Lépésről lépésre követhető útmutató:**
1. Importálja a hozamtérképezési CSV-fájlt a QGIS-be tagolt szövegrétegként, és a pontgeometria létrehozásához használja a hosszúsági és szélességi koordinátákat tartalmazó oszlopokat.
2. Jelenítse meg a pontokat osztályozott színskálával a hozamot tartalmazó oszlop alapján. Sorolja az adatokat öt kvantilis osztályba.
3. Számítsa ki a hozamoszlop alapvető leíró statisztikáit (átlag, szórás, variációs együttható, minimum, maximum) a mezőkalkulátor segítségével, vagy az adatok táblázatkezelőbe exportálásával.
4. Készítsen hisztogramot a hozamértékekről táblázatkezelőben, illetve R- vagy Python-környezetben.
5. Írjon egy egyoldalas összefoglalót (300--500 szó), amely értelmezi a térbeli mintázatot. Hol helyezkednek el a magas és alacsony hozamú zónák? Mi magyarázhatja a mintázatot? Mekkora termés- és árbevétel-kiesést okoz az, ha a teljes táblára a táblaszintű átlaghoz optimalizált egységes kijuttatási dózist alkalmaznak?

**Elvárt beadandók:**
- Stílusozott hozamponttérkép PDF- vagy képfájlformátumban exportálva.
- A leíró statisztikákat tartalmazó táblázat.
- A hozameloszlás hisztogramja.
- Írásos értelmezés (egy oldal).

---

## 2. gyakorlat: A táji változékonyság jellemzése

**Fejezethivatkozás:** 2. fejezet — A mezőgazdasági táj

**Cél:** Olyan topográfiai attribútumok levezetése egy digitális domborzatmodell (DEM) alapján, amelyek befolyásolják a táblán belüli változékonyságot.

**Szükséges eszközök/adatok:**
- QGIS SAGA vagy GRASS GIS feldolgozószolgáltatóval
- Mezőgazdasági területet lefedő DEM-részlet (pl. EU-DEM a Copernicusból, SRTM az USGS-től, vagy Magyarországon a FÖMI DDM-5)
- táblahatárt tartalmazó poligon (rajzoljon sajátot, vagy használjon MePAR-parcellát)

**Lépésről lépésre követhető útmutató:**
1. Töltse be a DEM-et a QGIS-be. Vágja a tábla határvonalára a Raster > Extraction > Clip Raster by Mask Layer eszközzel.
2. Számítsa ki a lejtőt (fokban) a SAGA > Terrain Analysis > Slope eszközzel.
3. Számítsa ki a kitettséget ugyanebben az eszköztárban.
4. Számítsa ki a Topographic Wetness Index (TWI) értékeit a SAGA > Terrain Analysis > SAGA Wetness Index eszközzel.
5. Készítsen négypaneles térképi elrendezést, amely egymás mellett mutatja a a domborzatmagasságot, a lejtőt, a kitettséget és a TWI-t, mindegyiket a tábla határvonalára vágva.
6. Azonosítsa azokat a zónákat, ahol valószínű a vízfelhalmozódás (magas TWI), valamint az erózióra hajlamos zónákat (meredek lejtő). Lássa el a térképet magyarázó jelölésekkel.

**Elvárt beadandók:**
- Egy négypaneles térképi elrendezés (PDF vagy képformátum).
- Rövid írásos elemzés (300 szó), amely összekapcsolja a topográfiai attribútumokat a várható agronómiai változékonysággal.

---

## 3. gyakorlat: A gazdaság adatleltárának összeállítása

**Fejezethivatkozás:** 3. fejezet — Az adatrevolúció a mezőgazdaságban

**Cél:** A valós vagy hipotetikus gazdaságban rendelkezésre álló összes adatforrás leltárba vétele, valamint térbeli, időbeli és tematikus felbontásuk értékelése.

**Szükséges eszközök/adatok:**
- Táblázatkezelő szoftver
- Hozzáférés egy valós gazdaság adataihoz (ha rendelkezésre áll), vagy a kurzusplatformon megadott hipotetikus gazdaságleírás használata

**Lépésről lépésre követhető útmutató:**
1. Sorolja fel a gazdaságban elérhető valamennyi adatforrást (pl. hozammonitor, talajminták, meteorológiai állomás, műholdképi előfizetések, talaj elektromos vezetőképességi térképeiei, kijuttatási térképek, drónrepülések, szemlereportok).
2. Minden adatforrás esetében rögzítse a következőket: adattípus (raster/vector/tabular), térbeli felbontás vagy mintavételi sűrűség, időbeli gyakoriság, fájlformátum, tárolási hely és becsült éves adatmennyiség.
3. Sorolja be az egyes forrásokat a 3. fejezet valamelyik kategóriájába: remote sensing, proximal sensing, manuális megfigyelés, gép által generált vagy külső/harmadik féltől származó adat.
4. Azonosítsa a hiányosságokat: mely agronómiai szempontból fontos változókat (pl. talaj szerves széntartalma, kártevőnyomás, mikroklíma) nem mérik jelenleg?
5. Tegyen javaslatot az adatinfrastruktúra három bővítési lehetőségére, a várható költség–haszon arány szerint rangsorolva, rövid indoklással.

**Elvárt beadandók:**
- Egy kitöltött adatleltár-táblázat.
- Egy egyoldalas hiányelemzés és ajánlási feljegyzés.

---

## 4. gyakorlat: Műholdkép-beszerzés és NDVI-számítás

**Fejezethivatkozás:** 4. fejezet — Műholdas és légi távérzékelés

**Cél:** Sentinel-2 műholdkép letöltése, NDVI kiszámítása és az eredmény értelmezése egy mezőgazdasági táblára.

**Szükséges eszközök/adatok:**
- Copernicus Browser (https://browser.dataspace.copernicus.eu/) vagy Google Earth Engine
- QGIS a Semi-Automatic Classification Plugin (SCP) bővítménnyel vagy SNAP (ESA)
- Egy tábla határvonalát tartalmazó poligon

**Lépésről lépésre:**
1. Nyissa meg a Copernicus Browser felületét. Keressen Sentinel-2 Level-2A (atmoszférikusan korrigált) felvételt a vizsgált területre a vegetációs időszakban. Válasszon olyan képet, amelynek felhőborítottsága 10% alatti.
2. Töltse le a B04 (Red) és B08 (NIR) sávokat 10 m térbeli felbontással.
3. Töltse be mindkét sávot a QGIS-be. A Raster Calculator segítségével számítsa ki az NDVI-t: (B08 − B04) / (B08 + B04).
4. Vágja ki az NDVI-rasztert a tábla határvonalára.
5. Alkalmazzon zöldtől barnáig terjedő színskálát (például RdYlGn). Osztályozza öt egyenlő intervallumú osztályba.
6. Helyezze rá a tábla határvonalát. Adjon hozzá északi nyilat, méretarányvonalat és jelmagyarázatot. Exportálja a térképet.
7. Ismételje meg az 1--6. lépést egy második időpontra is (például a vegetációs időszak elején és végén), majd hasonlítsa össze a két NDVI-térképet.

**Elvárt beadandók:**
- Két NDVI-térkép (korai és késői szezon), képként vagy PDF formátumban exportálva.
- Egy 300 szavas értelmezés, amely összehasonlítja a két időpontot, és azonosítja a problémás területeket (alacsony NDVI, váratlan mintázatok).

---

## 5. gyakorlat: A növényi stressz spektrális elemzése

**Fejezethivatkozás:** 5. fejezet — Hiperspektrális és multispektrális képalkotás

**Cél:** Több vegetációs index kiszámítása és összehasonlítása multispektrális felvételből a növényállapot különböző dimenzióinak értékelésére.

**Szükséges eszközök/adatok:**
- Egy Sentinel-2 Level-2A felvétel (mind a 13 sávval) vagy egy minta hiperspektrális adathalmaz
- QGIS vagy SNAP
- Táblázatkezelő vagy R/Python az ábrázoláshoz

**Lépésről lépésre követhető útmutató:**
1. Töltse be a Sentinel-2 felvételt a QGIS vagy SNAP szoftverbe.
2. Számítsa ki a következő indexeket a raszterkalkulátor vagy a Band Maths segítségével:
   - NDVI = (B08 − B04) / (B08 + B04) — általános vegetációs vitalitás.
   - NDRE = (B08 − B05) / (B08 + B05) — klorofill-/nitrogénállapot (Red Edge).
   - NDMI = (B08 − B11) / (B08 + B11) — nedvességstressz.
   - EVI = 2.5 × (B08 − B04) / (B08 + 6 × B04 − 7.5 × B02 + 1) — továbbfejlesztett vegetációs index.
3. Vágja ki mind a négy indexrasztert a táblahatár mentén.
4. Vegyen 20–30 véletlenszerű mintapontot a táblán belül. Nyerje ki mind a négy index értékét minden pontban.
5. Készítsen szórásdiagram-mátrixot (NDVI vs. NDRE, NDVI vs. NDMI, NDRE vs. NDMI stb.) R-ben, Pythonban vagy táblázatkezelőben.
6. Azonosítsa azokat a pontokat, ahol az indexek eltérő képet mutatnak (pl. magas NDVI, de alacsony NDMI, ami erőteljes, de vízstresszes vegetációra utal). Jelölje ezeket a térképen.

**Elvárt beadandók:**
- Négy indextérkép (indexenként egy), egyetlen elrendezésben.
- Egy szórásdiagram-mátrix.
- Egy 400 szavas értelmezés arról, hogy az egyes indexek mit tárnak fel, és hol térnek el egymástól.

---

## 6. gyakorlat: Proximális szenzoradatok értelmezése

**Fejezethivatkozás:** 6. fejezet — Proximális és táblán belüli szenzorok

**Cél:** Mobil talajszenzorral gyűjtött látszólagos elektromos vezetőképességű (ECa) adathalmaz feldolgozása és térképezése.

**Szükséges eszközök/adatok:**
- QGIS
- Minta ECa adathalmaz (CSV koordinátákkal, sekély ECa- és mély ECa-értékekkel — a kurzusplatformon elérhető vagy szimulált)
- Opcionálisan: R vagy Python gstat vagy scikit-learn csomaggal interpolációhoz

**Lépésről lépésre:**
1. Importáld az ECa CSV-fájlt a QGIS-be pontszerű rétegként.
2. Tisztítsd meg az adatokat: távolítsd el azokat a pontokat, ahol az ECa-érték 0 alatti vagy egy fizikailag nem valószínű küszöbérték feletti (például > 150 mS/m nem szikes talajok esetén). Távolítsd el a duplikált koordinátákat.
3. Jelenítsd meg a sekély ECa- és a mély ECa-adatokat két külön osztályozott ponttérképként.
4. Interpoláld mindkét réteget folytonos raszterré Inverse Distance Weighting (IDW) módszerrel QGIS-ben (Processing > Interpolation > IDW), vagy ordinary kriging módszerrel R-ben.
5. Hasonlítsd össze a sekély és a mély ECa-térképeket. Hol mutatnak egyezést? Hol térnek el? Milyen talajtulajdonságok magyarázhatják a mintázatokat (pl. agyagtartalom, nedvesség, sótartalom)?
6. Illessz rá egy talajtípus-határtérképet (ha rendelkezésre áll), és értékeld, mennyire igazodnak az ECa-mintázatok a térképezett talajegységekhez.

**Elvárt beadandók:**
- Két interpolált ECa-térkép (sekély és mély) egyetlen elrendezésben.
- Egy 400 szavas értelmezés, amely az ECa-mintázatokat valószínű talajtulajdonságokhoz kapcsolja.

---

## 7. gyakorlat: GNSS-adatminőség értékelése

**Fejezethivatkozás:** 7. fejezet — Helymeghatározás és navigáció

**Cél:** A GNSS-vevő helymeghatározási pontosságának értékelése különböző korrekciós módok és környezeti feltételek mellett.

**Szükséges eszközök/adatok:**
- Olyan GNSS-vevő, amely képes a nyers pozícióadatok naplózására (akár egy okostelefon is megfelelő GPS-naplózó alkalmazással, például GPSTest vagy Geo++ RINEX Logger)
- QGIS
- Egy ismert referencia-pont (például geodéziai alappont, vagy egy épület sarka, amely nagy felbontású felvételen jól azonosítható)

**Lépésről lépésre követhető útmutató:**
1. Álljon a referencia-ponton, és 5 percen keresztül naplózza a pozíciókat 1 Hz mintavételi frekvenciával (azaz gyűjtsön körülbelül 300 pozíciót). Ha lehetséges, ismételje meg a mérést különböző korrekciós módokkal is (standalone, SBAS/EGNOS, RTK, ha rendelkezésre áll).
2. Exportálja a naplózott pozíciókat CSV-formátumban (latitude, longitude, altitude, fix type, HDOP).
3. Importálja az adatokat QGIS-be. Vetítse át őket egy helyi vetületi CRS-be (például Magyarországon EOV/EPSG:23700, vagy UTM).
4. Számítsa ki az egyes naplózott pontok eltérését az ismert referencia-koordinátáktól. Határozza meg az átlagos hibát, a szórást, a CEP50-et (50%-os valószínűségű körkörös hiba) és a CEP95-öt.
5. Készítsen szórásdiagramot a referencia-pont körüli pozíciókról. A pontokat színezze fix type vagy HDOP alapján.
6. Ha több korrekciós módot is vizsgált, hasonlítsa össze azok pontossági statisztikáit egy táblázatban.

**Elvárt beadandók:**
- A naplózott pozíciók szórásdiagramja a referencia-pont körül.
- A pontossági statisztikákat összefoglaló táblázat korrekciós módonként.
- Egy 300 szavas értelmezés arról, hogyan befolyásolja a korrekciós mód és a HDOP a helymeghatározási pontosságot, és ez mit jelent a precíziós mezőgazdasági alkalmazások szempontjából (például automata kormányzás, talajmintavétel, táblahatár-térképezés).

---

## 8. gyakorlat: Talajmintavételi terv és geostatisztikai elemzés

**Fejezethivatkozás:** 8. fejezet — A talaj térbeli változékonyságának megértése

**Cél:** Talajmintavételi séma tervezése, szemivariogram-elemzés elvégzése és krigeléssel előállított tápanyagtérkép készítése.

**Szükséges eszközök/adatok:**
- QGIS
- R a gstat és sp (vagy sf és stars) csomagokkal, illetve Python scikit-gstat és scikit-learn csomagokkal
- Talajtápanyag-adatállomány (például foszfor- vagy káliumértékek ismert koordinátákhoz rendelve — a kurzusplatformon biztosítva vagy nyilvános talajfelmérésből)
- Táblahatárt leíró polygon

**Lépésről lépésre követhető útmutató:**
1. Töltse be a táblahatárt a QGIS-be. Hozzon létre rácsalapú mintavételi tervet 50 m-es osztásközzel a Vector > Research Tools > Regular Points eszközzel. Ezután készítsen egy második tervet rétegzett véletlen mintavétellel (a rétegek meghatározásához használjon menedzsmentzóna- vagy ECa-térképet). Vizuálisan hasonlítsa össze a két tervet.
2. Importálja a meglévő talajtápanyag-adatállományt. Ábrázolja a mintapontokat a QGIS-ben, a tápanyag-koncentráció szerinti jelkulccsal.
3. R-ben (vagy Pythonban) illesszen empirikus szemivariogramot a tápanyagadatokra. Határozza meg a nugget-, sill- és range-értéket. Illesszen elméleti modellt (szférikus, exponenciális vagy Gauss-féle).
4. Végezzen ordinary kriging eljárást folytonos becsült felület és kriging variance (bizonytalansági) felület előállításához.
5. Exportálja mindkét felületet GeoTIFF formátumba. Töltse be őket a QGIS-be, és jelenítse meg megfelelő színskálákkal.
6. Határoljon le menedzsmentzónákat úgy, hogy a krigeléssel előállított felületet három osztályba sorolja (alacsony, közepes, magas tápanyag-ellátottság).

**Elvárt beadandók:**
- A rácsalapú és a rétegzett véletlen mintavételi tervek összehasonlító térképe.
- Szemivariogram-ábra az illesztett modellel és a jelölt paraméterekkel.
- Krigeléssel előállított tápanyagtérkép és kriging variance térkép.
- A krigeléssel előállított felületből származtatott menedzsmentzóna-térkép.
- Egy 500 szavas beszámoló, amely tárgyalja a tápanyag térbeli szerkezetét, a kriging becslés minőségét, valamint azt, hogyan lehet a menedzsmentzónákat változó dózisú műtrágyázás irányítására felhasználni.

---

## 9. gyakorlat: Öntözésütemezés a vízmérleg-módszerrel

**Fejezethivatkozás:** 9. fejezet — Vízgazdálkodás és öntözés

**Cél:** Egyszerű napi talajvízmérleg-modell felépítése annak meghatározására, hogy mikor és milyen mennyiségű öntözést kell kijuttatni.

**Szükséges eszközök/adatok:**
- Táblázatkezelő szoftver (Excel vagy LibreOffice Calc) vagy R/Python
- Napi időjárási adatok egy tenyészidőszakra (hőmérséklet, csapadék, referencia ET vagy annak számításához szükséges adatok — Magyarországra az OMSZ-tól, globálisan a NASA POWER adatbázisból)
- Növényi együttható (Kc) görbe egy választott kultúrához (az értékek megtalálhatók a FAO Irrigation and Drainage Paper 56 kiadványban, amely ingyenesen elérhető online)
- A talaj víztartó képességét jellemző paraméterek (szántóföldi vízkapacitás, hervadáspont, gyökérzóna-mélység — becsülje meg talajtextúra alapján pedotranszfer-függvénnyel vagy táblázat segítségével)

**Lépésről lépésre:**
1. Hozzon létre egy napi bontású táblázatot a következő oszlopokkal: Dátum, Tmax, Tmin, Csapadék, ET0 (referencia evapotranszspiráció), Kc, ETc (= ET0 × Kc), Effektív csapadék, Talaj víztartalma, Öntözés.
2. Számítsa ki az ET0 értékét a Hargreaves-egyenlettel (vagy használjon előre számított értékeket a NASA POWER adatbázisból).
3. Az 1. napon a talaj víztartalmát állítsa be szántóföldi vízkapacitásra.
4. Minden következő napra: új talajvízkészlet = előző napi vízkészlet + effektív csapadék − ETc. Ha a talaj víztartalma a menedzsment által megengedett vízhiány (MAD, jellemzően a rendelkezésre álló víz 50%-a) alá csökken, indítson öntözési eseményt, amely visszatölti a talajt szántóföldi vízkapacitásig.
5. Ábrázolja a talaj víztartalmát a teljes szezon során, vízszintes vonalakkal jelölve a szántóföldi vízkapacitást, a MAD küszöbértékét és a hervadáspontot. Jelölje az öntözési eseményeket is.
6. Készítsen összegzést: az öntözési események teljes száma, az összes kijuttatott öntözővíz-mélység (mm), az összes ETc, valamint az öntözési hatékonyság (ETc / az összes kijuttatott víz, beleértve a csapadékot is).

**Elvárt beadandók:**
- Egy kitöltött napi vízmérleg-táblázat.
- A talaj víztartalmának idősoros grafikonja, megjelölt öntözési eseményekkel.
- Egy összefoglaló táblázat a szezonális vízfelhasználási statisztikákról.
- Egy 300 szavas értelmezés: ésszerű volt-e az öntözés ütemezése? Hogyan változna szárazabb vagy csapadékosabb évben?

---

## 10. gyakorlat: Változó dózisú műtrágya-kijuttatási térkép

**Fejezethivatkozás:** 10. fejezet — Tápanyag-gazdálkodás

**Cél:** Változó dózisú nitrogén-kijuttatási előírástérkép készítése terméscél-alapú megközelítéssel és talajvizsgálati adatok felhasználásával.

**Szükséges eszközök/adatok:**
- QGIS
- Menedzsmentzóna-térkép (a 8. gyakorlatból vagy megadott állomány)
- Talajvizsgálati eredmények zónánként (nitrogén vagy nitrát-N)
- Terméscél az adott növénykultúrához (pl. 8 t/ha őszi búza)
- Nitrogénajánlási algoritmus (pl. tömegmérleg-alapú megközelítés: N_rate = (Yield_goal × N_uptake_per_ton − Soil_N_supply − Other_credits) / Fertilizer_efficiency)

**Lépésről lépésre:**
1. Töltse be a menedzsmentzóna-térképet a QGIS-be.
2. Kapcsolja a talajvizsgálati eredményeket a zónapoligonokhoz a zónaazonosító alapján.
3. Az attribútumtáblában hozzon létre egy új oszlopot, majd számítsa ki az ajánlott N-dózist minden zónára a tömegmérleg-képlet alapján. Használjon reális paraméterértékeket (pl. N-felvétel = 25 kg N tonnánként búzaszemtermésre, műtrágya-hasznosulás = 0,7).
4. Jelenítse meg a zónákat az ajánlott N-dózis alapján szekvenciális színskálával (világos = alacsony dózis, sötét = magas dózis).
5. Számítsa ki a teljes műtrágyaköltséget a következő esetekre: (a) egységes, táblaszintű átlagdózis és (b) változó dózisú kijuttatási előírás. Határozza meg a költségkülönbséget és a környezeti N-többlet különbségét is.
6. Exportálja az előírástérképet VRT-vezérlővel kompatibilis formátumban (pl. shapefile RATE oszloppal, vagy szükség esetén ISOXML task file formátumban).

**Elvárt eredmények:**
- Változó dózisú N-kijuttatási előírástérkép (PDF/kép).
- Összehasonlító táblázat: egységes vs. változó dózisú kijuttatás esetén az összes kijuttatott N, a költség és a becsült többlet.
- Egy 300 szavas ismertetés a változó dózisú megközelítés agronómiai és környezeti előnyeiről.

---

## 11. gyakorlat: VRT-alkalmazás szimulálása

**Fejezethivatkozás:** 11. fejezet — Variable Rate Technology

**Cél:** Változó dózisú vetési művelet szimulálása, valamint annak értékelése, hogy a tényleges kijuttatási térkép mennyire egyezik az előírási térképpel.

**Szükséges eszközök/adatok:**
- QGIS
- Előírási térkép (shapefile célvetési dózisokkal zónánként — a 10. gyakorlatból, vetésre adaptálva, vagy biztosított állomány)
- Szimulált tényleges kijuttatási térkép (CSV vagy shapefile, amely azt mutatja, amit a vetőgép ténylegesen kijuttatott — a kurzusplatformon elérhető, vagy az előírási adatokhoz adott véletlen zajjal előállítható)

**Lépésről lépésre:**
1. Töltse be az előírási térképet és a tényleges kijuttatási térképet a QGIS-be.
2. Ha a tényleges kijuttatási adatok pontszerűek, interpolálja őket raszterré IDW használatával.
3. A Raster Calculator segítségével számítsa ki az eltérési térképet: tényleges kijuttatás mínusz előírás.
4. Sorolja be az eltérési térképet a következő kategóriákba: alulkijuttatás (< −10%), tűréshatáron belül (−10% és +10% között), túlkijuttatás (> +10%).
5. Számítsa ki a táblaterület százalékos arányát minden kategóriában.
6. Azonosítsa a hiba térbeli mintázatait: a vezérlő túllövi-e a célértéket a zónahatárokon? Késik-e az átmenet során, amikor magas dózisról alacsony dózisra vált?

**Elvárt eredmények:**
- Egymás melletti térképi megjelenítés az előírt és a tényleges kijuttatási dózisokról.
- Eltérési térkép alul-/tűréshatáron belüli-/túlkijuttatási kategóriákba sorolva.
- Összefoglaló táblázat az egyes kategóriák területi százalékos arányával.
- 300 szavas elemzés a VRT-vezérlő teljesítményéről és a fejlesztési lehetőségekről (pl. a lookahead distance növelése, nagyobb felbontású zónák alkalmazása).

---

## 12. gyakorlat: Növényi stressz kimutatása drónfelvételekből

**Fejezethivatkozás:** 12. fejezet — Növényállapot-monitoring és növényvédelem

**Cél:** Nagy felbontású drónfelvételek alapján azonosítani és térképezni a növényi stressz zónáit, majd helyspecifikus kezelési tervet javasolni.

**Szükséges eszközök/adatok:**
- QGIS
- Multispektrális drón-orthomosaic (GeoTIFF, legalább Red, Green, Blue, NIR sávokkal — elérhető a kurzusplatformon vagy az OpenDroneMap mintadatasetjeiből)
- Táblahatár-polygon

**Lépésről lépésre:**
1. Töltse be az orthomosaic állományt a QGIS-be. Vizsgálja meg vizuálisan valódi színes (RGB) és hamisszínes (NIR-R-G) kompozitokban.
2. Számítsa ki az NDVI-t, és ha Red Edge sáv is rendelkezésre áll, az NDRE-t is.
3. Végezzen nem felügyelt osztályozást (K-Means clustering, 4--5 osztállyal) az NDVI rasteren a Semi-Automatic Classification Plugin vagy a Processing toolbox segítségével.
4. Értelmezze az osztályokat: melyek képviselik valószínűleg az egészséges növényállományt, az enyhe stresszt, a súlyos stresszt, a csupasz talajt és a nem növényi elemeket (pl. keréknyomok, fordulósávok)?
5. Alakítsa polygonná a „súlyos stressz” osztályt. Ez a polygon jelöli azt a zónát, amely célzott helyszíni felderítést vagy helyspecifikus növényvédőszer-kijuttatást kapna.
6. Számítsa ki a stresszzóna területét a teljes táblaterület százalékában. Becsülje meg a növényvédőszer-megtakarítást a teljes felületre kiterjedő kijuttatáshoz képest.

**Elvárt beadandók:**
- Drónfelvételekből származtatott NDVI-térkép.
- Jelmagyarázattal ellátott osztályozott stressztérkép.
- A kezelési zónát lehatároló polygon.
- Egy 400 szavas jelentés, amely tartalmazza a növényvédőszer-megtakarítás becslését és az ajánlott felderítési/kezelési tervet.

---

## 13. gyakorlat: Terméstérképek tisztítása és többéves elemzése

**Fejezet hivatkozás:** 13. fejezet — Termésmonitorozás és térképezés

**Cél:** Nyers termésmonitor-adatállomány tisztítása, a gyakori hibák azonosítása és eltávolítása, valamint többéves termésstabilitási elemzés elvégzése.

**Szükséges eszközök/adatok:**
- QGIS
- R vagy Python (tidyverse/pandas és sf/geopandas csomagokkal)
- Ugyanarra a táblára vonatkozó nyers termésmonitor-adatállományok legalább 3 évből (a kurzusplatformon biztosítva, vagy nyilvános forrásokból, például az Iowa Soybean Association On-Farm Network adatbázisából)

**Lépésről lépésre követhető útmutató:**
1. Importálja az 1. év nyers termésadatait a QGIS-be. Vizuálisan azonosítsa a nyilvánvaló hibákat: a táblaszéleken elhelyezkedő pontokat (kombájnvágóasztal-késleltetés), a nulla vagy irreálisan magas termésértékű pontokat, valamint a tábla belépési/kilépési pontjai közelében megjelenő pontcsoportokat.
2. R-ben vagy Pythonban alkalmazzon szisztematikus tisztítási protokollt:
   a. Távolítsa el azokat a pontokat, ahol a termés = 0, vagy a termés > (átlag + 3 × SD).
   b. Távolítsa el azokat a pontokat, ahol a szemnedvesség egy életszerű tartományon kívül esik.
   c. Távolítsa el azokat a pontokat, amelyek a táblahatártól számított pufferen belül helyezkednek el (pl. 15 m) (a vágóasztal be- és kikapcsolásából származó műtermékek).
   d. Távolítsa el azokat a pontokat, ahol a sebesség < 1 km/h, vagy a sebesség > (átlag + 2 × SD).
   e. Alkalmazzon lokális térbeli kiugróérték-szűrőt (pl. jelölje meg azokat a pontokat, amelyek termésértéke több mint 2 SD-vel eltér a 8 legközelebbi szomszéd átlagától).
3. Ismételje meg a folyamatot minden rendelkezésre álló évre. Interpolálja az egyes tisztított adatállományokat közös raszterrácsra (pl. 10 m felbontással) IDW vagy kriging módszerrel.
4. Számítson többéves átlagtermés-rasztert és variációs együttható (CV) rasztert.
5. Sorolja a táblát négy kvadránsba: (1) magas átlag / alacsony CV (következetesen produktív), (2) magas átlag / magas CV (változékony, de gyakran produktív), (3) alacsony átlag / alacsony CV (következetesen gyenge), (4) alacsony átlag / magas CV (instabil és gyenge).

**Elvárt beadandók:**
- Egy évre vonatkozó összehasonlítás a nyers és a tisztított terméstérkép között.
- Többéves átlagtermés-térkép és CV-térkép.
- Négykvadránsos stabilitási osztályozási térkép.
- 500 szavas jelentés, amely értelmezi a stabilitási zónákat, és mindegyikhez kezelési stratégiákat javasol.

---

## 14. gyakorlat: Egyszerű adatfolyam felépítése

**Fejezethivatkozás:** 14. fejezet — Adatfolyamok és adatkezelés

**Cél:** A gazdasági szenzoradatok betöltésének, tisztításának és tárolásának automatizálása egy szkriptelt adatfolyammal.

**Szükséges eszközök/adatok:**
- Python 3 `pandas`, `geopandas` és `sqlalchemy` csomagokkal (vagy ezek R megfelelője)
- Minta szenzoradat-fájlok (hozamtérkép-monitor kimenetét, talajszenzor-naplókat és meteorológiai állomás rekordokat tartalmazó CSV-k — a kurzusplatformon elérhetők)
- SQLite vagy DuckDB (könnyűsúlyú, szerver nélkül használható megoldás)

**Lépésről lépésre követhető útmutató:**
1. Hozza létre a projekt mappastruktúráját: `raw/`, `cleaned/`, `database/`, `scripts/`.
2. Írjon egy Python szkriptet (`ingest.py`), amely:
   a. Beolvassa az összes CSV-fájlt a `raw/` mappából.
   b. Egységesíti az oszlopneveket (kisbetűk, aláhúzásjelek, következetes mértékegységek).
   c. A dátumokat ISO 8601 formátumra alakítja.
   d. A koordinátákat közös CRS-be vetíti át (például WGS84 / EPSG:4326 vagy EOV / EPSG:23700).
   e. Alapvető minőségi szűréseket alkalmaz (null értékek és tartományon kívüli értékek eltávolítása).
   f. A tisztított adatokat GeoParquet vagy CSV formátumban a `cleaned/` mappába írja.
   g. A rekordokat megfelelő táblákba illeszti be egy SQLite adatbázisba (adattípusonként egy táblába).
3. Futtassa az adatfolyamot a mintaadatokon.
4. Ellenőrizze az eredményeket az adatbázis lekérdezésével (például `SELECT COUNT(*), AVG(yield) FROM yield_data WHERE year = 2024`).
5. Készítsen egy metaadat-naplót (a szkript automatikusan generálja), amely rögzíti a következőket: bemeneti fájl, nyers rekordok száma, tisztítás utáni rekordok száma, időbélyeg.

**Elvárt beadandók:**
- Az `ingest.py` szkript (jól kommentálva).
- Egy feltöltött SQLite adatbázis.
- Egy metaadat-napló.
- Egy 300 szavas reflexió az adatszabványosítás kihívásairól, valamint arról, mi változna üzemi léptékben, több tucat adatforrás esetén.

---

## 15. gyakorlat: Növénykultúra-osztályozó tanítása gépi tanulással

**Fejezethivatkozás:** 15. fejezet — Mesterséges intelligencia és gépi tanulás a mezőgazdaságban

**Cél:** Felügyelt osztályozási modell tanítása, amely műholdfelvételek alapján megkülönbözteti a növénykultúrák típusait.

**Szükséges eszközök/adatok:**
- Python scikit-learn, rasterio (vagy rioxarray), geopandas és matplotlib csomagokkal
- Egy mezőgazdasági tájat lefedő, több sávos Sentinel-2 felvétel
- Tanítópoligonok legalább 3 növénykultúra-típushoz (pl. búza, kukorica, napraforgó) — digitalizálja QGIS-ben vizuális interpretáció alapján, vagy használja a MePAR (Hungarian LPIS) növénykultúra-bejelentési réteget, ha elérhető

**Lépésről lépésre követhető útmutató:**
1. Töltse be a Sentinel-2 felvételt és a tanítópoligonokat Python környezetbe.
2. Nyerje ki az összes sáv pixelértékeit minden tanítópoligonon belül. Minden pixelhez rendelje hozzá a megfelelő növénykultúra-típust címkeként.
3. Ossza fel az adathalmazt 70% tanító- és 30% tesztállományra (a növénykultúra-típus szerinti rétegzéssel).
4. Tanítson egy Random Forest osztályozót (n_estimators = 200) a tanítóállományon.
5. Értékelje a modellt a tesztállományon: számítsa ki a konfúziós mátrixot, az összpontosságot és az osztályonkénti F1-mutatókat.
6. Alkalmazza a betanított modellt a teljes felvételre, és készítsen osztályozott növénykultúra-térképet.
7. Jelenítse meg a térképet kategorikus színsémával.
8. Kísérlet: tanítsa újra a modellt kevesebb sávval (pl. csak RGB), majd hasonlítsa össze a pontosságot. Mekkora hozzájárulást adnak a NIR és Red Edge sávok?

**Elvárt eredmények:**
- Konfúziós mátrix és pontossági jelentés.
- Osztályozott növénykultúra-térkép (kép vagy GeoTIFF).
- Összehasonlító táblázat: pontosság az összes sáv használatával vs. csak RGB esetén.
- Egy 400 szavas értékelés a modell teljesítményéről, a valószínű hibaforrásokról és az osztályozó fejlesztési lehetőségeiről (több tanítóadat, időbeli jellemzők stb.).

---

## 16. gyakorlat: Egy döntéstámogatási forgatókönyv értékelése

**Fejezet-hivatkozás:** 16. fejezet — Döntéstámogató rendszerek

**Cél:** Egy egyszerű döntéstámogatási keretrendszer alkalmazása annak értékelésére, hogy szükséges-e fungicidet kijuttatni szenzoradatok, időjárás-előrejelzések és gazdasági küszöbértékek alapján.

**Szükséges eszközök/adatok:**
- Táblázatkezelő szoftver vagy R/Python
- Forgatókönyv-adatok (megadva): a kultúra fenológiai állapota, közelmúltbeli időjárás (hőmérséklet, páratartalom, levélnedvesség időtartama), NDVI-anomália a legutóbbi műholdas áthaladásból, a fungicid hektáronkénti költsége, a várható termésveszteség, ha a betegséget nem kezelik, valamint a termény piaci ára

**Lépésről lépésre követhető útmutató:**
1. Tekintse át a forgatókönyv leírását és a bemeneti adatokat.
2. Készítsen döntési fát (papíron vagy egy folyamatábra-készítő eszközben) a következő csomópontokkal:
   - A kultúra fogékony fenológiai állapotban van? (Igen → folytatás; Nem → ne permetezzen.)
   - Az időjárási feltételek kedveztek a fertőzésnek? (Levélnedvesség > 6 óra és 15--25 °C közötti hőmérséklet legalább 3 egymást követő napon?) (Igen → folytatás; Nem → monitorozás.)
   - Az NDVI-anomáliatérkép lokalizált stresszt mutat? (Igen → fontolja meg a célzott permetezést; Nem → fontolja meg a teljes táblás kezelést vagy a kihagyást.)
   - A várható gazdasági haszon (elkerült termésveszteség × ár) nagyobb, mint a permetezés költsége? (Igen → permetezzen; Nem → vállalja a kockázatot.)
3. Alkalmazza a döntési fát három különböző (megadott) forgatókönyvre, és rögzítse mindegyikhez a javasolt beavatkozást.
4. Végezzen érzékenységvizsgálatot: milyen terményárnál fordul át a döntés a „permetezzen” állapotból a „ne permetezzen” állapotba?
5. Vitassa meg ennek az egyszerűsített keretrendszernek a korlátait egy kereskedelmi DSS-hez viszonyítva.

**Elvárt beadandók:**
- Egy döntésifa-diagram.
- Egy táblázat, amely forgatókönyvenként bemutatja a javasolt beavatkozásokat.
- Egy fedezeti terményár-számítás.
- Egy 400 szavas kritikai értékelés a döntési keretrendszerről.

---

## 17. gyakorlat: A precíziós mezőgazdaság bevezetésének költség-haszon elemzése

**Fejezethivatkozás:** 17. fejezet — A precíziós mezőgazdaság ökonómiája

**Cél:** Ötéves költség-haszon elemzés készítése egy hipotetikus gazdaság számára, amely a változó dózisú műtrágyakijuttatási technológia bevezetését fontolgatja.

**Szükséges eszközök/adatok:**
- Táblázatkezelő szoftver
- Költségadatok (megadott vagy becsült): VRT-kompatibilis műtrágyaszóró korszerűsítésének költsége, éves prescription map szolgáltatási díj, többlet talajmintavételi költségek, RTK-előfizetés, GPS-vevő
- Haszonadatok: várható műtrágyamegtakarítás (5--15%), várható terméshozam-növekedés az optimalizált tápanyagellátásból (2--8%), csökkenő környezetvédelmi megfelelési kockázat (minőségi értékelés)

**Lépésről lépésre követhető útmutató:**
1. Határozza meg a gazdaság forgatókönyvét: növénykultúra, terület (pl. 200 ha őszi búza), jelenlegi egységes N-dózis, jelenlegi terméshozam, műtrágyaár, terményár.
2. Készítsen ötéves cash flow táblázatot, amely külön sorokban tartalmazza az egyes költségtételeket (beruházás, éves működési költségek) és haszontételeket (műtrágyamegtakarítás, terméshozam-többlet, esetleges támogatás vagy karbonkredit).
3. Számítsa ki a nettó jelenértéket (NPV) 5%-os diszkontrátával.
4. Számítsa ki a megtérülési időt (azt az évet, amikor a kumulált nettó haszon először meghaladja a kumulált költségeket).
5. Végezzen érzékenységvizsgálatot: külön-külön változtassa a műtrágyaárat (±30%), a terményárat (±30%) és a terméshozam-választ (±50%). Az eredményeket tornado diagram vagy táblázat formájában mutassa be.
6. Minőségileg értékelje a nem pénzbeli előnyöket (környezeti hatások, adatfelhalmozás, megfelelőség).

**Elvárt beadandók:**
- Egy ötéves cash flow táblázat.
- NPV és megtérülési idő.
- Egy érzékenységvizsgálati táblázat vagy tornado diagram.
- Egy 500 szavas beruházási memorandum, amely ajánlja vagy ellenzi a bevezetést, és egyértelműen rögzíti a feltételezéseket és korlátokat.

---

## 18. gyakorlat: Precíziós állattenyésztési adatok értelmezése

**Fejezethivatkozás:** 18. fejezet — Precíziós állattenyésztés és azon túl

**Cél:** Tejelő szarvasmarha-állomány gyorsulásmérő- és tejhozamadatai alapján ivarzási események és egészségügyi rendellenességek azonosítása.

**Szükséges eszközök/adatok:**
- R vagy Python `pandas` és `matplotlib` csomagokkal
- Mintadatállomány (a kurzus platformján elérhető): 50 tehén 60 napos napi adatai, beleértve a tejhozamot (kg/nap), az aktivitási indexet (nyakra szerelt gyorsulásmérőből származó tetszőleges egységekben), a kérődzési időt (perc/nap), valamint egy egészségügyi eseménynaplót

**Lépésről lépésre:**
1. Töltse be az adatállományt. Számítsa ki állományszinten a napi átlagot és szórást a tejhozamra, az aktivitásra és a kérődzésre.
2. Minden tehén esetében számítsa ki az egyes változók napi eltérését az állományátlagtól (z-score).
3. Jelölje meg azokat a napokat, amikor az aktivitás z-score > 2 (lehetséges ivarzás), vagy a tejhozam z-score < −2 (lehetséges egészségügyi probléma).
4. Vesse össze a megjelölt napokat az egészségügyi eseménynaplóval. Számítsa ki a szenzitivitást (az észlelt valódi események aránya) és a specificitást (a nem eseményként helyesen normálisnak minősített esetek aránya).
5. Készítsen idősoros ábrát egy tehénre, amely bemutatja a tejhozamot, az aktivitást és a kérődzést a 60 nap során, a megjelölt események feltüntetésével.
6. Tárgyalja, hogyan javítana egy kereskedelmi PLF-rendszer ezen az egyszerű z-score alapú megközelítésen (például egyedi bázisvonalak, többváltozós modellek vagy machine learning alkalmazásával).

**Elvárt beadandók:**
- Összefoglaló táblázat a megjelölt eseményekről.
- Szenzitivitási és specificitási számítások.
- Többpaneles idősoros ábra egy kiválasztott tehénre.
- Egy 400 szavas értékelés az egyszerű küszöbérték-alapú detektálás előnyeiről és korlátairól.

---

## 19. gyakorlat: Technológiai előretekintés — forgatókönyv-tervezés

**Fejezethivatkozás:** 19. fejezet — A precíziós mezőgazdaság jövője

**Cél:** Három, 2040-re vonatkozó, valószínű jövőbeli forgatókönyv kidolgozása a precíziós mezőgazdaság számára, valamint ezek következményeinek értékelése a gazdaságirányítás, a szakpolitika és az oktatás szempontjából.

**Szükséges eszközök/adatok:**
- Nincs szükség szoftverre; ez egy strukturált elemző gyakorlat
- Háttérolvasmány: 19. fejezet és legalább két további forrás (pl. FAO-jelentések, az EU Farm to Fork Strategy, friss összefoglaló tanulmányok a mezőgazdasági robotikáról vagy az AI-ról)

**Lépésről lépésre követhető útmutató:**
1. Azonosítson két kulcsfontosságú bizonytalansági tényezőt, amelyek alakítják a precíziós mezőgazdaság jövőjét (pl. „az autonóm robotika elterjedésének üteme” és „az adatvezérelt gazdálkodást támogató szabályozás mértéke”). Helyezze ezeket két tengelyre, és hozzon létre egy 2×2-es forgatókönyv-mátrixot.
2. Dolgozzon ki a négy kvadráns közül hármat (a negyedik akár valószínűtlen is lehet). Minden forgatókönyvhöz írjon egy 300 szavas narratívát, amely bemutatja a mezőgazdaság állapotát 2040-ben az adott feltételek mellett.
3. Minden forgatókönyv esetében határozza meg:
   - A használatban lévő meghatározó technológiákat.
   - A gazdálkodó szerepét (irányító, gépkezelő vagy adatelemző?).
   - A fő szakpolitikai kihívásokat.
   - Azokat a készségeket, amelyekre a mezőgazdasági végzettségű hallgatóknak szükségük lesz.
4. Foglalja össze a három forgatókönyvet egy „robusztus stratégiákból” álló készletté — olyan intézkedésekké, amelyek előnyösek függetlenül attól, melyik forgatókönyv valósul meg.

**Elvárt beadandók:**
- Egy 2×2-es forgatókönyv-mátrix ábra.
- Három forgatókönyv-narratíva (egyenként 300 szó).
- A robusztus stratégiák összegzése (egy oldal).
- Egy rövid reflexió (200 szó) arról, mit tár fel ez a gyakorlat az előrejelzés korlátairól és az adaptív tervezés értékéről.

---

## 20. gyakorlat: Magyarországi precíziós mezőgazdasági esettanulmány elemzése

**Fejezethivatkozás:** 20. fejezet — Precíziós mezőgazdaság Magyarországon — Esettanulmányok és perspektívák

**Cél:** A precíziós mezőgazdaság jelenlegi elterjedtségének vizsgálata magyarországi környezetben nyilvánosan elérhető adatok felhasználásával, és lehetőség szerint egy gazdaságlátogatás vagy interjú alapján.

**Szükséges eszközök/adatok:**
- Internet-hozzáférés kutatáshoz (MePAR viewer, Központi Statisztikai Hivatal / KSH, MATE kutatási publikációk, Magyarország EU KAP Stratégiai Terve)
- QGIS (opcionális, térképezéshez)
- Interjúsablon (a kurzusplatformon elérhető)

**Lépésről lépésre követhető útmutató:**
1. Válasszon ki egy magyar vármegyét vagy kistérséget.
2. Gyűjtsön nyilvánosan elérhető adatokat a következőkről: a gazdaságméret-eloszlás, a meghatározó növénykultúrák, az öntözési infrastruktúra, az internet-/mobilhálózati lefedettség, valamint a precíziós mezőgazdaság elterjedtségére vonatkozóan közölt statisztikák.
3. Ha lehetséges, készítsen strukturált interjút személyesen, telefonon vagy videóhívásban egy gazdálkodóval, agronómussal vagy mezőgazdasági szaktanácsadóval a kiválasztott térségben. Használja a rendelkezésre bocsátott interjúsablont, amely a következő témákat fedi le: alkalmazott technológiák, érzékelt előnyök és akadályok, adatkezelési gyakorlatok, képzési igények és szakpolitikai támogatás.
4. A MePAR (https://mepar.mvh.gov.hu/) vagy a FÖMI geoportál segítségével készítsen térképet a kiválasztott térségről, amely bemutatja a táblahatárokat, a talajtípusokat (ha elérhetők) és minden releváns infrastruktúrát.
5. Írjon egy 1000 szavas esettanulmány-jelentést az alábbi szerkezetben:
   - A térség mezőgazdasági profilja.
   - A precíziós mezőgazdaság jelenlegi elterjedtsége (adatok és interjú alapján).
   - Fő akadályok (költség, tudás, infrastruktúra, birtokaprózódás).
   - Lehetőségek (EU-támogatások, tudástranszfer, szövetkezetek).
   - Ajánlások az elterjedés felgyorsítására.

**Elvárt beadandók:**
- Egy regionális térkép (ha a GIS feladat is része a gyakorlatnak).
- Interjújegyzetek vagy összefoglaló (ha készült interjú).
- Egy 1000 szavas esettanulmány-jelentés.
- Egy egydiás összefoglaló, amely alkalmas egy 3 perces órai prezentációhoz.