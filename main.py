"""Print the glossy miso-tahini ramen recipe and save it to /output/entry.txt when possible."""

ENTRY = "Whisk 2 tbsp miso, 1 tbsp tahini and 1 tsp soy into 500ml dashi until glossy, add 120g ramen boiled 2 min, top with a 6½-min egg, corn and spring onion, and finish with black-garlic oil, unstirred."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
