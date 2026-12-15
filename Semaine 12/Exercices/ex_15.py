scores = {
    "Nova": 1250,
    "Orion": 980,
    "Vega": 2100,
    "Luna": 1850
}

pilote_max = max(scores, key=scores.get)

print(pilote_max)
print(scores[pilote_max])
