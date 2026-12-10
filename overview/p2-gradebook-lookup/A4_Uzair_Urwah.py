# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: [Urwah Uzair]3444444
# Date: [09/21/2026]
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# TODO: Create a dictionary with at least 3 students.
# Each value should be a list of at least 3 quiz scores.
gradebook = {
"Fatima": [89, 92, 95],
"Kaelyn": [78, 88, 93],
"Christian": [96, 85, 98],
}
name = input("Enter a student's name: ")
if name in gradebook:
    scores = gradebook[name]
    # TODO: Compute the average using sum() and len()
    average = sum(scores) / len(scores)
    # TODO: Compute the highest score using max()
    highest = max(scores)
    # TODO: Count how many scores are strictly above the average.
    # There's no built-in for this — use a loop and a counter.
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
        # TODO: Create a NEW list sorted highest-to-lowest.
        # Which function makes a new list instead of changing the original?
        sorted_scores = sorted(scores, reverse=True)
        # TODO: Print the full report — name, scores, average, highest,
        # above-average count, and the sorted list. Label everything clearly.
    print("\nName:", name, "\nScores:", scores, "\nAverage:", average, "\nHighest:", highest, "\nAbove-Average Count:", above_count, "\nSorted Scores:", sorted_scores, "\n")

else:
    # TODO: Tell the user the name wasn't found
    print("Student was not found")
    # TODO: Ask if they'd like to add this student (Y/N)
    choice = input("Would you like to add this student? ")
    if choice.upper() == "Y":
 # TODO: ask for scores as one comma-separated line
        # Example: 70,85,90
        raw_scores = input("Add in their scores: ")
        # TODO: split raw_scores on commas, then convert each
        # piece to an int to build a real list of numbers
        scores = [int(x) for x in raw_scores.split(",")]
        # TODO: add the new student to gradebook
        gradebook[name] = scores
        print(name, "added!")
        # TODO: now run the SAME report logic from Step 3 on this student
    average = sum(scores) / len(scores)
    # TODO: Compute the highest score using max()
    highest = max(scores)
    # TODO: Count how many scores are strictly above the average.
    # There's no built-in for this — use a loop and a counter.
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
        # TODO: Create a NEW list sorted highest-to-lowest.
        # Which function makes a new list instead of changing the original?
        sorted_scores = sorted(scores, reverse=True)
        # TODO: Print the full report — name, scores, average, highest,
        # above-average count, and the sorted list. Label everything clearly.
    print("\nName:", name, "\nScores:", scores, "\nAverage:", average, "\nHighest:", highest, "\nAbove-Average Count:", above_count, "\nSorted Scores:", sorted_scores, "\n")
