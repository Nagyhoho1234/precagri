# IrriCad Tutorial 1.4.5.-Using Computer Selection of Fittings, Simple K-Line Design

> Source: `Gyakorlat\Irricad tutorial\IrriCad Tutorial 1.4.5.-Using Computer Selection of Fittings, Simple K-Line Design.pptx`

---

## Slide 1

EGYSZERŰ K-VONALAS KIALAKÍTÁS

---

## Slide 2

A RENDSZER MEGRAJZOLÁSA

1. Nyissa meg a K-line.dez mintát a File|Open menüpont kiválasztásával, és jelölje ki a kívánt mintát. Kattintson a [Open]. This is the outline of a property. Az ingatlan bal oldala K-line rendszereken keresztül lesz öntözve.

2. Ez a terv a mezőgazdasági adatbázisunkat, az Agricultural.mdb-t használja, és előfordulhat, hogy meg kell keresnie az \IRRICAD Pro V16\Designs mappában vagy ott, ahová a Training mappát mentette.

3. Jelölje ki a jelenlévő tömör rajzvonalat az Select Object. Konvertáljon fővonalas csövekké a Mainline|Pipe. Hagyja a“Pipe Properties” értéket Computer Selected. Majd [OK]. A kiemelt vonalak fővonalas csövekké lesznek konvertálva.

4. Közelítsen a kút területére a Zoom|Window. Helyezze el a kutat a Mainline|Water Supply, használatával, minden mezőt hagyjon 0.

---

## Slide 3

5. A rajzvonalak az “Temporary” réteg, így ezeket ki lehet kapcsolni, miután a fővonalat megrajzoltuk, ha kiválasztjuk és letiltjuk a “Show” jelölőnégyzet a TEMPORARY réteg a Layer Bar a képernyő jobb oldalán vagy a Settings|Layers.

6. Válassza a Settings|Miscellaneous és változtassa meg a “Design Size” Large-ra. Majd [OK].

7. Menjen a Settings|Names és változtassa meg a “Default Zone Name” Zone No. ~~~ to Hydrant ~~~. Majd [OK].

8. Válassza a Zone|Control Valve és válassza a Camlock 50mm Hydrant. Majd [OK]. Helyezzen el egy szabályozószelepet a függőleges fővezeték csövek mind a négy végére.

---

## Slide 5

Egy nem összekapcsolt szóróvonalat fogunk használni, hogy megrajzoljuk a K-lines. Ne feledje, hogy a csatlakoztatás nélküli szóróvezeték egyszerűen csak egy eszköz, amellyel egy mozdulattal egyenletesen elosztott szórófejek és csövek húzhatók. Húzzuk K-lines nem összekapcsolt szóróvezetékekként, mivel minden egyes szóróvezetéken csak kis számú szórófej van.

8. Válassza a Zone|Sprayline és hagyja a csövet a “Computer Selected” (kiválaszthatja a csőméretet, de ha szeretné, hogy a csövek kombinációja 40mm és 32mm LDP cső, akkor hagyhatja, hogy IRRICAD tervezze meg. Azt is tudom, hogy nagy az esélye annak, hogy az IRRICAD ezeket a csőméreteket fogja kiválasztani a K-vezetékekhez, így gyorsabb hagyni, hogy az IRRICAD tervezze meg őket, és később elvégezni az esetleges változtatásokat, mint megpróbálni kézzel kitalálni, hogy a csőméret változásának hol kell megtörténnie).

9. Válassza a K-Line Naan 5022 a “Sprinkler” és a Orange 2.8mm a “Nozzle” ehhez a különleges kialakításhoz. Használja a “Pressure” 30m. Ne válasszon ki egy “Riser”, hanem adja meg a “Outlet spacing” 15m.

---

## Slide 6

A rajzolásnak két módja van K-lines:

A. Tudja, hogy milyen hosszú a vontatótömlő hossza az egyes pl. 50m (a karám leghosszabb hossza alapján), és ezt adja meg, mint a “Offset” a Sprayline dialógusban. Most, amikor minden egyes K-line a tűzcsapnál kezdődik, az első 50m csak tömlő lesz. Törölje az extra kivezetéseket és a csövet a K-line végén, hogy a megfelelő számú hüvelyt (gumót) kapja.

B. Rajzolja meg a saját K-line először (nem “Offset” a párbeszédpanelben) a karám legtávolabbi széle mentén. Törölje a vízcsaphoz legközelebbi végén lévő extra kifolyókat (outlets) és csöveket (pipe). Válassza ki a Zone|Pipe és húzzuk be a húzótömlőt, csatlakoztatva minden egyes K-line a tűzcsaphoz. Ezt a módszert általában akkor használják, ha nem ismeri a vonótömlő szükséges hosszát, vagy ha a vonótömlő hossza az egyes szóróvezetékeknél változik.

Ehhez a kialakításhoz a második módszert fogjuk használni, mivel a húzótömlő hossza változik.

10. Törölje a jelölőnégyzetet a “Connected”. Majd klikk a [Options] gombot, és győződjön meg róla, hogy a “Fixed Spacing” opció be van jelölve. Majd [OK] mindkét párbeszédpanelen. Egy üzenetet fog kapni a kimeneti távolságról, mivel az kevesebb, mint 40% (ahol 50% a fej-fej közötti távolság).

---

## Slide 7

Használja a  Zoom|Window a bal felső tűzcsap területére való ráközelítéshez. Rajzolja meg az első K-line a kerítés felső vonala mentén, a túlsó végétől kezdve, ügyelve arra, hogy ezen a vonalon legalább 7 hüvely legyen (a karám mérete, a szükséges csapadék mennyisége stb. alapján). Fejezze be a K-line azáltal, hogy kiválasztja RightClick|Restart. Most törölje az összes felesleges hüvelyt vagy csőhosszúságot a tűzcsaphoz legközelebbi oldalon. Válassza ki a  Zone|Pipe és csatlakoztassa az utolsó locsolót a tűzcsaphoz.

---

## Slide 8

Ez a tűzcsap is rendelkezik egy K-line az ellenkező irányba fut, 8 gumival rajta. Most is adj be két K-lines a bal alsó tűzcsaphoz, mindegyikhez 7 hüvelyt, mint ahogyan a képen van. Használhatja a Reports|Show Flow és húzzon egy lasszót a K-line a lasszón belüli kimenetek számának meghatározásához. Ez is gyorsabb a rajz az összes K-lines, győződjön meg róla, hogy mindegyikben van legalább a szükséges hüvelyekből, majd törölje a felesleges kivezetéseket és csöveket, majd húzza be a vonótömlőt. A teljes szóróvezetéket a blokkjában való elhelyezéshez a következőkkel mozgathatja el Modify|Select|Window és Modify|Move.

---

## Slide 9

Ismételje meg a folyamatot a fennmaradó két tűzcsapnál, mindkét tűzcsapból két K-lines és minden K-lines 7 hüvely van.

---

## Slide 10

A TERVEZÉSI FOLYAMAT

Válassza a Design|Zone Design|LP Design a K-lines méretezéshez. Az IRRICAD 40 mm-es kis sűrűségű cső és 32 mm-es kis sűrűségű cső kombinációját választotta.

A legtöbb K-lines rendszert úgy kezelik, hogy az összes K-lines egyszerre fut. Válassza ki Design|All Zone a One System Flow. A táblázatnak úgy kell kinéznie, mint az ábra, ahol mind a négy zóna együtt működik.

---

## Slide 11

Ha elégedett a zónatervezés eredményeivel, és nincs szükség változtatásra, futtassa le a Detailed Analysis. A futtatás érdekében Zone Detailed Analysis először állítsa be a szelepnyomást a Design|Zone Design Configuration. A “D/S Valve Pressure” coszlopban adja meg a nyomást, amelyet a “Actual Valve Pressure” oszlopba. Most futtassa a Zone Design|Detailed Analysis a zónatervezési eredmények véglegesítése. Ellenőrizze a Zone reports.

Válassza ki a Design|Mainline Design|LP Design a fővezeték méretezéséhez.

Mivel a K-line tűzcsapok általában nem rendelkeznek nyomásszabályozással, ha túl nagy nyomás érkezik a fővezetékből, ez a nyomás közvetlenül a kimeneti nyílásokba áramlik. Az IRRICAD-ban minden szabályozószelepről feltételezzük, hogy rendelkezik valamilyen módon a nyomás szabályozására. A gyakorlatban ez nem mindig lehetséges, és ezért az ebből eredő áramlás növekedése miatt ez a rendszer más részein problémákat okozhat, ha a kimenetek nem nyomáskiegyenlítő vagy áramlásszabályozottak. Ez a következőképpen elemezhető:

Állítsa be a vízellátási nyomást. Kattintson duplán a vízellátás szimbólumra (water supply), és adja meg a vízellátás tervezési magasságát és a maximális magasságot 60 m-nek, mint a vízellátásból érkező beállított nyomást, esetleg a fejműben lévő PRV miatt vagy egy öntözőrendszerből származó garantált nyomásként.

Futtassa a Mainline Design|Analyze. Ellenőrizze a hidránsok előtti nyomást a Mainline Summary Report és ezt a nyomást mínusz a szelep fejveszteségét adjuk meg a“D/S Valve Pressure” a Design|Zone Design Configuration. Futtassa a Zone Design|Detailed Analysis majd futtassa újra Mainline Design|Analyze.

---

## Slide 12

A fővonal tervezése során hibaüzenetet kell látnia, amely szerint “Insufficient pressure available for control valves”. Ez azt jelenti, hogy a megnövekedett áramlás és a nagyobb nyomásveszteség miatt a 60 m-es indulási nyomás nem elegendő. Az elképzelés az, hogy folyamatosan változtatni kell a “D/S Valve Pressure” amíg meg nem találjuk az egyensúlyt.

Ellenőrizze a nyomást a tűzcsapoktól felfelé a Mainline Summary Report és adjuk meg ezt a nyomást mínusz a szelep fejveszteségét, mint a “D/S Valve Pressure” a Design|Zone Design Configuration. Futtassa a Zone Design|Detailed Analysis majd futtassa újra Mainline Design|Analyze.

Ismételje meg a lépést, amíg a nyomások egyensúlyba nem kerülnek - azaz a vízellátás nem tudja biztosítani a szükséges nyomást a szükséges áramlások alapján. Megjegyzés: ha ugyanezt az eljárást a fővezetéki kifolyókra (fúvókákkal - nem igénybevételi pontokkal) alkalmazzuk, használjuk a következőket Zone Design|Analyze and Mainline Design|Detailed Analysis.

---

## Slide 13

FEJLETT K-LINE KIALAKÍTÁS

Mi van akkor, ha van néhány K-vonalú tűzcsap, amelyet nem használnak? Lehet, hogy van 10 k-line, de 15 tűzcsapja, attól függően, hogy a gazdaságban hol akarja az öntözést különböző évszakokban összpontosítani.

A szerelvények és anyagok szempontjából ezeket a tűzcsapokat a tervben szeretné feltüntetni, de fizikailag  a tervezési folyamat során semmit sem fognak csinálni. Ha ugyanazt a hidránt használnánk (a Control Valves-től), és  kihagynánk a k-lines csatlakoztatását, akkor az IRRICAD azt fogja mondani, hogy egy adott tűzcsap (vagy zóna) nem rendelkezik semmilyen  kivezetések, és nem tudja befejezni a tervezést.

A megoldás az, hogy a hidráns másolatát a Misc. Hydraulic adatbázisban. Ez azt jelenti, hogy amikor a terven a megfelelő szerelvények és anyagok lesznek kiválasztva, de a Design nem fog panaszt tenni, mivel a Misc.  Hydraulic objektumok bárhová elhelyezhetők a terven, feltéve, hogy a megfelelő adatbázisból vannak kiválasztva.  legördülő listából választjuk ki, és a megfelelő csőtípushoz (Zone vagy Mainline) csatlakoztatjuk.

Ha azonban a cső méretezéséhez az IRRICAD-ra van szüksége, vagy hidraulikai jelentést kell készítenie erre a szakaszra vonatkozóan,  adja meg a tűzcsapokat és a Mainline|Outlet igénypontokat.

---

## Slide 14

FŐVONALI TERVEK

A fővezeték kialakítása lehet bármilyen csővezeték-rendszer a vidéki vízellátásból, a törzsvízhálózatból stb.

A különbség a fővezeték tervezése és az általunk korábban vizsgált tervek között az, hogy a fővezeték tervezése a szelepet és a kivezetést egyben tartalmazza. Normális esetben egy rendszer vízellátásból, néhány fővezetékcsőből, vezérlőszelepekből, néhány zónacsőből és zóna kimenetekből áll, ahol a vezérlőszelepek a zóna és a fővezeték közötti kapcsolatot és az egyes zónák be-/kikapcsolásának vezérlését szolgálják. A fővezetékes kialakításban van egy  vízellátás, fővezetéki cső és fővezetéki kivezetések. Az IRRICAD minden egyes fővezetéki kimenetet szelep-fejes kimenetnek tekint - azaz saját be-/kikapcsoló vezérléssel rendelkezik. Ezért minden egyes fővezeték-kivezetés egyben zóna és vezérlőszelep is. Az IRRICAD tervezési elvei nem változtak; egyszerűen csak a zónaelemek és a vezérlőszelep egyetlen objektumba tömörültek.

A fővezetéktervezés tervei és elemzése szempontjából a zónatervezésre továbbra is szükség van a futtatás előtt a fővonal tervezési lehetőségei előtt.

---

## Slide 15

KERESLETI PONTOK FELHASZNÁLÁSÁVAL

A keresleti pontokat leggyakrabban a fővonali tervekben használják. Az igénypontok gyakori alkalmazása lehet a nagy golfpályák tervezése során, ahol ismert, hogy mekkora nyomásra és áramlásra van szükség bizonyos pontokon, vagy a nagy mezőgazdasági tervezések során, ahol egy hidránsnak meghatározott nyomásra és áramlásra van szüksége.

Az igénypontok csak akkor hasznosak, ha ismerjük az adott ponton szükséges nyomást és áramlást. Ne feledje: hogy a hidraulikai elemzés csak annyira helyes, mint az Ön által megadott információk. Az igénypontok felhasználhatók egy gyors fővezeték-elemzéshez. Ne feledje, hogy az igénypontok nem rendelkeznek nyomás/áramlás kapcsolattal és egyszerűen az Ön által megadott nyomást és áramlást fogják szolgáltatni, az adatbázisban az adott pontra meghatározott határértékekkel együtt. igényponthoz. Ezért nincs előnye a Detailed Analysis (részletes elemzés) lefuttatásának a tényleges áramlás megállapítására. a bejövő nyomás alapján. Ez egyes terveknél igen kritikus lehet, különösen akkor, ha a vízellátás nyomás (akár megadott, akár számított, ha egynél több zóna működik egyszerre) meghaladja a vízvezeték-nyomást. a nem nyomáskompenzáló kibocsátókhoz szükséges minimális nyomást.

---

## Slide 16

VIDÉKI VÍZELLÁTÁS

Kattintson duplán a Irricad icon vagy válassza a Start|Programs|Irricad|IRRICAD Pro 16és indítsa el az IRRICAD. Ha fut az IRRICAD válassza a  File|New hogy tiszta képernyővel kezdjen

Settings|Irrigation – Design Specific [Browse] a bemutató adatbázishoz Tutorial.mdb.

Menjen a Units tab és klikk a [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ehhez a bemutatóhoz módosítsa a “Outlet Flow”-t lph-ra.

---

## Slide 17

A RENDSZER ELRENDEZÉSÉNEK RAJZOLÁSA

Válassza a Mainline|Water Supply és helyezze a vízkészletet a képernyőre, a jobb oldalhoz közel. Hagyja a bejegyzéseket 0, hogy az IRRICAD kiszámítja a rendszer szolgálati idejét az Ön által rajzolt rendszerhez. Kattintson [OK] az elfogadáshoz és a párbeszédpanel bezárásához.

Válassza a Mainline|Pipe. Hagyja a csövet a “Computer Selected” hogy az IRRICAD kiválasztja az Ön számára a csőméretet. Kattintson a [OK] és kattintson a vízvezeték közepére a cső kezdőpontjának elhelyezéséhez (balra kattintva a képernyőn). A cső a kurzorral együtt gumiszalagot fog húzni, amíg el nem helyezi a cső végpontját vagy következő pontját (ha a cső hajlított). A cső eszköz olyan, mint egy folyamatos vonal eszköz, és gumiszalaggal fog haladni a pontok között, amíg a cső végét ki nem választja a következő elem kiválasztásával Right-Click|Restart

Válassza a Mainline|Outlet és válassza a Demand Flow. Ezt a fajta kivezetést nevezzük Demand Point. Nem rendelkezik nyomás/áramlás kapcsolattal, hanem egyszerűen csak lehetővé teszi, hogy megadjuk az adott ponton szükséges áramlást és nyomást. Adja meg a 30m és 5m3 /h. Majd [OK].

---

## Slide 18

Kattintson a bal gombbal arra a fővezetékcsőre, ahol keresleti pontot vagy csomópontot kíván elhelyezni. A kimenet automatikusan csatlakozik a csőhöz. Minden egyes kimenethez zónanevet kell rendelnie. Fogadja el az alapértelmezett neveket minden egyes elhelyezett csomóponthoz. Helyezzen el 3-4 kimeneti pontot az ábrán látható módon.

---

## Slide 19

Tervezés

Válassza a Design|Check Outlet Connectivity győződjön meg arról, hogy minden kimenet a fővezetékeken keresztül csatlakozik a vízellátáshoz. Ha nem kap üzenetet, folytassa a tervezést.

Ha mégis kap üzeneteket, ellenőrizze, hogy nem látszik-e fekete csőcsatlakozás, ahol a vízellátás vagy a kifolyók a csövekhez csatlakoznak. A csövekhez csőcsatlakozásokra van szükség, de ahol pontszerű objektumok csatlakoznak, ott a csomópontnak el kell tűnnie. Ha egy kivezetés nincs csatlakoztatva, jelölje ki a kivezetést a következő menüpont kiválasztásával Modify|Select Object és kattintson a konnektorra. Ezután válassza ki Modify|Move és mozgassa a kivezetést addig, amíg a kivezetés közepe a fekete csomópont közepére nem kerül, majd kattintson a bal gombbal. A fekete csomópont eltűnik, amikor a konnektor csatlakoztatva van. Ha továbbra is problémái vannak, győződjön meg róla, hogy az alapértelmezett bepattintási mód a Settings|Snap a következő értékre van állítva“Connect”

Annak ellenére, hogy a tervben csak fővonalelemek vannak jelen, a zónákat még mindig elemeznünk kell, hogy a fővonal tudja, mire lesz méretezve vagy elemezve. Válassza ki a Design|Zone Design|Analyse. Ennek elég gyorsnak kell lennie.

---

## Slide 20

Ha az összes konnektor elhelyezése megtörtént, meg kell mondanunk IRRICAD hogyan kell a rendszert működtetni. Ezt nevezzük Management. Ha az összes csomópontot egyszerre kell működtetni (ami a vidéki vízellátó rendszerek esetében feltételezhetően a szokásos vagy a legrosszabb forgatókönyv), akkor válassza ki a Design|Assign All Zones to One System Flow. IRRICAD automatikusan kitölti a táblázatot 1 rendszeráramlással, amely alapértelmezés szerint 1 órán keresztül fut (a futási idő nem fontos, csak azt szeretnénk tudni, mi történik, amikor fut), és az 1. rendszeráramláshoz rendelt összes zónával. Majd [OK].

---

## Slide 21

Most válassza a Design|Mainline Design|LP Design. LP design egy olyan számítógépes tervezési lehetőség, amely a csöveket a kimenetnél szükséges nyomás alapján választja ki.

Most tekintse meg a jelentéseket.

Mivel ez egy fővonalas terv, a fővonalas tervezési jelentések lesznek a leghasznosabbak. Válassza a Reports|Mainline Design Reports|System Duty Report. IRRICAD jelenti az Ön által tervezett rendszer működtetéséhez szükséges vízellátási nyomást és áramlást. A szivattyú ezen adatok alapján méretezhető. A Mainline Full Report hasznos, ha a csövekben lévő sebességet, a csövek hosszát és a nyomáskülönbséget szeretné megismerni. A Mainline Summary Report összefoglalja a zóna vezérlőszelepénél a tényleges és a szükséges nyomást. A Mainline Pipe Report felsorolja a csövekben lévő nyomásokat, valamint a csövek kezdő- és végpontjának magasságát.

---

## Slide 22

VARIÁCIÓK

Rajzoljon néhány kontúrt vagy pontmagasságot a terven. A magassági információk importálhatók a File|Import Contours. Ne feledje, hogy a magassági adatoknak az összes hidraulikus bemeneti adatot át kell ölelniük. Most tervezze újra a rendszert, és tekintse meg a jelentéseket.

A csövek méretezése Design|Mainline Design|Velocity Design. A maximális fővezetéki sebességet a Design|Design Parameters|Hydraulic Parameters. Ne feledje, hogy Velocity Design nem tud arról a nyomásról, amelyet a kimeneti nyíláson próbál elérni. Egyszerűen olyan csőméretet választ, amely a lehető legközelebb van a beállított maximális megengedett sebességhez.

Futtassa a Design|Computer Selection of Fittings. IRRICAD minden egyes csomóponthoz talál szerelvényeket.

Ne feledje, hogy nem kell meghatározott sorrendben elrendeznie a terveket. Elsőként elhelyezheti a csomópontokat, majd a csöveket, ha szeretné. Az IRRICAD nagyon rugalmas egészen addig a tervezési szakaszig, ahol irányításra van szükség, majd zónatervezés, aztán szabályozószelep-elemzés, majd a fővezeték tervezése ebben a sorrendben. Ne feledje, hogy a bemutató adatbázisban elérhető elemek csak egy kis részét képezik a teljes IRRICAD adatbázisokban elérhető elemeknek. Az adatbázisok is könnyen módosíthatók vagy kiegészíthetők.

---

## Slide 23

EGY EGYSZERŰ MOZGATHATÓ ÖNTÖZŐBERENDEZÉS

Miután megrajzoltuk vagy importáltuk a szükséges háttérinformációkat, itt az ideje a rendszer elrendezésének.

Mivel ez egy fővezetékes konstrukció, az összes hidraulikus elemet a Mainline menü a bemenethez. A Sprayline eszköz használható a tűzcsapok helyes elhelyezéséhez. Ebben a konstrukcióban nem használnak vezérlőszelepeket, mivel a Mainline Outlets a be/ki kapcsoló.

Nyissa meg a Travelling Irrigator-t a tervezés kiválasztásával File|Open és válassza a Travelling Irrigator.dez filet. Jelölje ki a fájlt, és kattintson a [Open]. Ez a terv a mezőgazdasági adatbázisunkat használja Agricultural.mdb és lehet, hogy keresni kell a  \IRRICAD Pro 16\Design mappába vagy oda, ahová a Training folder. Ez a terv mutatja az ingatlan körvonalát és a javasolt fővonal elhelyezését.

Kezdjük azzal, hogy a vízkészletet a főtömb közepén (a 345,331-es koordinátáknál) lévő pontmagasság tetejére helyezzük. Hagyja a mezőket 0 értéken, így az IRRICAD kiszámítja helyettünk a rendszer vámját.

---

## Slide 24

Válassza a Mainline|Sprayline (alternatívaként kiválaszthatja a Mainline|Outlet, helyezze el a konnektorokat, majd csatlakoztassa Mainline|Pipe). Hagyja a csövet“Computer Selected” és válassza a “Sprinkler” mint TurboRain Irrigator. Válassza a “Nozzle” a 38L/S 360 és hagyja a “Pressure” mint 24m. A módszer, amelyet ehhez az utazó öntözőberendezéshez használunk, lehetővé teszi, hogy a turbinán keresztüli nyomásveszteség kb. 7m, 3m magassági emelés a gémhez és 14 m üzemi nyomás a tényleges szórófejnél (Nelson Rotators) (7+3+14 = 24m). Írja be a “Radius” 105m. Válassza a 200m 127mm Angus hose (+2m) a “Riser” vagy kimeneti csatlakozó. Ehhez a tételhez a nyomásveszteség-számításhoz további 2 m-t adunk hozzá, hogy fedezze a tűzcsapok veszteségeit vagy más minimális veszteségeket. Adja meg a “Outlet Spacing” 105m. Majd klikk az [Options] gombot, és távolítsa el a “Fixed Spacing” jelölőnégyzetet, hogy a tűzcsapok egyenletesen legyenek elhelyezve a fővezeték hosszában. Klikk [OK] mindkét párbeszédpanelen (vegye figyelembe, hogy 2 figyelmeztetést fog kapni, amelyeket figyelmen kívül hagyhat. Ezek csupán figyelmeztető üzenetek az elvárt távolságról, nem hibaüzenetek - kattintson a [Yes] figyelmen kívül hagyni).

---

## Slide 25

Kezdje a szóróvonalat a bal szélső függőleges vonal tetejénél, és fejezze be a szóróvonalat a bal szélső vonal aljánál. Válassza ki a Right-Click|Restart a cső befejezéséhez. A szóróvezeték automatikusan el lesz nevezve Sprayline 1 - ^^, ahol minden egyes kihelyezett kimenetet úgy hívnak Sprayline 1 – 1, Sprayline 1 – 2 és így tovább.

Válassza a Mainline|Sprayline újra, és változtassa meg a “Radius” és “Outlet Spacing” 100m. Majd [OK]. Kezdje a következő szóróvonalat balról a 3. függőleges vonallal. Most már 5 tűzcsapnak kell itt lennie Sprayline 2 – 1, Sprayline 2 – 2 és így tovább. Végül futtassa a rövid permetezővonalat az utolsó függőleges vonalon. 3 tűzcsapnak kell lennie, amelyek neve Sprayline 3 – 1, Sprayline 3 – 2 és Sprayline 3 – 3.

---

## Slide 26

Most válassza a Mainline|Pipe és a csövet a megadott vonalak mentén futtassa, összekötve a meglévő tűzcsapokat és csöveket egymással. Csatlakoztassa a vízellátást a legközelebbi csőhöz az ábra szerint.

---

## Slide 27

Mivel ez egy fővezeték-tervezés, csak a zónát kell elemeznünk, mivel nincs méretezendő zónacső. Válassza ki a Design|Zone Design|Analyse.

Válassza a Design|Assign Each Zone a Unique System Flow mivel minden egyes tűzcsap külön-külön fog működni (csak egy öntözőberendezés tulajdonában). Az ábra szerint 15 rendszeráramlás van - 1 minden zónához / hidránshoz. Majd [OK].

---

## Slide 28

Mivel ez egy hurkolt rendszer, Velocity Design kell használni a csövek méretezésénél. Válassza ki a Design|Mainline Design|Velocity Design.

Ne feledje, hogy Velocity Design csak a csőméreteket választja ki a maximális fővezetéki sebesség alapján (a lehető legközelebb próbál kerülni a maximumhoz). Emiatt nem ritka, hogy a kimeneti nyílások nyomás alatt vagy fölött vannak. A TurboRain Az itt használt kimeneti nyílás tűréshatára 5%-kal a párbeszédpanelben megadott névleges nyomás (24m) alatt és 90%-kal felette van. Ez a tűréshatár az adatbázisban szigorítható az adott kimenethez. Sok esetben Velocity Design egy kiindulási pont, és manuálisan módosíthatja a csöveket, amíg elégedett nem lesz az eredménnyel.

---

## Slide 29

EGYNÉL TÖBB ÖNTÖZŐBERENDEZÉS FUT EGYSZERRE

Ha a fenti ingatlanon egynél több öntözőberendezés van, akkor bármelyik két tűzcsap működhet egyidejűleg.  Mivel 15 hidránsunk van, és a két öntöző bárhol működhet, az ingatlantulajdonos szerint elemeznünk vagy terveznünk kell ezeket a helyzeteket. Elég hosszú folyamat lenne megpróbálni elemezni a következő helyzeteket a két öntözőberendezés minden elképzelhető kombinációját, ezért az úgynevezett részleges irányítást alkalmazzuk.

A részleges kezelés lehetővé teszi számunkra, hogy kiválasszunk néhány olyan kombinációt, amelyet a "legrosszabb esetnek" tekintünk. Ez a  lehet, hogy az öntözők a lehető legtávolabb dolgoznak egymástól, egymás mellett, a birtok túlsó végén, vagy közel egymáshoz.  a vízellátáshoz közel (ha a túl nagy nyomást tekintjük a legrosszabb esetnek).

Úgy döntöttünk, hogy 8 legrosszabb esetre vonatkozó forgatókönyvünk lesz, ezért 8 rendszeráramlásunk van. Az első forgatókönyvünk a következő lesz  3-1 és 1-1 együttesen működik, a második a 3-1 és 1-7 együttesen működik. Ez a két forgatókönyv azt az esetet fedi le, ha a tűzcsapok egymástól távol működnek. A következő esetek azok lesznek, ha az öntözők  azonos területen dolgoznak, pl. 3-1 és 3-2, 1-1 és 1-2, 1-1 és 1-7, 2-1 és 2-2.

---

## Slide 30

Most, hogy világosan kijelöltük a rendszeráramlásainkat, meg kell szerkesztenünk a Design|Other Management Options/Assign System Flows to Zones táblázatot úgy, hogy csak a fenti zónák / tűzcsapok működjenek minden egyes kiosztott rendszeráramláson az ábrán látható módon.

---

## Slide 31

Klikk [OK] és klikk [Yes] a figyelmeztető üzenethez. Ez az üzenet azért jelenik meg, mert egyes zónák nem lettek hozzárendelve a rendszeráramláshoz. Csak azt ellenőrzi, hogy az összes zónát ki akarta-e rendelni.

Most futtassa a Design|Mainline Design|Velocity Design. Nyissa meg a Reports|Mainline Design Reports|System Duty Report hogy megtaláljuk a legrosszabb forgatókönyvet. Az Ön System Duty Report az ábrához hasonlóan kell kinéznie. Amint látható, az összes eredmény meglehetősen hasonló ebben a rendszerben.

---

## Slide 32

A Reports|Management Reports|System Flow Report segít felsorolni, hogy mely zónák futnak együtt, és jó ellenőrzés.

Most állítsa be a vízellátási nyomást a vízellátás szimbólumra való dupla kattintással. Az összefoglaló legmagasabb nyomást (56,01) adja meg a “Design Head” és a “Maximum Head”. Futassa a Design|Mainline Design|Detailed Analysis. Nyissa meg a Reports|Mainline Design Reports|Mainline Summary Report. Ez a jelentés megmutatja az egyes üzemi tűzcsapok tényleges nyomásából származó tényleges áramlásokat

---

## Slide 33

TÁJÉKOZTATÓ HÁLÓZATRÓL

Nyissa meg a StockWaterBack.dez és győződjön meg arról, hogy az adatbázis a következőre van állítva IanNZTrainingWS.mdb (Settings|Irrigation Design Specific - Component Database). Most File|Save As és mentse el a designt más néven (e.g. StockWater.dez).

Először állítsa be a csővezeték vastagságát a Settings|Irrigation Design Specific. Állítsa be a Mainline Pipes 3-ra. Most jelölje ki az összes vonalat, amely a csővezetékeket ábrázolja. Ezután közelítsen a vízforráshoz, hogy tisztán lássa a balra tartó két csövet. Most a Mainline|Pipe. Majd [OK] az üzenetben, és hagyja a pipát Computer Selected, majd [OK]. Ezután az összes kiválasztott vonal csővé alakul.

A rétegsávban kattintson a jobb gombbal a Troughs layer és válassza a “Select Layer Entities”. Minden szimbólum kiemelésre kerül, valamint a vízellátás/szivattyú szimbólum. Kattintson a pumpa szimbólumra a kijelölés megszüntetéséhez. Most a Mainline|Outlet. Majd [OK] az üzenetben, és állítsa be a “Sprinkler” a Water Trough és a “Nozzle” 2.3 m3/hr @5m opcióra. Állítsa be a “Radius” 30m, hogy látható legyen a grafikus kezeléshez.

---

## Slide 34

Helyezz egy Water supply által jelzett helyen a fővonalra “Pump”

Most kapcsolja ki a “Troughs” és a “Temporary” Layers.

Ellenőrizze a csatlakozást ezen keresztül Design|Check Outlet Connectivity

Két csőcselék raktáron van két vályúval mindegyik karámban, ezért egy irányítási rendszert fogunk felállítani, amely számos esetet lefed. Ehhez a grafikus ábrát fogjuk használni Design|Assign Zones to System Flows opció. Lépjen 14 System flows. Kezelés közben kapcsolja be, majd ki a rajzi réteget. Ez bekapcsolja a kerítés határait. Minden karámnak két vályúja van, és két csőcselék van a farmon. Ezért négy vályú fog folyamatosan futni (2 karám). Válassza ki az egyidejűleg futó vályúk kombinációját.

---

## Slide 35

A lebegő párbeszédpanel nyomon követi az egyes rendszeráramlások kombinált áramlásait. Ez egy jó módja annak, hogy ellenőrizze, nem rendelt-e több vagy kevesebb vályút az egyes rendszeráramlásokhoz. Ha végzett, kattintson a [Save & Exit].

Futtassa a Zone Design|Analyze mert nincsenek zónacsövek.

A fővonal maximális sebességét 1,0 m/s-ra állítsa be (Design|Design Parameters|Hydraulic Parameters). Most futtassuk a Design|Mainline Design|Velocity Design.

Rendezze a tervezést - pl. a 32 mm-es kis hosszokat cserélje 40 mm-esre stb. Vegye figyelembe, hogy előfordulhat, hogy van néhány "nem kiválasztott cső" cső (Gold) - cserélje ki ezt megfelelő csőméretre a következővel Change Type. A csövek kiválasztása után kattintson az egyik arany csőre és illessze be a Pipe in the Change Type filter

Most elemezze (Mainline Design|Analyze) és nézze meg a Mainline Design Summary jelentés a nyomások ellenőrzésére a mélyedéseknél

---

## Slide 36

Használja a Mainline Design|System Duty jelentés, hogy kitalálja a megfelelő nyomást a Water Supply (próbálja meg a 20 m). Most állítsa be a Water Supply nyomás (állítsa be mind a Design és a Maximum a fejek ugyanazok). Vegye figyelembe, hogy ha a nyomástartomány meglehetősen nagy, növelje a csőméreteket a legrosszabb rendszeráramlásokban.

Most futtassa a Mainline Design|Detailed Analysis. Ellenőrizze a Mainline Design Summary jelentést, és vegye figyelembe az e jelentés és a szokásos elemzés közötti különbségeket.

Futtassa a BOM + Costs és vegye figyelembe a rendszer teljes költségét

Érdemes kipróbálni néhány különböző tervváltozatot (érdemes az új variációkat új tervnévre menteni). Például "törje" meg a hurkokat, majd használja a LP Design (állítsa be a Water Supply nyomás először visszaáll 0,0-ra). Nézze meg a Mainline jelentések és talán kitalálni egy megfelelő Water Supply nyomás (19 m?). Zárja le a hurkokat egy megfelelő csővel és rendezze a méreteket. Futtassa a Detailed Analysis miután beállította a Water Supply Pressure és ellenőrizze a Mainline jelentések. Generáljon egy BOM + Costs és hasonlítsa össze a korábbi rendszerrel.