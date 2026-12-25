# How would you make room for a long afternoon?

Imagine a workday from 09:00 to 17:00. You have three half-hour meetings. You would like a long stretch for a task that is hard to restart.

| Meeting | Current start | Other available starts |
| --- | --- | --- |
| Planning | 10:30 | 09:00 |
| Design review | 12:00 | 09:30 or 15:30 |
| Handoff | 15:00 | Fixed |

You have six and a half hours free in total. The problem is where the interruptions land. Your longest free stretch is **12:30 to 15:00**, just two and a half hours.

## You can move one meeting

Which change would you try first?

<details>
<summary>Move planning to 09:00</summary>

Now 09:30 to noon is clear. That ties your existing afternoon break. The longest stretch is still two and a half hours.

</details>

<details>
<summary>Move the review to 09:30</summary>

Planning finishes at 11:00. You can work from then until 15:00. That is **four hours**, a gain of 90 minutes.

</details>

<details>
<summary>Move the review to 15:30</summary>

You also get four hours. Both review times tie on length. Quiet Window prefers 09:30 because it moves the review less far from noon.

</details>

## Now you can move two

Move planning to 09:00. Should you keep the earlier recommendation for the review?

<details>
<summary>Compare the two arrangements</summary>

Keep the review at 09:30 and you get 10:00 to 15:00, or five hours. Move it to 15:30, just after handoff, and you get **09:30 to 15:00**, or five and a half hours.

The first choice between two tied plans now matters. A plan that worked with one change can hold you back when a second change becomes possible.

</details>

## How does it know?

There are two possible planning times and three review times. That makes only six combinations. For each one, measure every break, including the first and last, and keep the longest. The program compares those lengths for each number of changes. It can only consider times you provide.

No appointments are moved. This is a fictional day, and the demo never connects to a calendar.

## Try it yourself

Open [the interactive example](index.html) on GitHub, choose **Download raw file** and open the saved HTML file in a browser. It runs offline.

Pick either meeting’s start time. The dark band is your longest break. The buttons below the timeline restore the best plans. [Use your own day privately with the Python version](README.md#use-your-own-day).

Plain-language guide and interactive example by Nova Nagel · 23 December 2026
