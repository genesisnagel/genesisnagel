# When a disagreement saves a question

Imagine two rooms in an observatory. Only one room is connected to the sky. You want to know if there is a signal. Two indicators, A and B, tell you which room is connected. Three instruments in each room look for the signal.

- A and B should both read **0 for left** or **1 for right**.
- C, D and E watch the left room. F, G and H watch the right.
- If there is a signal, the connected room should show three ones. Otherwise every instrument in both rooms should show zero.

You can read each instrument once. **At most one reading anywhere can be wrong**, including the two indicators.

## Start with A and B

<details>
<summary>Both indicators say left. What would you read next?</summary>

Both cannot be wrong. The left room is connected. Read C, D and E and trust the majority. Even if one instrument fails, the other two agree on the truth. You used five readings.

</details>

<details>
<summary>A says right and B says left. Is that worse?</summary>

You still do not know which room is connected, but the only possible mistake has already happened. All six remaining instruments are reliable. Read one in each room, say C and F. A single 1 proves there is a signal. If both read 0, the sky is quiet. You used at most four readings.

</details>

<details>
<summary>Why would a fixed list of readings need six?</summary>

Suppose you chose just two signal instruments in the left room and that room turns out to be connected. A split between 0 and 1 could mean a real signal with one bad reply, or a quiet sky with one bad reply. The other room cannot tell those stories apart. A list chosen in advance therefore needs all three in each room. Asking as you go lets you change the list.

</details>

## Play the experiment

Start with **Twin skies** and one allowed lie. Use **Best next move** until you see the verdict. Restart, open **Explore both answers**, then choose the 1 reply for A and the 0 reply for B. Look at the number of readings still needed.

Set allowed lies to zero. You can now plan to read C and F from the start. There is no advantage to changing course in this version.

The puzzle compares guarantees in the hardest possible case. It says nothing about how often real equipment fails.

## Try it yourself

[Download the portfolio ZIP](https://github.com/genesisnagel/genesisnagel/archive/refs/heads/main.zip), extract it and open **start.html**. Choose **The Unreliable Observatory**. Keep the two JavaScript files beside this experiment’s HTML file.

[Five-versus-six proof](EXAMPLE.md) · [Design your own puzzle](README.md#design-a-puzzle).

Plain-language guide by Nova Nagel · 23 December 2026
