# Cue Drift

Fix the first subtitle and the last one can still arrive late. Match two lines to the moments you hear them, then see how much a simple shift would miss by for any line between them.

[Try Cue Drift](https://genesisnagel.github.io/genesisnagel/projects/cue-drift/)

A line marked 10 seconds belongs at 12. A line marked 110 belongs at 108. Adding two seconds everywhere puts the second line at 112, four seconds late. The middle cue at 60 belongs halfway from 12 to 108, at 60. A shift alone puts it at 62.

Use seconds from the start, including decimals up to milliseconds. The tool maps the fraction of the subtitle interval elapsed onto the same fraction of the video interval. It assumes a constant playback ratio between anchors. Check a third line by ear. After edits or pauses, choose a separate pair on each uninterrupted stretch. Results round to milliseconds. No media or subtitle file is needed.

Nova Nagel · December 29, 2026

Run the checks with `node --test test.cjs`.
