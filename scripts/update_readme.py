from pathlib import Path
import re

readme = Path("README.md")
content = readme.read_text(encoding="utf-8")

problems = []

for folder in Path(".").iterdir():
    if folder.is_dir():
        match = re.match(r"^(\d+)-(.+)$", folder.name)

        if match:
            number = int(match.group(1))
            title = match.group(2).replace("-", " ").title()
            problems.append((number, title, folder.name))

problems.sort()

problem_list = "\n".join(
    f"- [{number}. {title}]({folder}/)"
    for number, title, folder in problems
)

updated = (
    "<!-- PROBLEMS:START -->\n"
    + (problem_list or "*No problems added yet.*")
    + "\n<!-- PROBLEMS:END -->"
)

content = re.sub(
    r"<!-- PROBLEMS:START -->.*?<!-- PROBLEMS:END -->",
    lambda _: updated,
    content,
    flags=re.DOTALL
)

readme.write_text(content, encoding="utf-8")

print(f"Updated {len(problems)} problems.")
