import csv
import sys
from statistics import mean, median


def main():
    filename = get_filename()
    students = read_students(filename)
    if not students:
        sys.exit("No valid scores found")
    print_summary(students)
    write_report(students)


def get_filename():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    return filename


def read_students(filename):
    students = []
    try:
        with open(filename) as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    score = float(row["score"])
                except ValueError:
                    print(f'Skipping {row["name"]}: score "{row["score"]}" is not a number')
                    continue
                students.append(
                    {"name": row["name"], "course": row["course"], "score": score}
                )
    except FileNotFoundError:
        sys.exit("File does not exist")
    return students


def letter(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def print_summary(students):
    scores = [s["score"] for s in students]
    highest = max(students, key=lambda s: s["score"])
    lowest = min(students, key=lambda s: s["score"])

    print(f"Students: {len(students)}")
    print(f"Mean: {mean(scores):.1f}")
    print(f"Median: {median(scores):.1f}")
    print(f"Highest: {highest['name']} ({highest['score']:.0f})")
    print(f"Lowest: {lowest['name']} ({lowest['score']:.0f})")


def write_report(students):
    ranked = sorted(students, key=lambda s: s["score"], reverse=True)
    with open("report.txt", "w") as file:
        for s in ranked:
            file.write(f"{s['name']},{s['score']:.0f},{letter(s['score'])}\n")
    print("Report saved to report.txt")


main()