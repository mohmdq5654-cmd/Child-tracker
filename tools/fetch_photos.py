"""Fetch real, licensed photographs from Wikimedia Commons.

For each item it asks the Commons API for candidate images, keeps only files
whose licence allows commercial reuse, downloads a 640px thumbnail into
assets/photos/ and records the file, author, licence and page URL in
assets/photos/credits.json. Nothing is guessed: the licence comes from the
file's own metadata, not from the search result.
"""
import json, os, re, sys, time, urllib.parse, urllib.request

UA = "ChildTrackerApp/1.0 (https://github.com/mohmdq5654-cmd/Child-tracker)"
API = "https://commons.wikimedia.org/w/api.php?"
ALLOWED = ("cc0", "public domain", "cc by 2.0", "cc by 3.0", "cc by 4.0",
           "cc by-sa 2.0", "cc by-sa 3.0", "cc by-sa 4.0", "pd")
OUT_DIR = "assets/photos"
CREDITS = os.path.join(OUT_DIR, "credits.json")


def api(params):
    url = API + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as fh:
        return json.load(fh)


def clean_html(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    return re.sub(r"\s+", " ", s).strip()


def licence_ok(name):
    n = (name or "").lower().strip()
    return any(n == a or n.startswith(a) for a in ALLOWED)


def find(term, limit=10):
    r = api({"action": "query", "format": "json", "generator": "search",
             "gsrsearch": f"filetype:bitmap {term}", "gsrnamespace": 6,
             "gsrlimit": limit, "prop": "imageinfo",
             "iiprop": "url|extmetadata", "iiurlwidth": 640})
    pages = r.get("query", {}).get("pages", {})
    for page in pages.values():
        ii = (page.get("imageinfo") or [{}])[0]
        md = ii.get("extmetadata", {})
        lic = clean_html(md.get("LicenseShortName", {}).get("value", ""))
        if not licence_ok(lic):
            continue
        thumb = ii.get("thumburl") or ii.get("url")
        if not thumb:
            continue
        return {
            "title": page["title"],
            "licence": lic,
            "licence_url": clean_html(md.get("LicenseUrl", {}).get("value", "")),
            "author": clean_html(md.get("Artist", {}).get("value", "")) or "unknown",
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(page["title"].replace(" ", "_")),
            "thumb": thumb,
        }
    return None


def download(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as fh:
        data = fh.read()
    if len(data) < 4000:
        raise ValueError("too small")
    with open(path, "wb") as fh:
        fh.write(data)


def main(terms_path):
    terms = json.load(open(terms_path))
    os.makedirs(OUT_DIR, exist_ok=True)
    credits = json.load(open(CREDITS)) if os.path.exists(CREDITS) else {}
    found = {}
    for slug, term in terms.items():
        if slug in credits:
            found[slug] = credits[slug]
            continue
        try:
            hit = find(term)
        except Exception as exc:
            print(f"ERR  {slug}: {exc}")
            continue
        if not hit:
            print(f"MISS {slug} ({term})")
            continue
        path = os.path.join(OUT_DIR, f"{slug}.jpg")
        try:
            download(hit["thumb"], path)
        except Exception as exc:
            print(f"DL   {slug}: {exc}")
            continue
        hit["search_term"] = term
        hit["file"] = path
        credits[slug] = hit
        found[slug] = hit
        print(f"OK   {slug} <- {hit['title']} [{hit['licence']}]")
        time.sleep(0.2)
    json.dump(credits, open(CREDITS, "w"), indent=1, ensure_ascii=False)
    print(f"\n{len(credits)} photos on disk")


if __name__ == "__main__":
    main(sys.argv[1])
