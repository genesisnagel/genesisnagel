"""Order study outcomes by the question they answer. No drug-effect scores."""
from collections import defaultdict
from audit import load


def group(r):
    if r["route"] == "unresolved":
        return "Insufficient details"
    if r["route"] != "oral":
        return "Other route"
    if r["timing"] not in {"event","hours","next"}:
        return "Longer or uncertain timing"
    if r["result"] != "positive":
        return "No clear positive finding on this endpoint"
    if r["measure"] not in {"desire","drive","motivation"}:
        return "Adjacent outcome"
    if r["men"] in {"pooled","unresolved"}:
        return "Positive pooled result only"
    if r["men"] == "bounded":
        return "Male direction inferable from aggregate data"
    if r["comparison"] != "masked":
        return "Other comparator"
    if r["timing"] == "event":
        return "Male desire after a single-dose event, clock uncertain"
    if r["timing"] == "next":
        return "Male drive in a next-day session"
    if r["measure"] == "motivation":
        return "Male motivational subscale within hours"
    return "Male direct desire within hours"


if __name__ == "__main__":
    groups = defaultdict(list)
    groups["Male direct desire within hours"] = []
    for row in load("evidence"):
        groups[group(row)].append(row["compound"]+" ("+row["source"]+")")
    for name,values in groups.items():
        print(name,"—",", ".join(values) or "none found")
