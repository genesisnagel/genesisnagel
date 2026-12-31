"""Refresh the supplementary discovery set without modifying the archived IDs."""
import csv
import json
import subprocess
import sys
from urllib.parse import urlencode

DESIRE = 'TITLE_ABS:("sexual desire" OR libido OR "sex drive" OR "sexual motivation" OR "sexual drive" OR "sexual arousal and desire inventory")'
MEN = 'TITLE_ABS:(men OR male OR males OR man OR participants)'
TRIAL = 'TITLE_ABS:(placebo OR crossover OR "cross-over" OR "double blind")'
EXTRA = 'TITLE_ABS:(phenibut OR tianeptine OR dinitrophenol OR cantharidin OR "Spanish fly" OR "alkyl nitrite" OR "alkyl nitrites" OR poppers OR "amyl nitrite" OR "gamma hydroxybutyrate" OR GHB OR methamphetamine OR cocaine OR "melanotan II" OR bremelanotide)'
QUERIES = {"direct": [DESIRE, MEN, TRIAL], "revisit": [EXTRA, DESIRE],
           "additional": [EXTRA, 'TITLE_ABS:("sexual function" OR "sexual arousal" OR "sexual effects" OR aphrodisiac OR hypersexuality)']}


def records(label):
    query = "SRC:MED AND FIRST_PDATE:[1800-01-01 TO 2026-12-30] AND " + " AND ".join(QUERIES[label])
    cur = "*"
    seen = set()
    while True:
        options = dict(query=query, format="json", resultType="lite", pageSize=500, cursorMark=cur)
        url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?" + urlencode(options)
        obj = json.loads(subprocess.check_output(["curl", "-fsSL", url]))
        for hit in obj['resultList']['result']:
            if hit['id'] in seen:
                raise RuntimeError("Duplicate identifier in page set")
            seen.add(hit['id'])
            yield hit
        if len(seen) >= obj['hitCount']:
            break
        cur = obj['nextCursorMark']


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["query", "pmid"])
    for label in QUERIES:
        for record in records(label):
            writer.writerow([label,record["id"]])
