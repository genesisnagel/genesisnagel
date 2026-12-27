"""Compile data/arch_to_1800.csv from the hand-read place lists below.

Usage: python3 -I compile_early.py GEONAMES_DIR OUT_CSV
GEONAMES_DIR holds the country dumps (DE.zip, FR.zip ...) from download.geonames.org.

Entry syntax, ';' separated:  Name<Historic>:CC@lat,lon|start|end|low|high|note|certainty|disputed
Everything after Name is optional. The group supplies defaults.
"""
import csv, hashlib, io, re, sys, unicodedata, zipfile
from pathlib import Path

W = 'https://en.wikipedia.org/wiki/'
J = 'https://www.jewishencyclopedia.com/articles/'
SALF = 'https://archive.org/details/quellenzurgesch00deutgoog'
TL, BD, CO = W + 'Timeline_of_antisemitism', J + '3349-black-death', J + '4685-cossacks-uprising'
CC = dict(DE='Germany', AT='Austria', CZ='Czechia', FR='France', CH='Switzerland', PL='Poland', UA='Ukraine', ES='Spain',
          PT='Portugal', GB='United Kingdom', IT='Italy', BE='Belgium', NL='Netherlands', LU='Luxembourg', HU='Hungary',
          BY='Belarus', LT='Lithuania', SI='Slovenia', TR='Türkiye')
G = []


def group(wave, cc, start, end, who, tmpl, src, items, src2='', cert='medium', box=None):
    G.append(dict(wave=wave, cc=cc, start=start, end=end, who=who, tmpl=tmpl, src=src, src2=src2, cert=cert, box=box, items=items))


FRANK = (48.3, 51.6, 8.3, 12.2)
MOB = 'Local crowd'
# ---------------------------------------------------------------- before 1096
group('Late antiquity and early Middle Ages', 'IT', '', '', MOB, '{n}', TL, '''
Mahón<Magona>:ES@39.89,4.26|0418||||After Bishop Severus arrived with a crowd, the synagogue was burned and about 540 Jews were pressed into baptism. Known chiefly from the bishop's own letter.|medium;
Ravenna|0519||||A crowd burned the synagogues. King Theodoric ordered the town to pay for rebuilding.|high;
Bari|0932||||A mob destroyed the Jewish quarter and killed a number of Jews.;
Córdoba:ES|1011||||A Muslim mob attacked the Jewish community.;
Córdoba:ES|1013||||Troops who took the city looted it and killed many residents, Jews among them. The violence was not directed at Jews alone.|medium|yes;
Zaragoza:ES|1039||||A crowd stormed the palace of the Jewish vizier and killed him after the ruler's assassination.;
Granada:ES|1066-12-30||||A crowd killed the vizier Joseph ibn Naghrela and attacked the Jewish community. The often-repeated figure of 1,500 families is disputed, so no total is given.|high''')
# ---------------------------------------------------------------- 1096
group('First Crusade, 1096', 'DE', '1096', '', 'Crusaders and local crowds', '{n}', W + 'Rhineland_massacres', '''
Speyer|1096-05-03||12|12|Crusaders killed twelve Jews. The bishop sheltered the rest.|high;
Worms|1096-05-18||800||Crusaders broke into the bishop's palace, where Jews had taken refuge. At least 800 were killed in the city.|high;
Mainz|1096-05-25||1100||The largest killing of 1096. At least 1,100 Jews died in the city.|high;
Cologne|1096-06||||The community was attacked. Many fled to nearby towns, which were attacked in turn.;
Neuss|1096-06||||Attacked in the early summer of 1096. The source prints 1095.;
Grevenbroich<Wevelinghoven>|1096-06||||Attacked in the early summer of 1096. The source prints 1095.;
Altenahr|1096-06||||Attacked in the early summer of 1096. The source prints 1095.;
Xanten|1096-06||||Attacked in the early summer of 1096. The source prints 1095.;
Moers|1096-06||||Attacked in the early summer of 1096. The source prints 1095.;
Magdeburg|1096||||The band led by the preacher Volkmar persecuted the Jews here on its way to Prague.;
Prague:CZ|1096-05-30||||Volkmar's crusaders attacked the community. The Nuremberg martyr book gives 30–31 May.|high''')
group('First Crusade, 1096', 'DE', '1096', '', 'Crusaders and local crowds', '{n}', SALF, '''
Regensburg|1096-05-23||||The martyr book dates the attack to 23 May.;
Trier|1096||||A chronicle quoted in the edition of the martyr book names Trier among the communities attacked.;
Metz:FR|1096||||A chronicle quoted in the edition of the martyr book names Metz among the communities attacked.''')
# ---------------------------------------------------------------- 12th-13th c.
group('Twelfth and thirteenth centuries', 'DE', '', '', MOB, '{n}', TL, '''
Toledo:ES|1108||||After the battle of Uclés many Jews were killed and houses and synagogues burned.;
Kyiv:UA@50.45,30.52|1113||||Riots and plundering of Jewish homes followed the death of Sviatopolk II.|high;
Halle:DE@51.48,11.97|1206||||Homes were burned and looted, Jews were killed and the survivors expelled. The martyr-book edition notes sources for 1205 as well.;
Béziers:FR|1209||200|200|Crusaders sacked the whole city. About 200 Jews were among the dead. Not directed at Jews alone.|medium|yes;
Istanbul<Constantinople>:TR@41.03,28.97|1203||||Crusaders burned the Jewish quarter during the siege.;
Frankfurt am Main|1241||180|180|About 180 Jews were killed after a conflict over conversion and marriage.|high''')
group('Twelfth and thirteenth centuries', 'DE', '', '', 'Crusaders and local crowds', '{n}', SALF, '''
Würzburg|1147-02-24||||Jews were killed as the Second Crusade gathered. The martyr book names the dead.|high;
Neuss|1197||||The martyr book records a second killing at Neuss, dated by its editor to early 1197.;
Erfurt|1221||||The martyr book lists those killed at Erfurt in this year.;
Friedberg@50.34,8.75|1216||||Noted by the editor of the martyr book among the persecutions of these years.|low;
Meiningen|1243||||The martyr book records martyrs of Meiningen. The circumstances are not given.|low;
Munich|1285-10-12||||The martyr book lists those who died on 12 October 1285 after a ritual murder accusation.|high;
Boppard|1179||13|13|The martyr-book edition records thirteen dead.;
Boppard|1196||||The martyr-book edition records a second killing here.;
Fulda|1235||||The martyr-book edition records those killed at Fulda after a child-murder accusation.|high;
Kitzingen|1243-08-05||||The martyr book names families killed on 5 August.;
Mainz|1283-04-19||10|10|Ten people were killed on the seventh day of Passover.|high;
Rockenhausen|1283-04-23||13|13|Thirteen people were killed on 23 April.|high;
Bacharach|1283||||The martyr-book edition records victims here in the same wave as Mainz.;
Mellrichstadt|1283||||The martyr-book edition records victims here in this year.;
Konstanz|1326-05-21||||The martyr book names those killed on 21 May 1326.;
Mosbach|1343||||The martyr book records people beaten to death and burned in spring 1343.''')
group('Shepherds’ Crusade, 1251', 'FR', '1251', '', 'Shepherds’ Crusade bands', '{n}', W + "Shepherds'_Crusade_(1251)", '''
Bourges|1251|||| The bands began to attack Jews when they reached Bourges.''')
group('Accusation at Oberwesel, 1287–89', 'DE', '1287', '', MOB, '{n}', SALF, '''
Oberwesel|1287||40||The wave began here after the death of a boy named Werner. The edition counts more than 40 dead.|high;
Siegburg|1287-09-04||||The martyr book names those killed on 4 September.|high;
Cochem|1287||||The martyr book names those killed here in the summer.|high;
Kirchberg@49.945,7.407|1287||4|4|Four dead are named: Jacob, son of Chalafta, and three boys.|high;
Kobern@50.31,7.456|1287-07-13||||The martyr book names those killed on 13 July.|high;
Münstermaifeld|1287-07-17||||The martyr book names those killed on 17 July. The editor's identification of the place is probable, not certain.;
Traben-Trarbach<Trarbach>|1287||36|36|The martyr book counts 36 dead between mid-June and the end of July.;
Sinzig|1287||46|46|The martyr book counts 46 dead.|high;
Rödingen@50.965,6.457|1287||8|8|The martyr book counts eight dead.;
Lechenich|1287||||The martyr book records martyrs of Lechenich.;
Bonn|1288-06-08||||The martyr book names those killed on 8 June.|high;
Bernkastel-Kues<Bernkastel>|1289-02|1289-03|||The martyr book dates the killings between 23 February and 23 March.''')
# ---------------------------------------------------------------- England
group('England, 1189–90', 'GB', '1190', '', 'Crowds and crusaders', '{n}', J + '5764-england', '''
London@51.515,-0.09|1189-09-03||||Crowds attacked Jews at and after the coronation of Richard I.|high;
King's Lynn<Lynn>@52.754,0.398|1190||||Residents and seafarers burned houses and killed Jews.|high;
Norwich|1190-02-06||||Jews found in their own homes were killed. Others reached the castle.|high;
Stamford@52.65,-0.48|1190-03-07||||Many were killed during the fair.|high;
Bury St Edmunds|1190-03-18||57|57|Fifty-seven Jews were killed.|high;
York@53.956,-1.08|1190-03-16|1190-03-17|150|500|Trapped in the royal castle, most took their own lives and the rest were killed by the besiegers. Estimates run from about 150 to 500.|high;
Colchester|1190||||Isolated attacks were reported.;
Thetford|1190||||Isolated attacks were reported.;
Ospringe|1190||||Isolated attacks were reported.''', TL)
group('England, barons’ war, 1263–65', 'GB', '1263', '1265', 'Baronial forces and crowds', 'The Jewry was looted by the barons’ party during the war against Henry III.', J + '5764-england', '''
London@51.515,-0.09|1264||||The Jewry was sacked. The martyr book claims 1,500 dead, a figure too doubtful to enter as a total.|high;
Canterbury;Northampton;Winchester;Cambridge;Worcester;Lincoln''')
# ---------------------------------------------------------------- 1298
group('Rintfleisch massacres, 1298', 'DE', '1298', '', 'Bands led by Rintfleisch and local crowds', 'Named in the Nuremberg martyr book among the communities destroyed or attacked in 1298.', SALF, '''
Röttingen|1298-04-20||||The wave began here after a host desecration accusation. The martyr book lists the dead.|high;
Neustadt an der Aisch|1298-06-23||||The martyr book lists the dead for 23 June.|high;Bad Windsheim<Windsheim>|1298-06-23||||The martyr book lists the dead for 23 June.|high;
Iphofen|1298-06-24||||The martyr book lists the dead for 24 June.|high;Ochsenfurt|1298-06-29||||The dead are listed for the night before 29 June.|high;
Bad Mergentheim<Mergentheim>|1298-06-30||||The martyr book lists the dead for 30 June.|high;Kitzingen|1298-06-30||||The martyr book lists the dead for 30 June.|high;
Sindringen|1298-07-22||||The martyr book lists the dead for 22 July.|high;Würzburg|1298-07-23||||One of the largest communities destroyed in 1298. The martyr book lists the dead for 23 July.|high;
Gamburg|1298-07-24||||Jews of Tauberbischofsheim were burned at Gamburg.|high;Berching|1298-07-27||||The martyr book lists the dead for 27 July.|high;
Mosbach|1298-07-28||||The martyr book lists the dead for 28 July.|high;Widdern|1298-07-29||||The martyr book lists the dead for 29 July.|high;
Nuremberg|1298-08-01||||Jews who had taken refuge in the castle were killed. The martyr book lists the dead by name.|high;
Neckargartach@49.172,9.187|1298-08-17||||The martyr book lists the dead for 17 August under “Gartach”.;Weinheim|1298-09-20||||The victims were burned in the synagogue on the Sabbath.|high;
Heilbronn|1298-10-19||||The martyr book lists the dead for 19 October.|high;
Lauda-Königshofen<Lauda>@49.565,9.703;Grünsfeld;Uissigheim;Walldürn;Forchtenberg;Freudenberg@49.753,9.327;Wertheim;Möckmühl;Klingenberg am Main;Neudenau;Öhringen;Ingelfingen;Künzelsau;Weinsberg;Krautheim@49.386,9.634;Niederstetten<Haltenbergstetten>;Königheim;Creglingen;Waldenburg@49.185,9.64;Karlstadt;Rieneck;Hammelburg;Gemünden am Main;Lohr am Main;Arnstein@49.977,9.97;Heidingsfeld;Hohenfeld@49.727,10.18;Gerolzhofen;Schweinfurt;Haßfurt;Münnerstadt;Mellrichstadt;Meiningen;Schmalkalden;Bad Kissingen;Schleusingen;Wasungen;Römhild;Themar;Bad Neustadt an der Saale;Bad Königshofen im Grabfeld;Forchheim@49.72,11.06;Höchstadt an der Aisch;Eggolsheim;Ebermannstadt;Hollfeld;Kronach;Lichtenfels;Burgkunstadt;Ostheim vor der Rhön;Bad Salzungen;Battgendorf;Königsee;Greußen;Herrieden<Aurach>@49.244,10.424|||||Listed as Aurach. The identification is uncertain.|low;Weißenburg in Bayern;Eichstätt;Heideck;Meckenhausen;Freystadt;Ornbau;Hürnheim;Dittelbrunn;Thurnau;Kulmain;Neumarkt in der Oberpfalz;Weikersheim;Ellwangen;Dinkelsbühl;Oettingen in Bayern;Wassertrüdingen;Hohentrüdingen;Windsbach;Gunzenhausen;Tauberbischofsheim;Lauingen;Endsee;Uffenheim;Langenzenn;Volkach;Greding;Aub@49.553,10.065;Schwanfeld;Nördlingen;Markt Bibart;Amberg;Hersbruck;Altdorf bei Nürnberg;Rothenburg ob der Tauber|||||Attacked repeatedly in the summer. The martyr book lists the dead.|high;Bamberg|||||The martyr book lists the dead by name.|high;Randersacker;Vohburg an der Donau''', W + 'Rintfleisch_massacres', box=FRANK)
group('Thuringia, 1303', 'DE', '1303', '', MOB, 'Part of the Thuringian persecution that followed a child-murder accusation at Weissensee.', SALF, '''
Weißensee@51.2,11.07|1303-03-14||||The dead are listed for 14 March, after a child-murder accusation.|high;Kölleda;Gotha''')
# ---------------------------------------------------------------- 1320-28
PA = J + '11936-pastoureaux'
group('Shepherds’ Crusade, 1320', 'FR', '1320', '', 'Shepherds’ Crusade bands', 'Named among the communities destroyed by the shepherd bands in the south of France.', PA, '''
Castelsarrasin;Agen;Albi;Gaillac;Condom;Mont-de-Marsan;Toulouse|1320-06||||Jews who had taken refuge in the Château Narbonnais were killed unless they accepted baptism.|high;
Verdun-sur-Garonne|1320||||Besieged in the castle, the Jews killed one another to avoid capture.|high''', W + "Shepherds'_Crusade_(1320)")
group('Shepherds’ Crusade, 1320', 'FR', '1320', '', 'Shepherds’ Crusade bands', 'Named among the places where the shepherd bands attacked Jews.', W + "Shepherds'_Crusade_(1320)", '''
Saintes;Cahors;Montclús:ES@42.33,0.17|1320-07||300||More than 300 Jews were killed at the fortress. The Crown of Aragon later executed some of those responsible. The month is approximate.|high''')
group('Navarre, 1321–28', 'ES', '1328', '', MOB, 'Named among the towns attacked after the death of King Charles. The source gives more than 6,000 dead for the whole kingdom, which cannot be divided by town.', J + '11390-navarre', '''
Tudela|1321||||The shepherd bands attacked the community and killed many.;Estella|1328-03-05||||The Jewish quarter was burned and almost all its people killed.|high;
Tudela;Viana@42.515,-2.37;Falces;Funes;Marcilla''')
# ---------------------------------------------------------------- 1336-38
AR = 'Armleder persecutions, 1336–38'
AW = 'Armleder bands and local crowds'
group(AR, 'DE', '1336', '', AW, 'Named in the martyr book’s list for the first Armleder rising, which began on 29 July 1336.', SALF, '''
Röttingen|1336-07-29||||The first Armleder rising began here.|high;Aub@49.553,10.065;Uffenheim;Kitzingen;Iphofen;Weikersheim;Bad Mergentheim<Mergentheim>;Widdern;Laudenbach@49.456,9.927;Krautheim@49.386,9.634''', W + 'Armleder_persecutions', box=FRANK)
group(AR, 'DE', '1337', '', AW, 'Named in the martyr book’s list for the attacks that resumed in June 1337.', SALF, '''
Tauberbischofsheim;Aschaffenburg;Buchen;Külsheim;Bretten;Lauda-Königshofen<Lauda>@49.565,9.703;Babenhausen@49.963,8.952;Hammelburg;Weilnau<Altweilnau>@50.32,8.44;Diez;Friedberg@50.34,8.75;Büdingen@50.29,9.11;Lorch@50.045,7.803;Bacharach;Oberwesel;Boppard;Kirchberg@49.945,7.407;Rheinböllen;Koblenz;Montabaur;Lay@50.315,7.54;Cochem;Alken@50.25,7.45;Münstermaifeld;Andernach''', W + 'Armleder_persecutions')
group(AR, 'FR', '1338', '', AW, 'Named in the martyr book’s list for the attacks in Alsace in early 1338.', SALF, '''
Rouffach|1338-01-25||||The Alsatian attacks are dated from 25 January.|high;Soultz-Haut-Rhin<Sulz>;Herrlisheim-près-Colmar<Herrlisheim>;Ribeauvillé<Rappoltsweiler>;Bergheim@48.205,7.36;Riquewihr<Reichenweier>;Kaysersberg;Munster@48.04,7.14;Turckheim;Mulhouse;Ensisheim;Cernay<Sennheim>@47.807,7.176;Thann@47.81,7.10;Ferrette<Pfirt>;Altkirch;Masevaux<Masmünster>;Delle;Belfort;Rethel<Reutenburg>@0,0;Florimont<Blumenberg>@47.49,7.06;Zellenberg;Soultzbach-les-Bains<Sulzbach>;Saverne<Zabern>;Ettenheim:DE;Oberkirch:DE@48.53,8.08''', W + 'Armleder_persecutions', box=(47.3, 49.1, 6.7, 8.3))
group('Pulkau and the Danube lands, 1338', 'AT', '1338', '', MOB, 'Named in the martyr book’s list for the persecution that spread from Pulkau in spring 1338.', SALF, '''
Pulkau|1338-04||||A host desecration accusation here started attacks across Lower Austria, Moravia and Bohemia.|high;Eggenburg;Retz;Horn;Zwettl;Raabs an der Thaya;Falkenstein@48.72,16.58;Hadersdorf am Kamp@48.458,15.72;Gars am Kamp;Rastenfeld@48.575,15.33;Mistelbach@48.57,16.577;Weiten@48.294,15.26;Emmersdorf an der Donau;Tulln;Klosterneuburg;St. Pölten@48.204,15.627;Laa an der Thaya;Drosendorf;Villach;
Wolfsberg@46.84,14.844|1338||70||More than 70 Jews were killed.;Passau:DE;
Znojmo<Znaim>:CZ;Hrádek<Erdberg>:CZ@48.77,16.26;Jemnice<Jamnitz>:CZ;Vratěnín<Fratting>:CZ;Třebíč:CZ;Valtice<Feldsberg>:CZ;České Budějovice<Budweis>:CZ;Čáslav:CZ;Jindřichův Hradec<Neuhaus>:CZ''')
group('Deggendorf and Bavaria, 1338', 'DE', '1338', '', MOB, 'Named in the martyr book’s list for the Bavarian attacks of autumn 1338.', SALF, '''
Deggendorf|1338-09-30||||The attack opened the Bavarian wave. Sources differ between 30 September and early October. The host legend was attached to it later.|high;
Landau an der Isar;Dingolfing;Braunau am Inn:AT;Vilshofen;Pfarrkirchen;Eggenfelden;Massing;Vilsbiburg<Biburg>|||||Listed as Biburg. The identification is uncertain.|low;Moosburg;Velden@48.366,12.256;Erding;Straubing;Pfeffenhausen;Landshut;Kraiburg am Inn;Altötting;Dorfen@48.27,12.15;Neumarkt-Sankt Veit;Kelheim;Cham''', W + 'Armleder_persecutions', box=(48.0, 49.4, 11.4, 13.6))
# ---------------------------------------------------------------- Black Death
BW = 'Black Death persecutions, 1348–50'
group(BW, 'DE', '1349', '', MOB, '{n}', SALF, '''
Augsburg|1348-11-22||||The martyr-book edition dates the attack to 22 November 1348.|high;Landsberg am Lech|1348-11||||A contemporary chronicler dates the burning to November 1348.|high;Burgau|1348-11||||A contemporary chronicler dates the burning to November 1348.|high;Memmingen|1348-11||||Dated to November 1348.;
Lindau@47.546,9.684|1348-12-06||||Dated to 6 December 1348.|high;Esslingen am Neckar|1348-12-27||||The community burned itself in the synagogue rather than be taken.|high;
Ravensburg|1349-01||||Dated to January 1349.;Friedrichshafen<Buchhorn>|1349-01-12||||Dated to 12 January 1349 under the old name Buchhorn.;Basel:CH|1349-01-17||||Jews were burned in a house on the Rhine. A chronicle claims 600 dead and 130 baptised children. The figure is doubtful.|high;
Speyer|1349-01-22||||Attacked on 22 January. Some burned themselves in their houses.|high;Ulm|1349-01-30||||Dated to 30 January 1349.|high;Freiburg im Breisgau|1349-01-30||||Dated to 30 January 1349.|high;
Überlingen|1349-02-11||||Dated to 11 February 1349.|high;Strasbourg:FR|1349-02-14|||2000|After the city council was overthrown, Jews were burned in their cemetery. The figure of 2,000 is traditional and probably too high.|high;
Sulgen:CH|1349-02-19||||Dated to 19 February 1349.;Schaffhausen:CH|1349-02-22||||Dated to 22 February 1349.|high;Zürich:CH|1349-02||||Usually placed in February 1349. An old chronicle gives 21 September 1348.|medium;
Meissen|1349-02||||Dated to February 1349.|high;Arnstadt|1349-02||||Dated to February or Lent 1349.;Ilmenau|1349-02||||Dated to February or Lent 1349.;Eisenach|1349-02||||Dated to February or Lent 1349.;Gotha|1349-02||||Dated to February or Lent 1349.;
Worms|1349-03-01||400|400|Many burned themselves in their houses. One account puts the death toll at about 400.|high;Konstanz|1349-03-03||330|330|About 330 Jews were burned. A further killing is dated to September.|high;
Baden:CH@47.473,8.308|1349-03-18||||Dated to 18 March 1349.;Rheinfelden:CH@47.554,7.794|1349-03-18||||Dated to 18 March 1349.;
Nordhausen|1349-03||||Dated to March 1349.|high;Erfurt|1349-03-21||100|3000|Townspeople attacked the quarter. A chronicle says over 100 were killed. A later claim is 3,000.|high;Mühlhausen@51.209,10.457|1349-03-21||||Dated to 21 March 1349.|high;
Würzburg|1349-04-20||||The community burned itself in its houses.|high;Radolfzell|1349-04-30||||Dated to 30 April 1349.;Wrocław<Breslau>:PL|1349-05-28||||Dated to 28 May 1349.|high;
Frankfurt am Main|1349-07-24||||The quarter burned on 24 July. Few survived.|high;Oppenheim|1349-07||||Dated to the end of July. Many burned themselves.|high;
Mainz|1349-08-24|||6000|The community defended itself, then burned its houses. The figure of 6,000 is a contemporary claim and is not reliable. Sources give 22 to 24 August.|high;Cologne|1349-08-23|1349-08-24|||The quarter was stormed in the night of 23 to 24 August.|high;
Kyburg:CH|1349-09-18||330|330|About 330 Jews sheltered in the castle were burned. The martyr-book edition prints 1348.|medium;Krems an der Donau:AT|1349-09-29||||Attacked around 29 September 1349.|high;
Rothenburg ob der Tauber|1349||||Placed between late June and late September 1349.;Nuremberg|1349-12-05||||The quarter was destroyed with the emperor's advance consent.|high;Nördlingen|1349||||Placed before 26 March 1349.;
Cheb<Eger>:CZ|1350-03-25||||Dated to 25 March 1350 in the literature. The martyr-book edition prints 1349.;Lübbecke|1349||||Named for 1349.;
Zofingen:CH|1348-11||||Dated to November 1348.|high;Solothurn:CH|1348-11||||Dated to November 1348.|high;Bern:CH|1348-11||||Among the first Swiss towns to burn Jews. The month is approximate.;St. Gallen:CH@47.424,9.376|1349||||Named for 1349.;
Halle:DE@51.48,11.97;Trier;Fulda;Munich;Pfaffenhofen@48.53,11.51;Sélestat<Schlettstadt>:FR;Mulhouse:FR;Hagenau<Haguenau>:FR@48.816,7.79;Colmar:FR''')
G[-1]['tmpl2'] = 'Named in the Black Death lists of the martyr-book edition. No separate local date is given there.'
group(BW, 'FR', '1348', '', MOB, '{n}', W + 'Black_Death_Jewish_persecutions', '''
Toulon|1348-04||40|40|About 40 Jews were killed in the first recorded attack of the plague years.|high''')
group(BW, 'ES', '1348', '', MOB, 'Attacked in the summer of 1348 as plague spread through Catalonia.', BD, '''
Barcelona|1348-06||||Attacked as plague spread through Catalonia. The month is approximate.|high;Cervera@41.67,1.27;Tàrrega@41.647,1.14''')
group(BW, 'BE', '1349', '', MOB, '{n}', BD, '''
Brussels|1349-12||||Attacked in December 1349. The community, put at about 500, was destroyed.|medium''')
JB = 'Named in the Jewish Encyclopedia’s alphabetical list of communities attacked in 1348–50. The list gives no local date or death toll.'
group(BW, 'DE', '1348', '1350', MOB, JB, BD, '''
Achenheim:FR;Bad Neuenahr-Ahrweiler<Ahrweiler>;Altenahr;Aichach;Ailingen@47.69,9.50;Aldenhoven;Alken@50.25,7.45;Alzey;Amorbach;Andernach;Angermünde;Ansbach@49.30,10.57;Aarau:CH;Aarburg:CH;Antwerp:BE;Arnhem:NL;Aschaffenburg;Babenhausen@49.963,8.952;Bacharach;Bamberg;Beilstein@50.112,7.24;Benfeld:FR;Bensheim;Bad Bentheim<Bentheim>;Berching;Bergheim:FR@48.205,7.36;Berlin;Bernkastel-Kues<Bernkastel>;Beuel@50.74,7.12;Bytom<Beuthen>:PL;Biberach an der Riß;Bielefeld;Bingen am Rhein;Tauberbischofsheim;Bischwiller:FR;Bonn;Bopfingen;Boppard;Brandenburg an der Havel;Braubach;Breisach am Rhein;Bretten;Bretzenheim@49.88,7.90;Bruchsal;Buchen;Büren@51.55,8.56;Burgdorf:CH;Burghausen@48.17,12.83;Butzbach;Kamp-Bornhofen<Kamp>;Treis-Karden<Karden>;Kassel;Kaub;Koblenz;Coburg;Cochem;Deidesheim;Deutz@50.937,6.98;Deventer:NL;Dieburg;Diessenhofen:CH;Diez;Dillingen an der Donau;Dinkelsbühl;Dormagen;Dortmund;Dülken@51.25,6.34;Düren;Bad Dürkheim<Dürkheim>;Durlach@48.999,8.47;Eberbach@49.467,8.99;Ebern;Echternach:LU;Ehingen@48.283,9.727;Obernai<Oberehnheim>:FR;Ellrich;Ellwangen;Eltville am Rhein;Endingen@48.14,7.70;Ensisheim:FR;Eppingen;Erkelenz;Erstein:FR;Eschwege;Ettenheim;Ettenheimweiler@48.244,7.80;Ettlingen;Euskirchen;Feuchtwangen;Bad Frankenhausen<Frankenhausen>;Vratěnín<Fratting>:CZ;Friedberg@50.34,8.75;Guebwiller<Gebweiler>:FR;Geislingen an der Steige;Gelnhausen;Germersheim;Gerolstein;Gießen;Mönchengladbach<Gladbach>;Göppingen;Graisbach;Greding;Gubin<Guben>:PL;Gundelfingen an der Donau@48.555,10.372;Gunzenhausen;Hachenburg;Schwäbisch Hall<Hall>;Hals@48.595,13.45;Hammelburg;Hanau;Harburg@48.786,10.69;Haslach im Kinzigtal;Haßfurt;Heideck;Heilbronn;Heiligenstadt@51.377,10.134;Bad Hönningen<Heimbach>@0,0;Heppenheim an der Bergstraße;Herford;Herrlisheim-près-Colmar<Herrlisheim>:FR;Hersbruck;Bad Hersfeld<Hersfeld>;Hildburghausen;Hildesheim;Hohebach;Homberg@51.03,9.40|||||Listed only as Homberg. Placed at Homberg (Efze), which is uncertain.|low;Ingolstadt;Innsbruck:AT;Iphofen;Kaiserslautern;Kaysersberg:FR;Kempen;Kenzingen;Keppel:NL@51.995,6.39|||||Listed only as Keppel. The identification is uncertain.|low;Kerpen@50.87,6.70;Châtenois<Kestenholz>:FR@48.27,7.40;Kirn;Kitzingen;Kobern@50.31,7.456;Königsberg in Bayern<Königsberg>;Bad Königshofen im Grabfeld;Koźle<Kosel>:PL@50.335,18.145;Crailsheim;Bad Kreuznach<Kreuznach>;Ladenburg;Lahnstein;Lahr@48.34,7.873;Landau in der Pfalz;Landshut;Lauda-Königshofen<Lauda>@49.565,9.703;Lauterbourg:FR;Lechenich;Leipheim;Linz am Rhein;Löwenstein;Luxembourg:LU;Magdeburg;Marburg@50.81,8.77;Marckolsheim:FR;Marmoutier<Maursmünster>:FR;Mayen;Mechelen:BE;Meiningen;Bad Mergentheim<Mergentheim>;Merseburg;Miltenberg;Minden@52.29,8.92;Monheim am Rhein<Monheim>;Montabaur;Mosbach;Müden@50.185,7.335;Mühldorf am Inn;Munster:FR@48.04,7.14;Münster@51.96,7.63;Bad Münstereifel<Münstereifel>;Münstermaifeld;Naumburg@51.15,11.81;Nysa<Neisse>:PL;Neuenburg am Rhein;Neumagen-Dhron<Neumagen>;Neumarkt in der Oberpfalz;Neuss;Neustadt an der Weinstraße;Bad Neustadt an der Saale;Neuwiller-lès-Saverne:FR;Nossen;Obermoschel;Oberwesel;Odernheim am Glan<Odernheim>|||||Listed as Odernheim. It could also mean Gau-Odernheim.|low;Öhringen;Oleśnica<Oels>:PL@51.213,17.38;Offenbach am Main<Offenbach>;Offenburg;Opole<Oppeln>:PL;Osnabrück;Osterburg@52.787,11.75;Paczków<Patschkau>:PL;Passau;Ferrette<Pfirt>:FR;Pforzheim;Rain@48.69,10.916;Rapperswil:CH@47.227,8.818;Ribeauvillé<Rappoltsweiler>:FR;Riquewihr<Reichenweier>:FR;Remagen;Reutlingen;Rhinau<Rheinau>:FR;Rockenhausen;Rödingen@50.965,6.457;Rosheim:FR;Rotenburg an der Fulda;Rouffach:FR;Bad Säckingen<Säckingen>;Saint-Hippolyte<St. Pilt>:FR@48.23,7.37;Salzburg:AT;Bad Salzungen;Sangerhausen;Schleusingen;Schmalkalden;Schriesheim;Schüttorf;Świdnica<Schweidnitz>:PL@50.844,16.489;Schweinfurt;Seligenstadt@50.044,8.975;Seltz:FR;Cernay<Sennheim>:FR@47.807,7.176;Siegburg;Sinzig;Bad Sobernheim<Sobernheim>;Soest;Bad Sooden-Allendorf<Sooden>;Spandau@52.535,13.20;Stendal;Stommeln;Straubing;Soultz-Haut-Rhin<Sulz>:FR;Sursee:CH;Thann:FR@47.81,7.10;Traben-Trarbach<Trarbach>;Trento:IT;Treuchtlingen;Wassertrüdingen<Trüdingen>;Turckheim:FR;Uerdingen;Utrecht:NL;Vacha;Vaihingen an der Enz;Villach:AT;Wachenheim an der Weinstraße<Wachenheim>;Waldkirch@48.095,7.96;Waldshut;Walldürn;Wasserburg am Inn;Wattwiller:FR;Weil der Stadt;Weilheim@47.84,11.14;Weimar@50.98,11.33;Weinheim;Weißensee@51.2,11.07;Wertheim;Wertingen;Wetzlar;Widdern;Bad Wimpfen<Wimpfen>;Bad Windsheim<Windsheim>;Winterthur:CH;Wissembourg:FR;Wittlich;Xanten;Saverne<Zabern>:FR;Zeil am Main;Zellenberg:FR;Znojmo<Znaim>:CZ;Biała Prudnicka<Zülz>:PL;Zutphen:NL;Zwolle:NL@52.51,6.09;
Kraków:PL|1349||||Listed by the encyclopedia, but modern writers doubt that the community was attacked.|low|yes;Prague:CZ|1349||||Listed by the encyclopedia. The editor of the martyr book doubts it.|low|yes;Regensburg|1349||||Listed by the encyclopedia, but citizens undertook to protect the community.|low|yes;Heidelberg|1349||||Listed by the encyclopedia, but documents show Jews protected here.|low|yes;Sinsheim|1349||||Listed by the encyclopedia, but documents show Jews protected in the Palatinate.|low|yes''')
# ---------------------------------------------------------------- 1355-1407
SP = J + '13940-spain'
group('Later fourteenth century', 'ES', '', '', MOB, '{n}', SP, '''
Toledo|1355-05-07|||12000|Troops of Henry of Trastámara and a crowd overran part of the Jewish quarter. The figure of about 12,000 comes from a chronicle and is widely thought too high.|high|no;
Nájera|1360||||Henry of Trastámara's forces killed the Jews of the town.;Miranda de Ebro|1360||||Jews were robbed and killed as Henry's forces entered Castile.''')
group('Later fourteenth century', 'DE', '', '', MOB, '{n}', TL, '''
Paris:FR|1382||16|16|Sixteen Jews were killed in the Maillotin tax revolt.;Nördlingen|1384||200|200|About 200 Jews were killed and the community ended.;
Prague:CZ|1389-04-18|||3000|A crowd attacked the quarter at Easter after a host desecration claim. Estimates range from several hundred to 3,000.|high;
Gornja Radgona<Radgona>:SI|1397||||An unidentified crowd set fire to the Jewish quarter.;Ptuj:SI|1397||||An unidentified crowd set fire to the Jewish quarter.;Kraków:PL|1407||||A crowd attacked and plundered the Jewish quarter.''')
# ---------------------------------------------------------------- 1391
RV = 'Spanish massacres, 1391'
group(RV, 'ES', '1391', '', MOB, 'Named among the communities attacked as the violence spread from Seville.', W + 'Massacre_of_1391', '''
Seville|1391-03-15||||A first riot broke out after ringleaders were whipped. Several Jews were killed.|high;Seville|1391-06-06|||4000|The great massacre that began the wave. The figure of 4,000 is traditional and doubtful.|high;
Córdoba|1391-06||||Attacked within days of Seville.|high;Toledo|1391-06-18||||Attacked on 18 June.|high;Valencia|1391-07-09||230|2300|The Jewish quarter was stormed. Figures range from 230 to 2,300.|high;
Barcelona|1391-08-05||300|400|The quarter and then the castle were stormed.|high;Palma|1391-08-02||300||The quarter was stormed and about 300 were killed. Some accounts date the main attack to 24 August.|high;Lleida|1391-08-13||||Attacked on 13 August.|high;Logroño|1391-08-12||||Attacked on 12 August.|high;
Andújar;Montoro;Jaén;Úbeda;Baeza;Ciudad Real<Villa Real>;Cuenca;Huete;Escalona;Madrid;Burgos;Orihuela;Xàtiva@38.99,-0.52;Illescas|||||Lesser damage was reported here.;Ocaña|||||Lesser damage was reported here.;Torrijos|||||Lesser damage was reported here.''', SP)
# ---------------------------------------------------------------- 15th-16th c.
group('Fifteenth to eighteenth centuries', 'IT', '', '', MOB, '{n}', TL, '''
Aix-en-Provence:FR|1430||9|9|Nine Jews were killed, many injured and 74 forcibly converted.|high;Kraków:PL|1464||30||More than 30 Jews were killed.;Poznań:PL|1468||||Homes were plundered and a number of Jews killed.;
Modica|1474-08-15||||A crowd killed Jews of the Cartellone quarter on the feast of the Assumption. It is described as the worst massacre of Sicilian Jews.|high;
Arles:FR|1484||||A number of Jews were killed and 50 men forced to convert.;Lecce|1495||||Jews were killed and their quarter burned.;
Asolo|1547||10|10|Ten of the town's 30 Jews were killed and their houses robbed.|high;Vilnius:LT|1635||||Anti-Jewish riots broke out in the city.;Vilnius:LT|1681||||A crowd attacked Jews. King John Sobieski ordered the guilty punished.;
Lviv:UA|1664||100|100|Students attacked the quarter, and militia sent to restore order joined them. About 100 Jews were killed.|high;
Uherský Brod:CZ|1683||||Kuruc rebels killed most of the Jewish residents, many of them refugees from Vienna.|high;Budapest<Buda>:HU@47.497,19.04|1684||||The Jewish quarter of Buda was attacked.|low;
Bamberg:DE|1699||||A crowd attacked the quarter and was driven off. The day was long commemorated locally.;Kaunas:LT|1761||||Riots led to the expulsion of the Jews.''')
group('Fettmilch uprising, 1614–15', 'DE', '1614', '', 'Guild rebels and local crowd', '{n}', W + 'Fettmilch_uprising', '''
Frankfurt am Main|1614-08-22||||Vincenz Fettmilch's followers stormed and looted the Judengasse. The Jews were driven out and later restored under imperial guard.|high''')
group('Attacks on converts, 1467–1506', 'ES', '1473', '', MOB, 'Named for the attacks of 1473 on Christians of Jewish descent.', TL, '''
Toledo|1467-07||||Fighting broke out between Old Christians and converts of Jewish descent. Many were killed.|high;Córdoba|1473-03-14||||Homes of converts of Jewish descent were plundered and burned and many people killed.|high;Valladolid;Segovia;Ciudad Real;
Lisbon:PT|1506-04-19|1506-04-21||4000|Crowds killed New Christians over three days. Estimates of the dead reach 4,000.|high''', SP)
# ---------------------------------------------------------------- 17th-18th c. east
KH = 'Khmelnytsky uprising and wars, 1648–56'
group('Cossack risings before 1648', 'UA', '1637', '', 'Cossack rebels', 'One of three towns where rebels killed Jews. The source gives about 200 dead for all three.', CO, '''
Pereiaslav;Lokhvytsia;Lubny''')
group(KH, 'UA', '1648', '', 'Cossack and allied forces', 'Named among the towns where Jews were killed in 1648. The surviving chronicles give totals that historians now reduce sharply.', CO, '''
Pereiaslav;Pyriatyn;Lubny;Lokhvytsia;Nemyriv@48.97,28.84|1648-06-10|||6000|Cossacks entered the fortress by ruse. Chronicles claim 6,000 dead, a disputed figure.|high;
Tulchyn@48.674,28.85|1648-06-24|||2000|Poles surrendered the Jews sheltering in the fortress. Chronicles give 1,500 to 2,000 dead.|high;
Polonne@50.12,27.51|1648-07|||10000|The town was stormed. The figure of 10,000 includes captives and is not reliable.|high;Iziaslav<Zaslav>@50.12,26.82;Ostroh@50.33,26.52;Starokostiantyniv;Bar@49.075,27.68;Kremenets@50.10,25.73;Narol:PL@50.35,23.33''', W + 'Khmelnytsky_Uprising')
group(KH, 'PL', '1655', '', 'Muscovite, Cossack and Polish forces', '{n}', CO, '''
Mahilioŭ<Mogilev>:BY@53.90,30.33|1655||||Jews were killed in late summer as the Muscovite garrison held the town.|high;Vilnius:LT|1655-08||||Jews who had not fled were killed when Muscovite and Cossack forces took the city.|high;
Lublin|1655-10|||2000|The quarter was burned. Chronicles give about 2,000 dead.|high;Sandomierz|1656-02||600|600|Polish troops under Stefan Czarniecki are reported to have killed about 600 Jews.''')
group('Haidamak risings', 'UA', '1768', '', 'Haidamak rebels', 'Named among the towns where rebels killed Jews and Poles during the rising of 1768.', J + '7056-haidamacks', '''
Uman@48.75,30.22|1768-06-20|1768-06-21||20000|Rebels killed Jews and Poles sheltering in the town. The figure of 20,000 covers both groups and is disputed.|high;Tetiiv;Balta@47.94,29.62|1768-07||||The border town was attacked in July.;Tulchyn@48.674,28.85;Lysianka;Fastiv''', W + 'Koliivshchyna')
group('Revolutionary Italy, 1799', 'IT', '1799', '', 'Anti-French insurgents and local crowd', '{n}', 'https://it.wikipedia.org/wiki/Viva_Maria', '''
Siena|1799-06-28||13|13|Insurgents of the Viva Maria rising sacked the ghetto and killed thirteen Jews.|high;Monte San Savino|1799||||Jews were ill-treated and their homes searched repeatedly by local people.''', 'https://it.wikipedia.org/wiki/Comunit%C3%A0_ebraica_di_Siena')

FIELDS = ('id wave start_date end_date date_precision place historical_name country_today lat lon coord_precision '
          'deaths_low deaths_high perpetrators summary certainty disputed source_1 source_2').split()


def norm(s):
    s = unicodedata.normalize('NFKD', s.casefold().replace('ß', 'ss').replace('ł', 'l'))
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in s if not unicodedata.combining(c)))


def parse():
    for g in G:
        for raw in g['items'].split(';'):
            assert not raw.startswith(' '), 'semicolon inside a note: ' + raw
            raw = ' '.join(raw.split())
            if not raw:
                continue
            f = [x.strip() for x in raw.split('|')] + [''] * 8
            m = re.fullmatch(r"([^<:@]+)(?:<([^>]+)>)?(?::([A-Z]{2}))?(?:@(-?[\d.]+),(-?[\d.]+))?", f[0])
            assert m, raw
            name, hist, cc, la, lo = m.groups()
            if la == '0':      # placeholder: no safe identification, reported in the notes
                continue
            yield g, name, hist or '', cc or g['cc'], (float(la), float(lo)) if la else None, f


def geocode(need, folder):
    found = {}
    for cc in {c for c, _ in need}:
        want = {n for c, n in need if c == cc}
        with zipfile.ZipFile(Path(folder) / f'{cc}.zip') as z, z.open(f'{cc}.txt') as fh:
            for line in io.TextIOWrapper(fh, 'utf-8'):
                c = line.split('\t')
                if c[6] != 'P':
                    continue
                main = {norm(c[1]), norm(c[2])}
                for n in want & (main | {norm(a) for a in c[3].split(',')}):
                    rank = (n in main, c[7] not in ('PPLX', 'PPLQ', 'PPLH', 'PPLW'), int(c[14] or 0))
                    found.setdefault((cc, n), []).append((rank, float(c[4]), float(c[5]), c[1]))
    return found


def main(folder, out):
    ents = list(parse())
    found = geocode({(cc, norm(n)) for _, n, _, cc, xy, _ in ents if not xy}, folder)
    rows, seen, missing = [], set(), []
    for g, name, hist, cc, xy, f in ents:
        if not xy:
            c = found.get((cc, norm(name)), [])
            b = g['box']
            if b and cc == g['cc']:
                c = [x for x in c if b[0] <= x[1] <= b[1] and b[2] <= x[2] <= b[3]]
            if not c:
                missing.append(f'{name} ({cc})'); continue
            c.sort(reverse=True)
            top = c[0]; xy = top[1:3]
            far = [x for x in c[1:] if x[0][:2] == top[0][:2] and abs(x[1]-top[1]) + abs(x[2]-top[2]) > .25 and x[0][2] * 4 >= top[0][2]]
            if far:
                print('ambiguous:', name, cc, top[1:3], top[0][2], '|', [(x[1], x[2], x[0][2]) for x in far[:3]])
        start, end = f[1] or g['start'], f[2] or ('' if f[1] else g['end'])
        note = f[5] or (g.get('tmpl2') if g['tmpl'] == '{n}' else g['tmpl'])
        assert note, (g['wave'], name)
        prec = 'range' if end and len(start) == 4 else {4: 'year', 7: 'month', 10: 'day'}[len(start)]
        key = (cc, norm(name), start[:4] if g['wave'] != RV else start)
        if g['src'] == BD and any((cc, norm(name), y) in seen for y in ('1348', '1349', '1350')):
            continue            # already entered with its own date
        assert key not in seen or start != '1298', key
        seen.add(key)
        rid = 'A' + hashlib.sha1(f'{cc}|{name}|{start}|{g["wave"]}'.encode()).hexdigest()[:10]
        rows.append([rid, g['wave'], start, end, prec, name, hist, CC[cc], round(xy[0], 4), round(xy[1], 4), 'locality',
                     f[3], f[4], g['who'], note, f[6] or g['cert'], f[7] or 'no', g['src'], 'https://www.bpb.de/themen/zeit-kulturgeschichte/juedischesleben/juedisches-leben-videos/342585/juedische-gemeinden-in-speyer-worms-mainz-und-frankfurt-a-m/' if rid == 'Aad58c45d69' else g['src2']])
    rows.sort(key=lambda r: (r[2], r[5]))
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh); w.writerow(FIELDS); w.writerows(rows)
    print(len(rows), 'rows; not located:', missing)


if __name__ == '__main__':
    main(*sys.argv[1:3])
