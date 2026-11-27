
Name: Rizalyn A. Cantong
Section: IV-BSIT A
Activity: P2 - Student Utility Functions
Date: November 17, 2026

def get_average(grades):
    return sum(grades) / len(grades)


def get_status(grades):
    average = get_average(grades)

    if average >= 75:
        return "PASSED"
    else:
        return "FAILED"


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)
