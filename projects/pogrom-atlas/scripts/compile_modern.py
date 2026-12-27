"""Compile data/arch_supplement.csv: attacks of 1881, 1903-06, 1914, 1918-19 and 1931-41 read from older printed lists.

Usage: python3 -I compile_modern.py GEONAMES_DIR OUT_CSV
Entry syntax, ';' separated:  BOX Name<Historic>@lat,lon|start|end|low|high|note|certainty|disputed
BOX is a former province (K Kyiv, P Podolia, V Volhynia, H Kherson, E Katerynoslav, T Taurida, L Poltava, C Chernihiv)
used to choose between places of the same name, or a two-letter country code. The group supplies defaults.
"""
import csv, hashlib, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from compile_early import geocode, norm

W = 'https://en.wikipedia.org/wiki/'
TIMES = 'https://archive.org/details/persecutionofjew00lond'
YB = 'https://archive.org/details/americanjewishye0008henr'
HF = 'https://archive.org/details/slaughterofjewsi00heif'
CIV = W + 'Pogroms_during_the_Russian_Civil_War'
CC = dict(UA='Ukraine', BY='Belarus', LT='Lithuania', LV='Latvia', MD='Moldova', PL='Poland', RU='Russia', RO='Romania',
          GR='Greece', IE='Ireland')
BOX = dict(K=(48.4, 51.6, 28.5, 32.95), P=(47.6, 49.95, 26.1, 31.0), V=(49.7, 52, 23.5, 29.7), H=(45.9, 49.2, 29, 34.7),
           E=(46.7, 49.3, 33, 40.3), T=(44.3, 47.95, 32, 37), L=(48.6, 51, 30.7, 35.7), C=(50.2, 52.4, 30.4, 34.6), UA=(44, 52.5, 22, 40.5))
FIELDS = ('id wave start_date end_date date_precision place historical_name country_today lat lon coord_precision deaths_low '
          'deaths_high perpetrators summary certainty disputed source_1 source_2').split()
G = []


def group(wave, start, who, note, src, items, src2='', cert='medium'):
    G.append((wave, start, who, note, src, src2, cert, items))


A, B, D = 'Russian Empire, 1881–84', 'Russian Empire, 1903–06', 'War and revolution, 1918–21'
MOB = 'Local crowd'
group(A, '1881-05', MOB, 'Listed among the places where Jewish homes or shops were attacked in 1881.', TIMES, '''
E Zaporizhzhia<Alexandrovsk>|1881-05-13||||Some 300 of 400 Jewish families were left homeless.;H Ananiv|1881-05-09||||The houses of the Jews were destroyed.;
P Balanivka<Balanovka>|1881-06;LT Balbieriškis<Balwierzyski>|1881-10-03||1|1|One Jew was killed and 20 were wounded. The synagogue was destroyed.;
C Berezna|1881-05-28||||Riot. The list gives the date as approximate.;H Berezivka|1881-05-21||15|15|The list reports deaths from exposure, assault and stoning, about 15 in all.;
H Beryslav|1881-05||2|2|Two Jews were killed, one of them burned.;K Berezan|1881-07-21;L Boryspil|1881-07-21|1881-07-24|||Some 30 houses were destroyed.;
K Buhaivka|1881-05;C Borzna|1881-08-18|1881-08-19;C Brovary|1881-05-09;K Cherkasy|1881-05;E Chumaky|0;
C Drimailivka@51.27,31.851|1881-08-27;C Divytsia|0;V Volochysk@49.536,26.207|1881-05-14|1881-05-15|||The narrative counts 30 houses destroyed. The list has the town under two spellings.;
P Frydrykhivka@49.533,26.2|1881-05-15;L Hadiach|1881-05;H Pervomaisk<Golta and Olviopol>|1881-05-07||||Two of the settlements that now form the town, Golta and Olviopol, were attacked on the same day.;
E Huliaipole|1881-05-17||||Farms were destroyed. The list says the riot ended after an appeal to the village elders.;E Husarka|1881-05-15;K Hermanivka|1881-06-05;
E Kamianske<Yanchekrak>@47.533,35.36|1881-05-20||||All the Jewish houses were destroyed.;C Ichnia|1881-08-28;E Komyshuvakha@47.717,35.531|1881-05-20|||||low;K Kaniv|1881-05;
K Kyiv|1881-11-18||||A second attack that year. Crowds turned on the Jewish quarter during the visit of the actor Sarah Bernhardt.;
MD Chișinău<Kishinev>|1881-05-14;L Kobeliaky|1881-05-20||||The rabbi was severely wounded.;C Konotop|1881-05-10;E Kopani@47.454,35.734|1881-05-20;
K Korsun-Shevchenkivskyi<Korsun>|1881-04-28;L Kremenchuk|1881-05||2|2|Two Jews were killed.;C Krasnyi Koliadyn|1881-08;L Liubartsi|1881-07-28;
L Lubny|1881-08-08||1|1|One Jew was killed.;K Liudvynivka|0;E Mala Tokmachka|1881-05-20;L Maskivtsi|1881-06;C Mena|1881-05-20||||Sixteen shops were attacked.;
H Mykolaiv|1881-05-15;E Nikopol|1881-05;C Nizhyn|1881-08-02;H Novoheorhiivsk@49.06,33.11|1881-05||||The town was later flooded by the Kremenchuk reservoir. The point is approximate.;
E Samar<Novomoskovsk>@48.633,35.217|1881-05;E Novopavlivka@48.143,36.744|1881-05-20|||||low;E Novosilka|0;K Obukhiv|1881-05-28||||Some 300 families were left homeless.;
H Odesa|1881-11-27||||A second attack that year, during the visit of the actor Sarah Bernhardt.;K Vilshana|1881-05-09;E Orikhiv|1881-05-07||||Farms were raided and 500 cattle and 10,000 sheep driven off.;
E Pavlohrad|1881-05;P Perehonivka|1881-05-09;L Pereiaslav|1881-07-12||3|3|Three Jews were killed and 176 houses attacked.;T Pidstepne|1881-05-15;
UA Pidvolochysk|1881-11-10||||Riot during the visit of the actor Sarah Bernhardt. The town was then in Austrian Galicia.;L Poltava|1881-05;E Preobrazhenka|1881-05-17|||||low;
L Prokhorivka|1881-05;E Rozdory|1881-05||1|1|One Jew was killed.;RU Saratov|1881-06-08||||Thirty people were wounded.;L Semenivka@49.602,33.178|1881-07-20;E Synelnykove|1881-06;
L Veselynivka<Skoptsi>|1881-05||||The list has the town twice, in May and on 28 July.;K Smila|1881-05-07||13|13|Thirteen people were killed, 20 wounded and 1,600 left homeless. The list also gives 15 May.;
K Shpola|1881-05-09;P Tarnoruda|1881-05-15;T Terpinnia|1881-05-20||1|1|A child was killed.;E Trudoliubivka|0;K Uman|1881-05-09;
K Vasylkiv|1881-05-10||8|8|Eight people were killed in and near the town.;E Verkhnodniprovsk|1881-05||5|5|Five people were killed.;H Viktorivka|0;L Viitivtsi|0;
K Berdychiv|1881-05-22;P Zhmerynka|1881-05-24||||Houses were destroyed.;T Velyka Znamianka<Znamenka>|1881-05-17||1|2|An innkeeper named Resser was killed and his wife assaulted. Both were thrown into the Dnieper.;
E Voskresenka|1881-05-17||||Houses were destroyed in this farming colony.|low;E Nechaivka|1881-05-18||||Attack on a farming colony.|low;E Mezhyrich|0;
E Hrafske|1881-05-17|||||low;E Zelenopillia|0;E Solodkovodne|1881-05-20||||Attack on a farming colony.|low;C Krynytsia|0''')

S4 = '1904-09-04'
group(B, '1905-11', MOB, 'Listed in the American Jewish Year Book table of pogroms for 1903 to 1906.', YB, '''
BY Gomel|1903-09-10||8|8|Eight Jews were killed and 100 injured.;MD Bender<Bendery>@46.832,29.477|1904-05-01;UA Khotyn|1904-05-30;PL Parczew|1904-08-12;
PL Ostrowiec Świętokrzyski|1904-08-18||20|20|Twenty Jews were reported killed.;MD Chișinău<Kishinev>|1904-09-04;E Dnipro<Katerynoslav>|1904-09-04;
K Smila|1904-09-04||||A hundred houses were burned and 150 shops attacked.;V Rivne|1904-09-04;PL Sosnowiec|1904-09-11;BY Knyazhytsy|1904-10-11;H Oleksandriia|1904-10-20;
K Kaniv|1904-10-23;BY Vitebsk|1904-10-24;BY Mogilev|1904-10-24;BY Horki<Gorki>@54.286,30.987|1904-10-24;RU Smolensk|1904-10-26;LV Ludza<Lyutsin>|1904-10-26;BY Mstislavl|1904-10-27;BY Bykhov|1904-10-27;
BY Buynichy|1904-10;BY Chausy|1904-10;BY Cherykaw|1904-10;P Balta|1904-10-29;BY Zhuravichi|1904-10-31;K Radomyshl|1904-11-02;K Bohuslav|1904-11;LT Ukmergė<Vilkomir>|1904-11;
H Dykivka|1904-11-04;H Ovidiopol|1904-11-04;RU Samara|1904-11-06;LT Rokiškis|1904-11-16;BY Slonim|1904-11-16;PL Ostrów Mazowiecka|1904-11-18;BY Ozyory<Azor>@53.72,24.18|1904-11-21;H Kropyvnytskyi<Yelisavetgrad>|1904-11-22;
V Troianivka|1904-11-28;PL Częstochowa|1904-12;PL Radomsko<Noworadomsk>|1904-12;
BY Gomel|1905-02-15;LV Daugavpils<Dvinsk>|1905-02-18;T Feodosia@45.032,35.382|1905-02-21||47|47|The table reports 47 Jews killed.;BY Minsk|1905-03-12;PL Warsaw|1905-04-02;P Vinnytsia|1905-04-17;T Melitopol|1905-04-18||||The table also has an entry for 4 May.;
PL Białystok|1905-04;LV Daugavpils<Dvinsk>|1905-04-26;PL Zduńska Wola|1905-04-27;LT Dusetos|1905-04-30;V Volodymyr|1905-05-03;LT Zarasai<Novo-Alexandrovsk>|1905-05;PL Gostynin|1905-05-10;
V Dubovets|1905-05-10;V Chudniv|1905-05-10;V Zhytomyr|1905-05-11||29|29|The table reports 29 Jews killed and 150 wounded. Attacks in two suburbs are dated 23 April.;RU Rostov-on-Don|1905-05-11;V Kroshnia@50.283,28.65|1905-05-12;
MD Chișinău<Kishinev>|1905-05-14;T Simferopol|1905-05-14;LV Rēzekne<Rezhitsa>|1905-05-29;V Troianiv|1905-05;BY Minsk|1905-06-09;BY Brest|1905-06-16;P Tulchyn|1905-06-23;PL Piotrków Trybunalski|1905-06-30;
PL Łódź|1905-06||||The table reports 341 Jews among 561 dead. This was mainly the army’s suppression of a workers’ rising, so no pogrom total is entered.|low|yes;PL Kutno|1905-06;PL Białystok|1905-07-12;
K Kyiv|1905-07-23||100|100|The table reports 100 killed and 406 wounded.;RU Makaryev@56.083,45.083|1905-07;E Dnipro<Katerynoslav>|1905-08-03;K Uman|1905-08-06;T Kerch|1905-08-13;K Berdychiv|1905-08-14;
PL Białystok|1905-08-14||60|60|The table reports 60 killed and 200 wounded.;BY Gomel|1905-08-14;BY Pinsk|1905-08-14;MD Rîșcani<Ryshkany>|1905-08;BY Gomel|1905-09-01;T Kerch|1905-09;MD Chișinău<Kishinev>|1905-09-04;RU Kursk|1905-09-30;
E Dnipro<Katerynoslav>|1905-09-30;RU Arkhangelsk|1905-10-01;PL Płock|1905-10-01;C Dobrianka|1905-10-05;RU Kursk|1905-10-19||||The table also has entries for 26 and 30 October.;UA Borodino|0;
PL Kielce|1905-10-31;H Kherson|1905-10-31;K Kyiv|1905-10-31||47|100|The table reports 60 killed and 369 wounded. A later history gives 47 to 100 dead.|high;C Ripky|1905-10-31;BY Chachersk|1905-10-31;LT Vilnius|1905-11-01||||The table also has an entry for 3 November.;
RU Smolensk|1905-11-01;RU Vyazma|1905-11-01;PL Łomża|1905-11-01;PL Łowicz|1905-11-01;E Dnipro<Katerynoslav>|1905-11-01;E Nikopol|1905-11-01;BY Minsk|1905-11-01||100|100|The table reports 100 killed.;RU Saratov|1905-11-01;RU Nevel|1905-11-01;
C Nizhyn|1905-11-01;RU Novozybkov|1905-11-01;H Mykolaiv|1905-11-01;T Simferopol|1905-11-01;E Bakhmut|1905-11-02;E Mariupol|1905-11-02;E Donetsk<Yuzovka>|1905-11-02;C Novhorod-Siverskyi|1905-11-02;RU Oryol|1905-11-02;
RU Rostov-on-Don|1905-11-02||34|34|The table reports 34 killed and 159 injured.;T Feodosia@45.032,35.382|1905-11-02;RU Velikiye Luki|1905-11-02;P Kamianets-Podilskyi|1905-11-02;T Henichesk|1905-11-02;RU Ivanovo|1905-11-02;RU Kazan|1905-11-02;
P Podilsk<Birzula>|1905-11-02;P Zhmerynka|1905-11-02;K Dymer|1905-11-03;K Hostomel|1905-11-03;K Rykun|1905-11-03;K Uman|1905-11-03||3|3|Three Jews were killed, according to the later account of the town.|medium;H Kropyvnytskyi<Yelisavetgrad>|1905-11-03;
MD Tiraspol|1905-11-03;BY Gomel|1905-11-03;BY Mogilev|1905-11-03;BY Orsha|1905-11-03||30|30|The table reports 30 killed.;L Zolotonosha|1905-11-03;L Romny|1905-11-03||||The table also has an entry for 4 November.;LT Naujoji Vilnia@54.69,25.42|1905-11-03;
RU Surazh|1905-11-03;C Chernihiv|1905-11-03;P Vinnytsia|1905-11-03;H Pervomaisk<Golta, Olviopol and Bohopil>|1905-11-04|1905-11-07|||The three settlements that now form the town are listed separately, on 4 and 7 November.;
H Rozdilna|1905-11-04;E Zaporizhzhia<Alexandrovsk>|1905-11-04;E Luhansk|1905-11-04;K Bila Tserkva|1905-11-04;K Obukhiv|1905-11-04;C Kozelets|1905-11-04;C Krolevets|1905-11-04;RU Bryansk|1905-11-04;
L Kremenchuk|1905-11-04||20|20|The table reports about 20 killed and 80 injured.;BY Polotsk|1905-11-04;LV Riga|1905-11-04;RU Voronezh|1905-11-04;RU Yaroslavl|1905-11-04;L Poltava|1905-11-05;L Hadiach|1905-11-05;
RU Klintsy|1905-11-05;UA Bilhorod-Dnistrovskyi<Akkerman>|1905-11-05||||The table has another entry for 24 November.;MD Ciuciuleni|1905-11-05;LV Rēzekne<Rezhitsa>|1905-11-05;H Novoheorhiivsk@49.06,33.11|1905-11-05||||The town was later flooded by the Kremenchuk reservoir. The point is approximate.;
H Ananiv|1905-11-06;H Mardarivka|1905-11-06;RU Starodub|1905-11-06;RU Voronok@52.362,32.666|1905-11-06;RU Yegoryevsk|1905-11-06;P Okny@47.543,29.456|1905-11-06;MD Călărași<Kalarash>|1905-11-07||100|100|The table reports 100 killed and 80 wounded. The town was burned.;
RU Ryazan|1905-11-07;E Veseli Terny|1905-11-07;C Semenivka@52.18,32.58|1905-11-07;C Stolne|1905-11-08;RU Lyskovo|1905-11-10;E Samar<Novomoskovsk>@48.633,35.217|1905-11;V Tatarynivka|0;MD Chișinău<Kishinev>|1905-11-19;V Kremenets|1905-11;
E Lykhivka|1905-11;RU Novocherkassk|1905-11;V Kovel|1905-11-28;RU Yartsevo|1905-11-29;UA Izmail|1905-11-30;P Balta|1905-11;T Yevpatoria@45.201,33.367|1905-11;RU Kostroma|1905-11;C Korolivka|0;L Kriukiv|0;RU Tula|1905-11;BY Vitebsk|1905-11;P Voroshylivka|1905-11;
C Nosivka|1905-12-08;P Bershad|1905-12;PL Czeladź|1905-12;C Berezna|1905-12;E Sofiivka@48.05,33.87|1905-12;K Novi Petrivtsi|1905-12;K Liutizh|1905-12;L Sribne|1905-12;K Horodyshche|1906-01-02;L Ivanytsia@50.789,32.635|1906-01|||||low;H Berezivka|1906-01;K Khodorivka|0;
BY Gomel|1906-01-26;K Vasylkiv|1906-01-31;BY Khotimsk|1906-01;PL Łapy|1906-02;PL Pińczów|1906-02;RU Kirov<Vyatka>@58.6,49.66|1906-02-19;K Boiarka|1906-06-16;PL Czarna Białostocka<Czarna Wieś>|1906-06;PL Starosielce@53.12,23.08|1906-06-18''')

DIR, OT, VOL, SOV = 'Troops of the Ukrainian Directory', 'Insurgent bands', 'Volunteer Army troops', 'Red Army units'
def m(s): return '1919-' + s
group(D, '1919', DIR, 'Named in the 1921 record of pogroms carried out by troops of the Directory.', HF, '''
V Ovruch|1918-12-31|1919-01-16|||Troops under Kozyr-Zyrko held the town and killed Jews over several weeks.;V Potapovychi|1918-12-31||9|9|Nine Jews were killed here and in the nearby village of Geshovo.;
V Zhytomyr|1919-01-07|1919-01-10;V Cherniakhiv|1919-01-10|1919-01-12|||Jewish homes were looted.;V Berdychiv|1919-01;V Hannopil@50.03,27.13|1919||15|15|Fifteen people were killed early in the year.|low;
K Vasylkiv|1919-02-07|1919-02-08;K Rosava|1919-02-14|1919-02-15|||The town was attacked again on 3 March.;K Stepantsi|1919-02-14;K Radomyshl|1919-02-18|1919-02-20;K Skvyra|1919-02;P Balta|1919-02-02|1919-04-06|100|120;
P Kalynivka|1919-03-09||10|10|Ten people were killed.;P Samhorodok@49.532,28.842|1919-03-13|||||low;V Cherniakhiv|1919-03-15||1|1|One person was killed.;V Zhytomyr|1919-03-22|1919-03-26|317|317|A second and larger pogrom began when the troops returned. The record counts 317 dead.|high;
V Ivanopil<Yanushpil>@49.861,28.216|1919-03-25|1919-03-29;V Korosten<Iskorost>|1919-03-31;V Ushomyr|1919-03-31;V Yemilchyne|1919-04-10|1919-04-11|11|11|Eleven people were killed.;V Rivne|1919-05-14||||The record gives a second date, 29 May.;
P Lityn|1919-05-14||100|120|The record counts more than 100 dead and gives a second date, 28 May.;V Kremenets|1919-05-22;P Derazhnia@49.269,27.429|1919-06-07|1919-06-17;P Khmilnyk|1919-06;P Stryzhavka|1919-06;P Stara Syniava|1919-06;
V Shershni|1919-06-23||1|1|A resident named Gines was killed.;V Dobryn|1919-06-27;P Zhmerynka|1919-07-03||8|8|Eight people were killed.;P Brailiv|1919-07-10||25|53|Twenty-five people were killed in one attack and 28 in another.;P Pykiv|1919-07-10;P Shenderiv|1919-07-10;
P Voronovytsia|1919-07-10||12|12|Twelve people were killed.;P Obodne@49.142,28.864|1919-07-10||4|4|Four people were killed.;P Ivaniv<Yaniv>|1919-07-10|1919-07-15|300|300|About 300 people were killed.;P Lityn|1919-07-18||7|7|Seven people were killed.;
P Novokostiantyniv@49.483,27.733|1919-07-20|1919-07-25;P Teplyk|1919-07-20|1919-07-25|15|15|Fifteen Jews were killed.;P Haisyn|1919-07-20|1919-07-25;P Pechera|1919-07-20|1919-07-25''', CIV)
group(D, '1919', SOV, 'Named in the 1921 record among attacks by Red Army units.', HF, '''
V Korosten<Iskorost>|1919-03-12;K Obukhiv|1919-05-07;K Pohrebyshche|1919-05-18;V Teofipol|1919||300|300|About 300 people were killed. The record gives no date within the year.''')
group(D, '1919-05', OT, 'Named in the 1921 record of attacks by insurgent bands in 1919.', HF, '''
K Chornobyl|1919-04-07|1919-04-12|||Struk’s band looted and killed for several days. A later summary counts 150 dead between February and May.|high;K Vasylkiv|1919-04-07|1919-04-15;K Vilshanka|0;K Bohuslav|1919-04-04|1919-04-25;K Orane|1919-04-10;
V Cherniakhiv|1919-04-18||||Homes were looted. No one was reported killed.;K Zlatopil|1919-05-02|1919-05-05|69|69|The record counts 69 killed and 300 wounded.;H Znamianka@48.713,32.673|1919-05-03;K Hornostaipil|1919-05-03;K Ivankiv@50.933,29.9|1919-05-04;K Lebedyn@48.98,31.53|1919-05-05;
P Voronovytsia|1919-05-09||1|1|One person was killed.;P Trostianets@48.513,29.215|1919-05-10||342|400|People gathered in one building were killed. The record gives about 400 dead.|high;P Kryve Ozero|1919-05-10||258|258|The record counts 258 killed and 150 wounded.|high;K Horodyshche|1919-05-11|1919-05-12;
K Orlovets|1919-05-12;L Zolotonosha|1919-05-12;P Haisyn|1919-05-12||340|340|The record counts 340 dead.;L Kremenchuk|1919-05-12|1919-05-14|21|21|The record counts 21 dead. At least five more died in Kriukiv, across the river.;K Dubova@48.636,30.448|1919-05-13|1919-05-14|34|34|The record counts 34 dead. The town was attacked again on 17 June.;
K Dubova@48.636,30.448|1919-06-17||15|15|Fifteen people were killed in a second attack.;K Talne|1919-05-13||15|15|Fifteen people were killed.;K Rotmistrivka|1919-05-13|1919-05-14;K Matusiv|1919-05-13|1919-05-14;K Bilozir'ia|1919-05-14|1919-05-15;K Smila|1919-05-14|1919-05-15;
K Kamianka@49.03,32.1|1919-05-14|1919-05-20|76|76|The record counts 76 dead.;K Oleksandrivka<Fundukliivka>@48.969,32.236|1919-05-15|1919-05-22|160|211|The sources list attacks here under two names. They may describe the same events.;K Cherkasy|1919-05-16|1919-05-21|700|700|About 700 people were killed.|high;
H Novomyrhorod|1919-05-17;P Kodyma|1919-05-18||120|120|The record counts 120 dead, including people killed while fleeing.|high;H Stepanivka|0;L Semenivka@49.602,33.178|1919-05-18|1919-05-19;H Raihorod|0;H Velyka Mykhailivka<Grosulovo>|1919-05-20;H Oleksandriia|1919-05-22;K Chyhyryn|1919-05-25;
K Shpola|1919-05-27||14|17|Fourteen people were killed, and three more about three weeks later.;K Medvedivka@49.173,32.376|1919-05;K Tsvitkove|1919-05;K Moshny|1919-05;L Hlobyne|1919-05;H Velykokomarivka<Kassel>|1919-05;K Khrystynivka|1919-05;K Ladyzhynka|1919-05;K Viazivok@49.173,31.415|1919-05;K Mankivka|1919-05;K Ivanky@48.991,30.448|1919-05;K Buky@49.089,30.409|1919-05;
K Radomyshl|1919-05||400|1000|Sokolovsky’s band killed at least 400 people. Estimates reach 1,000.;E Dnipro<Katerynoslav>|1919-05||150|150|A later summary counts 150 dead.;P Holoskove<Goloskov>|1919-06||95|95|A band led by Kozakov killed 95 people early in June.;K Stavyshche@49.39,30.19|1919-06-15;K Brusyliv|1919-06-15||||The town was attacked again on 5 July.;
K Tarashcha|1919-06-16;K Obukhiv|1919-06-17;K Khodorkiv|1919-06-20;K Volodarka|1919-06-20||||Further attacks followed on 2, 9 and 11 July.;K Ryzhanivka|1919-06-20;V Cherniakhiv|1919-06-20||14|14|Fourteen people were killed. More attacks followed on 24 and 28 June.;K Kaharlyk|1919-06-25;
H Oleksandriia|1919-06-27||11|11|Eleven members of the Jewish self-defence were killed.;K Boiarka@49.27,30.79|0;K Borshchahivka@49.4,29.6|0;P Stara Pryluka<Pryluky>@49.396,28.712|1919-07-04;K Dziunkiv|1919-07-05;K Makariv|1919-07-06;V Kodra|1919-07-06||||The village was attacked again on 15 July.;P Vakhnivka|1919-07-08;K Kornyn|1919-07-09;P Turbiv|1919-07-09;
V Kamianyi Brid@50.416,27.84|1919-07-10;V Stara Kotelnia<Kotelnia>@50.113,28.968|1919-07-10;V Dubrovytsia|1919-07-10|||||low;V Slovechne|1919-07-16|1919-07-19|62|62|The report counts 62 dead and 45 wounded. Another list in the same record gives 10 July.|high;V Ksaveriv|1919-07-10|||||low;K Novofastiv|1919-07-11;K Kivshovata<Koshevata>|1919-07-11|1919-07-24;
P Tulchyn|1919-07-14||519|519|A later summary counts 519 dead and dates the attack to 11 July.;P Kalynivka|1919-07-14;K Radomyshl|1919-07-13;K Rzhyshchiv|1919-07-01||||The town was attacked again on 13 July.;K Yasnohorodka|1919-07-15;L Pereiaslav|1919-07-15|1919-07-19;V Horshchyk|1919-07-16||8|8|Eight people were killed.;
K Kozyn|1919-07-17|||||low;K Uman|1919-07-29||154|154|The record counts 154 dead.;K Potash@48.897,30.499|1919-07-31||||Jews were taken from a train at the station and shot.;L Pereiaslav|1919-08;P Vinnytsia|1919-08-03;P Holovanivsk|1919-08-04||200|200|Sokolovsky’s band overcame the town’s self-defence and killed about 200 people.;
H Kropyvnytskyi<Yelisavetgrad>|1919-08-11||1000|1000|A later summary gives 1,000 dead.|low;K Pohrebyshche|1919-08-22||350|400;K Bila Tserkva|1919-08-25''', CIV)
group(D, '1919', VOL, 'Named in the 1921 record among attacks by the Volunteer Army during its advance in the second half of 1919.', HF, '''
E Synelnykove;UA Lozova;UA Valky;L Kremenchuk;K Motovylivka;L Boryspil;K Hrebinky;K Smila;K Korsun-Shevchenkivskyi<Korsun>;K Hermanivka;K Cherkasy|1919-08||250|250|A later summary counts 250 dead.;K Makariv;K Horodyshche;K Stepantsi;K Hnativka@50.39,30.212;K Trypillia;K Rosava;
K Bila Tserkva|1919|1920|300|850|A later summary gives 300 to 850 dead under several forces.;K Kyiv|1919-10-16|1919-10-20|500|600|The record gives 500 to 600 dead.|high;UA Kharkiv|1919||||Robberies and assaults on Jews were recorded.''', CIV)
group(D, '1918', '', '', CIV, '''C Hlukhiv|1918-03-07||400|400|About 400 people were killed as Bolshevik troops retook the town.|medium''')
G[-1] = G[-1][:2] + (SOV,) + G[-1][3:]

group('First World War', '1914', 'Russian imperial troops', '', W + 'Lwów_pogrom_(1914)', '''UA Lviv<Lwów>|1914-09-27||40|40|Cossacks attacked Jews after shots or a robbery were reported in the Jewish quarter. About 40 civilians died.''')
group(D, '1918', 'Soldiers and local crowd', '', W + 'Kielce_pogrom_(1918)', '''PL Kielce|1918-11-11||4|4|Soldiers and a crowd attacked people leaving a Jewish meeting at the theatre.|high''')
group(D, '1919', 'Polish Army', '', W + 'Pinsk_massacre', '''BY Pinsk|1919-04-05||35|35|Thirty-five Jews arrested at a relief meeting were shot without trial. Some would call this an execution rather than a pogrom.|high|yes''')
group('Interwar violence', '1931', MOB, '', W + 'Campbell_pogrom', '''GR Thessaloniki<Salonica, Campbell district>|1931-06-29|1931-06-30|1|1|Crowds burned a poor Jewish settlement. A Jewish pedlar died of injuries and a Christian baker was shot by rioters.|high''')
group('Interwar violence', '1933', MOB, '', W + 'Radziłów_pogrom', '''PL Radziłów|1933-03-23||1|1|Homes and stalls were smashed and one Jewish woman was killed. Police shot four attackers.|high''')
group('Early twentieth century', '1904', MOB, '', W + 'Limerick_boycott', '''IE Limerick@52.664,-8.623|1904|1906|||A boycott preached by a local priest came with assaults and stone throwing, and several families left. Some historians call it a boycott rather than a pogrom.|high|yes''')
WT = 'Wartime pogroms'
group(WT, '1940', 'Romanian soldiers', '', W + 'Dorohoi_pogrom', '''RO Dorohoi|1940-07-01||53|200|Soldiers attacked Jews during the retreat from Bessarabia. An official report counted 53 dead, the community up to 200.|high''')
group(WT, '1940', MOB, '', W + 'Easter_Pogrom', '''PL Warsaw|1940-03-22|1940-03-30|||About 500 people took part in attacks on Jews under German occupation.|high;PL Kraków|1940-03-22|1940-03-30|||The same wave of attacks reached the city.''')
group(WT, '1941', MOB, '', W + 'Radziłów_pogrom', '''PL Radziłów|1941-07-07||600|2000|Most of the town’s Jews were forced into a barn and burned. How far German orders were involved is debated.|high''')
group(WT, '1941', MOB, '', W + 'Szczuczyn_pogrom', '''PL Szczuczyn@53.563,22.286|1941-06||300|300|Residents killed about 300 Jews before passing German soldiers stopped them. About 100 more were killed in July.|high''')
group(WT, '1941', MOB, '', W + 'Wąsosz_pogrom', '''PL Wąsosz@53.52,22.32|1941-07-05||||A small group with axes and clubs killed several dozen Jews during the night. Some accounts say far more died.|high''')


def main(folder, out):
    ents = []
    for g in G:
        for raw in g[7].replace('\n', '').split(';'):
            if not raw.strip():
                continue
            f = [x.strip() for x in raw.split('|')] + [''] * 8
            if f[1] == '0':      # no safe identification: listed in the notes, never plotted
                continue
            box, name, hist, la, lo = re.fullmatch(r"(\w+) ([^<@]+)(?:<([^>]+)>)?(?:@([\d.]+),([-\d.]+))?", f[0]).groups()
            ents.append((g, box, box if box in CC else 'UA', name.strip(), hist or '', (float(la), float(lo)) if la else None, f))
    found = geocode({(cc, norm(n)) for _, _, cc, n, _, xy, _ in ents if not xy}, folder)
    rows, missing, seen = [], [], set()
    for (wave, gs, who, note, src, src2, cert, _), box, cc, name, hist, xy, f in ents:
        if not xy:
            c = found.get((cc, norm(name)), [])
            b = BOX.get(box)
            c = sorted((x for x in c if not b or b[0] <= x[1] <= b[1] and b[2] <= x[2] <= b[3]), reverse=True)
            if not c:
                missing.append(f'{box} {name}'); continue
            top = c[0]; xy = top[1:3]
            far = [x for x in c[1:] if x[0][:2] == top[0][:2] and abs(x[1]-top[1]) + abs(x[2]-top[2]) > .1 and x[0][2] * 4 >= top[0][2]]
            if far:
                print('ambiguous:', box, name, top[1:3], top[0][2], [(x[1], x[2], x[0][2]) for x in far[:4]])
        start, end = f[1] or gs, f[2]
        key = (cc, name, start)
        assert key not in seen, key
        seen.add(key)
        prec = 'range' if end and len(start) == 4 else {4: 'year', 7: 'month', 10: 'day'}[len(start)]
        text = f[5] or note
        assert text, key
        rid = 'S' + hashlib.sha1(f'{cc}|{name}|{start}|{wave}'.encode()).hexdigest()[:10]
        rows.append([rid, wave, start, end, prec, name, hist, CC[cc], round(xy[0], 4), round(xy[1], 4), 'locality', f[3], f[4], who, text,
                     f[6] or cert, f[7] or 'no', src, src2])
    rows.sort(key=lambda r: (r[2], r[5]))
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh); w.writerow(FIELDS); w.writerows(rows)
    print(len(rows), 'rows; not located:', missing)


if __name__ == '__main__':
    main(*sys.argv[1:3])
