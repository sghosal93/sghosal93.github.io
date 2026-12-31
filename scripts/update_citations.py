"""Copy citation counts from Sam's public Google Scholar profile into citations.json.

Google Scholar's robots.txt allows /citations?user= pages. This makes one request a day.
If Google refuses, or the page looks wrong, it stops and the last good numbers stay.
"""
import datetime, html, json, pathlib, re, sys, urllib.request

URL = "https://scholar.google.com/citations?user=gsQYjWcAAAAJ&hl=en"
FILE = pathlib.Path(__file__).resolve().parent.parent / "citations.json"
# Key used on the website: start of the paper's title on Google Scholar
PAPERS = {
    "pnas": "an explainable deep machine vision framework for plant stress phenotyping",
    "sorghum": "a weakly supervised deep learning framework for sorghum head detection",
}


def parse(page):
    total = re.search(r'class="gsc_rsb_std">(\d+)<', page)
    if not total:
        raise ValueError("no citation total on the page")
    out = {"total": int(total.group(1))}
    for row in re.findall(r'<tr class="gsc_a_tr">.*?</tr>', page, re.S):
        title = re.search(r'class="gsc_a_at"[^>]*>(.*?)</a>', row, re.S)
        cites = re.search(r'class="gsc_a_ac[^"]*"[^>]*>(\d+)<', row)
        if title and cites:
            name = html.unescape(re.sub(r"<[^>]+>", "", title.group(1))).lower()
            for key, start in PAPERS.items():
                if name.startswith(start) and key not in out:
                    out[key] = int(cites.group(1))
    return out


def merge(old, new, today):
    """Return updated data, or None if nothing needs saving."""
    for key in ["total", *PAPERS]:
        if key not in new:
            raise ValueError(f"missing count: {key}")
        if new[key] < old[key] * 0.9:
            raise ValueError(f"{key} fell from {old[key]} to {new[key]}, so it needs a person to look")
    changed = any(new[k] != old[k] for k in new)
    age = (today - datetime.date.fromisoformat(old["checked"])).days
    return {"checked": today.isoformat(), **new} if changed or age >= 7 else None


def main():
    old = json.loads(FILE.read_text())
    try:
        request = urllib.request.Request(URL, headers={"User-Agent": "samghosal-website-citations/1.0 (+https://sghosal93.github.io)"})
        page = urllib.request.urlopen(request, timeout=30).read().decode("utf-8", "replace")
        data = merge(old, parse(page), datetime.date.today())
    except Exception as error:
        print(f"::error::Citation counts were not updated: {error}")
        sys.exit(1)
    if data:
        FILE.write_text(json.dumps(data, indent=2) + "\n")
    print("Saved" if data else "No change", data or old)


if __name__ == "__main__":
    main()
