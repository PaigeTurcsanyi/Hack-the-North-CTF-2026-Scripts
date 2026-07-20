import csv

#set your file location here
path = "LOCATION"

rows = list(csv.DictReader(open(path, newline="")))
print("Distinct badges:", len({r["badge_id"] for r in rows}))
