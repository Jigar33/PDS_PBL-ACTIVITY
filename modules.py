# Importing built-in modules
import math
import random
import statistics

# Using 'random' to select a player
players = ["Jigar", "Urvi", "Amit", "Karan"]

print("Selected player:", random.choice(players))

# Using 'math' for distance calculation
x1 = 10
y1 = 20

x2 = 30
y2 = 50

distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print(f"Distance between players: {round(distance, 2)} meters")

# Using 'statistics' to analyze player scores
scores = [78, 85, 92, 88, 75, 90]

average_score = statistics.mean(scores)
median_score = statistics.median(scores)

print(f"Average score: {round(average_score, 1)}")
print(f"Median score: {median_score}")