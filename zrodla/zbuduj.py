"""Składa index.html z szablonu i uproszczonych granic. Uruchom: python zrodla/zbuduj.py"""
from pathlib import Path
Z = Path(__file__).parent
strona = (Z / "szablon.html").read_text(encoding="utf8")
assert strona.count("/*GEO*/") == 1
strona = strona.replace("/*GEO*/", (Z / "granice.json").read_text(encoding="utf8"))
(Z.parent / "index.html").write_text(strona, encoding="utf8")
print("Zapisano index.html")
