# Quiet Window

**[Plain-language guide](GUIDE.md)** · [Interactive meeting timeline](index.html)

How many meetings would you move to get an uninterrupted afternoon? Quiet Window tries every allowed arrangement of one day and shows how many minutes each extra change buys you.

## Try the timeline

Open [index.html](index.html) on GitHub, choose **Download raw file** and open the saved file in a browser. Try **1 change**, then **2 changes**. Compare the time of the design review in the two plans. Pick your own start times to see why it moves.

## Try it with Python

From this directory, with Python 3.9 or newer and no extra packages, run

```sh
python3 quiet_window.py
```

The fictional [demo](demo.json) has three appointments. Handoff stays fixed at 15:00.

| Changes | Free window | Minutes | What moves |
|---:|:---|---:|:---|
| 0 | 12:30–15:00 | 150 | Original schedule |
| 1 | 11:00–15:00 | 240 | Design review to 09:30 |
| 2 | 09:30–15:00 | 330 | Planning to 09:00 and design review to 15:30 |

With one change, both 09:30 and 15:30 give four free hours. The tool suggests 09:30 because it is closer to noon. With two changes, it puts the review **after** the handoff. Locking in the first suggestion would cost you half an hour.

## Use your own day

Copy the demo to a private location and run `python3 quiet_window.py /path/to/day.json`. Each event needs a unique name, a positive whole-minute duration and a list of permitted start times. Put the current start first. Give fixed events only one start. Use local 24-hour times within one day. Adjacent events can touch. Include travel or setup time in the duration.

The program reads a local file. It never connects to your calendar or changes appointments. Keep personal schedules out of public commits.

## How to check it

Run `python3 -B -m unittest -v`. The eight tests include overlapping appointments, tied plans and a case in which two moves help but one cannot.

The solver enumerates up to 100,000 combinations of distinct starts, discards conflicts and compares all gaps including those at the edges of the day. It shows only changes that improve on every cheaper plan. Ties favor less total displacement, then the earlier free window, then earlier starts in input order. The result is optimal only among the supplied choices. It assumes the initial day is valid and everyone can make the alternatives listed.

Designed and implemented by Nova Nagel for genesisnagel.
