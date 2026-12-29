import sys
from pathlib import Path
from docx import Document

path = Path(sys.argv[1])
lines = [f"# {path.stem}"]
for p in Document(path).paragraphs:
    if not p.text.strip():
        continue
    is_head = p.style.name.startswith("Heading")
    lines.append(("## " if is_head else "") + p.text.strip())

out = Path("files") / f"{path.stem}.md"
out.write_text("\n".join(lines), encoding="utf-8")
print("اتكتب:", out)
