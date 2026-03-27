# Irricad tutorial 1.3.1-1.3.6.

> Source: `Gyakorlat\Irricad tutorial\Irricad tutorial 1.3.1-1.3.6..pptx`

---

## Slide 1

Irricad

---

## Slide 2

Blokk/tömb (Block) | Lehetőség egy terület egyenletes távolságban elhelyezett szóróvonalakból (Spray Block) vagy szalagokból (Tape Block). A szóróvonalak lehetnek összekapcsoltak vagy nem összekapcsoltak (lásd alább). Közvetlenül a bevitel után minden egyes szóróvonal vagy szalag önálló elemmé válik. A blokk használata nem határozza meg öntözési blokkot. Ez azt jelenti, hogy a Block eszközök segítségével az összes permetezési vonalakat egy tervhez egyszerre. A zónák csak akkor válnak meghatározhatóvá, amikor ezek a A permetezővonalak vezérlőszelepekhez vannak csatlakoztatva

Vezérlőszelep/Szabályozószelep (Control Valve) | Bármely olyan eszköz, amellyel szabályozható a víz áramlása egy kifolyóhoz vagy kifolyócsoporthoz.

Öntözési blokk egység (Irrigation Block entity) | Lehetőség egy terület egyenletesen elosztott szórósorokból vagy szalagokból történő lefektetésére, az alcsövek, az öblítő elosztók és a vezérlőszelepek automatikus elhelyezésével. A szóróvezetékek lehetnek összekapcsoltak vagy nem összekapcsoltak (lásd alább). Minden blokkegységet öntözési zónaként definiálnak.  Ezeket egy teljes egységként kezeli, és az Eszközök|Blokkok felosztása opcióval fel lehet osztani.

Fővezetékcsövek (Mainline Pipes) | A vezérlőszelepek vízellátáshoz való csatlakoztatására használt csövek.

Fővonali csatlakozási pontok (Mainline Outlets) | Kimenetek egy fővonalon. Minden egyes kivezetést zónaként kezelünk, és feltételezzük, hogy a következő feladatokat is ellátja  zónaszabályozó szelep funkcióját is ellátja. A szelepes sprinklerek fővezetéki kimenetek.

Egyéb. Hidraulikus  Tételek (fővonal) (Misc. Hydraulic  Items (mainline)) | A fővezeték csővezetékbe vagy csővezetékre csatlakozó olyan elemek, mint például elzárószelepek, visszaáramlás-gátlók, légtelenítő szelepek.

Egyéb. Hidraulikus Tételek (zónák) (Misc. Hydraulic Items (zones)) | Olyan elemek, mint a leválasztó szelepek, visszaáramlás gátlók, légtelenítő szelepek, amelyek csatlakoztatva vannak a következőkhöz a zónacsőbe vagy a zónacsőre csatlakoznak.

Kimenet (Outlet) | Bármilyen eszköz, amely vizet bocsát ki az öntözőrendszerből.

---

## Slide 3

Sprayline (csatlakozás) | Egyenlő távolságban lévő külső kivezetéseket tartalmazó zónavezeték, más néven oldalvezeték. A összekapcsolt szóróvezetéket egyetlen egységként tartják fenn.

Sprayline (nem csatlakoztatva): | A kivezetések egyenletes elhelyezésének módszere egy zóna- vagy fővezetékcső mentén. Amint a permetezővonalba való belépés után egyedi csövekké és kifolyókká alakul át, azaz nem egyetlen egységként tartják fenn.

Rendszerkötelezettség (System Duty) | Olyan helyzet a fővezetékben (szabályozószelepek be- vagy kikapcsolásából adódóan), amelyben  az áramlások egy adott időintervallumra rögzítettek. Más néven állomások, készletek vagy csoportok.

Szalagok (Tapes) | Oldalvezeték belső kibocsátókkal (csepegtetőkkel), általában csepegtetővezetéknek nevezik.

Vízszolgáltatás/Vízellátás (Water Supply) | Az öntözőrendszer betáplálási helye

Zónák (Zone) | A vezérlőszelepek után következő elemek (beleértve magukat a szelepeket is). Egy zóna akkor válik meghatározhatóvá, amikor a vezérlőszelepek belépnek, és a zóna csövek vagy szóróvezetékek csatlakoznak hozzá, függetlenül attól, hogy a szóróvezetékek, csövek és kivezetések hogyan vagy mikor kerültek belépésre.

Zóna kimeneti pontok (Zone Outlets) | Kimeneti pontok egy zónán belül

Zónacsövek (Zone Pipes) | A zóna kimenetek és a vezérlőszelepek összekötésére szolgáló csövek. Más néven alcsatornák

---

## Slide 4

Az IRRICAD-ban található tervek a következőkből állnak:

Egy vízforrás

Fővezetékcsövek (a vízellátást vagy vízellátást a szelepekkel összekötő csövek).

Szelepeket tartalmazó zónák, zónacsövek (a zónaszelepeket a mellékcsatornákhoz vagy kifolyókhoz csatlakoztató csövek, pl. alcsatornákat), és kifolyók, szóróvezetékek (az oldalvezetékekkel egyenértékűek) vagy szalagok (csepegtetővezeték).

Egy zóna akkor válik meghatározhatóvá, amikor egy vezérlőszelep be van írva, és a zónacsövek, szóróvezetékek, szalagok és/vagy  kifolyók csatlakoznak hozzá.

---

## Slide 5

NAGYON EGYSZERŰ KEZDETI TERVEZÉS

Az ebben a részben lefedett feladatok:

Zóna és fővonal elemek használata

Egy egyszerű rendszer megrajzolása

Szelepek bekapcsolása

A csövek méretezése a szükséges nyomások alapján

Jelentések olvasása

---

## Slide 6

Ez a rész az IRRICAD-tervezés alapvető fogalmait mutatja be. Ezeknek a fogalmaknak és elveknek a megértése lehetővé teszi, hogy nagyobb és összetettebb tervekben is alkalmazza őket.

---

## Slide 7

1. Az IRRICAD indításához kattintson duplán az IRRICAD ikonra, vagy válassza Start|All Programs|IRRICAD Pro|IRRICAD Pro V16. Ha az IRRICAD már fut, válassza File|New egy új terv dolgozásához.

2. Menj a Settings|Irrigation - Design

Specific és [Browse] a Tutorial.mdb filet.

Jelölje ki és válassza ki [Open].

---

## Slide 8

3. Válaszd ki a Units részt, majd [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ezeket a beállításokat minden egyes tervnél megőrizheti, ha a [Save As Default] gombot választja.

---

## Slide 9

4. Válaszd a Misc fület (Settings|Miscellaneous) és válaszd a Medium “Design Size” (a párbeszéd központja). Majd [OK].

---

## Slide 10

A RENDSZER ALAPRAJZÁNAK MEGRAJZOLÁSA

5. Válassza ki a Mainline|Water Supply és

helyezze a vizet a képernyőre, a bal oldal közelébe.

Hagyja a a bejegyzéseket 0, így az IRRICAD

kiszámítja a rendszer alapját az Ön által

rajzolt rendszerhez.

Majd [OK] a párbeszédpanel elfogadásához és

bezárásához.

---

## Slide 11

6. Válassza ki a Mainline|Pipe. Hagyja a csövet úgy, ahogyan “Computer Selected” hogy az IRRICAD méretezze a csövet az Ön számára. Majd [OK] és kattintson a vízellátás közepére a cső kezdőpontjának elhelyezéséhez (bal egérgombbal kattintva a képernyőn). A cső a kurzorral együtt gumiszalagot húz, amíg el nem helyezi a cső végpontját vagy következő pontját (ha a cső hajlított). A cső olyan, mint egy folytonos vonal, és

gumiszalagot fog létrehozni a pontok között.

A cső befejezéséhez kattintson a jobb gombbal és

válassza a következő lehetőséget

Restart (Right-Click|Restart).

---

## Slide 12

A fővezeték és a zónaelemek között mindig kell lennie egy vezérlőszelepnek - a vezérlőszelepektől felfelé mindig vannak a fővezetéki tételek és a vezérlőszeleptől lefelé mindig zóna tételek. A vezérlőszelepet kiválaszthatja a Mainline or the Zone menu (Mainline|Control Valve or Zone|Control Valve).

7. Válassza a ¾” (20mm) Electric Valve, majd [OK] és helyezze azt a fekete csomópontra (négyzet) a fővezeték

cső végén. Az elhelyezés után az

IRRICAD egy alapértelmezett nevet

rendel hozzá, amely a következő

Zone no. 1 ehhez a vezérlőszelephez,

mert a szelepeket azonosítani kell.

Majd [OK].

A fekete csomópont eltűnik, amikor a

vezérlőszelep csatlakozik hozzá.

---

## Slide 13

8. Most válassza ki a Zone|Pipe. Hagyja a csövet a “Computer Selected”, majd [OK] és helyezze a kezdőpontot a vezérlőszelepre. Kattintson a zónacső végpontjának elhelyezéséhez. Ha elkészült a zónacső, Right-Click|Restart.

9. Válassza ki a Zone|Outlet. Majd válassza a Big Impact Drive Sprinkler. A “Nozzle” mezőben kiválaszthatja a kapcsolódó fúvókákatehhez a szórófejhez. Válassza ki a 4.9mm fúvóka. Hagyja a

“Pressure” and “Flow” mint alapértelmezett értékek.

Majd [OK] és helyezze a kimeneti nyílást a zóna

végére. A cső végét a fekete csomópont közepére.

A fekete csomópont eltűnik, amikor a kimenet

csatlakozik hozzá.  Megrajzoltuk a rendszer

elrendezését, kiválasztottuk a a szelepeket és a

sprinklereket, és lehetővé tettük az IRRICAD számára

a rendszer kiválasztását, csőméreteket és, hogy kiszámítsa

a szükséges rendszerteljesítményt.

---

## Slide 14

A CSATLAKOZÁSOK ELLENŐRZÉSE

10. Válassza a Design|Check Outlet Connectivity. Ha minden csatlakoztatva van, folytassa a Design. Ez az eszköz nem kötelező, de új felhasználóknak és összetett tervek esetén ajánlott. A nem összekapcsolt elemeket egy körben lévő piros kereszt jelzi. Ezek eltávolíthatók a Design|Clear Connectivity Marks.

---

## Slide 15

Ha valamelyik kivezetés vagy vezérlőszelep csatlakoztathatatlannak van jelölve, ellenőrizze, hogy nem látható-e fekete csomópont, ahol a kivezetés, a vezérlőszelep vagy a vízellátás csatlakozik a csövekhez (használja a View|Zoom Window és rajzoljon egy ablakot, ahol nagyítani szeretne). Ha e pontok valamelyikénél fekete csomópontot lát, az azért van, mert a szelep, a vízellátás vagy a vízkivezetés nem csatlakozik a csőhöz. Válassza ki a szelepet, a vízellátást vagy a kifolyót (Modify|Select Object és kattintson az elemre) és mozgassa az elemet a csomópont közepére (Modify|Move és kattintson az elemre). A csomópont eltűnik, ha az elemet egy csőhöz csatlakoztatják. Ha még mindig gond van a csatlakoztatással, ellenőrizze a “Default Snap Mode” a Settings|Snap majd “Connect”. Egy másik ok, amiért az elemek nem kapcsolódnak, az az, hogy zónaelemeket próbál összekapcsolni a fővonalelemekkel, vagy fordítva. Ne feledje, hogy a zóna és a fővezetéki elemek között szükség van egy szabályozószelepre.

---

## Slide 16

ZÓNATERVEZÉS

Most a csövek méretezésével megtervezhetjük a zónát. Látni fogja, hogy a Zónatervezés menü négy lehetőséget tartalmaz. Analyse akkor használatos, amikor kiválasztotta a csőméreteket, vagy miután további módosításokat végzett a terven. LP Design akkor használjuk, ha a zónacsöveket a kimeneteknél szükséges nyomás alapján kívánjuk méretezni. Velocity Design akkor használjuk, ha a csöveket egy maximális sebesség alapján szeretnénk méretezni, vagy ha a csövek hurkoltak. Detailed Analysis rendszerint a tervezés befejezésekor használják, és a számított nyomások alapján iteratív módon módosítja az egyes sprinklerek áramlását, így pontosabb elemzést ad, mint a névleges áramlásokon alapuló elemzés.

---

## Slide 17

11. Válassza Design|Zone Design|LP Design. Látnia kell, hogy a cső színe megváltozik. A csövek színe az adatbázisban van tárolva.

Az IRRICAD azt is ellenőrzi, hogy a szelepen áthaladó áramlás megfelel-e a gyártói előírásoknak, és kiszámítja a szelep fejveszteségét.

---

## Slide 18

A GAZDÁLKODÁSI KÖVETELMÉNYEK BEVITELE

Az IRRICAD-nak tudnia kell, hogy a rendszer hogyan fog működni. Ezt nevezzük Menedzsmentnek, és ezt a feladatot többféleképpen is el lehet végezni. A menedzsment lehetővé teszi számunkra, hogy megadjuk, mikor vannak be- és kikapcsolva a vezérlőszelepek.

12. A mi egyszerű példánkban csak egy szelep van, így a legegyszerűbb lehetőség a következő kiválasztása Design|Assign All Zones to One System Flow. Ez az opció automatikus. Az IRRICAD hozzárendeli “Zone no. 1” hogy működjön a System Flow 1. Majd [OK].

---

## Slide 20

FŐVONAL TERVEZÉSE

Most már méretezhetjük a fővonalat. Észre fogja venni, hogy itt ugyanaz a négy beállítási lehetőség áll rendelkezésre, mint a Zone Design menüpontban. Az egyetlen különbség az, hogy LP Design a csövek méretezése a vezérlőszelep előírt nyomása alapján történik, és hogy Velocity Design kell használni, ha a rendszer egynél több vízellátással rendelkezik.

13. Válassza a Design|Mainline Design|LP Design. Látnia kell, hogy a cső színe megváltozik. A csövek színe ismét az adatbázisban van tárolva.

---

## Slide 21

JELENTÉS

14. Válassza a Reports|Zone Design Reports|Zone Design Summary. Ez a jelentés összefoglalja, hogy mi történik a zónában - a kimeneti nyílásoktól a vezérlőszelepig.

---

## Slide 22

Talán a leghasznosabb jelentések a Full és a Pipe jelentés. A Full jelentés megadja a cső hosszát, a nyomáskülönbséget és a sebességet, míg a Pipe jelentés megadja a csőben lévő nyomást, valamint a kezdő- és végpont magasságát. Mindkét jelentés megadja a cső méretét és a csőben lévő áramlást.

---

## Slide 23

16. Most nyissa meg a Reports|Mainline Design Reports|System Duty Report. Itt láthatjuk az IRRICAD által az Ön által tervezett rendszer működtetéséhez kiszámított rendszerteljesítményt.

---

## Slide 24

A TERVEZÉS VÉGLEGESÍTÉSE

Ha a kimeneti nyílások nem nyomáskiegyenlítő üzeműek Detailed Analysis előnye, hogy az egyes kimeneti nyílásokon uralkodó tényleges nyomás alapján jelentheti a tényleges terepi áramlásokat. Ez jelentős lehet, ha a zóna nagy, ha fővezetéki kivezetéseket használtak, vagy ha magassági értékeket vettek figyelembe.

19. Ha elégedett a zónatervezés eredményeivel, és nincs szükség változtatásra, futtassa le a Detailed Analysis. A futtatáshoz Zone Design|Detailed Analysis először állítsa be a szelepnyomást a Design|Zone Design Configuration. A “D/S Valve Pressure” oszlopba írja be a “Actual Valve Pressure” oszlopot.

---

## Slide 25

20. Most futtassa le a Design|Zone Design|Detailed Analysis a zónatervezési eredmények véglegesítése. Ellenőrizze a zónajelentéseket a Reports|Zone Design Reports.

21. Ha a Zone reports jó, újra futtatni a Mainline Design. Because ebben a konstrukcióban csak egy vezérlőszelep van, nincs értelme a futásnak Mainline Detailed Analysis. Futassa a  Mainline Design|Analyze. Majd nézze meg a Mainline jelentést.

---

## Slide 26

EGYSZERŰ GYEPTERVEZÉS

Az ebben a bemutatóban lefedett feladatok:

Zóna és fővonal elemek

Egyszerű háttérinformációk megrajzolása

A csővezeték szélességének beállítása

Egyszerű gyeprendszer rajzolása

A szükséges kimeneti nyomások beállítása

Kimeneti csatlakozók (emelkedők) kiválasztása

Az adatbázis szimbólumainak átméretezése a tervezési méretnek megfelelően

A Módosítás eszköz használata

Az ívek manuális tájolása

Szelepek bekapcsolása

Csövek méretezése nyomás alapján

Jelentések olvasása

---

## Slide 27

Ez a bemutató egy egyszerű módszert mutat be több öntözőberendezés elhelyezésére és a vízellátáshoz való csatlakoztatására. Csak demonstrációs célokat szolgál, ezért kis terjedelmű.

---

## Slide 28

AZ INDULÁS

1. Kattintson duplán az IRRICAD ikonra, vagy válassza a Start|All Programs|IRRICAD Pro|IRRICAD 16 to indítsa el az IRRICAD-ot. Ha az IRRICAD már fut, válassza a File|New a tiszta tervezés megkezdéséhez.

2. Menjen a Settings|Irrigation - Design Specific és [Browse] válassza ki a Tutorial.mdb filet. Jelölje ki és válassza ki [Open].

3. Ugyanezen a lapon módosítsa a“Zone Pipes” vonalszélesség 2 és a “Mainline Pipes” vonalszélessége 3.

---

## Slide 29

4. Menjen a Units fülre, és kattintson a [Metric] gomb megnyomásával visszaállíthatja az alapértelmezett egységeket ehhez a bemutatóhoz. Ezek a beállítások minden egyes tervnél megőrizhetők a [Save As Default] gombbal.

Az előző bemutatóban nem vontunk be semmilyen háttérinformációt. Ez nem szokványos, hiszen a legtöbb esetben a területet, kerítésvonalakat stb. már a hidraulikus rendszer berajzolása előtt fel kell vázolni. Ebben a tervezésben néhány alapvető háttérinformációt fogunk beírni.

5. Válassza a Draw|Rectangle|2 Point és helyezze el az első pontot a képernyőn a bal egérgombbal kattintva. Mozgassa a kurzort, és kattintson újra a téglalap ellentétes sarkának (a második pont) elhelyezéséhez.

---

## Slide 30

6. Válassza ki a Modify|Change és kattintson a téglalap határára. A párbeszédpanelen módosítsa a “Width” és “Height” 3.5m. Majd [OK]. Válassza ki a View|Zoom All then View|Zoom Out.

---

## Slide 31

A RENDSZER KIALAKÍTÁSA

7. Válassza ki a Mainline|Water Supply és helyezze a vízkészletet a tér jobb szélére, némi távolságba (bal egérgombbal kattintva helyezheti el). A párbeszédablakban hagyjuk meg az összes mezőt  0. Majd [OK].

8. Válassza ki a Settings|Miscellaneous és változtassa meg 0.5 a “Base Database Symbol Size”, győződjön meg róla, hogy “Update Database Symbols” ellenőrizve van. Majd [OK]. A képernyőn megjelenő hidraulikus szimbólumok mostantól kisebbek lesznek.

---

## Slide 32

9. Válassza ki a Zone|Outlet. A párbeszédpanelben válassza ki a Garden Spray Sprinkler a lefelé mutató nyílra kattintva és a kívánt elem kiemelésével. A “Nozzle” mezőben megjelenik a 10 garden Nozzle. Változtassa meg a “Pressure” 20m és az ívet a 90o. A“Riser” mezőben válassza ki a ½” x ½” Flexible Swing Joint (a felszállócső határozza meg, hogy a sprinkler hogyan csatlakozik a csőhöz). Majd [OK].

---

## Slide 33

10. Helyezzen el egy kimeneteket a négyzet minden sarkában a bal egérgombbal kattintva.

11. Észre fogja venni, hogy az ívek nem a négyzet belsejében lévő vízre irányulnak. Ezt manuálisan fogjuk kijavítani a Modify|Change és egy nedvesített ívre kattintva. A párbeszédpanelen módosítsa a “Start Angle” 0, 90, 180 or 270 szükség szerint (bottom left = 0, top left = 270, top right = 180 and bottom right = 90). Majd [OK]. Ismételje meg ezt minden egyes ívnél.

---

## Slide 34

12. Csatlakoztassa a kivezetéseket a Zone|Pipe tool (Computer Selected pipe) és az egyes elemekre kattintva csatlakoztassa a csőhöz. Kezdje a bal felső kivezetésnél, majd a jobb felső, majd a jobb alsó és végül a bal alsó kivezetésnél. Right-Click|Restart.

13. Right-click|Snaps|Midpoint és kattintson a jobb felső és a jobb alsó locsolót összekötő csőre. Húzza ezt a csövet egy kicsit jobbra, körülbelül félúton a vízkészlet felé. Kattintson az egér bal gombjával a cső végpontjának elhelyezéséhez, majd Right-Click|Restart.

---

## Slide 35

14. Válassza ki a Zone|Control Valve és válassza a 1” (25mm)

Electric Valve. Helyezze a szelepet a zónacső végére.

15. Válassza ki a Mainline|Pipe és kattintson a bal gombbal a szelepre, majd kattintson a bal gombbal a vízellátásra. Right-Click|Restart.

---

## Slide 36

A CSATLAKOZÁSOK ELLENŐRZÉSE

16. Válassza ki a Design|Check Outlet Connectivity. Ha minden csatlakoztatva van, folytassa a Design. Ez az eszköz nem kötelező, de új felhasználóknak és összetett tervek esetén ajánlott. A nem összekapcsolt elemeket egy körben lévő piros kereszt jelzi. Ezek eltávolíthatók a Design|Clear Connectivity Marks.

---

## Slide 37

Ha valamelyik kivezetés vagy vezérlőszelep nem csatlakoztatottként van megjelölve, ellenőrizze, hogy nem látható-e fekete csomópont, ahol a kivezetés, a vezérlőszelep vagy a vízellátás csatlakozik a csövekhez (válassza a View|Zoom Window és rajzoljon egy ablakot, ahol nagyítani szeretne). Ha e pontok valamelyikénél fekete csomópontot lát, az azért van, mert a szelep, a vízellátás vagy a vízkivezetés nem csatlakozik a csőhöz. Válassza ki a szelepet, a vízellátást vagy a kifolyót (Modify|Select Object és kattintson az elemre) és mozgassa az elemet a csomópont közepére (Modify|Move és kattintson az elemre). A csomópont eltűnik, ha az elemet egy csőhöz csatlakoztatják. Ha még mindig gond van a csatlakoztatással, ellenőrizze a “Default Snap Mode” a Settings|Snap és “Connect”. Egy másik ok, amiért az elemek nem kapcsolódnak, az az, hogy zónaelemeket próbál összekapcsolni a fővonalelemekkel, vagy fordítva. Ne feledje, hogy a zóna és a fővezetéki elemek között szükség van egy szabályozószelepre.

---

## Slide 38

ZÓNATERVEZÉS

Most a csövek méretezésével megtervezhetjük a zónát.

17. Válassza ki a Design|Zone Design|LP Design. Látnia kell, hogy a cső színe megváltozik. A csövek színe az adatbázisban van tárolva. Ha a kiválasztott csőnek ugyanaz a színe, mint a “Computer Selected” cső nem fog színváltozást látni.

Az IRRICAD azt is ellenőrzi, hogy a szelepen áthaladó áramlás a gyártó által az adott szelepre megadott specifikáción belül van.

---

## Slide 39

A GAZDÁLKODÁSI KÖVETELMÉNYEK BEVITELE

Az IRRICAD-nak ismételten tudnia kell, hogy a rendszert hogyan fogják működtetni. Ezt nevezzük Menedzsmentnek, és ezt a feladatot többféleképpen is el lehet végezni. A menedzsment lehetővé teszi számunkra, hogy megadjuk, hogy a vezérlőszelepek mikor vannak be- és kikapcsolva.

18. A mi egyszerű példánkban csak egy szelep van, így a legegyszerűbb lehetőség a következő kiválasztása Design|Assign All Zones to One System Flow. Ez az opció automatikus, az IRRICAD hozzárendeli a “Zone no. 1” hogy működjön a System Flow 1. Majd [OK].

---

## Slide 41

FŐVONAL TERVEZÉSE

Most már megtervezhetjük a fővezetéket.

19. Válassza a Design|Mainline Design|LP Design. Látnia kell, hogy a cső színe megváltozik. A csövek színe ismét az adatbázisban van tárolva.

---

## Slide 42

JELENTÉS

20. Válassza ki a Reports|Zone Design Reports|Zone Design Summary. Ez a jelentés összefoglalja, hogy mi történik a zónában - a kimenetektől a vezérlőszelepig.

A teljes zónaáramlást jelentik. A legkisebb és legnagyobb megengedett kimeneti nyomás kiszámítása a kimeneti párbeszédpanelen megadott nyomás és az áramlási tűrés alapján történik. Garden Spray Sprinkler az adatbázisban. Ez a tűréshatár 12,8%-os nyomásingadozást tesz lehetővé. A tényleges kimeneti nyomásingadozás ebben a rendszerben 0%. Az IRRICAD kiszámítja a szükséges szelepnyomást (a szeleptől lefelé) és az ebből eredő minimális és maximális kimeneti nyomást a zónában.

---

## Slide 43

A TERVEZÉS VÉGLEGESÍTÉSE

21. Ha elégedett a zónatervezés eredményeivel, és nincs szükség változtatásra, futtassa le a Detailed Analysis. Ennek érdekében először állítsa be a szelepnyomást a Design|Zone Design Configuration. A“D/S Valve Pressure” oszlopba írja be a nyomást, amelyet a“Actual Valve Pressure” oszlopot.

22. Most futtassa a Zone Design|Detailed Analysis a zónatervezési eredmények véglegesítése. Ellenőrizze a Zone reports.

23. Ha a Zone reports jó újra lefuttatni Mainline Design. Mivel ebben a konstrukcióban csak egy vezérlőszelep van, nincs értelme a Mainline Detailed Analysis. Futassa a Mainline Design|Analyze. Nézze meg a Mainline Design Reports.

---

## Slide 44

ELHELYEZÉSI SEGÉDANYAGOK ÉS TIPPEK

A következő elhelyezési segédletek egyes feladatok egyszerűsítésére és felgyorsítására szolgálnak:

Köríves kurzor: Settings|Drawing Items – “Circular Cursor”

Közvetlen belépés: Keyboard

Hidraulikus elemek csatlakoztatása: Settings|Snap

Hely vs. Kapcsolat: Settings|Snap

Rács: Settings|Grid

Rácsra kattintás: Settings|Snap

Ortho üzemmód: Settings|Drawing Items – “Ortho”

Csapdák: Right-click|Snaps

Futó pillanatok: Settings|Snap.

---

## Slide 45

KÖR ALAKÚ KURZOR

A körkörös kurzor egy olyan eszköz, amely arra használható, hogy az elemeket egy adott távolságra pozícionálja egy meglévő elemtől. Megadunk egy sugarat a kívánt távolságban, és a kurzort vizuális helymeghatározóként használjuk a következő elem elhelyezéséhez.

Ez a szerszám minden geometriai és hidraulikus szerszámhoz használható.

Egy példa ennek az eszköznek a használatára az lenne, ha a kerítés vonalától meghatározott távolságban egy szalagtömböt rajzolnánk be.

---

## Slide 46

KÖZVETLEN BEJELENTKEZÉS

A távolságok, szögek és koordináták közvetlenül a billentyűzet segítségével adhatók meg. A karakterek beírása közben azok az állapotsor bal oldalán jelennek meg. Nyomja meg a <Enter> billentyűvel végrehajtja a parancsot.

Egyetlen szám mindig egy hossz; a szögeknél először egy hosszúságra van szükség, a koordináták pedig két szám, vesszővel elválasztva. Pl:

Hosszúság 	34 	<Enter>

Hossz és szög 	34,<90 	<Enter>

Koordináták 	0,0 	<Enter>

Ez a funkció minden geometriai objektumra használható.

---

## Slide 47

HIDRAULIKUS ELEMEK ÖSSZEKAPCSOLÁSA

Az IRRICAD-nak az irányítási, tervezési, elemzési és szerelvénykiválasztási folyamatok során "tudnia" kell, hogy a rendszerben lévő hidraulikai elemek hogyan kapcsolódnak egymáshoz, majd pedig a következőkhöz control valves vagy Water supplies. A kapcsolatoknak ezt a listáját nevezzük “Connectivity” és számos olyan szabályt és mechanizmust eredményez, amelyek segítenek biztosítani a rendszer helyes elrendezését.

A csöveknek, szóróvezetékeknek és szalagoknak mindig közvetlenül kell csatlakozniuk egy ponthidraulikus elemhez, nem pedig egy másik csőhöz, szóróvezetékhez vagy szalaghoz. Azokban az esetekben, ahol nincs vízellátás, szabályozószelep, kivezetés vagy egyéb hidraulikai elem, a csatlakozást egy “Junction”, amely jellemzően fekete négyzet alakú szimbólumként jelenik meg. Ha például egy csővezeték irányt változtat, a két cső között csomópont keletkezik. A csövek, szóróvezetékek és szalagok szabad végeinek szintén csatlakozniuk kell egy csomóponthoz vagy egy ponthidraulikus elemhez. Junctions általában az IRRICAD-eszközök által automatikusan beillesztésre kerülnek, és egyszerűen a tervezési folyamat belső csomópontjaiként, a szerelvények kiválasztásának helytartóiként és az információk megjelenítésének helyeként szolgálnak.

---

## Slide 48

Ennek a rendszernek néhány következménye a következő:

Junctions nem törölhetők külön-külön, kivéve, ha a csatolást feloldották. Automatikusan eltávolításra kerülnek, amikor az összes csatlakoztatott elemet eltávolítják.

Junctions eltávolításra kerülnek, amikor ponthidraulikus objektumokat csatlakoztatnak hozzájuk.

Ha egy ponthidraulikai elemet törölnek egy csőből, szóróvezetékből vagy szalagból, akkor a helyére egy csomópont.

A hidraulikus elemek csak az azonos osztályba tartozó elemekhez kapcsolódhatnak (Zone vagy Mainline). A kivétel az Control Valves amely mindkettőhöz kapcsolódhat Zone vagy Mainline pipes.

A felhasználó segítése és a megfelelő kapcsolódás biztosítása érdekében a hidraulikus entitás-létrehozó eszközök alapértelmezés szerint vizuális alapú „csatlakozási módot” (snap) alkalmaznak. Ez a módszer egy felhasználó által definiált (Settings|Snap) képernyő távolsága annak meghatározásához, hogy a kattintott pont közelében lévő elemek hogyan kapcsolódnak egymáshoz. Ha a képernyő távolsága (azaz képernyőmilliméterben vagy hüvelykben) a kattintott pont és a legközelebbi hidraulikus elem között kisebb, mint a beállítás, akkor kapcsolat jön létre. Ezen túlmenően, ha rákattint egy csőre, permetezővezetékre vagy szalagra, az elem végétől a beállítási távolságon belül, akkor a csatlakozás pontosan a végén történik.

Ezzel a módszerrel elkerülhető, hogy nemkívánatos kis csődarabok keletkezzenek a csatlakozásokon túl, és olyan helyzetekben, amikor a csövek nincsenek teljesen csatlakoztatva azokhoz az elemekhez, amelyeknek szánták. Ne feledje, hogy a kattintás előtti nagyítással szorosabb (valós értelemben vett) kapcsolatok hozhatók létre.

---

## Slide 49

RÁCSOK

Egy rács beállítható tetszőleges távolságra az X és Y tengely mentén. Adjon meg egy értéket az „X” tengely (vízszintes) és az „Y” tengely (függőleges) menti térközhöz. Jelölje be a „Rácspontok megjelenítése” lehetőséget, ha látni szeretné a rácspontokat a képernyőn. Ha van egy meglévő eleme a képernyőn, és szeretné, hogy rácspontok jelenjenek meg erre az elemre (vagy az elem sarkára), írja be az elem (vagy sarok) koordinátáit az X és Y mezőkbe “Grid Origin”.

Rácsra illesztés

A rács létrehozása után lehetősége van a használatára Settings|Snap “Snap to Grid”. Egyszer “Snap to Grid” engedélyezve van, a kurzor csak a rácspontok között mozoghat.

Ez egy nagyon hasznos eszköz egyenes csővezetékek rajzolásához, sprinklerek meghatározott távolságra történő elhelyezéséhez (anélkül, hogy a  Sprayline tool) valamint geometriai objektumok pozícionálására és rajzolására.

---

## Slide 50

ORTHO MÓD

Ortho Mode minden új pontot vízszintesen vagy függőlegesen igazít a geometriai elemek és csövek előző pontjához. Az igazítási szög vízszintesről és függőlegesről tetszőleges szögre változtatható Settings|Drawing Items “Ortho Angle” beállítás.

Ortho mód geometriai és hidraulikus elemekhez egyaránt használható.

Tartva a <Ctrl> belépéskor lenyomja a gombot Ortho Mode ki fog kapcsolni Ortho Mode. Tartva a <Ctrl> gomb lenyomva, ha nincs bent Ortho Mode bekapcsolódni fog Ortho Mode-ban beállított szög segítségével “Ortho Angle” párbeszédpanel.

---

## Slide 51

KAPCSOLÁSOK ÉS FUTÓ KAPCSOLÁSOK

A raszterek lehetővé teszik, hogy pontokat helyezzen el vagy korlátozzon a rajz más objektumaihoz képest. Ha Snap parancsot használ egy pont helyének meghatározása közben, a pont a helyére kattan.

Snap A gyakran használt eszközök beállíthatók futó snap-ként, hogy ne kelljen ismételten kiválasztani őket. A futó snapek mindaddig aktívak maradnak, amíg ki nem kapcsolják őket “Running Snaps” párbeszéd. Ha a “Show Preview” opció van kiválasztva, majd amikor a kurzor egy olyan pont hatókörén belül mozog, amelyhez futó raszter van beállítva, a kurzor mellett megjelenik az adott raszter ikonja. Futás Snaps már elérhető rajz- és hidraulikus cikkekhez. Menj a Settings|Snap és válassza a [Running Snaps] gombot. Kiválaszthatja bármelyiket vagy az összeset. Ne felejtse el ellenőrizni a “RN Snaps On” jelölőnégyzetet.

Válassza a Right-click|Snap szerszámot, mielőtt az első vagy a következő pontokat egy szerszámba helyezné, ha  Running Snaps nincsenek bekapcsolva. A Right-click|Snap eszköz csak a következő kattintáskor aktív. Egy elem vagy pont egy meglévő zárt objektum közepére helyezéséhez használja Right-click|Snap|Center.

---

## Slide 52

Amikor hidraulikus elemeket rajzol a képernyőre (beleértve Contours és Spot Heights), a Right-click|Snap|Place eszköz ugyanaz, mint a beállítás “Default Snap Mode” to “Place” (inkább mint “Connect”) de csak a következő egérkattintásra aktív. Nagyon hasznos, ha a hidraulikus elemek elhelyezése lezárja a meglévő hidraulikus elemeket, és nem szeretné, hogy összekapcsolódjanak.

A Snap az eszközök nagyjából ugyanúgy működnek, mint a Connect. Az IRRICAD tűréstartományt használ. Ha egy elem ezen a tartományon belül van, akkor az IRRICAD feltételezi, hogy ehhez az elemhez szeretne kapcsolódni/csatlakozni. A tűréstartományt a nagyítási tényező, a képernyő távolsága és a világ távolsága határozza meg.

---

## Slide 53

MÓDSZEREK A SPRINKLEREK  ELHELYEZÉSÉRE

Ezek az oktatóanyagok a sprinklerek elrendezésére rendelkezésre álló különféle módszereket mutatják be.

Három fő módszer létezik:

A sprinklerek elhelyezése egyenként (ahogyan az előző oktatóanyagban látható)

Sprinklerek elhelyezése fix vagy egyenletes távolságra a csőhossz mentén

Öntözőberendezések automatikus elhelyezése szabálytalan területeken

Mielőtt megvizsgálnánk ezeket a különböző módszereket, hasznos megjegyezni, hogy nem kell kézzel tájolni a részkör szórófejek íveit. Az előző oktatóanyag részletezte a kézi módszert, mivel kevés volt a sprinkler, és könnyen meghatározható volt a kívánt tájolás. Az Area eszköz (a rövidítése Irrigation Area) az ívek automatikus orientálására szolgál. Ezt az eszközt akkor magyarázzuk meg, amikor megvizsgáljuk a sprinklerek elrendezésének különböző módjait.

---

## Slide 54

KEZDÉS

1. Kattintson duplán az IRRICAD ikonra, vagy válassza ki Start|All Programs|IRRICAD|IRRICAD Pro V16 és indítsa el az IRRICAD. Ha az IRRICAD már fut, válassza a lehetőséget File|New hogy tiszta tervezéssel kezdjük.

2. Menjen a Settings|Irrigation - Design Specific és [Browse] a Tutorial.mdb fileba. Jelölje ki és válassza ki [Open].

3. Változtasd meg a“Zone Pipes” vonalszélesség 2 és a “Mainline Pipes” vonalszélesség 3.

4. Menjen Units fület, és kattintson a [Metric] gombot az oktatóanyag alapértelmezett mértékegységeinek visszaállításához.

Ezeket a beállításokat minden tervnél megőrizheti a gombra kattintva [Save As Default] gombra.

---

## Slide 55

A SPRINKLER ELHELYEZÉSE RÖGZÍTETT HELYRE

Az oktatóanyagban szereplő feladatok:

Egyszerű háttérinformációk rajzolása

Az ívek automatikus tájolása

Cső és fix távolságra elhelyezett esőztetők hozzáadása egy műveletben

Egy pontra pattanva

---

## Slide 56

Ez a módszer lehetővé teszi, hogy a csöveket és az esőztetőket meghatározott távolságra egy műveletben helyezzék el.

5. Rajzolj egy téglalapot 25 x 15m segítségével a képernyőn Draw|Rectangle|2 Point. A téglalapot bármilyen méretű kirajzolhatja, majd kiválaszthatja Modify|Change és kattintson a téglalap szegélyére. Cserélje le a “Width” 25m és “Height” 15m.

6. Válassza a Mainline|Water Supply és helyezze a vízellátást a téglalap jobb oldalára. Hagyja az összes mezőt beállítva 0. Válassza [OK]. Válassza ki a View|Zoom All.

---

## Slide 57

7. Kattintson a téglalap szélére, majd válassza ki Zone|Area a meglévő sokszög öntözési területté alakításához. Kattintson [OK] az üzeneten, hogy a kiválasztott elemet Területté konvertálja. A párbeszédpanelen ellenőrizze, hogy a “Set Arc Orientation Using Area” jelölőnégyzet be van jelölve.

---

## Slide 58

8. Válassza ki a Zone|Sprayline és hagyja a csövet úgy “Computer Selected”.

9. Válassza a Low Flow Garden Sprinkler

mint sprinkler. Ez a sprinkler csak egy szórófej

van  (Low Flow Nozzle) amely automatikusan

megjelenik a “Nozzle” területen.

Hagyd a “Pressure” mint az alapértelmezett

nyomást 21m. Hagyd a “Riser” mezőt

No Component Selected és lépj be a 4.5m

mint a “Outlet Spacing” (fej-fej távolságra).

---

## Slide 59

10. Törölje a jelölést a “Connected” jelölje be a jelölőnégyzetet, mivel azt szeretnénk, hogy ezeket a tételeket különálló kivezetésként és csövekként kezeljék. Kattintson [OK].

11. Right-click|Snaps|Endpoint és kattintson a téglalap bal felső sarkára. Right-click|Snaps|Endpoint ismét, és kattintson a téglalap jobb felső sarkára. Right-Click|Restart. Egy csővonalat húztak a sprinklerekkel rögzített távolságban. A bal oldalról kiindulva húzzon egy másik vonalat úgy, hogy a cső érintse a nedvesített sugarak kiterjedését az előző kimeneti vonalhoz képest.

---

## Slide 60

EGYENES KÖRÖK A CSŐ HOSSZÚSÁGA MENTÉN

Az oktatóanyagban szereplő feladatok:

Egyszerű háttérinformációk rajzolása

Az ívek automatikus tájolása

Cső és egyenletesen elhelyezett esőztetők hozzáadása egy műveletben

Egy pontra pattanva

---

## Slide 61

Ez a módszer hasonló a fentihez, de a megrajzolt permetezővonal hosszát (vagyis a cső hosszát) használja, és szórófejeket helyez el a vonal elején és végén. Ezután a sprinklerek körülbelül az Ön által megadott távolságban egyenletesen helyezkednek el a kezdet és a vége között.

12. Végezze el a fenti oktatóprogramot (Elhelyezés Sprinklers a Fixed Spacing).

13. Válassza ki a Zone|Sprayline. Ennek az eszköznek emlékeznie kell a sprinklerre, a fúvókára, a nyomásra és a kimeneti távolságra a korábbiakról. Kattints a[Options] gombot, és törölje a pipát a“Fixed Spacing” jelölőnégyzetet. Kattintson [OK] mindkét párbeszédablakban.

14. Right-click|Snaps|Endpoint és kattintson a téglalap bal alsó sarkára. Right-click|Snaps| Endpoint ismét, és kattintson a téglalap jobb alsó sarkára. Right-Click|Restart.

15. Egy csővonalat húztak a sprinklerekkel rögzített távolságban. A bal oldalról kiindulva húzzon egy másik vonalat úgy, hogy a cső érintse a nedvesített sugarak kiterjedését az előző kimeneti vonalhoz képest.

---

## Slide 62

Az IRRICAD meghatározza, hogy a sprinklerek csak a vízben öntözzenek Area lasszó, amely közvetlenül a téglalap határán kívül van. A legtöbb esetben a megfelelő ívet választják ki, a sprinkler elhelyezésétől függően. Bármilyen ív a rajta kívül Area használatával módosítható Modify|Change. Kattintson a nedvesített sugarakra, és állítsa be a “Include Angle” a fenti oktatóanyagban leírtak szerint (A Simple Turf Design- Egyszerű gyep kialakítás).

---

## Slide 63

16. Csatlakoztassa a permetezővezetékeket a zónacsőhöz az oldalsó oldalak jobb oldalán. Válassz egy 1” (25mm) valve és csatlakoztassa a szelepet a zónacső végéhez.

17. Válassza a Mainline|Pipe és csatlakoztassa a szelepet a vízellátáshoz a rendszer befejezéséhez.

---

## Slide 64

18. Kövesse ugyanazt a tervezési eljárást, mint az előző oktatóanyagokban.

19. Válassza a Reports|Show Zone Pressure Limits hogy a kimeneten a minimális nyomást, a kimeneten pedig a maximális nyomást jelölje meg.

A permetezőszerszám segítségével egyenletesen elhelyezhető az esőztetők, és ezt követően törölhetők a csövek, ha a csöveket más módon kell csatlakoztatni. Ez az eszköz a nélkül is használható Area szerszám, anélkül, hogy az ívek vagy a nedvesített sugarak megjelennének, használata nélkül Snaps és minden olyan alkalmazásban használható, ahol egyenletes távolságra vagy rögzített távolságra van szükség a kimenetek között. vel együtt használható Grid, “Snap to Grid” vagy “Circular Cursor” elhelyezési segédanyagként.

---

## Slide 65

SPRINKLEREK AUTOMATIKUS ELHELYEZÉSE SZABÁLYTALAN TERÜLETEKEN

Az oktatóanyagban szereplő feladatok:

Egyszerű háttérinformációk rajzolása

Az ívek automatikus tájolása

Automatikusan meghatározza a térközt és az íveket egy területen

Elem áthelyezése

Csőcsatlakozás egynél több elemhez gyorsan

---

## Slide 66

A sprinklerek elhelyezésére használt harmadik módszer az ún Autohead. Vegye figyelembe, hogy Autohead általában kis, szabálytalan területekre használják. Autohead igyekszik egyenletes csapadékot fenntartani a területen. Emiatt a legjobb eredményeket akkor éri el, ha a különböző ívekhez illeszkedő csapadékszórókat vagy rögzített szórófejeket kombinálnak fúvókákkal. Zone|Area mellett használják Autohead a nedvesített ívek eligazítására.

20. Kapcsolja be az Orto módot a ikonra kattintva Settings|Drawing Items és engedélyezze "Ortho Mode" at 0o.

21 Válassza a Draw|Polygon|Irregular. Helyezze az első pontot a képernyő bal alsó sarkába. Mozgassa a kurzort jobbra, és írja be 15 a billentyűzeten, és nyomja meg a gombot <Enter>. Mozgassa a kurzort felfelé, és írja be 10 és nyomja meg a <Enter>. Ezzel a módszerrel húzzon tovább egy másik vonalat balra 5m, lefelé 5m, bal felé a számára 10m. Válassza ki a Right-click|Done hogy befejezze a sokszöget.

21. Válassza ki a View|Zoom All.

22. Kattintson a téglalap szélére, majd válassza ki Zone|Area a meglévő sokszög öntözési területté alakításához. Kattintson [OK] az üzeneten, hogy a kiválasztott elemet Területté konvertálja. A párbeszédpanelen győződjön meg arról “Set Arc Orientation Using Area” ellenőrizve van. Válassza ki a View|Zoom Out.

---

## Slide 67

23. Válassza ki a Mainline|Water Supply és helyezze el a vízellátást a sokszögtől jobbra. A párbeszédpanel összes mezőjét hagyja így 0. Válassza ki a [OK].

24. Jelölje ki a Area lasszót, és válassza ki Zone|Autohead és válassza az OK az üzeneten:

---

## Slide 68

A párbeszédpanelen állítsa be a "Sprinkler„ Low Flow Garden Sprinkler. Ennek a sprinklernek csak egy fúvókája van (Low Flow Nozzle) amely automatikusan megjelenik a “Nozzle” terület. Hagyja a “Pressure” mint az alapértelmezett nyomás 21m. Hagyja a “Riser” mezőt No Component Selected. Majd [OK].

Right-click|Snaps|Endpoint és kattintson a téglalap bal alsó sarkára. Right-click|Snaps| Endpoint ismét, és kattintson a téglalap jobb alsó sarkára. Right-Click|Restart.

---

## Slide 69

25. Válassza ki a Modify|Move és kattintson a jobb alsó szórófejre. A sprinkler mozgatásához kattintson a jobb alsó sarokban lévő új helyére.

26. Válassza ki a Zone|Cut Pipe. Ez az eszköz hasonló a Zone|Pipe és egy olyan eszköz, amellyel egyenes csőbe helyezhető, gyors csatlakozásokkal minden zónaelemhez, amelyen a cső keresztezi, anélkül, hogy az egyes elemekre kattintani kellene a csatlakozáshoz. Kattintson a bal felső szórófejre. Most kattintson a sprinklerre, ahol a terület felfelé megy. Kattintson a bal felső sprinklerre, majd a jobb felső szórófejre. Most kattintson a jobb alsó szórófejre, majd a bal szélső locsolóra Right-Click|Restart.

---

## Slide 70

27. Kövesse ugyanazt a tervezési eljárást, mint az előző oktatóanyagokban.

28. Mentse el a tervet másként Lawn.dez.

---

## Slide 71

MEGHATÁROZOTT MENNYISÉGŰ VÍZ ALKALMAZÁSA EGY TERÜLETRE

Az oktatóanyagban szereplő feladatok:

Elem módosítása

Öntözési területek használata

Futási idők meghatározása

A vízfelhasználás meghatározása

Sok esetben meghatározott mennyiségű vizet kell a növényre vagy tájra juttatni. Ez a növények vagy a talaj típusától, valamint attól függően változhat, hogy a hely pázsit, kert, árnyékos vagy napos.

Korábban az Öntözési terület eszközt használtuk (Zone|Area) thogy a nedvesített sugarakat egyszerűen egy határon belül tájoljuk. Ugyanez az eszköz lehetővé teszi számunkra, hogy meghatározzuk a felvinni kívánt vízmennyiséget, és ezt követően kiszámítsuk a futási időt. A Terület eszköznek két, egymástól független célja van. Nincs szükség ívekre a Terület eszköz vízigényekhez való használatához.

---

## Slide 72

Az Area lasszó egy teljes szakasz köré rajzolható, amelynek vízigénye azonos, még akkor is, ha ebben a szakaszban különböző szórófejek vagy több zóna (szabályozó szelep) található.

1. Ha még nem fejezte be a fenti oktatóanyagot (Automatically Placing Sprinklers in Irregular Areas) tedd meg most. Ha van, nyissa meg a mentett tervet.

2. Dupla kattintás a Area lasso (dupla kattintás ugyanazt teszi, mint Modify|Change). Megjelenik a Terület párbeszédpanel.

---

## Slide 73

A TERÜLET ABLAKA

3. A maximális intenzitás mm/óra mértékegységben adható meg. Ez a maximális vízmennyiség óránként, amelyet az adott területre vagy talajtípusra ki lehet juttatni. Belép 5 mint a“Maximum Allowable Intensity”.

4. A kijuttatáshoz szükséges vízmennyiség lehet térfogatban

kifejezve (US gallon vagy liter) vagy mélyslgben (inches or

mm). Válassza a  “Depth” és használja a 2mm. Majd [OK].

---

## Slide 74

A ZÓNA FUTÁSI IDŐK SZÁMÍTÁSA

Ha a Területeket használja, továbbra is használhatja az alapértelmezett 1 órás futási időt Design|Assign System Flows opciók (Management). Az irányítás befejezése után a Zone Flows Report (Reports|Management Reports|Zone Flow Report) megadja a zóna futtatásához szükséges időt az Area párbeszédablakban megadott kívánt mélység vagy térfogat eléréséhez.

5. Nyissa meg a Reports|Management Reports|Zone Flow Report. Ennek a jelentésnek a szükséges futási ideje 26 perc.

A Zone Flow Report zónánként jelenti a futási időt és a kijuttatott csapadékot a területre. A Water Requirements jelentés felsorolja az alkalmazott mennyiségeket és mélységeket az aktuális futási idő alapján (ami 1 óra).

---

## Slide 75

Beállíthatja a futási időt Design|Other Management Options|Assign System Flows to Zones hogy az legyen, amiről a Zone Flows Report (26 perc). Nyissa meg a Water Requirements jelentést a frissített 26 perces futási idővel.

6. Teljes a Mainline Design (fővonali tervezés).