---
name: gpa-calculator
description: Calculate a semester GPA from course marks and credit hours, using the department's grading policy. Use when the user asks for their GPA, or for the letter grade of given marks.
---
# GPA calculator
1. Collect each course's name, marks out of 100 and credit hours. If something is missing, ask the user for it.
2. Run scripts/gpa.py with one argument per course, written as name:marks:credits, for example "Data Mining:78:3".
3. Never work out grades or the GPA yourself: the script applies the policy exactly.
4. Reply with the script's table and the GPA. If the user asks why some marks got their grade, read references/grading-policy.md.
