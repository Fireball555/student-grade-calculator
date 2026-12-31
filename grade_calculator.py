def grade(mark):
    for cutoff, letter in [(90, "O"), (80, "A+"), (70, "A"), (60, "B+"), (50, "B")]:
        if mark >= cutoff:
            return letter
    return "RA"

marks = {"Maths": 91, "Python": 84, "Networks": 47}
for subject, mark in marks.items():
    print(subject, mark, grade(mark))
print("Average:", sum(marks.values()) / len(marks))
