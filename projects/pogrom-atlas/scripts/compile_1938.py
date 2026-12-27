"""Add towns that the German synagogue inventory names for November 1938 and the first pass left out.

Entries: Name[<historical or fuller name>][=nearby place used to pick the right namesake][@lat,lon]
Prefix ~ means damaged or wrecked inside rather than destroyed.
Usage: python3 -I scripts/compile_1938.py GEONAMES_FOLDER data/arch_1938.csv
"""
import csv, hashlib, io, re, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from compile_early import norm
from compile_modern import FIELDS

INV = 'https://de.wikipedia.org/w/index.php?oldid=264797922'
CTX = 'https://encyclopedia.ushmm.org/content/en/article/pogroms'
WAVE = 'November pogroms, 1938'

DE = {
'01': '''Berwangen=Kirchardt;~Buchen=Mosbach;Bühl=Baden-Baden;Eberbach=Mosbach;~Freudenberg=Wertheim;~Freudental=Bietigheim-Bissingen;Gailingen am Hochrhein=Singen;~Hainstadt@49.5395,9.3304;~Hemsbach=Weinheim;~Kirchen=Efringen-Kirchen;~Königsbach=Pforzheim;~Lahr=Offenburg;~Leutershausen=Weinheim;~Lichtenau=Baden-Baden;~Michelbach an der Lücke=Crailsheim;~Müllheim=Freiburg;~Oberdorf am Ipf@48.874,10.320;Randegg=Gottmadingen;~Rust=Lahr;Steinbach=Schwäbisch Hall;~Talheim=Heilbronn;~Tiengen=Waldshut-Tiengen;Ulm;~Villingen@48.0605,8.4585;~Walldorf=Heidelberg;Wangen=Radolfzell;~Weingarten=Karlsruhe''',
'02': '''Adelsberg=Gemünden am Main;~Adelsdorf=Forchheim;~Altenstadt=Memmingen;~Alzenau=Aschaffenburg;~Amberg;~Ansbach;Baiersdorf=Erlangen;Bamberg;Bechhofen@49.1584,10.5484;~Binswangen=Dillingen;Forchheim=Erlangen;Fürth;~Hagenbach=Pretzfeld;~Harburg=Donauwörth;~Heßdorf=Karsbach;Hof;~Krumbach<Hürben>=Günzburg;Hüttenbach=Simmelsdorf;~Hüttenheim=Willanzheim;~Ingolstadt;~Karbach=Marktheidenfeld;~Kleinsteinach@50.1109,10.4485;~Memmelsdorf=Ebern;~Oettingen in Bayern=Nördlingen;~Reckendorf=Bamberg;~Weiden=Amberg;~Westheim=Knetzgau''',
'11': '''Fürstenwalde=Frankfurt (Oder);Lübben=Cottbus''',
'05': '''~Allendorf@50.675,8.820;~Alsbach=Bensheim;Altenstadt=Friedberg;~Assenheim=Niddatal;~Babenhausen=Dieburg;Bergen=Bergen-Enkheim;Birkenau=Heppenheim;~Borken=Fritzlar;Büdesheim=Schöneck;Darmstadt;~Ehringshausen=Wetzlar;~Eltville=Wiesbaden;~Felsberg=Fritzlar;Flörsheim=Wiesbaden;~Frankenberg=Marburg;Friedberg=Bad Nauheim;~Fronhausen=Marburg;Gersfeld=Fulda;Gießen;Gräfenhausen=Weiterstadt;Grebenau=Alsfeld;Groß-Karben=Bad Vilbel;~Großen-Buseck=Gießen;~Halsdorf=Wohratal;Hanau@50.1329,8.9169;Heppenheim=Bensheim;Hergershausen=Babenhausen;~Hochstadt=Maintal;~Hoof=Schauenburg;Kassel;Langen=Darmstadt;Laubach=Gießen;Lauterbach=Alsfeld;Marburg;~Mardorf=Amöneburg;~Merzhausen=Willingshausen;Naumburg=Wolfhagen;~Neukirchen=Schwalmstadt;~Nieder-Mockstadt=Nidda;~Ober-Seemen=Gedern;~Oestrich=Geisenheim;~Offenbach=Frankfurt am Main;~Rimbach=Heppenheim;~Rohrbach=Büdingen;~Rosenthal=Frankenberg;~Roßdorf=Darmstadt;~Roth@50.7286,8.7270;~Staden=Florstadt;Tann=Hünfeld;~Ziegenhain=Schwalmstadt''',
'12': '''~Hagenow=Schwerin;~Löcknitz=Pasewalk''',
'06': '''~Achim=Verden;Bremke=Gleichen;~Burgdorf=Hannover;~Dornum=Norden;Duderstadt=Göttingen;~Gehrden=Hannover;Gronau=Hildesheim;~Groß Freden=Alfeld;Haren=Meppen;Hildesheim;Lingen=Nordhorn;~Bad Münder am Deister<Münder>=Hameln;~Osterode am Harz=Herzberg;Pattensen=Hannover;Seesen=Goslar;~Stadthagen=Bückeburg;Varel=Oldenburg;Veldhausen=Neuenhaus;Verden=Achim''',
'07': '''Arnsberg=Meschede;~Bad Berleburg=Siegen;Blumenthal=Hellenthal;Borghorst=Steinfurt;Bornheim=Bonn;Brühl=Köln;Büren=Paderborn;Castrop-Rauxel<Castrop>=Herne;Düren;Düsseldorf;Epe=Gronau;Eschweiler=Aachen;Gemen=Borken;Gronau=Ahaus;~Haaren=Bad Wünnenberg;Hagen=Dortmund;~Hamborn=Duisburg;Hamm=Ahlen;~Heinsberg=Erkelenz;~Horn=Detmold;Horstmar=Steinfurt;Ibbenbüren=Rheine;Jüchen=Grevenbroich;Kalkar=Kleve;Kamen=Unna;Kempen=Krefeld;Langenfeld=Leverkusen;~Menden=Iserlohn;Rheda=Gütersloh;Werl=Soest;Barmen@51.2717,7.1996''',
'08': '''Altenkirchen=Hachenburg;~Frankenthal=Ludwigshafen am Rhein;Gemünden=Simmern;Hamm=Wissen;Herxheim=Landau;~Heßloch=Dittelsheim;~Hillesheim=Alzey;~Hoppstädten=Birkenfeld;Jugenheim=Ingelheim am Rhein;~Kirchberg=Simmern;~Kobern=Koblenz;Mainz;~Mehring=Trier;Mülheim=Koblenz;~Nassau=Bad Ems;Niedermendig@50.375,7.280;~Oberhausen=Wallhalben;Oberlustadt@49.247,8.275;Oberstein=Idar-Oberstein;Selters=Montabaur;Simmern=Kirchberg;Speyer;~Steinbach am Glan=Kusel;Urbach=Dierdorf;~Wawern=Konz;~Weyer=Sankt Goarshausen;~Zell=Traben-Trarbach''',
'09': '''Dillingen=Saarlouis;Illingen=Neunkirchen;Neunkirchen=Saarbrücken;Sankt Wendel=Neunkirchen''',
'13': '''Plauen''', '10': '''Kiel''',
'14': '''Bernburg=Köthen;Dessau;Halle=Merseburg;Jeßnitz=Bitterfeld-Wolfen;Köthen=Bernburg''',
'15': '''Barchfeld=Bad Salzungen;Erfurt;Gotha''',
'03': '''Bremerhaven<Wesermünde>''', '04': '', '16': ''}
PL = '''Choszczno<Arnswalde>;Kostrzyn nad Odrą<Küstrin>;Pokój<Carlsruhe>=Namysłów;Kędzierzyn-Koźle<Cosel>@50.3319,18.1500;Wałcz<Deutsch Krone>;Złotów<Flatow>;Ząbkowice Śląskie<Frankenstein>;Kłodzko<Glatz>;Gliwice<Gleiwitz>;Głogów<Glogau>=Lubin;Gołdap<Goldap>;Goleniów<Gollnow>;Gryfino<Greifenhagen>;Strzelce Opolskie<Groß Strehlitz>;Zielona Góra<Grünberg>;Gubin<Guben>;Dobre Miasto<Guttstadt>;Czarne<Hammerstein>=Szczecinek;Lidzbark Warmiński<Heilsberg>;Zabrze<Hindenburg>;Jelenia Góra<Hirschberg>;Jastrowie<Jastrow>;Kalisz Pomorski<Kallies>;Kietrz<Katscher>;~Chojna<Königsberg in der Neumark>=Gryfino;Koszalin<Köslin>;Kołobrzeg<Kolberg>;Wołczyn<Konstadt>=Kluczbork;Kluczbork<Kreuzburg>;Krajenka<Krojanke>;Kamienna Góra<Landeshut>;~Gorzów Wielkopolski<Landsberg an der Warthe>;Gorzów Śląski<Landsberg in Oberschlesien>;Lębork<Lauenburg>;Lędyczek<Landeck>=Jastrowie;Głubczyce<Leobschütz>;Legnica<Liegnitz>;Giżycko<Lötzen>;Lewin Brzeski<Löwen>;Ełk<Lyck>;Malbork<Marienburg>;~Wielowieś<Langendorf>=Gliwice;~Gdańsk<Danzig, Langfuhr and Mattenbuden>;Sopot<Zoppot>'''
RU = '''Chernyshevskoye<Eydtkuhnen>@54.64,22.74;Gusev<Gumbinnen>@54.59,22.20;Chernyakhovsk<Insterburg>@54.63,21.81;Kaliningrad<Königsberg>@54.71,20.51;Polessk<Labiau>@54.86,21.10;~Krylovo<Nordenburg>@54.33,21.55'''
SPECIAL = {  # name: (start, who, text, certainty, wave)
 'Fischach': ('02', 'Augsburg', '1938-11-15', 'SA men', 'SA men wrecked the synagogue interior on 15 November, several days after the main wave.', 'medium', WAVE),
 'Mellrichstadt': ('02', 'Bad Neustadt an der Saale', '1938-09-30', 'Not named in the source', 'The synagogue was destroyed on 30 September, weeks before the November pogroms.', 'medium', 'Interwar violence'),
 'Erlenbach bei Dahn': ('08', 'Dahn', '1938-10', 'Not named in the source', 'The synagogue was desecrated and its interior destroyed in early October, before the November pogroms.', 'medium', 'Interwar violence'),
 'Usingen': ('05', 'Bad Homburg', '1938-09', 'Not named in the source', 'The synagogue windows were smashed and the interior wrecked in September, before the November pogroms.', 'medium', 'Interwar violence'),
}
SPECIAL_PL = ('Gdańsk', 'Danzig', '1938-08', 'Not named in the source', 'Several synagogues were damaged or wrecked in August, before the November pogroms.', 'medium', 'Interwar violence')
TEXT = {
 'Kamen': 'The source says the synagogue was possibly destroyed during the November pogroms.',
 'Dornum': 'Objects were taken from the synagogue, which had been sold two days earlier.',
 'Groß Freden': 'An arson attack was made on the synagogue during the November pogroms.',
 'Gehrden': 'The synagogue building was damaged during the November pogroms.',
 'Frankenthal': 'The synagogue was set on fire during the November pogroms.',
 'Gdańsk': 'Synagogues in two districts were wrecked during the November pogroms. Danzig was then a Free City.',
 'Sopot': 'Attackers destroyed the synagogue during the November pogroms. Zoppot then belonged to the Free City of Danzig.',
}
LOW = {'Kamen'}
SHOW = {('02', 'Altenstadt'): 'Altenstadt (Iller)', ('05', 'Altenstadt'): 'Altenstadt (Hessen)', ('06', 'Gronau'): 'Gronau (Leine)', ('07', 'Gronau'): 'Gronau (Westfalen)',
        ('08', 'Hamm'): 'Hamm (Sieg)', ('02', 'Hagenbach'): 'Hagenbach (Pretzfeld)'}


def places(folder, cc):
    out = {}
    with zipfile.ZipFile(Path(folder) / f'{cc}.zip') as z, z.open(f'{cc}.txt') as fh:
        for line in io.TextIOWrapper(fh, 'utf-8'):
            c = line.split('\t')
            if c[6] != 'P' and c[7] not in ('ADM4', 'ADM3'):
                continue
            main = {norm(c[1]), norm(c[2])}
            for n in main | {norm(a) for a in c[3].split(',') if a}:
                out.setdefault((c[10] if cc == 'DE' else '', n), []).append((n in main and c[6] == 'P', int(c[14] or 0), float(c[4]), float(c[5]), c[1]))
    return out


def variants(n):
    return [norm(n)]


def main(folder, out):
    db = {'DE': places(folder, 'DE'), 'PL': places(folder, 'PL')}

    def find(cc, st, name, near):
        c = db[cc].get((st, norm(name)), [])
        if not c:   # fuller official names, such as "Lahr/Schwarzwald" or "Bühl (Baden)"
            k = norm(name)
            c = [x for (s, n), v in db[cc].items() if s == st and re.match(re.escape(k) + r'[ /(]', n) for x in v]
        if not c:
            return None
        if near:
            a = find(cc, st, near, '')
            if not a:
                print('no anchor', name, near); return None
            d = lambda x: ((x[2] - a[0]) ** 2 + ((x[3] - a[1]) * .63) ** 2) ** .5 * 111
            best = min(c, key=lambda x: (d(x) > 45, not x[0], d(x)))
            if d(best) > 40:
                print('far from anchor', name, near, best, round(d(best)))
            return best[2], best[3]
        best = max(c)
        return best[2], best[3]

    rows, missing = [], []

    def add(cc, country, st, name, hist, near, xy, start, who, text, cert, wave):
        xy = xy or find(cc, st, name, near)
        if not xy:
            missing.append(name); return
        shown = SHOW.get((st, name), name)
        text = text.replace(f' in {name}.', f' in {shown}.')
        rid = 'S' + hashlib.sha1(f'{cc}|{st}|{name}|{near}|{start}'.encode()).hexdigest()[:10]
        rows.append([rid, wave, start, '', 'day' if len(start) == 10 else 'month', shown, hist, country, round(xy[0], 4), round(xy[1], 4),
                     'locality', '', '', who, text, cert, 'no', INV, CTX])
    for cc, country, st, items in [('DE', 'Germany', k, v) for k, v in DE.items()] + [('PL', 'Poland', '', PL), ('RU', 'Russia', '', RU)]:
        for raw in filter(None, items.split(';')):
            soft, name, hist, near, la, lo = re.fullmatch(r'(~?)([^<=@]+)(?:<([^>]+)>)?(?:=([^@]+))?(?:@([\d.]+),([\d.]+))?', raw).groups()
            verb = 'wrecked the synagogue interior' if soft else 'destroyed the synagogue'
            add(cc, country, st, name, hist or '', near or '', (float(la), float(lo)) if la else None, '1938-11', 'Nazi-led campaign',
                TEXT.get(name) or f'During the November pogroms, attackers {verb} in {name}.', 'low' if name in LOW else 'medium', WAVE)
    for name, (st, near, start, who, text, cert, wave) in SPECIAL.items():
        add('DE', 'Germany', st, name, '', near, None, start, who, text, cert, wave)
    n, h, start, who, text, cert, wave = SPECIAL_PL
    add('PL', 'Poland', '', n, h, '', None, start, who, text, cert, wave)
    rows.sort(key=lambda r: (r[2], r[5]))
    with open(out, 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh); w.writerow(FIELDS); w.writerows(rows)
    print(len(rows), 'rows; not located:', missing)


if __name__ == '__main__':
    main(*sys.argv[1:3])
