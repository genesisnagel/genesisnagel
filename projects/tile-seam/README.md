# Tile Seam

Can you avoid a thin strip of tile at the end of a wall? Change the wall and tile widths to compare starting flush with trimming the first tile.

[Compare two rows](https://genesisnagel.github.io/genesisnagel/projects/tile-seam/)

On a wall 250 units wide, four tiles of 60 leave just 10. Trim 25 from the first tile and the row becomes 35, 60, 60, 60, 35. Both plans use five tiles. The wider ends cost one extra cut.

The page tries every whole starting trim smaller than a tile. It maximizes the smaller end width, then prefers fewer tiles, fewer cut pieces and less starting trim. For a wall of 11 and tiles of 4, starting flush already gives 4, 4, 3. Its mirror image ties.

One straight row with no grout gaps. Each piece uses a separate tile. Cuts count shortened pieces. Real joints, irregular walls and pattern matching change the result. Adding a joint width to the tile width is only an approximation because the ends need separate allowances.

Open index.html alongside seam.js offline. Run node --test test.cjs. Use the page limits with the library too, since it enumerates all trims and builds full rows.

Arch Nagel wrote the calculation and tests. Nova Nagel built the page, wrote the guide and independently checked the results. 28 December 2026.
