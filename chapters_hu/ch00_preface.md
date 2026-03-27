\newpage

# Előszó

## Miért született meg ez a könyv?

A precíziós mezőgazdaság ma már nem egy szűk technológiai érdeklődésű kör hobbija, és nem is csupán a kutatóállomásokhoz kötődő, távoli ígéret. A korszerű élelmiszer-termelés egyik gyakorlati, gyorsan fejlődő megközelítésévé vált, amely világszerte világszerte alakítja át több millió hektár mezőgazdasági művelését. Mindezzel együtt a precíziós mezőgazdaságot még mindig sokan nem értik kellő mélységben éppen azok körében, akik a legtöbbet nyerhetnének vele. Az egyetemi tantervek gyakran csak mellékes, választható témaként kezelik. A gazdálkodók szakkiállításokon hallanak a drónokról és a változó dózisú kijuttatásra képes gépekről, de nehezen jutnak világos, tárgyilagos útmutatáshoz arról, hogy a gyakorlatban mi működik, és miért. A klasszikus talajtan vagy növényélettan felől érkező agronómusok sokszor bizonytalanul mozognak a műholdfelvételek, a gépi tanulás vagy a mezőgazdasági sajtót elárasztó rövidítések -- NDVI, RTK, VRT, IoT -- világában. A támogatási rendszereket vagy környezetvédelmi szabályozásokat kialakító döntéshozóknak pedig olyan szinten kell érteniük ezeket a technológiákat, hogy valódi előrelépést ösztönző, ne pusztán eszközbeszerzést jutalmazó kereteket tudjanak alkotni.

Ez a könyv azért készült, hogy áthidalja ezeket a hiányokat. Alapját az a meggyőződés adta, hogy egyetlen átfogó, ugyanakkor közérthető forrás egyszerre tudja megszólítani mindezeket az olvasói csoportokat -- nem úgy, hogy leegyszerűsíti a tudományos tartalmat, hanem úgy, hogy világos nyelven magyarázza el, minden fogalmat a mezőgazdasági gyakorlatba ágyaz, és elegendő mélységet ad ahhoz, hogy a könyv végére érő olvasó valódi magabiztossággal tudja értékelni, bevezetni és kritikusan megítélni a precíziós mezőgazdasági technológiákat.

A könyv egy földrajzi hiányra is választ kíván adni. Bár angol nyelven több kiváló precíziós mezőgazdasági tankönyv is elérhető, magyarul alig található átfogó szakirodalom -- pedig Magyarország Közép-Európa egyik meghatározó agrárországa, kiváló termőtalajokkal és évszázadokra visszanyúló gazdálkodási hagyományokkal. Az angol és magyar nyelvű kiadással azt szeretnénk elérni, hogy a könyv ne csak a nemzetközi olvasóközönséget szolgálja, hanem azokat a magyar hallgatókat, gazdálkodókat, szaktanácsadókat és kutatókat is, akik a Kárpát-medencében formálják a precíziós mezőgazdaság jövőjét.

## Célközönség

A könyvet széles olvasóközönség számára készítettük:

- **Egyetemi hallgatók** számára a mezőgazdaság, környezettudomány, geoinformatika, bioszisztéma-mérnöki tudományok és rokon területeken, akiknek alapos elméleti és gyakorlati alapokra van szükségük a precíziós mezőgazdaság megértéséhez.
- **Gazdálkodók és gazdaságvezetők** számára, akik szeretnék átlátni a rendelkezésükre álló technológiákat, mérlegelni azok költségeit és hasznait, és megalapozott döntést hozni a bevezetésükről.
- **Agronómusok és mezőgazdasági szaktanácsadók** számára, akik termelőket támogatnak, ezért lépést kell tartaniuk a gyorsan változó eszközökkel és módszerekkel.
- **Technológiai szakemberek** -- szoftverfejlesztők, adattudósok, drónpilóták, szenzorgyártók -- számára, akik az agrártechnológiai szektorban dolgoznak, és mélyebben szeretnék megérteni azt az agronómiai környezetet, amelyet eszközeik szolgálnak.
- **Döntéshozók és közigazgatási szakemberek** számára, akik mezőgazdasági támogatásokkal, környezetvédelmi szabályozással, vidékfejlesztéssel és élelmezésbiztonsági stratégiával foglalkoznak.

A könyv nem feltételez emelt szintű matematikai előképzettséget. Ahol képletek szerepelnek, ott közérthető magyarázatot adunk hozzájuk. Ahol szoftvereszközöket mutatunk be, ott lépésről lépésre követhető útmutatást nyújtunk. Úgy építettük fel a könyvet, hogy egy középfokú végzettséggel rendelkező, a mezőgazdaság iránt érdeklődő olvasó az elsőtől az utolsóig végig tudja követni valamennyi fejezetet.

## Hogyan használjuk ezt a könyvet?

### Hagyományos tankönyvként

A könyv lineárisan is olvasható, az 1. fejezettől a 20. fejezetig. Az egyes fejezetek az előzőekben bevezetett fogalmakra épülnek, a kereszthivatkozások pedig segítenek eligazodni a kapcsolódó részek között. A fejezetek végén található összefoglalók és kulcsüzenetek rendszerezik a legfontosabb tudnivalókat, az A függelék gyakorlati feladatai pedig közvetlen alkalmazási lehetőséget kínálnak.

### A webes platformon

A könyv interaktív webalkalmazásként is elérhető. A platform több olyan funkciót kínál, amely túlmutat a nyomtatott formátum lehetőségein:

- **RAG-alapú chatbot.** A retrieval-augmented generation (RAG) elvén működő chatbot a könyv teljes szövegére és a felhasznált forrásokra épül. Magyarul és angolul is lehet tőle kérdezni; a rendszer előkeresi a legrelevánsabb szövegrészeket, majd ezek alapján kontextusérzékeny választ ad. Úgy érdemes rá tekinteni, mint egy jól felkészült oktatási asszisztensre, aki a nap bármely szakában rendelkezésre áll.
- **Fejezetkvízek.** Minden fejezethez feleletválasztós és rövid választ igénylő kérdésekből álló feladatsor tartozik, amelyek segítik a megértés ellenőrzését és az aktív felidézést. A kvízek tetszőleges alkalommal kitölthetők, a platform pedig nyomon követi az előrehaladást.
- **Tanulókártyák.** Minden fejezet legfontosabb fogalmai, definíciói és összefüggései digitális tanulókártyák formájában is elérhetők, támogatva az időben elosztott ismétlésen alapuló tanulást, amelyet a kutatások következetesen a technikai ismeretek megőrzésének egyik leghatékonyabb módszereként azonosítanak.
- **Fogalmi gráf.** Az interaktív tudásgráf összekapcsolja a húsz fejezetben tárgyalt fogalmakat, technológiákat és módszereket, így jól láthatóvá válik, hogyan épülnek egymásra az egyes témák.
- **Kétnyelvű hozzáférés.** Minden fejezet angolul és magyarul is rendelkezésre áll. A nyelvek között bármikor lehet váltani, a RAG-asszisztens pedig azon a nyelven válaszol, amelyen a kérdést feltették.

### Kézikönyvként

A fogalomtár (B függelék), az adatforrás-jegyzék (C függelék) és a szoftverkalauz (D függelék) gyorsan használható referenciaanyagként szolgál, és a főszöveg elolvasása után is hosszú távon hasznos marad.

## A könyv felépítése

A húsz fejezet hat nagy egységbe rendeződik, amelyek a precíziós mezőgazdaság fő dimenzióit tárgyalják.

### I. rész: Alapok (1--3. fejezet)

- **1. fejezet: Miért precíziós mezőgazdaság?** — A helyspecifikus gazdálkodás mozgatórugói, történeti háttere és alapfilozófiája.
- **2. fejezet: A mezőgazdasági táj** — A talaj, az éghajlat és a domborzat térbeli és időbeli változékonysága mint a precíziós megközelítések alapvető indoka.
- **3. fejezet: Az adatrevolúció a mezőgazdaságban** — Hogyan alakította át a digitális adatgyűjtés a mezőgazdaságot a papíralapú nyilvántartásoktól a cloud-alapú szenzorhálózatokig.

### II. rész: Érzékelés és megfigyelés (4--7. fejezet)

- **4. fejezet: Műholdas és légi távérzékelés** — Platformok, pályatípusok, felbontások, valamint a műhold- és drónfelvételek mezőgazdasági alkalmazása.
- **5. fejezet: Hiperspektrális és multispektrális képalkotás** — A növényállományok és talajok spektrális jellemzői, vegetációs indexek és fejlett képalkotó rendszerek.
- **6. fejezet: Közeli és táblán belüli szenzorok** — Talaj-, növényállomány- és mikroklíma-mérésre szolgáló földfelszíni érzékelési technológiák.
- **7. fejezet: Helymeghatározás és navigáció** — GNSS, RTK, automata kormányzás és a precíziós mezőgazdaság térbeli infrastruktúrája.

### III. rész: A termőföld kezelése (8--11. fejezet)

- **8. fejezet: A talajváltozékonyság értelmezése** — Talajmintavétel, digitális talajtérképezés, menedzsmentzónák és geostatisztika.
- **9. fejezet: Vízgazdálkodás és öntözés** — A talaj–növény–légkör rendszer vízkapcsolatai, a precíziós öntözési technológiák és az öntözés ütemezése.
- **10. fejezet: Tápanyag-gazdálkodás** — Helyspecifikus tápanyag-kijuttatás, tápanyagmérlegek és környezeti felelősség.
- **11. fejezet: Variable Rate Technology** — Hardver, szoftver, kijuttatási térképek és a változó dózisú kijuttatás műszaki alapjai.

### IV. rész: Monitoring és növényvédelem (12--13. fejezet)

- **12. fejezet: A növényállapot monitorozása és védelme** — Kártevők és betegségek felismerése, precíziós permetezés, gyomszabályozás és integrált növényvédelem.
- **13. fejezet: Termésmonitorozás és terméstérképezés** — A termésmérő rendszerek technológiája, adattisztítás, többéves elemzés és a precíziós menedzsment visszacsatolási folyamata.

### V. rész: Adatok, intelligencia és döntések (14--17. fejezet)

- **14. fejezet: Adatfolyamok és adatkezelés** — Adatformátumok, tárolás, tisztítás, integráció, interoperabilitás és a FAIR-elvek.
- **15. fejezet: Mesterséges intelligencia és gépi tanulás a mezőgazdaságban** — Felügyelt és nem felügyelt tanulás, deep learning, számítógépes látás és a mesterséges intelligencia gyakorlati agráralkalmazásai.
- **16. fejezet: Döntéstámogató rendszerek** — Az egyszerű küszöbérték-alapú riasztásoktól a gazdaságirányítást támogató összetett, többkritériumos optimalizáló rendszerekig.
- **17. fejezet: A precíziós mezőgazdaság gazdaságtana** — Költség-haszon elemzés, megtérülés, az elterjedés akadályai és a precíziós technológiák üzleti megalapozottsága.

### VI. rész: Kitekintés (18--20. fejezet)

- **18. fejezet: Precíziós állattartás és azon túl** — A precíziós szemlélet kiterjesztése az állattenyésztésre, az akvakultúrára és az erdőgazdálkodásra.
- **19. fejezet: A precíziós mezőgazdaság jövője** — Feltörekvő technológiák, társadalmi következmények és a várható fejlődési irányok.
- **20. fejezet: Precíziós mezőgazdaság Magyarországon — esettanulmányok és perspektívák** — A magyar agrárkörnyezet, az adaptáció mintázatai, a kutatás főbb eredményei és a Kárpát-medence tanulságai.

### Függelékek

- **A függelék: Gyakorlati feladatok** — Húsz gyakorlati feladat, fejezetenként egy.
- **B függelék: Fogalomtár** — Több mint 150 kulcsfogalom angol és magyar nyelvű meghatározással.
- **C függelék: Adatforrások** — Nyílt adatportálok válogatott jegyzéke műholdfelvételekhez, meteorológiai, talaj-, növénytermesztési és adminisztratív adatokhoz.
- **D függelék: Szoftverkalauz** — A precíziós mezőgazdaság szempontjából releváns GIS, távérzékelési, növénymodellezési, statisztikai és gazdaságirányítási szoftverek áttekintése.

## Megjegyzés a forrásokról

A könyv széles körű publikált szakirodalomra támaszkodik, köztük több alapműre is: Shannon és munkatársai *Precision Agriculture Basics* (2018), Zhang *Precision Agriculture Technology for Crop Farming* (2016), Oliver és Bishop *Precision Agriculture for Sustainability and Environmental Protection* (2013), Stafford és Werner European Conference on Precision Agriculture konferenciakötete (2003), Fiaz *AI and Data Sciences for Precision Agriculture* (2026), Zhao hiperspektrális képalkotásról szóló munkái (2023--24), valamint Berckmans *Advances in Precision Livestock Farming* (2022) című kötete. A magyar nézőpontot Vértesy és munkatársainak, a MATE-hoz kapcsolódó munkái (2023) is formálták. A teljes hivatkozásjegyzék minden fejezet végén megtalálható.

## Köszönetnyilvánítás

*[Később kerül kitöltésre.]*

Hálásan köszönjük mindazon kutatók, gazdálkodók és technológiafejlesztők munkáját, akiknek eredményei e könyv alapját adják. Külön köszönet illeti [institution] oktatóit és hallgatóit, akiknek visszajelzései minden fejezet tartalmát és szerkezetét alakították. Köszönettel tartozunk továbbá azoknak a nyílt forráskódú eszközöknek a fejlesztői felé -- QGIS, R, Python, SNAP és sok más rendszer alkotói felé --, amelyek mindenki számára hozzáférhetővé teszik a precíziós mezőgazdaságot, valamint azoknak az intézményeknek -- Copernicus, USGS, FAO, OMSZ és más szervezetek --, amelyek adataikat szabadon elérhetővé teszik kutatási és oktatási célokra.

Ezt a könyvet Magyarország és a világ gazdálkodóinak ajánljuk, akiknek mindennapi munkája táplálja a civilizációt, és akiknek tanulási, alkalmazkodási és megújulási készsége okot ad a bizakodásra az élelmiszer-termelés jövőjét illetően egy egyre zsúfoltabb bolygón.