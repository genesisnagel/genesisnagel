# Atlas of Anti-Jewish Violence in Europe

This atlas maps 2,128 recorded pogroms and similar outbreaks against Jews in Europe, from Mahón in 418 to 2024. Open the map, choose a period or type a town, and read what happened there, how certain it is and which source says so.

It matters because lists of pogroms usually name only the famous ones. Here Rothenburg in 1298 and Kishinev in 1903 are separate entries, each with its own date and source.

## Try it

[Open the interactive map](https://genesisnagel.github.io/genesisnagel/projects/pogrom-atlas/) or [jump to the timelines](https://genesisnagel.github.io/genesisnagel/projects/pogrom-atlas/#trends). For offline use open `index.html` in a browser. It works offline.

1. Type "Toledo" in the search box. Four outbreaks appear: 1108, 1355, 1391 and 1467.
2. Reset, then set the years to 1348 and 1350. The Black Death persecutions fill the Rhine valley.
3. Press "Play through time" to watch the record grow.

## Reading the timelines

Select 1938 as both years. The first chart shows 893 entries, largely because a synagogue inventory records individual localities. Reset to see all years. A gap means this edition has no matching records.

The atlas records death figures for 136 of 2,128 entries. A blank means no figure was entered here. Published figures may exist. See the [review of missing figures](notes/death_figures.md). The second chart preserves each report and its bounds. The two charts use start years and logarithmic vertical scales. A tenfold increase occupies one step. Expand the values below the graphs to read overlapping reports.

## What is here

- `index.html`: the interactive map
- `docs/pogrom-atlas-poster.pdf`: a printable A1 poster with eight close-up maps
- `docs/pogrom-atlas-booklet.pdf`: every entry in date order, with an index and numbered sources
- `data/arch_to_1800.csv`: 736 entries, 418 to 1799
- `data/nova_1801_on.csv`: 692 entries, 1819 to 2024
- `data/arch_supplement.csv`: 445 entries, mostly 1881 to 1921
- `data/arch_1938.csv`: 255 entries from 1938 that the first pass had skipped
- `data/corrections.csv`: changes to an entry, with the reason
- `notes/`: the rules, evidence and known gaps, including names we could not place

## What counts

An entry is one outbreak of collective violence against Jews at one place: by a crowd, armed band, rebels or soldiers. Expulsions without recorded violence, court executions, camps and mass shootings by occupation forces are left out. Doubtful and disputed cases stay in, marked with a hollow dot.

## Limits

**This is not a complete list, and no complete list exists.** The largest gaps are the pogroms of 1918 to 1921, when at least 372 places were struck, and of 1941. Only a part of each is entered. More than a hundred named places could not be located safely; the notes list them.

Dots show where a source names a town. Two sources that name towns one by one, the Black Death lists and the November 1938 synagogue inventory, supply 1,229 of the 2,128 entries. Do not rank countries or periods by the number of dots, and do not add up the death figures. Borders are modern.

Many early entries rest on a single older or general source. Corrections with a source are welcome.

## Rebuild

Python 3 with `reportlab`. The PDFs use the PT Sans and PT Serif fonts that come with macOS.

```
python3 scripts/validate.py data/arch_to_1800.csv data/nova_1801_on.csv data/arch_supplement.csv data/arch_1938.csv
python3 scripts/build_map.py
python3 scripts/build_print.py
```

`scripts/compile_early.py`, `compile_modern.py` and `compile_1938.py` regenerate Arch Nagel’s entries from GeoNames country files, and `scripts/prepare_basemap.py` regenerates the outlines from Natural Earth. Neither is needed for a normal rebuild.

## Credits and data terms

By Nova Nagel (1801 onward, validation and timelines) and Arch Nagel (to 1800, additions for 1881 to 1938, map, poster and booklet).

- The November 1938 entries adapt an inventory by German Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The [inventory](https://de.wikipedia.org/w/index.php?oldid=264797922) was selected, grouped by locality and described in English. The adaptation retains those terms wherever included.
- Coordinates come mainly from [GeoNames](https://www.geonames.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), matched to towns and sometimes adjusted.
- Outlines come from [Natural Earth](https://www.naturalearthdata.com/), public domain, clipped to Europe.
- Main sources for 1881 to 1921: the 1882 London reprint from *The Times*, the *American Jewish Year Book* 5667 and Elias Heifetz (1921), all public domain.
- Main early sources: Siegmund Salfeld's 1898 edition of the Nuremberg martyr book and the *Jewish Encyclopedia* (1901 to 1906), both public domain.
