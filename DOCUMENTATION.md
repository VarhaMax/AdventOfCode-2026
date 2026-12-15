# Documentation

## Day 1
Můj první nápad jak tuto úlohu řešit byl udělat 2 for cykly, jež by projížděli seřazený list všech čísel. První cyklus by se zastavil vždy na novém čísle, další by pak našel nové číslo a porovnala by se vzdálenost mezi oběma cyklama. Pak mi ale došlo, že mít řešení které je O(n^2) na první den nebude nejlepší volba, proto jsem se rozhodl udělat lehký počítací systém přes slovník, který vždy zapíše číslo jako klíč a jako value přidá jeho počet. Slovník jsem zvolil protože mi to přišlo jako nejlepší způsob jak uchovat 2 hodnoty které na sobě závisí společně.

Naštěstí jsem ve své funkci počítání musel použít reversed=True jelikož sorted() funkce Pythonu jde vzestupně, tudíž byla part B jen v změnění reversed na False.

## Day 2
U úlohy na den 2 jsem si uvědomil že vlastně nepotřebujeme vůbec vědět na jakém písmeně v řadě jsme, pouze potřebujeme spočítat skoky mezi nima. Tímpádem můj první nápad bylo vytvořit linked list, ve kterém by poslední element ukazoval na ten první, což udělá stejnej vzor jako v zadání (pořád opakující se roygbvroygbv...)

Po delší době snažení se najít způsob jak využít linked list jsem došel k tomu, že jim nerozumím dost abych je mohl použít v téhle úloze, plus jsem chtěl najít lehčí řešení

Došel jsem nakonec k řešení, které využívá počítání skoků mezi předešlým a aktuálním indexem ve vzoru.

Část B byla zase jednoduchá. Jelikož už mi řešení fungovalo, tak mi stačilo jen najít způsob jak udělat z instrukcí nejlepší možnou sekvenci. Nejdelší skok jsme věděl že může být pouze 6 (stejné písmeno na stejné písmeno), a při nedostatku písmen chceme použít písmeno vzdálené 5 skoků. List jsem seřadil podle rvbgyo. Na r začínáme, tudíž každý skok by měl 6, a dál jdou písmena které jsou od sebe 5 vzdálené. Tohle jsem udělal a stačilo to.

## Day 3
Úloha 3 mi hned přišla těžká. Jediný co, tak jsem hned ze začátku věděl že budu muset použít 2D list a system koordinací. Úloha A byla lehká, hned jsem věděl že způsob jak zjistim jestli existuje čtverec je podle toho že najdu 2 body a podívám se dolů jestli se ten čtverec nedokončí. Žádné velké problémy nebyly, pouze malé syntax chyby či přehlédnutí

Část B byla o hodně těžší, moje první myšlenka byla: ,,wtf tohle nedám". Po hodně dlouhém přemýšlením jsem si vzpomněl na vektory a jak udělat kolmý vektor, což jsem využil na to abych našel další body. Zjistit jakto všechno zapsat nebylo lehký, hlavně z důvodu mého nepřehledného programování.

Nejvíc mi vadí, že moje řešení bylo na O(n^3) a na O(n^4), i když jsem se snažil najít lepší řešení přes jakékolive metody.

## Day 4
Už je to dlouho od doby co jsem tuhle úlohu dělal, ale co si pamatuju tak jako první jsem chtěl najít nějaký pattern či opakování v hledání patternu písmen. Vůbec mě nenapadlo že nejlepší metoda bude zase brute force, kde jen vyzkouším všechny délky patternu do té doby než najdu pattern který fittuje. Tohle byla první úloha, která mi trvala víc jak den. Strávil jsem totiž první


Part B byl naštěstí jednoduchý a jen stačilo v importování dat vymazat každý newline a spustit stejný program.

## Day 5
Můj oblíbený den, jelikož jsem hned od začátku viděl řešení. A to bylo prostě a jednoduše brute forcenout všechny kombinace a spočítat které kombinace mi dají 3 místné číslo. Brute force funguje, jelikož instrukcí může být na nejvýš počet který není pro počítač moc těžký na computing. Také jsem využil toho že jsem se podíval do inputu a viděl jsem že je to krátky i pro mě.

Part B byla o něco horší, jelikož řešení toho na mě i hned nevyskočilo. Netrvalo dlouho a můj první pokus použití BFS však vyšel, takže den 5 byl v pohodě a o hodně lehčí než den 4 pro mě.

Od toho dne už jsem přestal řešit časovou komplexitu či jakoukoliv optimalizaci.

## Day 6
Den 6 byl strašný pro mě. Jako první řešení co jsem chtěl použít si už přesně nepamatuju 😭 ale vim že to bylo něco strašně překomplikovanýho na to jak lehký to zadání je. Nakonec mi vlastně došlo, že stačí najít jen venkovní vrstvu přes počet konekcí, tu odříznout a tohle opakovat dokud mi nezbyde jedno číslo. Part 1 byla lehká.

Part 2 však byla pro mě strašně těžká. Pochopit samotné zadání bylo hodně zajimavý, ale pak to vůbec napsat do kódu bylo 10x horší. Nakonec jsem došel k tomu, že si udělám provizorní coordinates v levým a pravým horním rohu, a poté shiftnu, rotatnu a flipnu čtverec tak aby vycházeli i ostatní coordinates. Zase jsem musel použít BFS abych spočítal vzdálenosti. Když se na to koukám zpětně, tak je ta úloha docela jednoduchá, ale pamatuju si že při řešení jsem to vůbec nezvládal.

## Day 7
Den 7 si skoro nepamatuju jak jsem ho řešil, vim jediný že moje metoda byla vždy se snažit najít předka který má přesně zadanou polohu, a při jakémkoliv between si zapamatovat 2 lokace, a poté co najdu první najít i tu druhou. Tenhle kód je fakt nehezký, ale funguje, takže jsem strašně rád.

Potom co mi hned nefungoval part 2 a netušil jsem proč jsem se rozhodnul, že už jsem do toho času investoval hodně a party 2 budou od teď až moc těžké i na mě, proto jsem se uspokojil s part 1.

## Day 8
Day 8 byl poměrně jednoduchý? Byl jsem až překvapen jak rychle jsem ho udělal. Kód je celkem jasný, ani nevim co sem napsat

U partu 2 mě lehce zklamalo, že nestačilo to jen nechat chvilku běžet. Pár minut jsem to zkoušel, pak mi došlo že asi proti tomuhle to je právě ochráněné. Vím přibližně jak bych udělal part 2, nevím ale jak bych to napsal do kódu a proto jsem part 2 neřešil.

## Day 11?
Pár dnů jsem přeskočil, u dnu 9 mi stačilo se podívat na zadání a řekl jsem si, že tohle řešit nebudu. Den 10 vím jak bych řešil, a přišel mi docela lehký, ale nenašel jsem čas na to to napsat, a když už jsem měl čas tak jsem se podíval na den 11 a ten se mi líbil víc, proto jsem 10 přeskočil. Použil bych však zase BFS na to abych našel nejkratší cestu u každého individuálního robota a poté to sečetl.

Part 1 byla až moc lehká, naučil jsem se díky ní o exec() a eval() funkci v pythonu, a hned od začátku jsem věděl jak to budu řešit. Zkusil jsem podobný kód i na part 2 ale po tom co mi to zase chvilku běželo, bralo 70% CPU a asi 3 gb RAM jsem si řekl že na part 2 musí být i lepší řešení

Part 2 byla však nejtěžší věc co jsem v advent of code dělal zatím. Kód vím jak funguje, dělal jsem ho však tak dlouho a už je tak pozdě že jsem ho celý dělal bez komentářů. V podstatě jde o to, že si rozdělím na instrukce, if podmínky a použiju intervaly na to abych nehledal všechna čísla zvlášť. V kódu jsem v rámci komentařů nechal pár zápisku které jsem si dělal. Přijít na to, jak mergovat tuples, brát z nich hodnoty a nakonec kompletně všechny mergenout nakonec bylo strašně težký. Jsem rád že už to mám za sebou, dělat znova bych to ale nechtěl. Doufám že budou stačit zápisky na konci souboru, které přibližně říkají co kód dělá.

## Day 12
Ten jsem fakt nedělal co to je 😭🙏
