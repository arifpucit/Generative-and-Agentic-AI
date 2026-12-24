"""Check a lab report against the department format.
Usage: python check.py "<the whole report as one argument>"
"""
import re
import sys

SECTIONS = ["## Aim", "## Method", "## Results", "## Conclusion", "## References"]

# Three patterns (regular expressions). re.M: '^' and '$' match at the start and the end of every line
PLACEHOLDER = re.compile(r"<[^<>\n]{2,60}>")            # '<', then 2 to 60 characters, then '>': e.g. <YYYY-MM-DD>
TABLE = re.compile(r"^\|.*\|[ \t]*\n\|[ \t:|-]+\|[ \t]*$", re.M)   # a line | ... |, and below it a line such as |---|---|
REFERENCE = re.compile(r"^\[(\d+)\]", re.M)             # a line that starts with a number in square brackets: [1]


def section(report, heading):
    """Return the text between a heading and the next '## ' heading."""
    start = report.find(heading)                        # find() returns the position, or -1 if the text is not there
    if start == -1:
        return ""
    start = start + len(heading)                        # skip the heading itself
    end = report.find("\n## ", start)                   # the next heading
    if end == -1:                                       # there is none: this is the last section
        return report[start:]
    return report[start:end]


def check(report):
    """Return a list of problems. An empty list means that the report is fine."""
    if "## " not in report:
        return ["The argument must be the complete text of the report, not a file name or a placeholder"]
    problems = []

    # Rule 1: every section is there, in the right order
    last_position = -1
    in_order = True
    for heading in SECTIONS:
        position = report.find(heading)
        if position == -1:
            problems.append(f"Missing section: {heading}")
            continue
        if position < last_position:                    # this section stands before the one that should come first
            in_order = False
        last_position = position
    if not in_order:
        problems.append("The sections are not in the order Aim, Method, Results, Conclusion, References")

    # Rule 2: no template placeholder is left
    if PLACEHOLDER.search(report):
        problems.append("A template placeholder <...> is still in the report")

    # Rule 3: Results contains a Markdown table
    results = section(report, "## Results")
    if not TABLE.search(results):
        problems.append("Results has no Markdown table")

    # Rule 4: the conclusion has fewer than 150 words
    conclusion = section(report, "## Conclusion")
    words = len(conclusion.split())
    if words >= 150:
        problems.append(f"The conclusion has {words} words; it must have fewer than 150")

    # Rule 5: every reference is numbered, and cited in the text
    references = REFERENCE.findall(section(report, "## References"))
    if not references:
        problems.append("References has no numbered entry such as [1] ...")
    parts = report.split("## References")
    text = parts[0]                                     # everything before the references
    for number in references:
        if f"[{number}]" not in text:
            problems.append(f"Reference [{number}] is never cited in the text")

    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:                              # sys.argv: the script's name, then its arguments
        sys.exit('Usage: python check.py "<the whole report as one argument>"')
    problems = check(sys.argv[1])
    for problem in problems:
        print("FAIL:", problem)
    if problems:
        print(f"RESULT: FAIL ({len(problems)} to fix)")
    else:
        print("RESULT: PASS")
