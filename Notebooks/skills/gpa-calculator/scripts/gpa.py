"""Semester GPA under the department's grading policy (see references/grading-policy.md).
Usage: python gpa.py "Data Mining:78:3" "Deep Learning:91:3" ...
"""
import sys

# (lowest marks, grade, grade points), from the highest grade down
POLICY = [
    (85, "A", 4.0),
    (80, "A-", 3.7),
    (75, "B+", 3.3),
    (70, "B", 3.0),
    (65, "B-", 2.7),
    (61, "C+", 2.3),
    (58, "C", 2.0),
    (55, "C-", 1.7),
    (50, "D", 1.0),
    (0, "F", 0.0),
]


def grade(marks):
    """Return the letter grade and the grade points for these marks."""
    marks = int(marks + 0.5)                            # round half up: 84.5 -> 85
    for lowest, letter, points in POLICY:
        if marks >= lowest:                             # the first row that fits is the right one
            return letter, points


if len(sys.argv) < 2:                                   # sys.argv: the script's name, then its arguments
    sys.exit('Usage: python gpa.py "Course name:marks:credit hours" ...')

total_points = 0
total_credits = 0
print(f"{'Course':<22}{'Marks':>6}{'Credits':>9}  Grade  Points")   # :<22 pads to 22 characters, :>6 aligns to the right

for argument in sys.argv[1:]:
    try:
        name, marks, credits = argument.rsplit(":", 2)  # split at the last two colons
        marks = float(marks)
        credits = float(credits)
    except ValueError:
        sys.exit(f"Error: '{argument}' is not written as name:marks:credits")
    if not (0 <= marks <= 100 and credits > 0):
        sys.exit(f"Error: '{argument}': marks must be 0 to 100 and credits more than 0")

    letter, points = grade(marks)
    total_points = total_points + points * credits
    total_credits = total_credits + credits
    print(f"{name:<22}{marks:>6g}{credits:>9g}  {letter:<5}  {points:.2f}")

gpa = total_points / total_credits
print(f"\nGPA = {total_points:.2f} grade points / {total_credits:g} credit hours = {gpa:.2f}")
