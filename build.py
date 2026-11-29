"""Builds the site into docs/. Everything that names the company comes from environment variables,
so none of it is in the repository: COMPANY, BRAND, DOMAIN, ADDRESS, KVK, EMAIL, NAME_STORY.
Anything that depends on a variable left empty is left out of the pages."""
import datetime, os, pathlib, re, shutil

KEYS = ["COMPANY", "BRAND", "DOMAIN", "ADDRESS", "KVK", "EMAIL", "NAME_STORY"]
root = pathlib.Path(__file__).parent
details = {key: os.environ.get(key, "").strip() for key in KEYS}
today = datetime.date.today()
details |= {"YEAR": str(today.year), "DATE": today.strftime("%-d %B %Y")}
out = root / "docs"
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(root / "src", out)
if details["DOMAIN"]:
    (out / "CNAME").write_text(details["DOMAIN"] + "\n")
(out / ".nojekyll").write_text("")
for page in out.rglob("*.html"):
    text = page.read_text()
    text = re.sub(r"<!--if:(\w+)-->(.*?)<!--end-->", lambda m: m.group(2) if details.get(m.group(1)) else "", text, flags=re.S)
    for key, value in details.items():
        text = text.replace("{{" + key + "}}", value)
    page.write_text(text)
print(f"Built {len(list(out.rglob('*.html')))} pages; left out: {', '.join(k for k in KEYS if not details[k]) or 'nothing'}")
