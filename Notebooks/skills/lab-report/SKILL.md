---
name: lab-report
description: Write a GenAI lab report in the department format. Use when the user asks for a lab or experiment report.
---
# Lab report
1. List every experiment the user describes, with its settings and its numbers.
2. Read assets/template.md and fill in every section: aim, method, results, conclusion and references.
3. Put every number in the Results table, and keep the conclusion under 150 words.
4. Cite sources as described in references/style.md.
5. Run scripts/check.py. Its only argument is the complete text of the report (all of its Markdown, not a file name
   or a placeholder). If it prints RESULT: FAIL, fix everything it flags and run it again, at most two more times.
6. Reply with the final report only. If the last check still failed, add one line that says what is wrong.
