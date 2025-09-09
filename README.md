
# Relační databáze

## ER Diagram

v úloze se má z dat vytvořit ER diagram databáze, která bude odpovídat datům. (Png obrázek, nebo také kód, pro [dbDiagram.io](https://dbdiagram.io/))

Diagram obsahuje několik tabulek odpovídající datům, které zpracovávám.

V datech se nacházeli stringové listy, tak pro tyto data jsem vytvořil spojovací tabulky

## Načtení dat do pythonu

pro načtení dat z excelu a csv do pythonu jsem použil knihovnu pandas s další knihovnou openpyxl, která je použita jako engine pro načtení excelu

## Připojení k databázi

vytvořil jsem připojení k databázi přes sqlalchemy

Vytvořil jsem odpovídající ORM modely dle diagramu také přes SQLAlchemy

## Vkládání dat

data jsem do databáze vkládal přes sadu funkcí, kterou jsem iteroval nebo přes samotný funkce které iterovali nad celou sadou

účel byl optimalizace, aby kód neměl 200 řádků přes jeden DF, a ani neiteroval přes data mnonásobně

## Dotazy

Dotazy jsem pak dělal nad ORM modely, poslední query jsem nestihl.


## Postup použití

Nejdříve je třeba připravit si postgres databázi a upravit si konstanty pro připojení

přes přiložený venv, nebo přes vlastní prostředí spuštěním `main_script.py` nahrajete data do databáze

a následně přes `queries.py` se vrátí chtěné dotazy


## výstupy dotazů:

```
Zařízení na obec
        Obec: Bečov, Zařízení: 1
        Obec: Benešov nad Ploučnicí, Zařízení: 2
        Obec: Bílina, Zařízení: 6
        Obec: Bohušovice nad Ohří, Zařízení: 1
        Obec: Brandov, Zařízení: 1
        Obec: Brozany nad Ohří, Zařízení: 1
        Obec: Budyně nad Ohří, Zařízení: 2
        Obec: Bystřany, Zařízení: 1
        Obec: Česká Kamenice, Zařízení: 3
        Obec: Chabařovice, Zařízení: 1
        Obec: Chlumec, Zařízení: 1
        Obec: Chomutov, Zařízení: 26
        Obec: Chřibská, Zařízení: 1
        Obec: Chuderov, Zařízení: 1
        Obec: Děčín, Zařízení: 21
        Obec: Dolní Podluží, Zařízení: 1
        Obec: Dolní Poustevna, Zařízení: 2
        Obec: Domoušice, Zařízení: 1
        Obec: Dubí, Zařízení: 2
        Obec: Duchcov, Zařízení: 4
        Obec: Havraň, Zařízení: 1
        Obec: Hora Svaté Kateřiny, Zařízení: 1
        Obec: Horní Beřkovice, Zařízení: 2
        Obec: Horní Jiřetín, Zařízení: 1
        Obec: Hoštka, Zařízení: 1
        Obec: Hostomice, Zařízení: 2
        Obec: Hřivice, Zařízení: 1
        Obec: Hrob, Zařízení: 1
        Obec: Jetřichovice, Zařízení: 1
        Obec: Jílové, Zařízení: 2
        Obec: Jimlín, Zařízení: 1
        Obec: Jiříkov, Zařízení: 2
        Obec: Jirkov, Zařízení: 6
        Obec: Kadaň, Zařízení: 10
        Obec: Klášterec nad Ohří, Zařízení: 6
        Obec: Košťany, Zařízení: 1
        Obec: Kovářská, Zařízení: 2
        Obec: Krásná Lípa, Zařízení: 3
        Obec: Křešice, Zařízení: 2
        Obec: Krupka, Zařízení: 3
        Obec: Kryry, Zařízení: 1
        Obec: Ledvice, Zařízení: 2
        Obec: Lenešice, Zařízení: 1
        Obec: Levín, Zařízení: 1
        Obec: Liběšice, Zařízení: 2
        Obec: Libochovice, Zařízení: 2
        Obec: Libouchec, Zařízení: 1
        Obec: Lipová, Zařízení: 1
        Obec: Litoměřice, Zařízení: 17
        Obec: Litvínov, Zařízení: 11
        Obec: Lom, Zařízení: 2
        Obec: Louny, Zařízení: 13
        Obec: Lovečkovice, Zařízení: 1
        Obec: Lovosice, Zařízení: 11
        Obec: Ludvíkovice, Zařízení: 1
        Obec: Lukavec, Zařízení: 1
        Obec: Málkov, Zařízení: 1
        Obec: Mariánské Radčice, Zařízení: 1
        Obec: Mašťov, Zařízení: 1
        Obec: Měcholupy, Zařízení: 1
        Obec: Meziboří, Zařízení: 2
        Obec: Mikulášovice, Zařízení: 2
        Obec: Most, Zařízení: 29
        Obec: Nepomyšl, Zařízení: 1
        Obec: Nová Ves v Horách, Zařízení: 1
        Obec: Nové Sedlo, Zařízení: 1
        Obec: Novosedlice, Zařízení: 1
        Obec: Obrnice, Zařízení: 1
        Obec: Osek, Zařízení: 2
        Obec: Panenský Týnec, Zařízení: 1
        Obec: Perštejn, Zařízení: 1
        Obec: Peruc, Zařízení: 1
        Obec: Petrovice, Zařízení: 1
        Obec: Podbořany, Zařízení: 4
        Obec: Podsedice, Zařízení: 1
        Obec: Polepy, Zařízení: 1
        Obec: Postoloprty, Zařízení: 1
        Obec: Proboštov, Zařízení: 1
        Obec: Radonice, Zařízení: 1
        Obec: Řehlovice, Zařízení: 2
        Obec: Ročov, Zařízení: 1
        Obec: Roudnice nad Labem, Zařízení: 10
        Obec: Rumburk, Zařízení: 9
        Obec: Rybniště, Zařízení: 1
        Obec: Šluknov, Zařízení: 4
        Obec: Srbská Kamenice, Zařízení: 1
        Obec: Staňkovice, Zařízení: 1
        Obec: Štětí, Zařízení: 5
        Obec: Straškov-Vodochody, Zařízení: 1
        Obec: Strupčice, Zařízení: 1
        Obec: Těchlovice, Zařízení: 1
        Obec: Teplice, Zařízení: 29
        Obec: Terezín, Zařízení: 2
        Obec: Tisá, Zařízení: 1
        Obec: Třebívlice, Zařízení: 1
        Obec: Trmice, Zařízení: 1
        Obec: Úštěk, Zařízení: 1
        Obec: Ústí nad Labem, Zařízení: 42
        Obec: Varnsdorf, Zařízení: 9
        Obec: Vejprty, Zařízení: 5
        Obec: Velemín, Zařízení: 1
        Obec: Velké Chvojno, Zařízení: 1
        Obec: Velký Šenov, Zařízení: 1
        Obec: Verneřice, Zařízení: 1
        Obec: Vilémov, Zařízení: 1
        Obec: Vroutek, Zařízení: 1
        Obec: Žalany, Zařízení: 1
        Obec: Žatec, Zařízení: 8

Zařízení na obec na 1000 obyvatel
        Obec: Bečov, Zařízení na 1000: 0.719942
        Obec: Benešov nad Ploučnicí, Zařízení na 1000: 0.567215
        Obec: Bílina, Zařízení na 1000: 0.413879
        Obec: Bohušovice nad Ohří, Zařízení na 1000: 0.414079
        Obec: Brandov, Zařízení na 1000: 3.355705
        Obec: Brozany nad Ohří, Zařízení na 1000: 0.754148
        Obec: Budyně nad Ohří, Zařízení na 1000: 0.926355
        Obec: Bystřany, Zařízení na 1000: 0.513347
        Obec: Česká Kamenice, Zařízení na 1000: 0.595593
        Obec: Chabařovice, Zařízení na 1000: 0.392927
        Obec: Chlumec, Zařízení na 1000: 9.090909
        Obec: Chomutov, Zařízení na 1000: 0.555900
        Obec: Chřibská, Zařízení na 1000: 0.750188
        Obec: Chuderov, Zařízení na 1000: 0.853971
        Obec: Děčín, Zařízení na 1000: 0.452820
        Obec: Dolní Podluží, Zařízení na 1000: 0.867303
        Obec: Dolní Poustevna, Zařízení na 1000: 1.199041
        Obec: Domoušice, Zařízení na 1000: 1.582278
        Obec: Dubí, Zařízení na 1000: 0.246488
        Obec: Duchcov, Zařízení na 1000: 0.460035
        Obec: Havraň, Zařízení na 1000: 1.577287
        Obec: Hora Svaté Kateřiny, Zařízení na 1000: 2.087683
        Obec: Horní Beřkovice, Zařízení na 1000: 2.022245
        Obec: Horní Jiřetín, Zařízení na 1000: 0.459559
        Obec: Hoštka, Zařízení na 1000: 0.565611
        Obec: Hostomice, Zařízení na 1000: 1.033592
        Obec: Hřivice, Zařízení na 1000: 1.584786
        Obec: Hrob, Zařízení na 1000: 0.502513
        Obec: Jetřichovice, Zařízení na 1000: 2.531646
        Obec: Jílové, Zařízení na 1000: 0.405515
        Obec: Jimlín, Zařízení na 1000: 1.136364
        Obec: Jiříkov, Zařízení na 1000: 0.570288
        Obec: Jirkov, Zařízení na 1000: 0.311850
        Obec: Kadaň, Zařízení na 1000: 0.552792
        Obec: Klášterec nad Ohří, Zařízení na 1000: 0.426500
        Obec: Košťany, Zařízení na 1000: 0.308737
        Obec: Kovářská, Zařízení na 1000: 2.081165
        Obec: Krásná Lípa, Zařízení na 1000: 0.897935
        Obec: Křešice, Zařízení na 1000: 1.347709
        Obec: Krupka, Zařízení na 1000: 0.234503
        Obec: Kryry, Zařízení na 1000: 0.423549
        Obec: Ledvice, Zařízení na 1000: 3.717472
        Obec: Lenešice, Zařízení na 1000: 0.713267
        Obec: Levín, Zařízení na 1000: 6.289308
        Obec: Liběšice, Zařízení na 1000: 1.312336
        Obec: Libochovice, Zařízení na 1000: 0.590319
        Obec: Libouchec, Zařízení na 1000: 0.524384
        Obec: Lipová, Zařízení na 1000: 1.338688
        Obec: Litoměřice, Zařízení na 1000: 0.746695
        Obec: Litvínov, Zařízení na 1000: 0.491357
        Obec: Lom, Zařízení na 1000: 17.857143
        Obec: Louny, Zařízení na 1000: 0.719504
        Obec: Lovečkovice, Zařízení na 1000: 1.642036
        Obec: Lovosice, Zařízení na 1000: 1.260456
        Obec: Ludvíkovice, Zařízení na 1000: 1.070664
        Obec: Lukavec, Zařízení na 1000: 2.702703
        Obec: Málkov, Zařízení na 1000: 8.264463
        Obec: Mariánské Radčice, Zařízení na 1000: 2.173913
        Obec: Mašťov, Zařízení na 1000: 1.763668
        Obec: Měcholupy, Zařízení na 1000: 4.761905
        Obec: Meziboří, Zařízení na 1000: 0.435066
        Obec: Mikulášovice, Zařízení na 1000: 0.956023
        Obec: Most, Zařízení na 1000: 0.456880
        Obec: Nepomyšl, Zařízení na 1000: 2.298851
        Obec: Nová Ves v Horách, Zařízení na 1000: 2.049180
        Obec: Nové Sedlo, Zařízení na 1000: 0.395726
        Obec: Novosedlice, Zařízení na 1000: 0.468823
        Obec: Obrnice, Zařízení na 1000: 0.488043
        Obec: Osek, Zařízení na 1000: 2.333722
        Obec: Panenský Týnec, Zařízení na 1000: 2.227171
        Obec: Perštejn, Zařízení na 1000: 0.865801
        Obec: Peruc, Zařízení na 1000: 0.426076
        Obec: Petrovice, Zařízení na 1000: 0.755287
        Obec: Podbořany, Zařízení na 1000: 0.639693
        Obec: Podsedice, Zařízení na 1000: 1.485884
        Obec: Polepy, Zařízení na 1000: 1.555210
        Obec: Postoloprty, Zařízení na 1000: 0.213995
        Obec: Proboštov, Zařízení na 1000: 0.370370
        Obec: Radonice, Zařízení na 1000: 0.871080
        Obec: Řehlovice, Zařízení na 1000: 1.383126
        Obec: Ročov, Zařízení na 1000: 1.748252
        Obec: Roudnice nad Labem, Zařízení na 1000: 0.789391
        Obec: Rumburk, Zařízení na 1000: 0.832178
        Obec: Rybniště, Zařízení na 1000: 1.386963
        Obec: Šluknov, Zařízení na 1000: 0.710606
        Obec: Srbská Kamenice, Zařízení na 1000: 3.597122
        Obec: Staňkovice, Zařízení na 1000: 3.816794
        Obec: Štětí, Zařízení na 1000: 0.584590
        Obec: Straškov-Vodochody, Zařízení na 1000: 0.902527
        Obec: Strupčice, Zařízení na 1000: 0.848896
        Obec: Těchlovice, Zařízení na 1000: 2.012072
        Obec: Teplice, Zařízení na 1000: 0.569610
        Obec: Terezín, Zařízení na 1000: 0.701754
        Obec: Tisá, Zařízení na 1000: 0.995025
        Obec: Třebívlice, Zařízení na 1000: 1.197605
        Obec: Trmice, Zařízení na 1000: 0.295770
        Obec: Úštěk, Zařízení na 1000: 0.351617
        Obec: Ústí nad Labem, Zařízení na 1000: 0.462219
        Obec: Varnsdorf, Zařízení na 1000: 0.612078
        Obec: Vejprty, Zařízení na 1000: 1.807664
        Obec: Velemín, Zařízení na 1000: 0.589971
        Obec: Velké Chvojno, Zařízení na 1000: 1.136364
        Obec: Velký Šenov, Zařízení na 1000: 0.496771
        Obec: Verneřice, Zařízení na 1000: 0.853971
        Obec: Vilémov, Zařízení na 1000: 1.164144
        Obec: Vroutek, Zařízení na 1000: 0.539374
        Obec: Žalany, Zařízení na 1000: 1.980198
        Obec: Žatec, Zařízení na 1000: 0.421963

Zařízení na okres
        Okres: Okres Beroun, Zařízení: 5
        Okres: Okres Český Krumlov, Zařízení: 1
        Okres: Okres Cheb, Zařízení: 1
        Okres: Okres Chomutov, Zařízení: 58
        Okres: Okres Děčín, Zařízení: 69
        Okres: Okres Kolín, Zařízení: 1
        Okres: Okres Kutná Hora, Zařízení: 1
        Okres: Okres Litoměřice, Zařízení: 66
        Okres: Okres Louny, Zařízení: 36
        Okres: Okres Most, Zařízení: 50
        Okres: Okres Plzeň-jih, Zařízení: 1
        Okres: Okres Praha-východ, Zařízení: 1
        Okres: Okres Příbram, Zařízení: 1
        Okres: Okres Sokolov, Zařízení: 1
        Okres: Okres Strakonice, Zařízení: 2
        Okres: Okres Teplice, Zařízení: 52
        Okres: Okres Ústí nad Labem, Zařízení: 50
```
