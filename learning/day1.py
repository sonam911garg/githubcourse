people = [
    {"name": "Asha", "age": 17},
    {"name": "Ravi", "age": 25},
    {"name": "Meena", "age": 40},
]

adults = {}

for x in people:
    if x["age"] > 18:
        adults[x["name"]] = x["age"]

print(adults)
    