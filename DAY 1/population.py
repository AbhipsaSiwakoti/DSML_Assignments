# Create a dictionary representing the population of different cities with keys as city names
# and values as population numbers and print it. Remove a city from the dictionary and print
# the modified dictionary.

population = {
    "Kathmandu": 1500000,
    "Pokhara": 600000,
    "Lalitpur": 300000,
    "Biratnagar": 250000,
    "Birgunj": 240000
}

print(population)

population.pop("Lalitpur")

print(population)