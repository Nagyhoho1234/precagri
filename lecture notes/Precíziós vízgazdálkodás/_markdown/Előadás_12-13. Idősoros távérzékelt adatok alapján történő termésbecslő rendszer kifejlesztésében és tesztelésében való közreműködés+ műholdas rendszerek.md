# 12-13. Idősoros távérzékelt adatok alapján történő termésbecslő rendszer kifejlesztésében és tesztelésében való közreműködés+ műholdas rendszerek

> Source: `Előadás\12-13. Idősoros távérzékelt adatok alapján történő termésbecslő rendszer kifejlesztésében és tesztelésében való közreműködés+ műholdas rendszerek.pptx`

---

## Slide 1

Műholdas rendszerek,Idősoros távérzékelt adatok alapján történő termésbecslő rendszer kifejlesztésébend és tesztelésében való közreműködés

Szabó Andrea

tanársegéd

---

## Slide 2

Regionális és farm szintű termésbecslés

A mezőgazdasági nyersanyagok globális kereskedelmi árai nagymértékben függnek:

a szezonalitás termelési szintjeitől,

a termőterület teljes nagyságától,

a terméshozamok fontosságától,

az export-import tevékenységektől,

illetve a nemzeti és nemzetközi kereskedelemtől.

A növekvő gabona iránti kereslet miatt fontossá váltak a növénytermesztésre vonatkozó korai, megbízható információk

A termés becslését korábban a gazdák vizuálisan, vagy pontszerű adatok alapján állapították meg, de az idő előrehaladtával és a precíziós mezőgazdaság fejlődésével a spektrális anyagvizsgálat megjelent a mezőgazdasági aszály, a mezőgazdasági vízforgalmi tényezők és ezek által kialakuló termés mennyiségi és minőségi értékelésének eszközeként is, kiegészítve ezzel a hagyományos kutatási módszertant

A módszer használata egységes adatokat szolgáltat globális szinten, majd a modellezési eredmények potenciálisan nagy régiókban is felhasználhatók.

---

## Slide 3

Regionális és farm szintű termésbecslés

A gazdálkodóknak szükségük van megbízható és korai terméshozambecslésre az intézkedések (általában technikai intézkedések) végrehajtásához, ezáltal időben csökkenteni tudják a lehetséges terméskiesés kockázatát

Az elmúlt évtizedekben a terméshozambecsléssel és előrejelzéssel kapcsolatos kutatások az agrometeorológiai modellektől, a távérzékelési adatokat felhasználó regressziós modelleken át egy átfogóbb módszerig fejlődtek, amely integrálja a termés növekedési környezetét, folyamatalapú modelleket és távérzékelési adatokat

A modellekhez jellemzően éghajlati, talajtani, növényökofiziológiai paramétereket és gazdálkodási információkat használnak fel.

A modellek paraméterezéséhez és a modellezési eredmények relevanciájának igazolásához azonban elkerülhetetlenül szükség van a szántóföldi kísérletekre

---

## Slide 4

Műhold

A bolygók körül keringő mesterséges égitesteket műholdaknak nevezzük. Az első világűrbe indított űreszköz, a Szputnyik–1 a Föld műholdja volt. 1957 óta több ezer műhold állt pályára a Föld körül, de a Naprendszerben már más bolygók és holdak körül is keringenek műholdak. A műholdak az energiát általában a Napból nyerik, napelemek segítségével.

A műholdra helytelenül használt szó a műbolygó vagy mesterséges bolygó. A bolygók a Nap körül keringenek, ellenben a holdak, akár természetesek, akár mesterségesek, egy bolygó körül.

A műholdra vagy mesterséges holdra újságírók más szavakat is használnak. Az orosz szputnyik (спутник) szó eredeti jelentése útitárs, de ezt a nevet adták az első szovjet műholdaknak is, így egy időben nálunk is használatban volt. A 'mesterséges hold' jelentésű orosz kifejezésben ma is ezt használják.

---

## Slide 5

Hasonló az értelme a gyakran látott szatellit vagy szatellita szónak is. A latin satelles jelentése 'testőr, kísérő, csatlós', a szatellita ennek egy kicsinyítőképzős változata.

Érdekesség a műholdakra használt másik német szó: a trabant. Ennek a jelentése szintén 'csatlós', a már elavult magyar darabont szó is ebből ered. Az érdekessége az, hogy a Trabant nevet a szocialista országokban egy fogalommá vált kisautó neveként ismerjük, amit még csak fokoz, hogy az NDK-ban az autónak ezt a nevet az első szovjet műhold felbocsátásának tiszteletére (1957) adták.

---

## Slide 6

Műholdak típusai

Csillagászati műholdak: csillagászati méréseket végző műholdak.

Távközlési műholdak: rádió és mikrohullámú frekvenciát használva kommunikációs feladatokat látnak el. A legtöbb távközlési hold geoszinkron vagy közel-geostacionárius pályát használ, de vannak alacsony pályán is.

Földfigyelő vagy távérzékelő műholdak: a Földet figyelik a világűrből a felderítő műholdakhoz hasonlóan de nem katonai célokra. Környezeti, térképezési vagy meteorológiai feladatokat látnak el.

Navigációs műholdak: rádiójeleket használnak egy felszíni jelvevő berendezés pontos helyzetének a meghatározására.

Felderítő műholdak: katonai vagy kémkedési célokat szolgáló földfigyelő vagy távközlési műholdak. Keveset tudunk a teljesítményeikről, a működtető kormányzatok legtöbbször titokban tartják az ezekről szóló információkat.

---

## Slide 7

Meteorológiai műholdak: a földi időjárást és/vagy éghajlatot figyelő műholdak.

Bioműholdak: élőlényeket visznek magukkal kísérletek céljából.

Geodéziai műhold: ezen műholdak két frekvencián jeleket sugároznak, melyeket speciális geodéziai GPS vevők venni tudnak, és segítségükkel akár 1–2 cm pontosságú helymeghatározásra képesek.

A kis műholdak tömegük szerint lehetnek:

Miniműholdak 500–1000 kg között

Mikroműholdak 100 kg alatt

Nanoműholdak 10 kg alatt

Pikoműholdak 1 kg alatt

---

## Slide 8

Pályatípusok

alacsony Föld körüli pálya (LEO, Low Earth Orbit) a Föld felszínétől 200–2000 km-re.

közepes magasságú Föld körüli pálya (ICO vagy MEO, Medium Earth Orbit) a felszíntől 2000–35 786 km-re.

geoszinkron pálya (GEO, Geosynchronous Orbit) a felszíntől 35 786 km-re.

geostacionárius pálya (GSO, Geostationary Orbit) nulla inklinációs geoszinkron pálya.

magas Föld körüli pálya (HEO, High Earth Orbit) 35 786 km felett.

Molnyija-pálya: elnyúlt pálya magas apogeummal.

helioszinkron vagy napszinkron pálya.

poláris pálya: a sarkok felett elhaladó pálya.

holdi átmeneti pálya (LTO, Lunar Transfer Orbit): a Holdhoz vezető Föld körüli pálya.

Hohmann-pálya: a Nap körül keringő objektumok között vezető olyan pálya, ami minimális üzemanyag-felhasználást igényel.

szuperszinkron pálya: GEO feletti pálya nyugat felé sodródással.

szubszinkron pálya: GEO alatti pálya kelet felé sodródással.

a műholdak keringhetnek librációs pontok körül is.

---

## Slide 9

Műholdakkal rendelkező égitestek

Föld (Szputnyik–1, Szovjetunió, 1957);

Hold (Luna–10, Szovjetunió, 1966);

Mars (Mariner–9, USA, 1971);

Vénusz (Venyera–9, Szovjetunió, 1975);

Jupiter (Galileo, USA, 1989);

Eros kisbolygó (NEAR Shoemaker, USA, 1996);

Szaturnusz (Cassini, USA, 1997);

Merkúr (MESSENGER, USA, 2004);

Csurjumov–Geraszimenko üstökös (Rosetta, Európa, 2004);

---

## Slide 10

úton van:

Ceresz (Dawn, USA, 2006) (ideiglenesen);

Vesta kisbolygó (Dawn, USA, 2006) (ideiglenesen);

tervezett:

Europa hold (Jupiter Europa Orbiter, USA, 2008);

Neptunusz (Neptune Orbiter, USA, 2017);

---

## Slide 11

MODIS

Az 1980′-as évek óta a terméshozam becslés és megfigyelés fő adatforrása a Nemzeti Óceán- és Légkörkutatási Hivatal (National Oceanic and Atmospheric Administration - NOAA) fejlett, nagy felbontású radiométere (AVHRR) volt

A közelmúltban a távérzékelésen alapuló termésbecsléssel

kapcsolatos kutatások a Nemzeti Repülési és

Űrhajózási Hivatal (NASA) mérsékelt felbontású

képalkotó spektroradiométereire a MODIS, Landsat, illetve

az Európai Űrügynökség (ESA) által kifejlesztett Sentinel

műholdakra helyeződnek át, amelyek jobb térbeli felbontású

adatokat szolgáltatnak

---

## Slide 12

A műholdas távérzékelés használatának korlátai közé tartozik a vetésforgóra vonatkozó információk, az érvényes vetésmaszkokra vonatkozó adatok, a kis mezőméretek és a helyileg kalibrált modellek más területekre való kiterjesztése

A területek biotikus és abiotikus stresszhatásokra adott válaszának idősoros monitorozására alkalmas és felhasználható a MODIS műholdas képek elemzése

A MODIS a 2330 kilométeres széles látószögével

1-2 nap alatt 36 spektrális sávban készít felvételeket a világ minden pontján méri a bolygó felületének azokat a részét is, amelyet a felhők szinte minden nap lefednek

---

## Slide 13

A MODIS NDVI felvételek 250 m-es térbeli felbontása

6,25 ha/pixel-t jelent  így elegendő a közép-kelet-európai régióban a szántóföldi, de inkább a regionális léptékű hozam monitorozására.

A feldolgozott adatokból megfigyelhetőek:

a növényi betegség alakulások,

a növényi sűrűség változások

és a termésmennyiség alakulások.

---

## Slide 14

A MODIS olyan műszerek számára fejlesztették ki, amelyek képeket és adatokat gyűjtenek a Föld felületéről és atmoszférájáról. Ezek a műszerek a látható fény és az infravörös tartományban működnek, és lehetővé teszik a Föld felszínének és atmoszférájának részletes megfigyelését. A MODIS olyan képeket készít, amelyek segítségével tanulmányozhatók az időjárási mintázatok, a tengerszennyezés, a vulkáni tevékenység, az erdőirtás és a mezőgazdasági változások, valamint az éghajlatváltozások hatásai.

Ezenkívül a MODIS a levegőszennyezés, az éghajlati változások és a természeti katasztrófák (például erdőtüzek és hurrikánok) figyelésében is fontos szerepet játszik. Az adatok, amelyeket a MODIS gyűjt, rendkívül hasznosak az időjárási előrejelzések, a környezetvédelem, a tudományos kutatások és a közönség számára elérhető információk terén.

A MODIS folyamatosan működik és széles körben használják világszerte a környezetvédelem, az időjárási előrejelzések és a tudományos kutatások területén. Az adatok, amelyeket a MODIS gyűjt, számos fontos területen segítenek a Föld megfigyelésében és megértésében.

---

## Slide 15

http://nimbus.elte.hu/kutatas/sat/modis.html

Firoplanktonvirágzás a Fekete-tengerben

(MODIS Terra, 2017.06.08.)

---

## Slide 16

http://nimbus.elte.hu/kutatas/sat/modis.html

A Fekete-tenger és áramlásai

(MODIS Terra, 2017.07.06.)

---

## Slide 17

http://nimbus.elte.hu/kutatas/sat/modis.html

Derült Észak-Olaszország és térsége (MODIS Aqua, 2017.03.08.)

---

## Slide 18

LANDSAT

A Landsat program egy hosszú életű és jelentős földmegfigyelő műholdprogram, amelyet az Egyesült Államok Nemzeti Ûrkutatási Hivatala (NASA) és a Földmegfigyelési Tudományi Társaság (USGS) közösen üzemeltet. A program célja a Föld felszínének rendszeres és folyamatos megfigyelése, a különböző éghajlati változások, környezeti változások és földhasználati változások nyomon követése, valamint a természeti katasztrófák és az erőforráskezelés figyelése.

Az első mindenki által megszerezhető termékeket előállító polgári távérzékelési műholdat a LANDSAT-1-et 1972-ben lőtték fel mint egy hat műholdra tervezett kísérleti program első tagját (mind a műholdat, mind a programot akkor még ERTS-nek hívták és 1975-ben keresztelték át LANDSAT-nak).  Landsat műholdak a következő generációkban indultak, és minden generáció javított technológiai teljesítményt és megfigyelési képességeket hozott magával. A legutóbbi generáció, a Landsat-8 (vagy Landsat Data Continuity Mission - LDCM) 2013-ban indult, és rendkívül magas felbontású multispektrális képeket készít a Föld felszínéről.

A Landsat műholdak műszerei különböző hullámhosszú sávokban rögzítik az adatokat, ami lehetővé teszi a különböző éghajlati, ökológiai és földhasználati jelenségek tanulmányozását. Az adatokat kutatók, környezetvédők, agronómusok, várostervezők és számos más szakember felhasználják a kutatásban és a gyakorlati alkalmazásokban.

---

## Slide 19

Az USGS ingyenesen elérhetővé teszi a Landsat adatokat, így bárki hozzáférhet ezekhez az információkhoz, és felhasználhatja őket saját kutatásokban vagy alkalmazásokban. A Landsat program hosszú távú, folyamatos földmegfigyelést tesz lehetővé, ami segíti az emberiség megértését a Föld változásairól és azok hosszú távú hatásairól.

A Landsat 1, korábban ERTS 1 (Earth Resources Technology Satellite) amerikai földfigyelő műhold, a Landsat program első műholdja. A NIMBUS–4 meteorológia műholdon alapul, annak módosított változata. 1972. július 23-án indították. Ezzel a műholddal vált lehetővé, hogy a Föld felszínéről folyamatosan rendelkezésre álljanak globális távérzékelési adatok. A műhold televíziós képet és multispektrális felvételeket biztosított a földfelszínről.

A műhold tömege 953 kg, ebből a műszerek tömege 150 kg. A kamerákat összefogó test egy alacsony henger (átmérője 1,6 méter), melyre kúpos csővázon (legnagyobb magassága 3,1 méter) helyezték el a napelemeket. Ezek fesztávolsága 3,4 méter. A működést biztosító berendezéseket, üzemanyagtartályt, antennákat, a telemetria (azonnali, illetve mágnesszalagról biztosított képtovábbítás) berendezést, a helyzetstabilizáló egységet. A műhold háromtengelyesen stabilizált, a stabilizálást pörgettyűvel oldották meg. A pályakorrekcióhoz három, hidrazinnal üzemelő korrekciós hajtóművel rendelkezett. Energiaellátását napelemek biztosították, az űreszközhöz elfordítható tengelyen rögzítették a két napelemtáblát. Földárnyékban az energiaellátást nikkel-kadmium akkumulátorokkal oldották meg.

---

## Slide 20

A műhold fő műszere az MSS multispektrális szkenner,[1] amely az elektromágneses spektrum négy tartományát – a látható fény tartományában a kék (0,5–0,6 µm), zöld (0,6–0,7 µm) és narancssárga-piros (0,7–0,8 µm) színt, valamint a közeli infravörös tartományt (0,8–1,1 µm) – érzékeli. Az MSS optomechanikai elven működő eszköz, a keresztirányú nyalábeltérítést forgó tükör biztosította. A keresztirányú pásztázó nyaláb előremozgásból adódó torzulását kompenzációs tükörrendszer küszöbölték ki. Az érzékelőbe jutó elektromágneses sugárnyalábot prizmával bontották fel és az egyes sávokat színszűrők mögött elhelyezett CCD-k érzékelték. Mindegyik sávhoz hat érzékelő tartozott, így egy keresztirányú pásztázással hat sort tapogatott le. Az MSS terepi felbontása 68×83 m. Ezt a felbontást a nyers adatok feldolgozása során 57–60 m-esre módosították. Ezt az tette lehetővé. hogy a sorok között átfedések voltak. Az MSS 185 km széles sávot pásztázott. A nyers adatokból 185×185 km-t lefedő képeket készítettek. Az MSS radiometriai felbontása 6 bites, azaz a műszer 64 különböző intenzitásértéket érzékelhetett. A műholdképek azonosítására a Landsat programhoz kidolgozták a Worldwide Reference System (WRS) koordináta-rendszert.

A műholdat emellett felszerelték még egy RBV (Return Beam Vidicon, magyarul: visszatérő sugárnyalábú vidikon) kamerával is.[2] Az RBV három vidikonnal rendelkezett, amelyek a látható tartomány zöld, piros és közeli infravörös sávját érzékelték. Az egyes spektrális sávok szerinti elkülönítést a vidikonok optikájára szerelt szűrők biztosították. Az RBV által szolgáltatott képeket elsősorban meteorológiai célokra használták fel. Az RBV azonban nem vált be, két heti üzemelés után műszaki hiba miatt 1972. augusztus 5. után használhatatlanná vált. Annak ellenére, hogy a Landsat műholdak fő szenzorának eredetileg az RBV-t szánták és az MSS csak kiegészítő, kísérleti műszerként került a műholdra, a későbbi Landsat műholdak fő műszerévé a multispektrális letapogatók váltak és a Landsat 3-as műhold után az RBV-t már elhagyták.

---

## Slide 21

A szenzorok időbeli felbontása 18 nap, ami azt jelenti, hogy a műhold 18 naponként halad el a Föld azonos pontjai fölött. Ennek biztosítására a műhold napszinkron pályán mozgott.

Az érzékelők által gyűjtött adatokat a műhold a telemetriai rendszerén keresztül a földi állomásokra sugározta. Amikor a műhold a földi állomások vételkörzetén kívül volt, az adatokat mágnesszalagos adatrögzítő mentette, majd a vételkörzetbe érve a műhold lesugározta a földi állomásokra.

A Landsat 2 1975. január 22-én indult, két és fél évvel a Landsat 1 után. A második Landsat még kísérleti projektnek számított, és a NASA üzemeltette.A Landsat 2 ugyanazokat az érzékelőket hordozta, mint elődje: a Return Beam Vidicon (RBV) és a Multispectral Scanner System (MSS).Hét év szolgálat után, 1982. február 25-én a Landsat 2-t a forgásirányítási problémák miatt kivonták a forgalomból; 1983. július 27-én hivatalosan is leszerelték.

---

## Slide 22

A Landsat 3 1978. március 5-én indult, három évvel a Landsat 2 után.

A Landsat-program műszaki és tudományos sikere, valamint a politikai és gazdasági nyomás együttesen vezetett a döntéshez, hogy a Landsat kereskedelmi forgalomba kerüljön. Ennek érdekében a felelősséget a NASA-tól (kutatási és fejlesztési ügynökség) a Nemzeti Óceán- és Légkörkutatási Hivatalhoz (NOAA), az időjárási műholdak üzemeltetésével megbízott ügynökséghez tervezték áthelyezni. Ez az 1979. november 16-án aláírt NSC-54 elnöki irányelv révén történt, amely a NOAA-t bízta meg "a polgári operatív szárazföldi távérzékelési tevékenységek irányítási felelősségével". (Az üzemeltetési irányítás azonban csak 1983-ban került át a NASA-tól a NOAA-hoz).

A Landsat 3 ugyanazokat az érzékelőket hordozta, mint elődje: a Return Beam Vidicon (RBV) és a Multispectral Scanner (MSS). A Landsat 3 fedélzetén lévő RBV műszer 38 m-es felbontású volt, és két RCA kamerát használt, amelyek mindkettő egy széles spektrális sávban (zöldtől a közeli infravörösig; 0,505-0,750 µm) készített képet, nem pedig három külön sávban (zöld, vörös, infravörös), mint elődei.Az MSS továbbra is szisztematikusan négy spektrális sávban gyűjtött képeket a Földről. A Landsat 3 MSS-nek egy ötödik hősáv is része volt, azonban a csatorna röviddel a start után meghibásodott.

1983 márciusában a Landsat 3-at készenléti üzemmódba helyezték; 1983. szeptember 7-én kivonták a forgalomból.

---

## Slide 23

A Landsat 4 1982. július 16-án indult. A Landsat 4 űreszköz jelentősen különbözött az előző Landsat-októl, és a Landsat 4 nem hordozta az RBV műszert.

A Landsat 4 (és a Landsat 5) a Multispectral Scanner System (MSS) műszer mellett egy jobb spektrális és térbeli felbontású érzékelőt is hordozott, azaz az új műholdak az elektromágneses spektrum szélesebb (és tudományos igényű) részét látták, és részletesebben látták a talajt. Ez az új műszer a Thematic Mapper (TM) nevet kapta.

A Landsat 4 TM műszer hét spektrális sávval rendelkezett. Az elektromágneses spektrum kék, zöld, vörös, közeli infravörös, közép-infravörös (2 sáv) és termikus infravörös tartományából gyűjtöttek adatokat.Az indítást követő egy éven belül a Landsat 4 elvesztette két napelemtábláját és mindkét közvetlen lefelé irányuló adókészülékét.

Így az adatok lefelé történő továbbítása nem volt lehetséges mindaddig, amíg a nyomkövető és adattovábbító műholdrendszer (TDRSS) működésbe nem lépett: A Landsat 4 ekkor Ku-sávú adójával adatokat tudott továbbítani a TDRSS-nek, a TDRSS pedig továbbítani tudta ezeket az információkat a földi állomásoknak.

---

## Slide 24

1987-ben, miután a Landsat 5 elsődleges TM X-sávú közvetlen lefelé irányuló lekapcsolási útvonalát egy utazóhullámú csöves erősítő (TWTA) energiaellátási anomália miatt kikapcsolták, a Landsat 4 ismét elkezdte használni a funkcionális Ku-transzmitterét a megszerzett nemzetközi adatok TDRSS-en keresztüli lekapcsolására.

Ez 1993-ig tartott, amikor ez az utolsó megmaradt tudományos adatátviteli képesség a Landsat 4-nél meghibásodott.A Landsat 4-et a 2001-es leszereléséig pályán tartották a háztartási telemetriai parancs- és követési adatok (amelyeket egy külön adatátviteli útvonalon, az S-sávon keresztül továbbított) céljából.Bár a Landsat 4 műholdat a NASA építette és indította el, kezdetben a NOAA felügyelte a műhold üzemeltetését. A Landsat 4 üzemeltetését 1984-ben az Earth Observation Satellite Company (EOSAT) társasággal kötötték meg.

1998-ra a Landsat 4 (és a Landsat 5) üzemeltetési szerződésének irányítása a NOAA-tól az USGS-hez került; az üzemeltetést a magánszektor folytatta 2001 közepéig, amikor a Space Imaging (korábban EOSAT) visszaadta az üzemeltetési szerződést az amerikai kormánynak.A műholdak üzemeltetésének számos átadása ellenére az USGS maradt felelős a Landsat-adatok hosszú távú megőrzéséért a dél-dakotai Sioux Fallsban található Nemzeti Műholdas Földtávérzékelési Adattárában (NSLRSDA).

---

## Slide 25

1984. március 1-jén a NASA fellőtte a Landsat 5 műholdat, az ügynökség utolsó, eredetileg megrendelt Landsat műholdját. A Landsat 5-öt a Landsat 4-gyel egy időben tervezték és építették, és ugyanazt a hasznos terhet hordozta: a Multispectral Scanner System (MSS) és a Thematic Mapper (TM) műszereket.1988-ban a Landsat 5 elsődleges TDRSS adója (Ku-sáv) meghibásodott, majd 1992 júliusában a tartalék Ku-sávú adó is meghibásodott.

Ez a meghibásodás lehetetlenné tette az amerikai adatgyűjtési körön kívül (azaz az amerikai földi vevőantennák hatótávolságán) szerzett adatok továbbítását; a Landsat 5 nem rendelkezett fedélzeti adatrögzítővel, amely a későbbiekben továbbítandó adatokat rögzítette volna.Az MSS műszert 1995 augusztusában kikapcsolták.2011 novemberében a TM műszer egy gyorsan romló elektronikai alkatrész miatt leállította a képfelvételt. Néhány hónappal később a mérnökök újra bekapcsolták az MSS műszert, és új képességeket vezettek be a műszer nyers adatainak a földi állomáson történő bevitelére. 2

012. december 21-én az USGS bejelentette, hogy a Landsat 5 műszert kivonják a forgalomból, miután egy redundáns giroszkóp meghibásodott. A műhold három giroszkópot hordoz a helyzetszabályozáshoz, és kettőre van szüksége az irányítás fenntartásához. 2013 januárjában a Landsat 5 műszereit kikapcsolták, és a műholdat alacsonyabb pályára állították. A küldetés operátorai több égést hajtottak végre, hogy az összes felesleges üzemanyagot felhasználják, és 2013 júniusában a műholdat megsemmisítő pályára állították. Az utolsó parancsot 2013. június 5-én küldték el a jeladó kikapcsolására.

---

## Slide 26

A Landsat 5 túlélve hároméves tervezési élettartamát, 28 évig és 10 hónapig szolgáltatott kiváló minőségű, globális adatokat a Föld felszínéről, ezzel hivatalosan is új Guinness-rekordot állítva fel a "Leghosszabb ideig működő földmegfigyelő műhold" címre.

A privatizáció kora

A Landsat 5 indításának évében a Kongresszus úgy döntött, hogy a földi műholdakat privatizálni lehet (1984 Land Remote Sensing Commercialization Act). A NOAA-t, a Landsat összes műveletéért felelős ügynökséget utasították, hogy keressen kereskedelmi szállítót a Landsat-adatokra. A NOAA az Earth Observation Satellite Company-t (EOSAT) választotta.A szerződés az EOSAT-ot bízta meg a jelenlegi Landsat-adatok archiválásával, gyűjtésével és terjesztésével, valamint a következő két Landsat műhold megépítésével, indításával és üzemeltetésével (állami támogatással).A kereskedelmi hasznosítás nehézkesnek bizonyult; az EOSAT korlátozott kereskedelmi szabadsággal rendelkezett az 1984-es törvény rendelkezései miatt.

E korlátozások miatt a NOAA, majd az EOSAT a képek árát 650 dollárról 3700 dollárra emelte, és korlátozta a továbbterjesztést.  Bár a Landsat-szerű adatok amerikai monopóliuma lehetővé tette ezt a 600%-os emelést, ez a gyakorlat sok adatfelhasználót kizárt.  (Ennek eredményeképpen sok adatfelhasználó áttért a meteorológiai műholdak által rögzített ingyenes, alacsony felbontású szárazföldi adatokra).  1986-ban egy francia Landsat-szerű műhold indítása megtörte az amerikai monopóliumot.

---

## Slide 27

Az EOSAT kereskedelmi forgalomba hozatalának korszakában a Landsat lefedettségi szabványai elmaradtak.  Számos 1984 és 1999 közötti megfigyelés kimaradt, mert nem volt nyilvánvaló és azonnali vevő.  A kereskedelmi adatmarketing esetében csak olyan adatokat érdemes gyűjteni, amelyekre már van vevő, míg egy valódi tudományos küldetés a lehető legtöbb globális adatot gyűjti a jövőbeli tudományos tanulmányok számára.

A Landsat 4 és 5 rendszer kalibrálása és jellemzése is ebben az időszakban esett ki.1989-re, két öregedő műholddal és működési költségvetés nélkül a NOAA utasította az EOSAT-ot, hogy kapcsolja ki a műholdakat (egyetlen kormányzati ügynökség sem volt hajlandó a műholdak további üzemeltetésének finanszírozását biztosítani, az adatfelhasználók pedig nem voltak hajlandóak komoly beruházásokat eszközölni a számítógépes feldolgozó hardverekbe, ha a jövőbeli adatgyűjtés bizonytalan volt).

A programot csak a kongresszus, valamint a külföldi és hazai adatfelhasználók erőteljes tiltakozása és az alelnök közbelépése mentette meg.Tekintettel erre a felháborodásra és a privatizáció váratlan kimenetelére, a Kongresszus elősegítette az 1992. évi Land Remote Sensing Policy Act-et, amely utasította a Landsat Program Managementet, hogy építsen egy állami tulajdonú Landsat 7-et.Két évvel a Landsat 7 indítása után a Space Imaging (korábban EOSAT) visszaadta a Landsat 4 és Landsat 5 üzemeltetési felelősségét az amerikai kormánynak.

2001. július 1-jén, amikor az operatív irányítás hivatalosan visszakerült a szövetségi kormányzathoz, a Space Imaging lemondott a Landsat-adatok kereskedelmi jogáról is, így az USGS az USGS árpolitikájának megfelelően értékesíthette a Landsat 4 és Landsat 5 összes adatát.

---

## Slide 28

1993. október 5-én az EOSAT tulajdonában lévő Landsat 6 az indításkor meghibásodott, miután nem érte el a pályára álláshoz szükséges sebességet.A műhold nem érte el a pályát, mert megrepedt a hidrazin elosztócső. A gyorsítórakétáról való leválasztás szabályosan történt, azonban a megrepedt rakéta üzemanyagkamra megakadályozta, hogy az üzemanyag elérje az apogee kick motort. Ez a hiba azt eredményezte, hogy az űreszköz ahelyett, hogy elegendő energiát gyűjtött volna a tervezett pálya eléréséhez, bukdácsolt. NOAA sajtóközlemény 1995 márciusából).

A Landsat 6 egy továbbfejlesztett tematikus térképezőt (Enhanced Thematic Mapper, ETM) hordozott. Az ETM érzékelő ugyanabban a hét spektrális sávban és ugyanolyan térbeli felbontással gyűjtött volna adatokat, mint a Landsat 4 és 5 TM műszere. Az ETM műszer egy nyolcadik sávot is tartalmazott 15 m térbeli felbontással. A nyolcadik sávot élesítő sávnak vagy pánkromatikus sávnak nevezték. Érzékeny volt az elektromágneses spektrum zöld és közeli infravörös hullámhosszúságú fényre.1993-ban, amikor a Landsat 4 és 5 már túl volt a tervezett élettartamán, a Landsat 6 elvesztése és a készülő Landsat 7 program miatt úgy tűnt, hogy az adathiány küszöbön áll.  A Landsat 5 mégis egészen 2013 júniusáig működött.

---

## Slide 29

A kormány tulajdonában lévő Landsat 7-et 1999. április 15-én sikeresen indították a kaliforniai Vandenberg Légibázis nyugati tesztpályájáról, egy Delta-II típusú hordozórakétával. A Landsat 7 földmegfigyelő műszere, az Enhanced Thematic Mapper Plus (ETM+) a Landsat 4 és 5 rendkívül sikeres Thematic Mapper műszereinek képességeit követi.Az ETM+ olyan további funkciókat is tartalmaz, amelyek a globális változások tanulmányozására, a földtakaró megfigyelésére és értékelésére, valamint a nagy területű térképezéshez sokoldalúbb és hatékonyabb műszerré teszik, mint tervező elődei.

Ezek a funkciók a következők:

15 méteres térbeli felbontású pánkromatikus sáv

fedélzeti, teljes apertúrájú, 5%-os abszolút radiometriai kalibráció

egy 60 m térbeli felbontású termikus IR-csatorna

fedélzeti adatrögzítő

---

## Slide 30

A Landsat 7 műhold vázlata

A Landsat 7 műhold vázlata a Delta II hordozórakéta fedélzetén. Hitel: BoeingA Landsat 7 akkoriban a legpontosabban kalibrált földmegfigyelő műhold volt, azaz mérései rendkívül pontosak a földi mérésekkel összehasonlítva.  A Landsat 7 érzékelőjét "a valaha pályára állított legstabilabb, legjobban jellemzett Föld-megfigyelő műszernek" nevezték.  A Landsat 7 szigorú kalibrációs szabványainak köszönhetően számos durva felbontású érzékelő validálására esett a választás.A Landsat 7 kiváló adatminősége, következetes globális archiválási rendszere és kedvezőbb ára (600 dollár) a Landsat-adatok felhasználóinak nagymértékű növekedéséhez vezetett. 2008 októberében az USGS a Landsat 7 összes adatát ingyenessé tette a nyilvánosság számára (2009 januárjában az összes Landsat-adatot szinte azonnal ingyenessé tették, ami az adatok letöltésének 60-szoros növekedéséhez vezetett).

Gyors tények

Indítás dátuma: április 15., 1999

Állapot: üzemképes a letapogató vonaljavító (SLC) meghibásodása ellenére 2003. május 31.

Érzékelők: ETM+Magasság: 705 km

Dőlésszög: 98,2°

Pálya: poláris, napszinkron pálya.

Egyenlítői átkelési idő: névlegesen 10 óra (± 15 perc) helyi idő szerint (ereszkedő csomópont).

Forgási periódus: 99 perc; ~14,5 keringés/nap

Ismétlődő lefedettség: 16 nap

A kalibrációs diadalnak tekintett Landsat 7 küldetés 2003 májusáig hibátlanul zajlott, amikor egy hardveralkatrész meghibásodása miatt a Landsat 7 képeinek mindkét oldalán ék alakú, hiányzó adatokkal teli területek maradtak.

---

## Slide 31

A Landsat 8 2013. február 11-én indult a kaliforniai Vandenberg Légibázisról a United Launch Alliance, LLC Atlas-V 401 rakétáján, a kiterjesztett hasznos teherhordó burkolattal (EPF). (A Landsat 8 indítása idézőjelben.)

A Landsat 8 műhold hasznos terhe két tudományos műszerből áll - az Operational Land Imager (OLI) és a Thermal Infrared Sensor (TIRS). Ez a két érzékelő a globális szárazföldi tömeg szezonális lefedettségét biztosítja 30 méteres (látható, NIR, SWIR); 100 méteres (termikus); és 15 méteres (pánkromatikus) térbeli felbontással.

A Landsat 8 a NASA és az Amerikai Földtani Intézet (USGS) együttműködésében jött létre. A NASA vezette a tervezési, építési, indítási és pályára állítási kalibrációs fázisokat, amely során a műholdat Landsat Data Continuity Mission (LDCM) néven emlegették.

2013. május 30-án az USGS vette át a rutinüzemeltetést, és a műhold Landsat 8 lett. Az USGS a Föld erőforrás-megfigyelő és tudományos központban (EROS) vezeti a felbocsátás utáni kalibrációs tevékenységeket, a műhold üzemeltetését, az adattermékek előállítását és az adatok archiválását.

---

## Slide 32

Evolúciós előrelépések

A Landsat 8 műszerek a technológia evolúciós fejlődését jelentik. Az OLI a korábbi Landsat-érzékelőket továbbfejleszti a NASA kísérleti EO-1 műholdján repült érzékelő által bemutatott technikai megközelítéssel. Az OLI egy négytükrös teleszkóppal és 12 bites kvantálással rendelkező tolószőnyeges érzékelő. Az OLI a látható, a közeli infravörös és a rövidhullámú infravörös színképsávokban, valamint egy pánkromatikus sávban gyűjt adatokat. Ötéves tervezési élettartammal rendelkezik. Az alábbi ábra az OLI spektrális sávjait a Landsat 7′ ETM+ sávjaival hasonlítja össze. Az OLI két új spektrális sávot biztosít, az egyiket kifejezetten a cirruszfelhők észlelésére, a másikat pedig a part menti zónák megfigyelésére alakították ki.

---

## Slide 33

MSS | Landsat 1-3, Landsat 4-5 | Hullámhossz (nm) | Térbeli felbontás (m)

 | Band 4 - Green | 500-600 | 60

 | Band 5 – Red | 600-700 | 60

 | Band 6 – Near Infrared (NIR) | 700-800 | 60

 | Band 7 – Near Infrared (NIR) | 800-1100 | 60

TM | Landsat 4-5 | Hullámhossz (nm) | Térbeli felbontás (m)

 | Band 1 - Blue | 450-520 | 30

 | Band 2 – Green | 520-600 | 30

 | Band 3 – Red | 630-690 | 30

 | Band 4 – Near Infrared (NIR) | 760-900 | 30

 | Band 5 – Shortwawe Infrared (SWIR) 1 | 1550-1750 | 30

 | Band 6 - Thermal | 10400-12500 | 120 (30)

 | Band 7 – Shortwawe Infrared (SWIR) 2 | 2080-2350 | 30

Landsat műholdak csatornakiosztása

---

## Slide 34

ETM+ | Landsat 7 | Hullámhossz (nm) | Térbeli felbontás (m)

 | Band 1 - Blue | 450-520 | 30

 | Band 2 – Green | 520-600 | 30

 | Band 3 – Red | 630-690 | 30

 | Band 4 – Near Infrared (NIR) | 770-900 | 30

 | Band 5 – Shortwawe Infrared (SWIR) 1 | 1550-1750 | 30

 | Band 6 - Thermal | 10400-12500 | 60 (30)

 | Band 7 – Shortwawe Infrared (SWIR) 2 | 2090-2350 | 30

 | Band 8 - Panchromatic | 520-900 | 15

---

## Slide 35

OLI
TIRS | Landsat 8 | Hullámhossz (nm) | Térbeli felbontás (m)

 | Band 1 – Ultra Blue (coastal/aerosol) | 435-451 | 30

 | Band 2 - Blue | 452-512 | 30

 | Band 3 – Green | 533-590 | 30

 | Band 4 – Red | 636-673 | 30

 | Band 5 – Near Infrared (NIR) | 851-879 | 30

 | Band 6 – Shortwawe Infrared (SWIR) 1 | 1566-1651 | 30

 | Band 7 – Shortwawe Infrared (SWIR) 2 | 2107-2294 | 30

 | Band 8 - Panchromatic | 503-676 | 15

 | Band 9 - Cirrus | 1363-1384 | 30

 | Band 10 – Thermal Infrared (TIRS) 1 | 10600-11190 | 100 (30)

 | Band 11 – Thermal Infrared (TIRS) 2 | 11500-12510 | 100 (30)

---

## Slide 36

A Landsat 9 sikeresen elindult 2021. szeptember 27-én, hétfőn a kaliforniai Vandenberg Űrkutatási Bázisról. A Landsat 9 adatai nyilvánosan elérhetők az USGS-től.A Landsat 9 - a NASA és az amerikai földtani intézet közötti partnerség - folytatja a Landsat-program kritikus szerepét az emberi élet fenntartásához szükséges szárazföldi erőforrások megfigyelésében, megértésében és kezelésében.Napjainkban a globális földtakaró és földhasználat változásának megnövekedett üteme mélyreható következményekkel jár az időjárásra és az éghajlatváltozásra, az ökoszisztémák működésére és szolgáltatásaira, a szén-dioxid-körforgásra és -megkötésre, az erőforrás-gazdálkodásra, a nemzeti és globális gazdaságra, az emberi egészségre és a társadalomra nézve.A Landsat az egyetlen olyan amerikai műholdrendszer, amelyet úgy terveztek és üzemeltetnek, hogy a globális földfelszínt ismételten megfigyelje mérsékelt léptékben, amely a természetes és az ember okozta változásokat egyaránt mutatja.

---

## Slide 37

A Sentinel-2 (S2) A és B, 10 m-es felbontással, heti visszatérési gyakorisággal és a felhőalapú számítástechnikai platformokon, például a Google Earth Engine-en keresztül nyilvánosan hozzáférhető adatokkal megoldást kínálnak a kistermelői mezőgazdasággal rendelkező régiók értékelésére

A zöld vegetáció spektrális visszaverődési tulajdonságai nyomon követhetőek, a Normalizált Különbség Vegetációs Index (Normalized Difference Vegetation Index - NDVI) használatával.

Az NDVI használata egyike a tápanyag- és vízgazdálkodás számos megoldásának, amelyek a fotoszintetikus aktivitáshoz kapcsolódó pigmentaktivitás mérésén alapulnak.

Az NDVI a fotoszintetikusan aktív növényzet mutatója, értéke pedig egybeesik a terület növényzeti borítottságának fajlagos klorofilltartalmával és biomassza mennyiségével

Emellett különböző proximális szenzorok alkalmazásai is rendelkezésre állnak a fotoszintetikus aktivitással kapcsolatos pigmentek meghatározására

Sentinel

---

## Slide 38

Regionális és farm szintűtermésbecslés

A növényzet spektrális visszaverődése és a terméshozam összefüggésére gyakorolt hatások eloszlásának csökkentése érdekében egyes kutatók távolságalapú vegetációs indexeket, például a Talajhoz Igazított Vegetációs Indexet (Soil Adjusted Vegetation Index - SAVI) alkalmaznak

A SAVI alkalmazható az NDVI korrigálására, olyan területeken, ahol a növénytakaró alacsony

A Továbbfejlesztett vegetációs index (Enhanced Vegetation Index-EVI) az NDVI javítására fejlesztették ki a vegetációs jel optimalizálásával és a magas levélfelület-indexszel (Leaf area index-LAI) rendelkező területeken. Az index a kék visszaverődési tartományt használja a háttérben lévő talaj jelek korrekciójára és a légköri hatások, köztük az aeroszol szóródás csökkentésére. Az EVI értékeknek 0-1 között kell mozogniuk a vegetációs képpontok esetében. Az olyan világos jellemzők, mint a felhők és a fehér épületek, valamint a sötét jellemzők, mint a víz, anomális pixelértékeket eredményezhetnek

A Zöld normalizált vegetációs különbségindex (Green NDVI) hasonló az NDVI-hez, azzal a különbséggel, hogy a vörös spektrum helyett a zöld spektrumot méri a 0,54-0,57 mikron közötti tartományban. A növénytakaró fotoszintetikus aktivitásának a mutatója, leggyakrabban a növényi levelek nedvesség tartalmának és nitrogén koncentrációjának értékelésére használják olyan multispektrális adatok alapján, amelyek nem rendelkeznek szélsőséges vörös csatornával. Az NDVI indexhez képest érzékenyebb a klorofill koncentrációra.

A Normalizált különbség vörös él index (Normalized Difference Red Edge-NDRE) egy, az NDVI-hez hasonló index, különbsége, hogy a termés egészségi állapotában bekövetkező eltéréseket előrehaladottabb állapotokban is képes észlelni. Ennek oka, hogy vörös szegélyű fényt (red edge) használ, amely sokkal mélyebbre hatol a levelekbe, mint a vörös fény

---

## Slide 39

Regionális és farm szintűtermésbecslés

A termés becslése során az NDVI idősorok zajosságának a csökkentéséhez szükség van egy simítási folyamatra, a szakirodalomban erre többféle technika is rendelkezésre áll

ATKINSON et al., (2012) egy összehasonlító tanulmányban, amely több, általánosan használt szűrővel foglalkozott, kimutatták, hogy a "Whittaker simító" magas eredményeket ad különböző zajszintek és különböző vágási minták esetén.

A simítás mellett a terméshozamok távérzékelt képekkel történő sikeres modellezésének és becslésének másik korlátozó tényezője a képmaszkok meghatározása.

Amennyiben a termőterület nem ismert, az NDVI és a terméshozam közötti kapcsolat nem nyújt információt a végső terméshozamról

A termőföld maszkolásáról akkor beszélünk, amikor minden kellően megművelt pixel bekerül a maszkba, függetlenül a terménytípustól, bizonyítottan javítja a terméshozam becslését és előrejelzését

A termőföld maszkokat általában meglévő földhasználati/földborítási térképekből származtatják.

---

## Slide 40

Regionális és farm szintűtermésbecslés

Amikor a maszkolást több éves képfelvételekre alkalmazzák, számos nehézség adódhat.

Az egyik fő probléma a vetésforgó széles körben elterjedt gyakorlatával kapcsolatos, amikor egyetlen szántóföldi maszk nem lenne megfelelő  Ezen okok miatt általában a közvetlen NDVI/termés regressziónak csak bizonyos feltételek mellett van értelme.

REMBOLD et al. (2013) pontos áttekintést adott a biomassza és a terméshozam becslésének a módszeréről. Két fő módszert alkalmaztak, az első a műholdas távérzékelési adatok beépítése a meglévő vagy fejlett növényfiziológiai és növénynövekedési modellekbe.

Az általános stratégia második módszere a műholdas távérzékelés és a terméshozamok közötti közvetlen matematikai összefüggések használata.

Egyes kutatások során csak műholdas távérzékelési adatokat használnak a kalibráláshoz jelentett termés statisztikai adatokkal, míg mások a távérzékelési mutatók becslését javítják a meteorológiai és agronómiai adatoknak a modellekbe való beillesztésével