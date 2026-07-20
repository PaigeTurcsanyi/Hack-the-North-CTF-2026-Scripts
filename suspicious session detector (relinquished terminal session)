from collections import Counter

path = "LOCATION"

text = open(path).read()

chunks = [b for b in text.split("\n\n") if "session=" in b]

for c in chunks:
    event_lines = [line for line in c.splitlines() if "event=" in line]
    if len(event_lines) != 4: 
        print(c)
