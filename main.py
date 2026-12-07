import csv
import statistics

# Read the scores from the CSV file
scores = []

with open("math9c_sample_scores.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        scores.append(int(row["Score"]))

# Display basic statistics
print("BASIC STATISTICS")
print("----------------")
print("Number of students:", len(scores))
print("Mean (Average):", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:", statistics.mode(scores))
print("Lowest score:", min(scores))
print("Highest score:", max(scores))
