"""Ricostruisce la versione locale senza dipendenze esterne."""
from pathlib import Path
import hashlib
import re

root = Path(__file__).resolve().parent
page = (root / "index.html").read_bytes().replace(b"\r\n", b"\n")
body = page.split(b"---\n", 2)[2]


def include(match):
    path = root / "_includes" / match[1].decode("ascii")
    return path.read_bytes().replace(b"\r\n", b"\n")


html = re.sub(rb"{% include ([a-z0-9-]+\.txt) %}", include, body)
expected = "c3f116bf511536c681f2c30c7b032bda328b4b87b51e6bacc0106345eb01d21d"
if hashlib.sha256(html).hexdigest() != expected:
    raise SystemExit("Verifica fallita. Controlla che i file della versione 0.9.3 siano completi.")

destination = root / "Monte_Free_Flight_v093.html"
if destination.exists() and destination.read_bytes() != html:
    raise SystemExit("Il file esiste già con contenuto diverso. Rinominalo per conservarlo.")
destination.write_bytes(html)
print("File verificato e pronto:", destination)
