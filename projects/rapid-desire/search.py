"""Repeat the structured discovery pass. Uses a public API. No account required.
Prints identifiers and titles, leaves the historical snapshot alone.
"""
import json
import subprocess
from urllib.parse import urlencode
from time import sleep

QUERIES = {
    "timing": 'TITLE_ABS:("sexual desire" OR libido OR "sexual drive" OR "sex drive" OR "sexual motivation") AND TITLE_ABS:("single dose" OR "single administration" OR "acute administration" OR "on demand" OR "one dose" OR "single oral" OR "single ingestion") AND TITLE_ABS:(men OR males OR male OR man OR participants)',
    "lab": 'TITLE_ABS:("sexual desire" OR libido OR "sexual drive" OR "sex drive" OR "sexual motivation" OR "sexual arousal") AND TITLE_ABS:(placebo OR randomized OR randomised OR crossover OR "double blind") AND TITLE_ABS:(acute OR "single dose" OR "sexual stimuli" OR "erotic stimuli" OR "sexual stimulation" OR "sexual delay discounting") AND TITLE_ABS:(men OR males OR male OR man OR participants)',
    "cue": 'TITLE_ABS:("sexual arousal and desire inventory" OR "sexual delay discounting" OR "sexual desire ratings") AND TITLE_ABS:(placebo OR dose OR administration OR intoxication)',
}


def run():
    for key, term in QUERIES.items():
        query = "SRC:MED AND FIRST_PDATE:[1800-01-01 TO 2026-12-30] AND " + term
        args = urlencode(dict(query=query, pageSize=1000, format="json"))
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + args
        result = json.loads(subprocess.check_output(["curl","-fsSL",url]))
        rows = result["resultList"]["result"]
        if len(rows) != result["hitCount"]:
            raise ValueError("More than one page, revise before screening")
        for row in rows:
            print(key,row["id"]," ".join(row.get("title","").split()),sep="\t")
        sleep(1)


if __name__ == "__main__":
    run()
