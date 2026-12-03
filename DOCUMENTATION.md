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
