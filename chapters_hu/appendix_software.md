# D. függelék: Szoftverkalauz

Ez a függelék áttekintést ad a precíziós mezőgazdasági kutatásban, oktatásban és gyakorlati alkalmazásban leggyakrabban használt szoftvereszközökről. Az eszközöket kategóriák szerint rendeztük, és minden tételnél feltüntettük a nevét, típusát (open-source vagy kereskedelmi), URL-címét, fő funkcióit, valamint azt, hogy a könyv mely fejezeteihez kapcsolódik.

---

## Földrajzi információs rendszerek (GIS)

### QGIS

- **Típus:** Open-source (ingyenes)
- **URL:** https://qgis.org/
- **Fő funkciók:** Teljes értékű asztali GIS vektoros és raszteres elemzési lehetőségekkel, térképszerkesztéssel, geofeldolgozási eszköztárral, kiterjedt bővítmény-ökoszisztémával (>1 000 plugin), az összes fontos térbeli adatformátum támogatásával, beépített WMS/WFS-kapcsolatokkal, valamint GRASS GIS- és SAGA-feldolgozók integrációjával.
- **Kapcsolódás:** A könyv szinte teljes egészében erre támaszkodik (2., 4–13. és 20. fejezet, valamint az A. függelék gyakorlatai). A gyakorlati feladatokhoz a QGIS az ajánlott GIS-környezet. Ingyenes elérhetősége miatt hallgatók és kisebb gazdaságok számára egyaránt jól hozzáférhető.

### ArcGIS Pro

- **Típus:** Kereskedelmi (Esri)
- **URL:** https://www.esri.com/en-us/arcgis/products/arcgis-pro/
- **Fő funkciók:** Iparági szabványnak számító asztali GIS fejlett geofeldolgozási, 3D megjelenítési, térstatisztikai, képosztályozási és deep learning funkciókkal, valamint zökkenőmentes kapcsolattal az ArcGIS Online cloud szolgáltatásaihoz. Kiemelkedően gazdag eszközkészlet és dokumentáció jellemzi.
- **Kapcsolódás:** 2., 4., 8., 11., 13., 14. fejezet. A kereskedelmi precíziós mezőgazdasági gyakorlatban és a kormányzati szervezeteknél széles körben használják. Az egyetemi intézményi licencek gyakoriak. A könyvben szükséges funkciók többségét open-source alternatívák, elsősorban a QGIS, is biztosítják.

### ArcGIS Online / ArcGIS Enterprise

- **Típus:** Kereskedelmi (Esri), cloud-alapú
- **URL:** https://www.arcgis.com/
- **Fő funkciók:** Felhőalapú GIS-platform térbeli adatok webes térképeken és alkalmazásokban történő közzétételéhez, megosztásához és elemzéséhez. A Story Maps, Dashboards és Field Maps eszközök támogatják a gazdaság adataival kapcsolatos közös munkát és adatkezelést.
- **Kapcsolódás:** 14., 16. fejezet. Különösen hasznos kijuttatási tervekhez kapcsolódó térképek és táblaszintű adatok csapaton belüli megosztására.

---

## Távérzékelés és képfeldolgozás

### SNAP (Sentinel Application Platform)

- **Típus:** Open-source (ingyenes, ESA)
- **URL:** https://step.esa.int/main/download/snap-download/
- **Fő funkciók:** Kifejezetten Sentinel-1 (radar), Sentinel-2 (optikai) és Sentinel-3 adatok feldolgozására fejlesztett környezet. Tartalmaz légköri korrekciót (Sen2Cor), radiometriai kalibrációt, sávmatematikai műveleteket, osztályozási eszközöket, idősorelemzést és gráfalapú kötegelt feldolgozást.
- **Kapcsolódás:** 4., 5., 12. fejezet. A könyvben ez az elsődleges eszköz a Sentinel műholdadatok feldolgozásához.

### Google Earth Engine (GEE)

- **Típus:** Kereskedelmi platform, bizonyos nem kereskedelmi, kutatási, oktatási és nonprofit felhasználásokhoz korlátozott díjmentes hozzáféréssel (Google)
- **URL:** https://earthengine.google.com/
- **Fő funkciók:** Cloud-alapú platform bolygóléptékű térinformatikai elemzésekhez. JavaScript- és Python-API is rendelkezésre áll a programozott feldolgozáshoz. Petabájtos nagyságrendben biztosít hozzáférést műholdképekhez (Sentinel, Landsat, MODIS), klímaadatokhoz és felszínborítási termékekhez. Nem igényel helyi adattárolást vagy nagy számítási kapacitást.
- **Kapcsolódás:** 4., 5., 12., 15., 19. fejezet. Különösen alkalmas vegetációs idősorok monitorozására, nagy területek osztályozására és hardverkorlátok nélküli oktatási bemutatókra.

### Orfeo ToolBox (OTB)

- **Típus:** Open-source (ingyenes, CNES)
- **URL:** https://www.orfeo-toolbox.org/
- **Fő funkciók:** Távérzékelési képfeldolgozó algoritmusok gyűjteménye, többek között ortorektifikációhoz, pansharpeninghez, szegmentáláshoz, osztályozáshoz (SVM, Random Forest) és változásdetektáláshoz. Önállóan és QGIS-bővítményként is használható.
- **Kapcsolódás:** 4., 5., 15. fejezet. A SNAP egyik alternatívája fejlettebb képosztályozási munkafolyamatokhoz.

### ENVI

- **Típus:** Kereskedelmi (L3Harris Geospatial)
- **URL:** https://www.l3harrisgeospatial.com/Software-Technology/ENVI
- **Fő funkciók:** Professzionális távérzékelési szoftver spektrális elemzési, osztályozási, változásdetektálási, légköri korrekciós és hiperspektrális feldolgozási eszközökkel.
- **Kapcsolódás:** 5. fejezet. A hiperspektrális kutatásokban széles körben alkalmazzák. A könyv legtöbb gyakorlatához azonban open-source alternatívák is elegendők, például a SNAP, az OTB vagy a Python spektrális könyvtárakkal.

### Agisoft Metashape

- **Típus:** Kereskedelmi
- **URL:** https://www.agisoft.com/
- **Fő funkciók:** Drónfelvételek fotogrammetriai feldolgozása: átfedő képekből ortomozaikokat, digitális felszínmodelleket, pontfelhőket és 3D modelleket állít elő. Támogatja a multispektrális és termális felvételeket is.
- **Kapcsolódás:** 4., 12. fejezet. Drónos felmérések adatainak elemzésre kész ortomozaikokká alakítására használható. Open-source alternatívája az OpenDroneMap.

### OpenDroneMap (ODM) / WebODM

- **Típus:** Open-source (ingyenes)
- **URL:** https://www.opendronemap.org/
- **Fő funkciók:** Drónfelvételekből ortomozaikokat, DEM-eket és pontfelhőket készít. A WebODM webes felületet biztosít a használatához. A multispektrális adatok feldolgozását is támogatja.
- **Kapcsolódás:** 4., 12. fejezet. Ingyenes alternatíva a Metashape-hez drónadatok feldolgozására.

---

## Növénymodellezés és szimuláció

### DSSAT (Decision Support System for Agrotechnology Transfer)

- **Típus:** Open-source (ingyenes, regisztráció szükséges)
- **URL:** https://dssat.net/
- **Fő funkciók:** Növényszimulációs modellek együttese (CERES-Wheat, CERES-Maize, CROPGRO és más modellek), amelyek az időjárás, a talaj, a genetikai háttér és a termesztéstechnológia függvényében írják le a növekedést, fejlődést és terméshozamot. Szezonális elemzésekhez, klímaváltozási hatásvizsgálatokhoz és a nitrogén-gazdálkodás optimalizálásához is kínál eszközöket.
- **Kapcsolódás:** 9., 10., 16., 19. fejezet. A mezőgazdasági kutatásban széles körben használják termésbecslésre, öntözéstervezésre és műtrágya-optimalizálásra.

### APSIM (Agricultural Production Systems sIMulator)

- **Típus:** Open-source (ingyenes)
- **URL:** https://www.apsim.info/
- **Fő funkciók:** Moduláris modellezési keretrendszer termesztési rendszerek szimulációjára, beleértve a talaj vízháztartását, a nitrogénkörforgást, a növénynövekedést és a termesztéstechnológiai szabályokat. Különösen erős a vetésforgó és a társított termesztés modellezésében.
- **Kapcsolódás:** 9., 10., 16. fejezet. Rendszerszintű elemzésekhez és hosszú távú fenntarthatósági kérdések vizsgálatához különösen hasznos.

### AquaCrop

- **Típus:** Ingyenes (FAO)
- **URL:** https://www.fao.org/aquacrop/
- **Fő funkciók:** A FAO által fejlesztett, vízvezérelt növénymodell, amely a terméshozam vízellátásra adott válaszát szimulálja. Kevés bemenő adatot igényel (éghajlat, talaj, növény, termesztéstechnológia). Kiválóan alkalmazható öntözésütemezésre és az aszályhatások értékelésére.
- **Kapcsolódás:** 9. fejezet. A vízmérleg-gyakorlathoz (9. gyakorlat) ajánlott, és jól használható öntözési forgatókönyvek vizsgálatára vízhiányos környezetben.

### CROPWAT

- **Típus:** Ingyenes (FAO)
- **URL:** https://www.fao.org/land-water/databases-and-software/cropwat/
- **Fő funkciók:** Döntéstámogató eszköz öntözéstervezéshez. Kiszámítja a referencia evapotranszspirációt (ET0), a növény vízigényét és az öntözési ütemezést talaj-, éghajlati és növényadatok alapján. A FAO Irrigation and Drainage Paper 56 módszertanára épül.
- **Kapcsolódás:** 9. fejezet. Egyszerűbb alternatíva az AquaCrop mellett alapvető öntözésütemezési és ET-számítási feladatokra.

### WOFOST

- **Típus:** Open-source (ingyenes, Wageningen University)
- **URL:** https://www.wur.nl/en/research-results/research-institutes/environmental-research/facilities-tools/software-models-and-databases/wofost.htm
- **Fő funkciók:** Mechanisztikus növénynövekedési szimulációs modell, amelyet széles körben alkalmaznak az európai növénymonitoringban (MARS bulletinok), valamint a CGMS keretrendszerben termés-előrejelzésre.
- **Kapcsolódás:** 16., 19. fejezet. Az EU-léptékű növénymonitoring és előrejelző rendszerek megértéséhez fontos.

---

## Statisztikai elemzés és adattudomány

### R

- **Típus:** Open-source (ingyenes)
- **URL:** https://www.r-project.org/
- **Fő funkciók:** Programozási nyelv és környezet statisztikai számításokhoz. Kiterjedt csomagkínálata támogatja a térbeli elemzést (sf, terra, stars), a geostatisztikát (gstat, geoR), a gépi tanulást (caret, tidymodels, ranger), az adatvizualizációt (ggplot2) és a reprodukálható kutatást (R Markdown, Quarto).
- **Kapcsolódás:** 8., 13., 14., 15., 17., 18. fejezet, valamint az A. függelék gyakorlatai. Az R a könyv két elsődlegesdatelemző nyelvének egyike.
- **A precíziós mezőgazdaság szempontjából fontos csomagok:**
  - `sf` — egyszerű térbeli objektumok vektoros adatokhoz
  - `terra` / `stars` — raszteres adatok kezelése
  - `gstat` — geostatisztika (variogramok, krigelés)
  - `ranger` — gyors Random Forest implementáció
  - `ggplot2` — adatvizualizáció
  - `tidyverse` — adatelőkészítés és adatkezelés (dplyr, tidyr, readr)

### Python

- **Típus:** Open-source (ingyenes)
- **URL:** https://www.python.org/
- **Fő funkciók:** Általános célú programozási nyelv gazdag könyvtárkészlettel adattudományi, térinformatikai, gépi tanulási és automatizálási feladatokhoz. A tudományos életben és az iparban egyaránt széles körben elterjedt.
- **Kapcsolódás:** 14., 15., 18., 19. fejezet, valamint az A. függelék gyakorlatai. A Python a könyv másik elsődlegesdatelemző nyelve, és a gépi tanulási, illetve adatfolyam-építési feladatok első számú eszköze.
- **A precíziós mezőgazdaság szempontjából fontos könyvtárak:**
  - `pandas` / `geopandas` — táblázatos és térbeli adatok kezelése
  - `rasterio` / `rioxarray` — raszteres I/O
  - `scikit-learn` — gépi tanulás (osztályozás, regresszió, klaszterezés)
  - `scikit-gstat` — geostatisztika
  - `matplotlib` / `seaborn` — vizualizáció
  - `tensorflow` / `pytorch` — deep learning
  - `xarray` — többdimenziós tömbadatok kezelése (műholdas idősorok)
  - `earthengine-api` — Google Earth Engine Python kliens

### RStudio / Posit

- **Típus:** Open-source IDE (ingyenes kiadás elérhető)
- **URL:** https://posit.co/products/open-source/rstudio/
- **Fő funkciók:** Integrált fejlesztőkörnyezet R-hez (és Pythonhoz), kódszerkesztési, vizualizációs, hibakeresési, valamint R Markdown / Quarto dokumentumkészítési lehetőségekkel.
- **Kapcsolódás:** Minden olyan fejezethez, amely R-t használ. Az R-alapú gyakorlatokhoz ez az ajánlott IDE.

### Jupyter Notebook / JupyterLab

- **Típus:** Open-source (ingyenes)
- **URL:** https://jupyter.org/
- **Fő funkciók:** Interaktív számítási környezet Python, R és más nyelvek támogatásával. A notebookok egyetlen dokumentumban egyesítik a kódot, a szöveget és a vizualizációkat, ezért különösen alkalmasak reprodukálható elemzésre és oktatásra.
- **Kapcsolódás:** 14., 15. fejezet és az A. függelék gyakorlatai. A Python-alapú gyakorlatokhoz ajánlott környezet.

---

## Gazdaságirányítási szoftverek

### John Deere Operations Center

- **Típus:** Kereskedelmi (John Deere géptulajdonosok számára ingyenes)
- **URL:** https://operationscenter.deere.com/
- **Fő funkciók:** Cloud-alapú gazdaságirányítási platform. Feltölti és megjeleníti a terméstérképeket, kijuttatási térképeket, talajadatokat és műholdfelvételeket. Előírási térképeket készít, kezeli a gépkiosztást, és támogatja az adatok megosztását a szaktanácsadókkal.
- **Kapcsolódás:** 11., 13., 14., 16. fejezet. Jól példázza az integrált OEM gazdaságirányítási platformok működési modelljét.

### Climate FieldView (Bayer)

- **Típus:** Kereskedelmi (többszintű árazás)
- **URL:** https://climate.com/
- **Fő funkciók:** Digitális mezőgazdasági platform műholdfelvételekkel, táblakondíciós térképekkel, terméselemzéssel, változó dózisú vetési előírásokkal és adatelemzési funkciókkal. A legtöbb jelentős gépmárka adatformátumait képes importálni.
- **Kapcsolódás:** 11., 13., 16., 17. fejezet. Az egyik legszélesebb körben elterjedt kereskedelmi digitális mezőgazdasági platform.

### Ag Leader SMS (Spatial Management Software)

- **Típus:** Kereskedelmi
- **URL:** https://www.agleader.com/farm-management/sms-software/
- **Fő funkciók:** Asztali szoftver termésadatok, talajadatok és kijuttatási adatok importálására, tisztítására, elemzésére és térképezésére. Változó dózisú előírásokat készít, és támogatja az összes fontos adatformátumot (shapefile, ISOXML, Ag Leader saját formátumok).
- **Kapcsolódás:** 11., 13., 14. fejezet. Régóta bevált eszköz termésadatok tisztítására és előírási térképek készítésére.

### NEXT Farming (FarmFacts)

- **Típus:** Kereskedelmi
- **URL:** https://www.nextfarming.de/en/
- **Fő funkciók:** Európai fókuszú gazdaságirányítási platform táblatörzskönyvezéssel, tápanyagtervezéssel, változó dózisú előírásokkal és a KAP-követelményekhez kapcsolódó megfelelőségi dokumentációval. Támogatja az ISOBUS rendszert.
- **Kapcsolódás:** 11., 14., 16., 17. fejezet. Különösen releváns az európai gazdaságok számára a KAP-előírások és a kölcsönös megfeleltetés teljesítésében.

### FarmHack / OpenAg

- **Típus:** Open-source közösség
- **URL:** https://farmhack.org/
- **Fő funkciók:** Közösségi alapú platform, amely open-source mezőgazdasági eszközterveket, adatstandardokat és saját kivitelezésű precíziós mezőgazdasági megoldásokat oszt meg.
- **Kapcsolódás:** 19. fejezet. Jól szemlélteti a mezőgazdasági technológiák open-source és maker irányzatait.

---

## Precíziós öntözéstervezés

### IrriCAD

- **Típus:** Kereskedelmi
- **URL:** https://www.irricad.com/
- **Fő funkciók:** CAD-alapú öntözéstervező szoftver csepegtető, szórófejes és mikroöntözési rendszerekhez. Hidraulikai számításokat végez, csőméretezést, emitterválasztást és rendszerelrendezés-optimalizálást támogat.
- **Kapcsolódás:** 9. fejezet. Az iparág egyik szabványos eszköze precíziós öntözőrendszerek tervezésére.

### EPANET

- **Típus:** Ingyenes (US EPA)
- **URL:** https://www.epa.gov/water-research/epanet
- **Fő funkciók:** Hidraulikai modellezőszoftver vízelosztó hálózatokhoz. Eredetileg települési rendszerekhez fejlesztették, de mezőgazdasági öntözőhálózatok elemzésére is jól adaptálható, például nyomáseloszlás és vízhozamszimuláció vizsgálatára.
- **Kapcsolódás:** 9. fejezet. Összetett öntözőhálózatok fejlett hidraulikai elemzésére hasznos.

---

## Speciális precíziós mezőgazdasági eszközök

### ISARIA / xarvio SCOUTING (BASF Digital Farming)

- **Típus:** Kereskedelmi
- **URL:** https://www.xarvio.com/
- **Fő funkciók:** Műholdalapú táblamonitoring, biomassza-térképek, nitrogén- és növekedésszabályozó-kijuttatási térképek, valamint automatizált állományfelvételezési ajánlások.
- **Kapcsolódás:** 10., 12., 16. fejezet. Jó példa a növényvédőszeres és tápanyag-gazdálkodási ajánlásokkal integrált kereskedelmi döntéstámogató szolgáltatásokra.

### Solvi

- **Típus:** Kereskedelmi
- **URL:** https://www.solvi.ag/
- **Fő funkciók:** Cloud-alapú elemzőplatform drón- és műholdfelvételekhez. Automatizált indexszámítás, növényszámlálás, gyomfelismerés és előírási térképkészítés.
- **Kapcsolódás:** 4., 12. fejezet. Egyszerűsíti a drónfelvételektől a beavatkozást támogató térképekig vezető feldolgozási láncot.

### Pix4Dfields

- **Típus:** Kereskedelmi
- **URL:** https://www.pix4d.com/product/pix4dfields
- **Fő funkciók:** Kifejezetten mezőgazdasági dróntérképezésre fejlesztett szoftver. A multispektrális drónfelvételekből ortomozaikokat, indextérképeket és kijuttatási/előírási térképeket készít. Egyszerű kezelőfelületét inkább agronómusok, mint fotogrammetriai szakértők igényeihez igazították.
- **Kapcsolódás:** 4., 12. fejezet. Felhasználóbarát kereskedelmi megoldás drónalapú növényállapot-monitoringhoz.

---

## Térinformatikai könyvtárak és API-k

### GDAL/OGR

- **Típus:** Open-source (ingyenes)
- **URL:** https://gdal.org/
- **Fő funkciók:** Alapvető könyvtár raszteres (GDAL) és vektoros (OGR) térinformatikai adatformátumok beolvasására, írására és átalakítására. Erre épül a QGIS, számos R térinformatikai csomag, a Python rasterio/geopandas ökoszisztémája, valamint gyakorlatilag az összes jelentős open-source GIS-szoftver.
- **Kapcsolódás:** 14., 15. fejezet. Az adatfolyamok kialakításában és a formátumkonverzióban alapvető szerepet játszik.

### PostGIS

- **Típus:** Open-source (ingyenes)
- **URL:** https://postgis.net/
- **Fő funkciók:** A PostgreSQL adatbázis térbeli kiterjesztése, amely lehetővé teszi térinformatikai adatok tárolását, lekérdezését és elemzését SQL használatával. Támogatja a vektoros, raszteres és topológiai adatokat.
- **Kapcsolódás:** 14. fejezet. Nagyvállalati léptékű gazdasági adatkezeléshez és térbeli lekérdezésekhez releváns.

### GeoServer

- **Típus:** Open-source (ingyenes)
- **URL:** https://geoserver.org/
- **Fő funkciók:** Java-alapú szerver térinformatikai adatok megosztására OGC-szabványokon (WMS, WFS, WCS) keresztül. Lehetővé teszi webes térképmegjelenítést és adatszolgáltatást.
- **Kapcsolódás:** 14. fejezet. Hasznos webalapú gazdasági adatportálok kialakításához és térképek megosztásához együttműködő partnerekkel.

---

## Összefoglaló táblázat

| Szoftver | Kategória | Típus | Operációs rendszer | Elsődleges fejezetek |
|---|---|---|---|---|
| QGIS | GIS | Open-source | Win/Mac/Linux | 2, 4--13, 20 |
| ArcGIS Pro | GIS | Kereskedelmi | Windows | 2, 4, 8, 11, 13, 14 |
| SNAP | Távérzékelés | Open-source | Win/Mac/Linux | 4, 5, 12 |
| Google Earth Engine | Távérzékelés / Cloud | Ingyenes (kutatás) | Web | 4, 5, 12, 15, 19 |
| OpenDroneMap | Fotogrammetria | Open-source | Win/Mac/Linux | 4, 12 |
| Agisoft Metashape | Fotogrammetria | Kereskedelmi | Win/Mac/Linux | 4, 12 |
| DSSAT | Növénymodellezés | Open-source | Windows | 9, 10, 16, 19 |
| APSIM | Növénymodellezés | Open-source | Win/Mac/Linux | 9, 10, 16 |
| AquaCrop | Növénymodellezés | Ingyenes (FAO) | Windows | 9 |
| CROPWAT | Öntözéstervezés | Ingyenes (FAO) | Windows | 9 |
| R | Statisztika / Adattudomány | Open-source | Win/Mac/Linux | 8, 13--15, 17, 18 |
| Python | Adattudomány / ML | Open-source | Win/Mac/Linux | 14, 15, 18, 19 |
| John Deere Ops Center | Gazdaságirányítás | Kereskedelmi | Web | 11, 13, 14, 16 |
| Climate FieldView | Gazdaságirányítás | Kereskedelmi | Web/Mobil | 11, 13, 16, 17 |
| Ag Leader SMS | Gazdaságirányítás | Kereskedelmi | Windows | 11, 13, 14 |
| IrriCAD | Öntözéstervezés | Kereskedelmi | Windows | 9 |
| GDAL/OGR | Térinformatikai könyvtár | Open-source | Win/Mac/Linux | 14, 15 |
| PostGIS | Térbeli adatbázis | Open-source | Win/Mac/Linux | 14 |