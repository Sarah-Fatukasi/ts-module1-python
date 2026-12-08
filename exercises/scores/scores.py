import csv
from statistics import mean, median

def main():
    students = []

    with open("exercises/scores/scores.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({"name": row["name"], "score": float(row["score"])})

    scores = [student["score"] for student in students]
    top = max(students, key=lambda s: s["score"])
    bottom = min(students, key=lambda s: s["score"])

    print(f"Mean: {mean(scores):.2f}")
    print(f"Median: {median(scores):.2f}")
    print(f"Top: {top['name']} ({top['score']:.0f})")
    print(f"Bottom: {bottom['name']} ({bottom['score']:.0f})") 

main()          