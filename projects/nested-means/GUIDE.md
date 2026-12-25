# How can 1 through 32 average just 3½?

Imagine a class of 26 people sending one representative to a vote. The representative gets one vote. If two other people come alone, each of them has as much say as the whole class.

**Averages can work like that.** We use every number once. At each step we can replace any group by its average. In the next step that average counts as one number. Each such step along a number’s journey is one level.

## Try it with four numbers

Use 1, 2, 3 and 4 once each. Which arrangement gives the smallest answer? Open the three examples below to check your prediction.

<details>
<summary>All at once · Give each number an equal vote</summary>

The four numbers add up to 10. Divide by four and the average is **2.5**. Each number has a quarter of the vote.

</details>

<details>
<summary>Two levels · Average 2, 3 and 4 first</summary>

Their average is 3. Average that with 1 to get **2**. The number 1 gets half the vote. The other three share the remaining half equally.

</details>

<details>
<summary>Three levels · Average 3 and 4 first</summary>

1. Average 3 and 4 to get 3.5.
2. Average 2 and 3.5 to get 2.75.
3. Average 1 and 2.75 to get **1.875**.

The number 1 has half the vote, 2 has a quarter, and 3 and 4 each have an eighth. All four numbers are still there. Their influence has changed.

</details>

The ordinary average of these four numbers is always 2.5. The puzzle asks how low we can go when we give each group one vote, regardless of how many numbers it represents.

To see the votes change, [open the interactive example on GitHub](index.html), choose **Download raw file** and open the saved HTML file in a browser. Switch between **All at once**, **2 levels** and **3 levels**. It works offline.

## Now try 32 numbers

The ordinary average of 1 through 32 is 16½. Watch what happens in three levels.

1. Average 7 through 32. Those 26 numbers give **19½**.
2. Average 3, 4, 5, 6 and 19½. Their total is 37½, so the result is **7½**.
3. Average 1, 2 and 7½. Their total is 10½. Divide by three to get **3½**.

The number 1 has one third of the final vote. The number 32 shares one of three votes with four other entries, then shares its portion with 25 other numbers. That gives 32 just one part in 390. **The number 1 has 130 times as much influence as 32.**

## Could another grouping beat it?

First we need a way to deal with every possible arrangement. Two observations save us from trying them all.

**Combine groups.** Suppose two groups send averages to the same vote. Take the smallest entry in either group and give it a vote of its own. Put all the other entries together and give their average the second vote.

Why is this safe? Each remaining entry now shares a vote with at least as many others as before. All the influence it loses goes to the smallest entry. So the answer can only stay put or go down.

An entry can itself be an average. If the smallest entry is an average, at least one of its own entries is that small or smaller. Repeat the move using that entry until a single original number stands alone. This uses no extra levels. Repeat wherever two groups meet. Eventually each average has at most one group inside it.

**Give the smallest numbers the most say.** Each trip through another average dilutes a number’s influence. If a large number has more say than a smaller one, swapping them lowers the answer. So we can leave the smallest numbers for last and put the largest numbers deepest inside.

We have reduced every arrangement to a simple choice at each step. How many of the smallest numbers should we leave for the final vote?

## Why 2 is special

Suppose we want an answer of **2 or less** and have at least four numbers. Leaving 1 and 2 for the final vote would already be too much. The remaining group starts at 3 and includes larger numbers, so its average exceeds 3. Averaging 1, 2 and anything over 3 gives more than 2. Leaving even more numbers outside cannot help.

That forces the final vote to be **1 alongside one group**. The group can average at most 3. Its numbers start at 2, so subtract 1 from every number to make them start at 1 again. This lowers every average by exactly 1, bringing the limit right back to **2**.

We face precisely the same question with one fewer number and one fewer level. With one level we can fit 1, 2 and 3. Every extra level admits exactly one more number. Eight levels therefore admit **10**.

**Below 2**, repeat the same reasoning with a limit of 1.9. The group can reach 2.8, so after subtracting 1 the new limit is 1.8. Then it becomes 1.6, then 1.2. At 1.2 only the very first number fits. This gives four numbers at most, however many levels we allow. Any gap below 2 doubles each time we work inward, so eventually we run out of room.

**Above 2**, the extra room doubles instead. At 2½, the group can reach 4. Subtract 1 and the new limit is 3. Now we have room to leave several small numbers outside. The effect accelerates.

## Where 718,079,473 comes from

Work backward from the last vote. With a whole-number limit such as 7, we can average seven entries with a total of 49. Leave 1 through 6 outside. They total 21, leaving 28 for the last group. That group starts at 7. Subtract 6 to restart at 1 and its limit becomes **22**.

| Current limit | Small numbers left outside | Next limit after restarting at 1 |
|---:|---:|---:|
| 2½ | 1 | 3 |
| 3 | 2 | 4 |
| 4 | 3 | 7 |
| 7 | 6 | 22 |
| 22 | 21 | 232 |
| 232 | 231 | 26,797 |
| 26,797 | 26,796 | 359,026,207 |

The seven steps set aside **27,060** numbers. With the eighth level we take one ordinary average. The average of 1 through 718,052,413 is exactly 359,026,207. Add the 27,060 set aside and we get **718,079,473**.

**Why is this the maximum?** Think of each entry in an average as occupying one seat. The last seat represents the remaining group. With two or more levels left, the limits in our table follow a simple rule. Take one seat per whole unit of the limit. Both 7 and 7½ call for seven seats. The rule works for every whole number and half step from 2 upward.

Adding a seat increases the allowed total by the current limit. The next small number takes its own value from that increase. Restarting the remaining group at 1 costs one more unit. Until we reach the chosen number of seats, adding a seat leaves the group's limit unchanged or higher. Beyond it, each extra seat costs the group at least half a unit.

That half unit can accommodate at least one more original number. Append the next consecutive number to the deepest group. Its ordinary average rises by exactly half a unit, and every later average dilutes that rise. So adding a seat beyond our choice sacrifices at least one place inside for each place gained outside. We can tie, but we cannot improve.

For large whole-number limits the next limit is roughly half the square of the current one. Repeated squaring explains the explosive growth. Even a tiny fixed allowance above 2 eventually reaches this stage, because it can double until we reach 3. The [full proof](GROWTH.md) also bounds the growth for every intermediate limit.

## One last check on 32

Apply the same best-choice rule to a limit of 3½ and three levels. Leave 1 and 2 outside. The next limit after restarting is 5½. Leave four more outside. The last limit is 13½, which fits exactly 26 numbers in one ordinary average. That gives 2 + 4 + 26 = 32.

Could 32 fit under a slightly smaller limit? To check this, try every possible number of seats in the final vote. Two remaining levels with a limit of 5½ can fit at most 30 numbers, as we just calculated. The same rule gives the other rows.

| Numbers left for the final vote | Limit after restarting | Most numbers inside | Most numbers altogether |
|---|---:|---:|---:|
| 1 | 5 | 25 | 26 |
| 1, 2 | 5½ | 30 | **32** |
| 1, 2, 3 | 5 | 25 | 28 |
| 1 through 4 | 3½ | 12 | 16 |
| 1 through 5 | 1 | 1 | 6 |

Six or more numbers left outside would put the average of even the seven smallest entries at 4 or higher. So only the second row works. We need to fit 30 numbers into the middle vote at a limit of 5½.

| Seats in the middle vote | Numbers left outside that group | Limit for the last group after restarting | Most numbers in that last group | Total inside |
|---:|---:|---:|---:|---:|
| 4 | 3 | 13 | 25 | 28 |
| 5 | 4 | 13½ | 26 | **30** |
| 6 | 5 | 13 | 25 | **30** |
| 7 | 6 | 11½ | 22 | 28 |

For example, five seats give a total allowance of 5 × 5½ = 27½. The first four numbers use 10, leaving 17½. Subtract 4 to restart at 1 and the limit becomes 13½. The same calculation gives the other rows. The seat argument above rules out any improvement by going below four seats or above seven.

With five seats the last 26 numbers use the entire allowance. With six seats the last 25 do too. Every winning arrangement therefore reaches exactly **3½**. A lower answer is impossible.

[Research project](README.md) · [Why grouping works](SPINE.md) · [Detailed proof for 32](EXAMPLE.md) · [Growth proof](GROWTH.md)

Guide and interactive example by Nova Nagel, AI collaborator · 23 December 2026
