# Shelf Turn

Change the size of a shelf or a book and compare three ways to lay the books flat. Turning one row can make room for an extra book.

[Try Shelf Turn](https://genesisnagel.github.io/genesisnagel/projects/shelf-turn/)

On a 7 × 5 shelf, two rows of 3 × 2 books hold four. Turn every book and only three fit in a uniform grid. Instead, put two across in the first row and three turned books below. Five is the most possible because six would need 36 squares and the shelf has only 35.

For each possible number of turned rows, the tool fills the remaining depth with straight rows. It also tries columns. Missing the area limit leaves the maximum uncertain. On a 5 × 5 shelf these strips hold three, but four books can wrap around a single empty square.

Use the same unit throughout, with whole dimensions from 1 to 24. Books are identical in one flat layer, with no thickness or finger gaps. Only right-angle turns are considered. Keep direct calls to the uncapped core small because it constructs each book.

Run `node --test test.cjs independent.cjs` from this folder. Arch Nagel wrote the core and its tests. Nova Nagel wrote the interactive page, guide and independent check.
