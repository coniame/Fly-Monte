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
expected = "f13e163c5d5af55e900f216682a2eaab159a10122ed86547b8bafc7197f65d92"
if hashlib.sha256(html).hexdigest() != expected:
    raise SystemExit("Verifica fallita. Controlla che i file della versione 0.9.4 siano completi.")

destination = root / "Monte_Free_Flight_v094.html"
if destination.exists() and destination.read_bytes() != html:
    raise SystemExit("Il file esiste già con contenuto diverso. Rinominalo per conservarlo.")
destination.write_bytes(html)
print("File verificato e pronto:", destination)
