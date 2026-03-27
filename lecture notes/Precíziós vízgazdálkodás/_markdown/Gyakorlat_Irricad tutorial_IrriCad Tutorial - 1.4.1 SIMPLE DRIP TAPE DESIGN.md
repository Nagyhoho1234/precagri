# IrriCad Tutorial - 1.4.1 SIMPLE DRIP TAPE DESIGN

> Source: `Gyakorlat\Irricad tutorial\IrriCad Tutorial - 1.4.1 SIMPLE DRIP TAPE DESIGN.pptx`

---

## Slide 1

IrriCad Tutorial - 1.4.1 EGYSZERŰ CSEPEGTETŐSZALAG KIALAKÍTÁS

---

## Slide 2

Az ebben a bemutatóban lefedett feladatok

Egy szalagtömb rajzolása

A szimbólum méretének megváltoztatása a képernyőn

Több zónaelemhez való gyors csatlakozás

Tapadás egy objektum középpontjához

---

## Slide 3

SZALAGOK ÁTTEKINTÉSE

A csepegtetőszalag egy vékony falú cső, a cső falába épített kibocsátókkal. A szalagokat az IRRICAD-ban másképp kezelik, mivel hidraulikai jellemzőik eltérnek a szabványos, szórófejjel vagy csepegtetővel ellátott csövekétől. Ennek oka elsősorban az alacsony üzemi nyomás, valamint a szalagfutás során a különböző hosszúságú és bemeneti nyomások mellett fellépő áramlásváltozások mértéke. Néhány keményfalú csőterméket szintén szalagként kezelnek ezen okok miatt.

---

## Slide 4

EGYSZERŰ CSEPEGTETŐSZALAG KIALAKÍTÁS

1. Kattintson duplán a IRRICAD ikonra és válassza ki a Start|All Programs|IRRICAD|IRRICAD Pro V19 , hogy elkezdje az IRRICAD. Ha az IRRICAD fut, válassza ki a File|New a tiszta tervezés kezdéséhez.

2. Menjen a Settings|Irrigation - Design Specific és válassza a [Browse] a Tutorial.mdb adatbézist. Jelölje ki és válassza ki majd [Open].

3. Módosítsa a “Zone Pipes” vonalszélesség 2 és a “Mainline Pipes” vonalszélesség 3.

4. Menjen a Units tab és válassza a [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ezeket a beállításokat minden egyes mintánál meg lehet tartani a [Save As Default] gombbal.

5. Válassza ki a Misc tab és click a Medium “Design Size”. Módosítsa a “Base Database Symbol Size” 3m-re. Ez határozza meg a szimbólumok méretét a minta méretének megfelelően. Ha végzett, kattintson a [OK].

---

## Slide 5

6. Válaszd a  Draw|Rectangle|2 Point és helyezze el az első pontot a képernyőn a bal egérgombbal kattintva. Mozgassa a kurzort, és kattintson újra a téglalap ellentétes sarkának (a második pont) elhelyezéséhez. Válassza ki a Modify|Change, vagy ha a Select|Object módban dupla kattintással, a téglalap határán. A párbeszédpanelen változtassa meg a “Width” 60m-re és “Height”  50m-re. Majd [OK]. Válassza a View|Zoom All majd  View|Zoom Out.

---

## Slide 6

7. A Modify|Select|Object használatával, jelölje ki a téglalap határát, ha egyszer rákattint, majd válassza ki a Zone|Tape Block majd [Yes] az objektum átalakításáról szóló üzenetre.

8. Válassza a Drip tape a dropdown list of tapes-ből. Hagyja a “Depth” 0, mivel a szalagok a talaj szintjén lesznek. Adja meg az alapértelmezett bemeneti nyomást 10m és győződjön meg róla, hogy a “Regulated” jelölőnégyzet nincs bejelölve. Ez a “Regulated” opció azt jelentené, hogy minden szalag elején vannak PRV-k, ami ebben az esetben nincs meg.

---

## Slide 7

9. Adja meg a 2m a “Lateral Spacing” és hagyja a “Number of Laterals” 0. Győződjön meg róla, hogy a “Determine Automatically” opció a “Lateral Direction” van kiválasztva.  Majd [OK]

---

## Slide 8

10. Most az oldalirányt kell kiválasztanunk. Mivel “Determine Automatically” ki volt jelölve, egyszerűen rákattinthatunk arra a határvonalra, amelyhez igazítani szeretnénk az oldalirányokat. A blokk automatikusan megtelik 2 m távolságra lévő szalagokkal. Válassza a View|Zoom All. A blokknak a következőképpen kell kinéznie

---

## Slide 9

11. Most válassz a Settings|Snap majd válassza a [Running Snaps] gombot. Ellenőrizze a “RN Snaps On” opciót, és ellenőrizze a “Show Preview” opciót. Klikk a [Enable All Snaps] gombra. Most válassza az [OK] és [OK] a Settings|Snap párbeszédpanel bezárásához.

---

## Slide 10

12. Válassza a Zone|Cut Pipe. A blokk közepén keresztül szeretnénk elhelyezni egy alvezetéket. A Cut Pipe párbeszédpanel hagyja a réteget <DEFAULT>. Győződjön meg arról, hogy a kiválasztott cső “Computer Selected”. Hagyja a “Depth” 0, majd [OK].

13. Kattintson a bal szélső oldalsó középső részének közelében (az előnézet a Running Snaps meg kell mutatnia, hogy mikor van a közepén). Most kattintson a jobb külső oldalsó középső rész közelében. Az IRRICAD berajzolja a mellékhálózatot, és csatlakozik minden egyes oldalsó vezetékhez, amelyet keresztez. Folytassa a csövet körülbelül 4 méterrel az utolsó oldalsó csatorna után. Kattintson a jobb gombbal és válassza a Restart a cső befejezéséhez.

14. Válassza a Zone|Control Valve. A legördülő listából válassza ki a 1” (25mm) Electric Valve”, hagyja a “Depth” 0, és helyezze ezt a képernyő jobb oldalán lévő alfővonal végére. Fogadja el az alapértelmezett zónanevet.

---

## Slide 11

15. Válassza ki a Mainline|Pipe. Hagyja a csövet a “Computer Selected” 0 mélységen. Klikk [OK]. Csatlakoztassa a fővezeték csövet a vezérlőszelephez balra kattintva, és húzzon felfelé körülbelül 10 métert. Balra kattintva helyezze el a végét, majd Right-Click és válassza a Restart. Válassza a Mainline|Water Supply és helyezze a fővezeték cső végére balra kattintva.  Hagyja a Water supply részleteit the default; majd [OK]

---

## Slide 12

A CSATLAKOZÁSOK ELLENŐRZÉSE

16. Futassa a Design|Check Outlet Connectivity. Ha nem jelenik meg hibaüzenet, folytassa. Ha hibaüzenetet kap egy nem csatlakoztatott elemmel kapcsolatban, menjen a hibaüzenetben megadott koordinátákhoz, és csatlakoztassa az elemet a csőhöz.

ZÓNATERVEZÉS

17. Válassza a Design|Design Parameters|Hydraulic Parameters és adja meg a “Maximum Zone Pipe Velocity” 1.5m/s. Majd [OK].

18. Az első lépés a fővezeték alatti csövek méretezése. Válassza ki a Design|Zone Design|LP Design. Mindig jó ötlet megnézni néhány jelentést, mielőtt folytatná.

---

## Slide 13

19. Nézze meg a Reports|Zone Design Reports|Zone Design Summary. A Zone Design Summary a jelentés jól mutatja, hogy mi történik az övezetekben.

A jelenlegi maximális csepegtetőnyomás 10,31 m, a minimális pedig 9,00 m. A zóna tényleges nyomásingadozását a névleges bemeneti nyomáshoz viszonyított tényleges legkisebb és legnagyobb kimeneti nyomásból számították ki, és ez 12,79%. Ez a nyomásingadozás tartalmazza az alcsövek súrlódási veszteségét, valamint a szalagok veszteségét. Zárja be a jelentés ablakot az X-re kattintva.

---

## Slide 14

KEZELÉSI KÖVETELMÉNYEK BEVITELE

20. Most a zónákat szeretnénk hozzárendelni a rendszeráramlásokhoz. Válassza ki a Design|Assign All Zones to One System Flow mivel csak egy van Zone (szabályozószelep vagy blokk). Észre fogja venni, hogy Zone no. 1 működni fog System Flow 1. Majd [OK].

---

## Slide 15

FŐVONAL-TERVEZÉS

21. Futtassa a Mainline|Mainline Design|LP Design.

22. Nézze meg az olyan jelentéseket, mint Reports|Mainline Design Reports|System Duty a vízellátás iránti igényeket az egyes rendszeráramlásokhoz. Mentse el a tervezést egyszerű dripline.des.

VÉGLEGESÍTSE A TERVET

Ha a kimenetek nem nyomáskiegyenlítő üzeműek Detailed Analysis előnye, hogy az egyes kimeneti nyílásokon uralkodó tényleges nyomás alapján jelentheti a tényleges terepi áramlásokat. Ez jelentős lehet, ha a zóna nagy, ha fővezetéki kivezetéseket használtak, vagy ha magassági értékeket vettek figyelembe.

---

## Slide 16

23. Ha elégedett a zónatervezés eredményeivel, és nincs szükség változtatásra, futtassa le a Detailed Analysis. A futtatáshoz Zone Detailed Analysis először állítsa be a szelepnyomást a Design|Zone Design Configuration. A “D/S Valve Pressure” oszlopba írja be a nyomást, amelyet a “Actual Valve Pressure”.

24. Most futassa a Zone Design|Detailed Analysis a zónatervezési eredmények véglegesítése. Nézze meg a Zone reports.

25. Ha Zone reports jó újra lefuttatni a Mainline Design-t. Mivel ebben a konstrukcióban csak egy vezérlőszelep van, nincs értelme a Mainline Detailed Analysis. Futassa a Mainline Design|Analyze. Nézze meg a Mainline reports.

---

## Slide 17

IrriCad Tutorial - 1.4.2 EGYSZERŰ AUTOMATA CSEPEGTETŐSZALAG KIALAKÍTÁS

---

## Slide 18

Az ebben a bemutatóban lefedett feladatok

Automatikus szalagblokk rajzolása

Szelepnyomás beállítása

Automatikus címkézés

Egy tétel mozgatása

---

## Slide 19

EGYSZERŰ AUTOMATA CSEPEGTETŐSZALAG KIALAKÍTÁS

1. Dupla kattintás az IRRICAD ikonra vagy válassza ki a Start|All Programs|IRRICAD|IRRICAD Pro V16 és indítsa el az IRRICAD. Ha IRRICAD fut, válassza ki a File|New egy tiszta tervezés indításához.

2. menjen a Settings|Irrigation - Design Specific és [Browse] a Tutorial.mdb adatbázist. Jelölje ki és válassza ki [Open].

3. Módosítsa a “Zone Pipes” vonalszélesség 2 és a “Mainline Pipes” vonalszélesség 3.

4. Menjen a Units tab és válassza ki a [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ezeket a beállításokat minden egyes tervnél megőrizheti, ha a [Save As Default] gombot választja.

5. Válassza ki a Misc tab és válassza a Medium “Design Size”. Módosítsa a “Base Database Symbol Size” 3m. Ez határozza meg a szimbólumok méretét a minta méretének megfelelően. Ha végzett, kattintson a [OK].

---

## Slide 20

6. Válassza a Draw|Rectangle|2 Point és helyezze el az első pontot a képernyőn a bal egérgombbal kattintva. Mozgassa a kurzort, és kattintson újra a téglalap ellentétes sarkának (a második pont) elhelyezéséhez.

7. Válassza a Modify|Change, vagy a Select|Object módban dupla kattintással, a téglalap határán. A párbeszédpanelen változtassa meg a “Width” 60m és “Height” 50. Majd [OK]. Válassza a View|Zoom All then View|Zoom Out.

---

## Slide 21

8. Használja a Modify|Select|Object, jelölje ki a téglalap határát, ha rákattint, majd válassza ki a Zone|Tape Irrigation Block és majd [Yes] az objektum átalakításáról szóló üzenetre.

9. Válassza a Drip tape a szalagok legördülő listájából. Hagyja a “Depth” 0, mivel a szalagok a talaj szintjén lesznek. Hagyja az alapértelmezett “Inlet Pressure” 10m and és győződjön meg róla, hogy “Regulated” ki van kapcsolva. Ez a Regulated opció azt jelentené, hogy minden egyes szalag elején PRV-k vannak, ami ebben az esetben nincs meg. Írja be a 2m-t a “Lateral Spacing” és hagyja a “Number of Laterals” 0. Győződjön meg róla, hogy a “Determine Automatically” opció “Lateral Direction” van kiválasztva.

---

## Slide 22

10. Most válassza ki a Block tab. Itt kiválaszthatjuk, hogy az alcsővezeték és a szelep szükség esetén automatikusan kirajzolódjon. A ”Submain” a párbeszédpanel beállított területe Centre a “Position” de hagyja a “Computer Selected”. A “Valve” aa párbeszédablakban állítsa be a “Position” a End és adja meg a szelepet, mint a 1” (25mm) Electric Valve és állítsa be a “Submain Stub” a 4m. Válassza a [OK].

---

## Slide 23

11. Most az oldalirányt kell kiválasztanunk. Mivel “Determine Automatically” ki volt jelölve, egyszerűen rákattinthatunk arra a határvonalra, amelyhez igazítani szeretnénk az oldalirányokat. A blokk automatikusan kitöltődik a 2 m távolságra lévő szalagokkal. Válassza ki a View|Zoom All. Ha ez megtörtént, az oldalvezetékek automatikusan kirajzolódnak, a blokk közepén áthaladó alvezetékkel és egy központi szeleppel,

12. Most válassza a Mainline|Pipe. Hagyja a csövet “Computer Selected” és a“Depth” 0. Válassza [OK]. Csatlakoztassa a mainline pipe a control valve bal egérgombbal kattintsunk, és rajzoljunk felfelé körülbelül 10 métert. A bal egérgombbal kattintva helyezze el, majd Right-Click|Restart.

---

## Slide 24

13. Válassza a  Mainline|Water Supply és bal egérgombbal kattintva helyezze a fővezeték cső végére. Hagyja a Water supply részleteit the defaults; majd [OK]. Most válassza ki a View|Zoom All.

---

## Slide 25

A CSATLAKOZÁSOK ELLENŐRZÉSE

14. Válassza ki a Design|Check Outlet Connectivity. Ha minden csatlakoztatva van, folytassa a Design. Ez az eszköz nem kötelező, de új felhasználóknak és összetett tervek esetén ajánlott. A nem összekapcsolt elemeket egy körben lévő piros kereszt jelzi. Ezek eltávolíthatók a Design|Clear ConnectivityMarks.

Ha valamelyik kivezetés vagy vezérlőszelep nem csatlakoztatottként van megjelölve, ellenőrizze, hogy nem látható-e fekete csomópont, ahol a kivezetés, a vezérlőszelep vagy a vízellátás csatlakozik a csövekhez (használjon View|Zoom Window és rajzoljon egy ablakot, ahol nagyítani szeretne). Ha e pontok valamelyikénél fekete csomópontot lát, az azért van, mert a szelep, a vízellátás vagy a vízkivezetés nem csatlakozik a csőhöz. Válassza ki a szelepet, a vízellátást vagy a kifolyót (Modify|Select Object és kattintson az elemre) és mozgassa az elemet a csomópont közepére (Modify|Move és kattintson az elemre). Az elágazás eltűnik, ha az elemet egy csőhöz csatlakoztatjuk. Ha még mindig gond van a kapcsolattal, ellenőrizze a “Default Snap Mode” a Settings|Snap “Connect”. Egy másik ok, amiért az elemek nem kapcsolódnak, az az, hogy zónaelemeket próbál összekapcsolni a fővonalelemekkel, vagy fordítva. Ne feledje, hogy a zóna és a fővezetéki elemek között szükség van egy szabályozószelepre.

---

## Slide 26

ZÓNATERVEZÉS

15. Válassza a Design|Design Parameters|Hydraulic Paraméterek és írja be a “Maximum Zone Pipe Velocity” 1.5m/s. Majd [OK].

16. Az első lépés a fővezeték alatti csövek méretezése. Válassza ki a Design|Zone Design|LP Design. A folytatás előtt mindig hasznos néhány jelentést megtekinteni. Nézze meg a Reports|Zone Design Reports|Zone Design Summary, ez a jelentés jól mutatja, hogy mi történik az övezetekben.

A jelenlegi maximális csepegtetőnyomás 10,75 m, a minimális pedig 9,43 m. A zóna tényleges nyomásingadozását a tényleges maximális és minimális kimeneti nyomásnak a tényleges maximális kimeneti nyomáshoz viszonyított különbségéből számítják ki, és ez 12,27%. Ez a nyomásingadozás tartalmazza az alrendszer súrlódási veszteségét, valamint a szalagok veszteségét. Zárja be a jelentés ablakát az [X]

---

## Slide 27

Ha ez a blokk be van építve, a vezérlőszelep nyomáscsökkentő lesz, és a nyomóáramban lévő nyomás10,5 m-re lesz beállítva

17. Ennek megadásához menjen a Design|Zone Design Configuration és állítsa be a10.50 a “D/S Valve Pressure” oszlop a Area no. 1. Majd [OK] és futassa a Design|Zone|Detailed Analysis.

---

## Slide 28

18. Nyissa meg a Reports|Zone Design Reports|Zone Design Summary és vegye észre, hogy a szelepnyomást 10,5-re állította be, és az egész zónában az eredő nyomásokat ebből számította újra. Vegye figyelembe, hogy ez a lépés egyben a zóna kialakítását is "véglegesíti".

---

## Slide 29

AZ IRÁNYÍTÁSI KÖVETELMÉNYEK BEVITELE

19. Most a zónákat szeretnénk hozzárendelni a rendszeráramlásokhoz. Válassza ki a Design|Assign All Zones to One System Flow mivel csak egy van Zone (vezérlő szelep vagy blokk). Észre fogja venni, hogy “Area no. 1” működni fog System Flow 1 a jelek szerint. Majd [OK].

---

## Slide 30

FŐVONAL KIALAKÍTÁSA

20. Most a fővezetéket szeretnénk méretezni, válasszuk a Design|Mainline Design|LP Design.

21. Nézd meg a Reports|Mainline Design Reports|System Duty Report a vízellátás iránti igényt. Ez az a nyomás és áramlás, amely a fejmű után szükséges az Ön által tervezett rendszer működtetéséhez.

22. A minta automatikus mentése dripline.dez

AUTOMATIKUS CÍMKÉZÉS

23. Most válaszd ki a Settings|Labels a címkézési beállítások megnyitásához. Ebben a párbeszédpanelben a megfelelő jelölőnégyzetek bejelölésével kiválaszthatja, hogy milyen típusú elemeket szeretne felcímkézni. Jelölje be a “Irri. Blocks” opciót, majd kattintson a [Text] gombra.

A szövegdobozokba más kulcsszavakat is beírhatunk, így az automatikus címke annyit mondhat, amennyit csak akarunk. A szövegdoboz a terület nevének alapértelmezésével töltődik be. A terület méretét, a szalag nevét, a sorok számát és az áramlást a megfelelő mértékegységekkel szeretnénk hozzáadni. Ehhez a megfelelő kulcsszavakat kell használnunk

---

## Slide 31

#NAME# A neve a Block/Area-nak.

#DESC# A szalag leírása

#AREA# #AREAUNIT# A blokk területe az egységekkel együtt.

#NUMROW# A sorok száma (ne feledje, hogy a kulcsszó után egy szóköz, majd a "Sorok„ („Rows” szó következik).

#ACTFLOW# #FLOWUNIT# A tervezési folyamat során kiszámított tényleges áramlás, beleértve az egységeket is.

#VALVEPRESS# #PRESSUNIT# A szelepnyomás és a nyomásegység

#SHIFT# Station or System Flow (Állomás vagy rendszer) száma

---

## Slide 32

24. Adja hozzá a szöveget és a kulcsszavakat Kattintson az [OK]

25. Most beállíthatjuk a [Background] opciókat. Megadhatunk egy kitöltést a címke mögött egy általunk választott színben és egy keretet. Válasszuk ki a kitöltés színét, valamint a szegély színét és vonalvastagságát. Kattintson a  gombra [OK].

26. Hagyja a “Layer” beállítva [DEFAULT] – ez azt jelenti, hogy a címkék automatikusan elhelyezésre kerülnek a IRRICAD Layer.

27. A következő beállítás meghatározza, hogy a címke hova kerüljön. Ez lehet BELOW az objektum (ebben az esetben a Block), ABOVE, INLINE, a LEFT vagy a RIGHT. Válassza INLINE. Majd [OK].

---

## Slide 33

28. Válassza a Modify|Select All és aTools|Create Labels. A címke a közepén kerül elhelyezésre a Block.

Ha meg szeretné változtatni a meglévő címkék stílusát, lépjen a következő menüpontba Settings|Labels és végezze el a szükséges módosításokat. Például válassza ki a [Text] gomb a “Irri. Blocks” és cserélje a“Justify” a “Left” ahelyett, hogy “Center”. Majd [OK] mindkét párbeszédpanelen, majd válassza a Tools|Update Labels. A terv összes meglévő címkéje frissül a beállítások módosításainak megfelelően. Megjegyzés: ha a címke mögötti kitöltés nem tűnik elég nagynak a címke számára, nagyítsa ki a képet, és válassza a Tools|Update Labels.

---

## Slide 34

IrriCad Tutorial - 1.4.3EGYSZERŰ GYÜMÖLCSÖSKERT KIALAKÍTÁSA

---

## Slide 35

Az ebben a bemutatóban lefedett feladatok

Egyszerű háttérinformációk rajzolása

Permetezővonal-kivezetések létrehozása

Összekapcsolt szóróvezetékek (oldalvezetékek) blokkjának megrajzolása

Oldal- és kimeneti távolságok megadása

A körkörös kurzor használata elhelyezési segédeszközként

Több zónaelem összekapcsolása

Terv mentése

A maximálisan megengedett sebesség megadása

A számítógépes méretezéssel kiválasztott csőméretek számának korlátozása

---

## Slide 36

EGYSZERŰ GYÜMÖLCSÖSKERT KIALAKÍTÁSA

1. Kattintson duplán a IRRICAD ikonra és válassza ki a Start|All Programs|IRRICAD|IRRICAD Pro V16 és indítsa el az IRRICAD. Ha IRRICAD fut válassza a File|New egy tiszta tervezés elindításához.

2. Menjen a Settings|Irrigation - Design Specific és [Browse] aTutorial.mdb adatbázisból. Jelölje ki és válassza ki [Open].

3. Módosítsa a “Zone Pipes” vonalszélesség 2 és a “Mainline Pipes” vonalszélesség 3.

4. Menjen a Units tab és válassza a [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ezeket a beállításokat minden egyes tervnél megőrizheti, ha a [Save As Default] gombon.

5. Válassza a Misc tab és a Medium “Design Size”. Módosítsa a “Base Database Symbol Size” 3m. Ez határozza meg a szimbólumok méretét a minta méretének megfelelően. Ha végzett, kattintson a [OK].

---

## Slide 37

HÁTTÉRINFORMÁCIÓK MEGADÁSA

A háttérinformációk az öntözőrendszer elhelyezéséhez szükséges információk. Ilyenek például a határok, utak, épületek, szövegek és szimbólumok. Ehhez a bemutatóhoz egy 120 x 45 m-es téglalapot fogunk beilleszteni a blokkhatárhoz.

6. Válassza a Draw|Rectangle|2 Point és mozgassa a kurzort a képernyő bal alsó sarkába, majd kattintson a bal egérgombbal a téglalap elindításához. Észre fogja venni, hogy az állapotsor az egérrel való kattintás előtt meg fogja kérni, hogy adja meg a téglalap sarokpontját, majd az első sarok elhelyezése után az ellenkező sarkot. Húzza el a kurzort az első ponttól, és kattintson a bal gombbal a második pont elhelyezéséhez.

7. Most válassza ki a Modify|Change és kattintson a téglalap szélére. Szerkessze a “Width” a 120 és a “Height” a 45. Majd [OK].

---

## Slide 38

8. Válassza ki a View|Zoom All.

A kapott képnek hasonlónak kell lennie

---

## Slide 39

A BLOKK ELHELYEZÉSE

9. Az oldalvezetékek elhelyezése előtt válassza ki a Settings|Irrigation – Design Specific. Nézze meg, hogy a “Create Sprayline Outlets” legyen bejelölve. Kattintson a [OK].

10. Most tekintse meg a képernyő jobb oldalán lévő rétegsávot, vagy lépjen be a Settings|Layers és görgessen lefelé, amíg meg nem látja a  SPRAYLINE_OUTLETS. Jelölje be a négyzetet, hogy bekapcsolja ezt a réteget (ez a réteg bekapcsolható a View|Sprayline Outlets). Majd [OK].

Az egyes szóróvonalak berajzolása nagyon fárasztó lenne, azonban megadhatjuk az összefüggő szóróvonalak (oldalvonalak) blokkját egy poligon kiválasztásával és a kívánt blokk tulajdonságainak "alkalmazásával".

11. Ehhez használja a Modify|Select Object menu és kattintsunk a téglalap szélére (a színének meg kell változnia), majd válasszuk a Zone|Spray Irrigation Block. Majd [OK] az üzenetre, amely megkérdezi, hogy szeretne-e blokk-egységeket létrehozni a kiválasztott elemből.

12. Ekkor megjelenik egy párbeszédpanel az oldalirányú és a blokk tulajdonságainak beállításához. Mivel új tervezést készítünk, azt szeretnénk, ha az IRRICAD méretezné az oldalvezetékeket, ezért hagyjuk a csövet a következő értéken “Computer Selected”. Az oldalsó csatornákat a talaj szintjén helyezik el, így a“Depth” mező maradhat 0.0.

13. Ugyanebben a párbeszédpanelben válassza ki a Microsprinkler 360 degrees és kattintson rá a kijelöléshez. Válassza a WHITE 360 mint a fúvóka a “Nozzle” mezőt, jelölje ki a kívánt fúvókát, és kattintson az egér bal gombjával. Adjon meg egy nyomást 14m.

---

## Slide 40

14. A felszállóvezeték (kimeneti csatlakozó) kiválasztása opcionális, de ebben a példában egy Microsprinkler stake and tube 3/8” (10mm). Ugyanebben a párbeszédpanelben válassza ki a Microsprinkler stake and tube 3/8” (10mm) a “Riser” listából.

15. Adja meg a “Lateral Spacing” 4m. Adja meg a “Outlet Spacing” 3.5m.

16. Válassza ki a [Options] majd nézze meg a “Determine Automatically” a “Lateral Direction”, győződjön meg róla, hogy a “Reference Outlet” az “Determine Automatically”. Majd [OK].

17. Állítsa be a kimeneti távolság típusát “Rectangular” egy “Offset” of 0%.

---

## Slide 41

18. Most kattintson a Block fülre, ez a fül tartalmazza az alcsatornák és vezérlőszelepek automatikus elhelyezésének lehetőségeit.

19. Hagyja a “Submain” a “Computer Selected” és válassza a Start –ot a “Position” részben. Válassza a 3” (80mm) Electric Valve from the “Control Valve” és válassza a Centre a “Position”-ban. Adja meg a “Valve Stub” 1.5m. Majd [OK].

---

## Slide 42

20. Mivel kiválasztottuk a “Determine Automatically” a “Lateral Direction” egyszerűen ki kell választanunk a bal oldali határt, hogy jelezzük a sor irányát. Az oldalvezetékek most automatikusan kirajzolódnak, a blokk tetején egy alvezetékkel és egy központi szeleppel, 1,5 m-es csonkkal.

---

## Slide 43

21. Most már készen állunk, hogy belépjünk a Mainline. Válassza a  Mainline|Pipe. Állítsa be a csövet “Computer Selected”, a “Depth” 0 és a “Line Width” 3. Válassza ki a [OK]. Csatlakoztassa a csövet a vezérlőszelepre kattintva, majd húzza ki a fővezeték csövét felfelé kb. 10 m hosszan. Vegye figyelembe, hogy az állapotsor a legutóbbi balra kattintás óta megtett távolságot jelzi a ‘d=’ field. Kattintson az egér bal gombjával a cső végének elhelyezéséhez, majd Right Click|Restart.

22. Válassza a Mainline|Water Supply. Csatlakoztassa a fővezetékcső bal végén lévő elágazáshoz úgy, hogy az evőkészülék-ellátást az elágazás tetejére helyezi. Fogadja el az alapértelmezett nevet Supply No. 1. Ne adjon meg semmilyen áramlási vagy nyomáskövetelményt (az IRRICAD feltételezi, hogy a vízellátás nem korlátozott, és ezeket a követelményeket a tervezés és elemzés során határozza meg). Kattintson [OK].

---

## Slide 44

23. Válassza a File|Save és mentsük el a tervet gyümölcsösként design.des. Ezzel befejeződik a terv hidraulikus alkotóelemeinek bevitele.

A TERVEZÉSI ELJÁRÁSCsatlakozások ellenőrzése

24. Válassza a Design|Check Outlet Connectivity. Ha minden csatlakoztatva van, folytassa a Design. Ez az eszköz nem kötelező, de új felhasználóknak és összetett tervek esetén ajánlott. A nem összekapcsolt elemeket egy körben lévő piros kereszt jelzi. Ezek eltávolíthatók a Design|Clear Connectivity Marks.

Ha valamelyik kivezetés vagy vezérlőszelep nem csatlakoztatottként van megjelölve, ellenőrizze, hogy nem látható-e fekete csomópont, ahol a kivezetés, a vezérlőszelep vagy a vízellátás csatlakozik a csövekhez (használjon View|Zoom Window és rajzoljon egy ablakot, ahová nagyítani szeretne). Ha ezen pontok valamelyikénél fekete csomópontot lát, az azért van, mert a szelep, a vízellátás vagy a vízkivezetés nincs csatlakoztatva a csőhöz. Válassza ki a szelepet, a vízellátást vagy a kifolyót (Modify|Select Object és kattintson az elemre), majd mozgassa az elemet a csomópont közepére (Modify|Move és kattintson az elemre). A csomópont eltűnik, ha az elemet egy csőhöz csatlakoztatták. Ha még mindig gond van a csatlakozással, ellenőrizze a “Default Snap Mode” a Settings|Snap a “Connect”. A másik ok, amiért az elemek nem kapcsolódnak, az az, hogy zónaelemeket próbál összekapcsolni a fővonalelemekkel, vagy fordítva. Ne feledje, hogy csak egy szabályozószelep csatlakozhat zóna és fővezeték elemekre is.

---

## Slide 45

Zónatervezés

25. Válassza a Design|Design Parameters|Hydraulic Parameters és állítsa be a “Maximum Zone Pipe Velocity” to 1.5m/s. Majd [OK].

---

## Slide 46

26. Válassza a Design|Zone Design|LP Design. Ez a számítógépes méretezési módszer figyelembe veszi a maximálisan megengedett sebességeket (a Design|Design Parameters|Hydraulic Parameters) és a sprinklerek nyomásigénye. Válassza ezt az opciót, hogy az IRRICAD méretezze a zónához tartozó mellék- és alvezetékeket.

27. Észre fogja venni, hogy 5 csőméret van kiválasztva az alrendszerhez. A telepítés egyszerűsítése érdekében korlátozzuk az alcsővezetékhez választható csőméretek számát. Válassza ki a Design|Zone Design Configuration és állítsa 3 a“Number of Submain Sizes” oszlopot. Majd [OK] és futtassa le újra Design|Zone Design|LP Design.

---

## Slide 47

28. A zónakialakítás után célszerű ellenőrizni a zónajelentésekben szereplő adatokat (Reports|Zone Design Reports). Ebben a szakaszban a Zone Design Summary jelentés jól mutatja a zóna általános tervezési teljesítményét, feltüntetve a megengedett tartományt, valamint a tényleges legkisebb és legnagyobb kimeneti áramlásokat és nyomásokat. Kattintson az [X]-re a jelentés ablak bezárásához.

Irányítási követelmények megadása

A kezelés elsődleges célja, hogy lehetővé tegye a zónavezérlő szelepek működési sorrendjének meghatározását. Ez a működési sorrend azután egy sor áramlási feltétel beállítására szolgál, hogy a fővezeték megfelelően méretezhető és elemezhető legyen.

---

## Slide 48

29. Válassza a Design|Assign All Zones to One System Flow. IRRICAD hozzárendeli a Area no. 1 hogy működjön a System Flow 1. A rendszeráramlásra vonatkozó be- és kikapcsolási idők (egyórás üzemidő) automatikusan felsorolásra kerülnek. Kattintson a [OK]. Most már készen állunk a tervezési folyamat folytatására.

---

## Slide 49

30. Most az IRRICAD méretezze meg a fővezetéket, ehhez válassza ki a Design|Mainline Design|LP Design. Az IRRICAD ezután méretezi a fővezetéket, és kiszámítja a szükséges vízellátási nyomást, hogy a zónavezérlő szelep megkapja a szükséges nyomást.

---

## Slide 50

RIPORTOK MEGJELENÍTÉSE

31 Érdemes megtekinteni néhány tervezési jelentést. A korábban leírtak szerint a Zone Design Summary Report (Reports|Zone Design Reports). A jelentés, a blokkban lévő nyomásváltozások összefoglalóját mutatja.

---

## Slide 51

A System Duty Report (Reports|Mainline Design Reports) a vízellátásnál szükséges vámot mutatja. A Mainline Summary Report a zónavezérlő szelepnél a tényleges és a szükséges nyomások összefoglalása.Az alábbiakban további eszközöket ismertetünk, amelyek hasznosak lehetnek, különösen a hullámzó blokkokban.

A hidraulikus gradiensvonal eszköz (Reports|Hydraulic Gradeline) lehetővé teszi, hogy egy oldal- vagy alcsőre kattintson, és grafikusan megjelenítse a nyomást a csőszakasz mentén. Az eszközzel kapcsolatos további információkért lásd a Release Notes (Help|Release Notes). Egy másik hasznos eszköz, Reports|Show Pressure Zone Limits, vizuálisan mutatja a kibocsátók helyét a zónán belüli minimális és maximális nyomással. Ha gondjai akadtak a tervezéssel, kérjük, ellenőrizze a következőket: A téglalap mérete - válassza ki Modify|Change és kattintson a téglalap határán, hogy ellenőrizze a“Height” és “Width” 120 x 45m. Megjegyzés: Ez a bemutató megismételhető a Zone|Tape Irrigation Block tool for Drip tape blocks.

---

## Slide 52

TÖBBSZELEPES KONSTRUKCIÓKKAL VALÓ MUNKAVÉGZÉS

Az ebben a bemutatóban lefedett feladatok:

A kiválasztási szűrő használata

Blokkok felosztása

Szelepek automatikus csatlakoztatása

Egynél több szelep futtatása

Több szelep kezelése a tervezésben

A kiválasztott csövek számának korlátozása

Több szelep együttes futtatása

---

## Slide 53

1. Fejezze be a fenti bemutatót (Egy egyszerű gyümölcsöskert kialakítása), ha még nem tette meg. Ezt a tömböt több zónára kívánjuk bontani, mivel az egész tömb áramlása túl nagy a vízellátás számára.

2. A blokk automatikus 3 páros részre bontásához használhatjuk a subdivide eszközt. Menjünk a Modify|Selection Filter és állítsa be a “Type” –ot Area és állítse a be “Filter” jelölőnégyzet. Győződjön meg róla, hogy a párbeszédpanel összes többi mezőjében az áll [ALL]. Majd [OK].

---

## Slide 54

A szűrő biztosítja, hogy csak Irrigation Area tételek

kijelölhető, hogy megkönnyítse a megfelelő tétel

kiválasztását.

3. Menjen a Modify|Select Object először, majd

kattintson a ciánszínűre Area boundary majd válassza a

Tools|SubDivide Block.

A “Slices” részben válassza a „Number” és állítsa be 3.

A “Cuts” résznél válassza a “None”.

---

## Slide 55

4. Válassza az [OK]. Megjelenik egy párbeszédpanel, és a megadott alosztás előnézete megjelenik a tervezési nézetben. Kattintson a [Accept/View Changes] gombot a felosztás elfogadásához.

---

## Slide 56

Az IRRICAD automatikusan felosztja a blokkot, és minden új alblokkhoz alcsatornákat és vezérlőszelepeket csatlakoztat, így három új zónát hoz létre.

5. Most pedig térjünk vissza a Selection Filter és kikapcsolja, kattintson bal gombbal az állapotsor jobb alsó sarkában lévő piros mezőre.

---

## Slide 57

6. Most válassza a Tools|Connect Valves hogy az IRRICAD automatikusan csatlakoztassa a fővezetéki csővezetéket az új szelepekhez.

7. Most azt határozzuk meg, hogy a zónák hogyan fognak működni. Mivel azt akarjuk, hogy minden zóna önmagában működjön, válasszuk ki a következőt  Design|Assign Each Zone to a Unique System Flow. A párbeszédpanel automatikusan hozzárendeli a rendszeráramlásokat a zónáinkhoz. Vegyük észre azt is, hogy minden zóna új nevet kapott az eredeti blokkterület neve alapján. Kattintson a  gombra [OK]

---

## Slide 58

8. Válassza a  Design|Zone Design|LP Design. Ismét észre fogja venni, hogy több alfőméret lett kiválasztva.

9. Menjen a Design|Zone Design Configuration és változtassa meg a “Number of Submain Sizes” 3-ra az összes zónára vonatkozóan, futtassa le újra  Design|Zone Design|LP Design.

10. Ha elégedett a zónatervezés eredményeivel, és nincs szükség változtatásra, futtassa le a Detailed Analysis. A futtatáshoz Zone Detailed Analysis először állítsa be a szelepnyomást a Design|Zone Design Configuration. A “D/S Valve Pressure” oszlopba írja be a nyomást, amelyet a “Actual Valve Pressure” oszlopban talál.

11. Most futassa Zone Design|Detailed Analysis a zónatervezési eredmények véglegesítése. Nézze meg a Zone reports.

12. Futtassa a Design|Mainline Design|LP Design. Nézze meg a System Duty jelentés, ha befejeződött (Reports|Mainline Design Reports|System Duty)

---

## Slide 59

EGYMÁS MELLETT FUTÓ SZELEPEK

A fenti útmutatókban általában úgy határoztuk meg, hogy minden szelep függetlenül működik, függetlenül a rendszerben lévő szelepek számától. Most olyan különböző forgatókönyveket fogunk megvizsgálni, ahol egynél több szelep működik egyszerre.

13. Válassza a Design|Assign Zones to System Flows. Növelje az összes “Number of System Flows” 4-re. Majd [OK] a képernyő frissítéséhez és az új rendszerfolyamat mezőjének létrehozásához. Hagyja a “Operating Times” alapértelmezettként (default) (a tényleges futási idő ebben az esetben lényegtelen), és kattintson a [OK] újra. Most már vizuálisan kiválaszthatja, hogy melyik zóna melyik rendszeráramlással működjön. Mint terület no. 1-1 már ki van osztva a System Flow 1, Area no. 1-2 már ki van osztva a System Flow 2 és Area no. 1-3 ki van osztva a System Flow 3, egyszerűen csak hozzá kell adnunk a 4th System Flow.

14. Most kattintson mindhárom területre – 1-1, 1-2 és 1-3 egymás után az egérrel az egyes területek kiemeléséhez. Még egyszer Right-click|Assign a Sys Flow és változtassa meg a “System Flow Number” 4-re. Törölje a jelölőnégyzetet a “Replace existing system flows in Zones” jelölőnégyzet. Ezzel megadtuk, hogy a három zóna egymástól függetlenül ÉS egyidejűleg is működhessen. Kattintson a  gombra [OK].

---

## Slide 61

A “System Flows” párbeszédpanelen most már mindhárom egyedi áramlásnak és mindhárom zóna együttes áramlásának is meg kell jelennie az alábbiakban System Flow 4. Ezenkívül a zónák szimbólumai a hozzájuk rendelt rendszeráramlásokat is megjelenítik. Például Area no. 1-1 a következőhöz van rendelve system flows 1 and 4.

---

## Slide 62

15. Újrafuttatás a Mainline Design|LP Design. Ne feledje, hogy nem kell újra futtatnia a Zone Design vagy a Analysis since semmi sem változott a zónákban. Azonban a következő futtatásra lesz szükség LP Design for Mainline Design mivel a szükséges csőméretek változhatnak a különböző áramlási rendszerekkel.

16. Most nyissa meg a System Duty report (Reports|Mainline Design Reports|System Duty).

---

## Slide 63

Beállítás

Most egy gyors pillantást vetünk az IRRICAD-ra, amely befejezi számunkra az illeszkedő kiválasztást. A fenti bemutatót viszonylag egyszerűnek tartottuk, de ahhoz, hogy használható anyagjegyzéket kapjunk, a csöveket a relatív mélységükbe kell helyeznünk, hogy a megfelelő szerelvényeket válasszuk ki.

1. Válassza ki a teljes rajzot a Modify|Select All. Most válassza ki a Modify|Change Type eszközzel, és kattintson az egyik fővezetékcsőre, például a vízvezetékből lefelé vezető csőre. A párbeszédpanelen adjon meg egy “Depth” 600-ra és válassza az [OK].

---

## Slide 64

A következő párbeszédpanel segítségével szűrhetjük a módosítani kívánt elemeket. Törölje a  jelölőnégyzetet “Pipe” in the “Match” oszlopban.

---

## Slide 65

Ez azt jelenti, hogy az összes cső megváltozik, nem csak azok a csövek, amelyek mérete megegyezik azzal, amelyre kattintottunk. Mivel azt szeretnénk, hogy mind a Zone (kivéve a szóróvonalakat) és a Mainline pipes hogy ugyanarra a mélységre változzon, nem fogjuk megadni, hogy ugyanannak a rétegnek kell megfelelnie, mint a csőnek, amelyre kattintottunk. Az egyetlen ellenőrzött elem a“Depth” a “Change” oszlopban.

3. Majd [OK]. A Status Bar megmondja, hogy hány elem felelt meg a kritériumoknak, és ezért hányat változtattak meg. Most a fő- és mellékvezetékeink mind ebben a mélységben vannak. Ezután a vezérlőszelepek magasságát szeretnénk megváltoztatni. Ezt a terepen megteheti, vagy nem, azonban a szelepek és a szóróvezetékek közötti magasságkülönbség azt jelenti, hogy az egyes csoportokra külön szabályokat alkalmazhat.

4. Újra Select All majd kattintson az egyik szelepre. A párbeszédpanelen írja be -100 a “Depth” a szelep pont a talajszint felett lesz. Kattintson [OK].

---

## Slide 66

5. Ebben az esetben nem számít, hogy a szelepek illeszkednek-e vagy sem, mivel mindhárom azonos. Győződjön meg róla, hogy a “Change” “Depth” ellenőrzik, mielőtt a [OK]. A Status bar kellene 3 matched.

---

## Slide 67

EMELKEDŐ KIVÁLASZTÁSI SZABÁLYOK

Az emelkedők kiválasztási szabályai lehetővé teszik számunkra, hogy megváltoztassuk a szabályokat, hogy hogyan szeretnénk az emelkedőket kiválasztani, vagy magunk határozzuk meg az emelkedőt.

Ha a Rules nem változik, az IRRICAD feltételezi, hogy a függőleges felszállócső átmérője megegyezik a legnagyobb cső vagy szelep átmérőjével a két összekötött mélység közül a nagyobbikban. Az IRRICAD azt is feltételezi, hogy a felszállócső anyagtípusa megegyezik a két mélység közül az alacsonyabb mélységben lévő legnagyobb (Size of the Top and Type of the Bottom).

Azonban általában a Sprayline blocks vagy Tape blocks konkrét elképzeléseink vannak arról, hogy milyen legyen az emelkedő. Ez azt jelenti, hogy meg kell változtatnunk a szabályokat, vagy ki kell választanunk egy konkrét emelkedőt a Pipe adatbázisban.

4. Válassza a Design|Riser Selection Rules. “Depth 1” mindig a felső mélység, ebben az esetben 0 mivel ez a szóróvonalak mélysége “Depth 2” az alfővonal mélysége, tehát írja be, hogy 600. Ahhoz, hogy az emelkedő ugyanolyan méretű és típusú legyen, mint a Sprayline önmagában hagyjuk Rule ellenőrizve “Riser” és ugyanúgy ellenőrzive a Top for “Size” and Top for “Type”.

---

## Slide 68

Szeretnénk azonban meghatározni egy adott emelkedőt, amelyet ki kell választani. Válassza a User for “Riser” és válassza a 3/4" (20mm) Polyethylene Hose mint a felszállóegység, amelyet ilyen kialakításban kívánunk használni. Ezután a méret és a típus, ami a blokkban van, figyelmen kívül hagyjuk, amikor kiválasztjuk a csőadatbázisból a felszállóvezetéket.

5. Most beállíthatjuk a “Rule” a vezérlőszelepekhez. A “Depth 1” to -100 és “Depth 2” 600. Mivel a felszállóvezetékünk ugyanolyan méretű és típusú lesz, mint maga az alcsőhálózat, így meghagyjuk Rule nézzük a “Riser” és szintén ellenőrizzük a Top for “Size” és a Bottom for “Type”.

---

## Slide 69

Ha a szelepeket a talajszinten hagytuk volna, akkor a ¾"-os felszállóvezetéket választottuk volna a csöveken lévő szelepek összekötésére. Ha a szelepek más mélységben vannak, akkor ez megszűnik.

6. Most futassa a Design|Computer Selection of Fittings. Ha ez megtörtént, nézze meg a Report|Costing/BOM Reports. Többféle közül lehet választani, és ezeket igény szerint ki lehet nyomtatni.

7. Ráközelíthet egy csomópontra, és a Select Object, kiemelni a csomópontot, és a Change hozzáférhet a [Show Fittings] gombra a csomópont párbeszédpanelen, hogy láthassa az IRRICAD által az adott csomópont megoldásához kiválasztott szerelvényeket. Vegye figyelembe, hogy ha az adatbázisban nincs megfelelő oldalirányú elvezetés, amely engedélyezve van a kiválasztásra, akkor helyette egy téglalap lesz kiválasztva.