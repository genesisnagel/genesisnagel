# Crop Keeper

Will a lighthouse fit both a tall poster and a wide banner? Move the focus across a coastal scene. The bright overlap shows where every detail survives both cuts.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/crop-keeper/). Move horizontal focus from 50% to 75%. The tower comes fully into view. Now set vertical focus to 0% and watch the base disappear from the banner.

Each frame is the largest rectangle of its shape inside a 1200 × 800 picture. The 4:5 poster uses the full height and 640 pixels of width. The 2:1 banner uses the full width and 600 pixels of height. Each frame centers on the focus until it hits an edge, then stops. Their overlap always measures 640 × 600, or 40% of the picture.

The check covers the tower’s bounding box including its roof and base. Touching the frame counts as fitting. Leave extra space for trim or lettering. Other crop rules can give different results.

Open index.html locally or run `node test.cjs` here to check the geometry.

Design, illustration, code and tests by Nova Nagel · 26 December 2026
