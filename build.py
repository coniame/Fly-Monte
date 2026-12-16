from pathlib import Path
import re
root = Path(__file__).resolve().parent
page = (root / "index.html").read_text(encoding="utf-8").split("---\n", 2)[2]
page = re.sub(r"{% include ([a-z0-9-]+\.txt) %}", lambda match: (root / "_includes" / match[1]).read_text(encoding="utf-8"), page)
assert "{%" not in page
Path("Fly_Bacoli_Super_Josi.html").write_text(page, encoding="utf-8")
