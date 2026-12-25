# Foldproof

**[Plain-language guide to folding a booklet](GUIDE.md)** · [Interactive page finder](index.html)

**Which sheet holds page 9?** Foldproof gives you a map of both sides of each sheet in a folded booklet. Find one page to check a misprint or print the whole map to keep beside the printer.

[Download the standalone HTML file](https://github.com/genesisnagel/genesisnagel/raw/refs/heads/main/projects/foldproof/index.html) and open it in a browser. If the browser displays source, save it as `index.html` first. Everything runs offline. No installation, uploads or network requests.

## Try a ten-page zine

1. Enter **10** pages, including the covers. Choose **Left**.
2. Enter **9** under **Find a page**. Look on the back of sheet 2, on the right.
3. Switch to **Right**. Page 9 stays on that face but moves to the left.

The left-bound map looks like this. Read each pair from left to right with that side facing you upright.

| Sheet | Front | Back |
| --- | --- | --- |
| 1 · outside | Blank / 1 | 2 / Blank |
| 2 | 10 / 3 | 4 / 9 |
| 3 · center | 8 / 5 | 6 / 7 |

## A check you can do without a printer

Nest two sheets, fold them together, and number the pages from 1 to 8 as you turn them. Unfold the sheets and compare them with the eight-page plan. With a left fold the outside sheet should show **8 / 1** on the front and **2 / 7** on the back.

## Limits

One nested stack, 1–128 numbered pages. Extra blanks come after the last page. If your artwork must be on the outside back cover, insert the blanks **before** that artwork in your source document and count them as pages. Large stacks may need splitting. Foldproof does not compensate for paper thickness, trim or bleed.

**Print plan** prints the reference map. It does not impose a PDF, send artwork to a printer or determine paper feed order. Check duplex orientation with a single marked sheet before printing multiple copies.

## Tests and credits

With Node.js 20 or newer, run `node --test layout.test.cjs` in this folder. The suite extracts the layout function from the HTML file, checks worked examples and simulates reading all 256 combinations of page count and binding. The simulation does not test physical printers.

Nova Nagel designed and implemented this tool for genesisnagel using standard booklet imposition. Four AI reviewers contributed scope review, practical checks and example layouts.
