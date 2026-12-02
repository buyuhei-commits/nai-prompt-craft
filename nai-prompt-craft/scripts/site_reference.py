import argparse
import concurrent.futures
import hashlib
import io
import json
import re
import sys
import urllib.parse
import urllib.request
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


SITE = "https://novelai.quicktagcloud.com"
ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "assets" / "site-reference.zip"
OFFICIAL_PAGES = (
    "models", "tags", "strengthening-weakening", "multiplecharacters",
    "textrendering", "qualitytags", "undesiredcontent", "stepsguidance", "sampling",
)


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=45) as response:
        return response.read()


def decode(payload):
    return json.loads(payload.decode("utf-8-sig"))


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def emit(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


def snapshot_bytes(path=ARCHIVE):
    if path.is_file():
        return path.read_bytes()
    index_path = path.with_suffix(".parts.json")
    index = decode(index_path.read_bytes())
    if not isinstance(index, dict) or index.get("format") != 1:
        raise ValueError("Unsupported snapshot parts format")
    parts = index.get("parts")
    if not isinstance(parts, list) or not parts:
        raise ValueError("Snapshot parts list is empty or invalid")
    payload = bytearray()
    for position, part in enumerate(parts, 1):
        expected_name = f"{path.name}.part{position:03d}"
        if not isinstance(part, dict) or part.get("name") != expected_name:
            raise ValueError(f"Unexpected snapshot part: {expected_name}")
        chunk = (path.parent / expected_name).read_bytes()
        if len(chunk) != part.get("bytes") or digest(chunk) != part.get("sha256"):
            raise ValueError(f"Snapshot part checksum mismatch: {expected_name}")
        payload.extend(chunk)
    if len(payload) != index.get("bytes") or digest(payload) != index.get("sha256"):
        raise ValueError("Snapshot parts do not match the original archive")
    return bytes(payload)


def open_archive(path=ARCHIVE):
    if path.is_file():
        return zipfile.ZipFile(path)
    return zipfile.ZipFile(io.BytesIO(snapshot_bytes(path)))


def archive_size(path=ARCHIVE):
    if path.is_file():
        return path.stat().st_size
    return decode(path.with_suffix(".parts.json").read_bytes())["bytes"]


def refresh():
    config = decode(fetch("/".join((SITE, "data-source.json"))))
    pointer = decode(fetch(f"{config['baseUrl'].rstrip('/')}/{config['pointer']}"))
    release = pointer["release"]
    if not re.fullmatch(r"r-[0-9a-f]{20}", release):
        raise ValueError("Unexpected release identifier")
    base = f"{config['baseUrl'].rstrip('/')}/releases/{release}"
    manifest_bytes = fetch(f"{base}/manifest.json")
    manifest = decode(manifest_bytes)
    if manifest["release"] != release or manifest["contentHash"] != pointer["contentHash"]:
        raise ValueError("Release pointer and manifest disagree")
    records = {}
    coverage = {"fetched_at": datetime.now(timezone.utc).isoformat(), "site": SITE,
                "release": release, "published_at": pointer.get("publishedAt"),
                "resources": [], "failures": []}

    def load_release(item):
        name, expected = item
        if name.startswith("/") or ".." in name.split("/") or "\\" in name:
            raise ValueError(f"Unexpected resource path: {name}")
        url = f"{base}/{name}"
        payload = fetch(url)
        if len(payload) != expected["size"] or digest(payload) != expected["sha256"]:
            raise ValueError(f"Manifest verification failed: {name}")
        decode(payload)
        return name, url, payload

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for name, url, payload in pool.map(load_release, manifest["files"].items()):
            archive_name = f"release/{name}"
            records[archive_name] = payload
            coverage["resources"].append({"path": archive_name, "url": url,
                                          "sha256": digest(payload), "bytes": len(payload),
                                          "verification": "release-manifest"})

    catalog = decode(records["release/codexes.json"])
    extras = [("pages/index.html", f"{SITE}/"),
              ("pages/strings.html", f"{SITE}/strings.html"),
              ("community.json", f"{SITE}/api/community")]
    extras.extend((f"official/{page}.html", f"https://docs.novelai.net/en/image/{page}/")
                  for page in OFFICIAL_PAGES)
    extras.extend((f"external/{book['id']}.json", book["dataUrl"])
                  for book in catalog if book.get("dataUrl"))
    for name, url in extras:
        try:
            payload = fetch(url)
            if name.endswith(".json"):
                decode(payload)
            records[name] = payload
            coverage["resources"].append({"path": name, "url": url,
                                          "sha256": digest(payload), "bytes": len(payload),
                                          "verification": "download-hash"})
        except (OSError, ValueError) as error:
            coverage["failures"].append({"path": name, "url": url, "error": str(error)})

    records["manifest.json"] = manifest_bytes
    records["coverage.json"] = json.dumps(coverage, ensure_ascii=False, indent=2).encode("utf-8")
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    temporary = ARCHIVE.with_suffix(".pending.zip")
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, payload in sorted(records.items()):
            archive.writestr(name, payload)
    audit_archive(temporary)
    temporary.replace(ARCHIVE)
    summary()


def read_json(archive, name):
    return decode(archive.read(name))


def books(archive):
    for meta in read_json(archive, "release/codexes.json"):
        external = f"external/{meta['id']}.json"
        source = external if meta.get("dataUrl") and external in archive.namelist() else f"release/{meta['id']}.json"
        yield meta, read_json(archive, source), source


def all_records(archive):
    for meta, book, source in books(archive):
        for entry in book.get("entries", []):
            yield {"kind": "entry", "book": meta["id"], "book_title": meta["title"],
                   "version": meta.get("version"), "source": source,
                   "url": f"{SITE}/?c={urllib.parse.quote(meta['id'])}&entry={urllib.parse.quote(str(entry['id']))}",
                   "entry": entry}
    tutorials = read_json(archive, "release/tutorials.json")
    for tutorial in tutorials.get("tutorials", []):
        source = f"release/tutorials/{tutorial['id']}.json"
        for slide in read_json(archive, source).get("slides", []):
            yield {"kind": "tutorial", "book": tutorial["id"], "source": source,
                   "entry": {**slide, "id": f"{tutorial['id']}:{slide['no']}"}}
    for table in tutorials.get("tables", []):
        source = "release/" + table["data"]
        for sheet in read_json(archive, source).get("sheets", []):
            for position, row in enumerate(sheet.get("rows", []), 1):
                yield {"kind": "tutorial", "book": table["id"], "source": source,
                       "entry": {**row, "id": f"{sheet['id']}:{position}", "title": sheet["title"],
                                 "headers": sheet.get("headers", [])}}
    if "community.json" in archive.namelist():
        for entry in read_json(archive, "community.json").get("entries", []):
            yield {"kind": "community", "book": "community", "source": "community.json",
                   "url": f"{SITE}/strings.html?entry={urllib.parse.quote(str(entry['id']))}", "entry": entry}


def normalize(value):
    return str(value).casefold().replace("_", " ")


def search(args):
    terms = normalize(args.query or "").split()
    matches = []
    with open_archive() as archive:
        for record in all_records(archive):
            entry = record["entry"]
            if args.book and record["book"] not in args.book:
                continue
            if args.kind and record["kind"] != args.kind:
                continue
            if args.id and str(entry.get("id")) != args.id:
                continue
            content = normalize(json.dumps(entry, ensure_ascii=False))
            if not all(term in content for term in terms):
                continue
            title = normalize(entry.get("title", ""))
            tags = normalize(entry.get("tags", entry.get("prompt", "")))
            score = sum(6 * (term in title) + 3 * (term in tags) for term in terms)
            phrase = " ".join(terms)
            if phrase and phrase in (title, tags):
                score += 20
            score += 2 if "nai5" in record["book"] else 0
            matches.append((score, record))
    matches.sort(key=lambda item: item[0], reverse=True)
    selected = []
    for score, record in matches[:args.limit]:
        if args.full or args.id:
            selected.append(record)
        else:
            entry = record["entry"]
            selected.append({key: value for key, value in record.items() if key != "entry"} | {
                "id": entry.get("id"), "title": entry.get("title", entry.get("navTitle")),
                "path": entry.get("path", entry.get("category")),
                "preview": str(entry.get("tags") or entry.get("prompt") or entry.get("cells") or entry.get("note") or "")[:450]})
    emit({"matched": len(matches), "shown": len(selected), "results": selected})


def audit_archive(path):
    with open_archive(path) as archive:
        if archive.testzip() is not None:
            raise ValueError("Corrupt archive")
        coverage = read_json(archive, "coverage.json")
        manifest = read_json(archive, "manifest.json")
        for name, expected in manifest["files"].items():
            payload = archive.read(f"release/{name}")
            if digest(payload) != expected["sha256"] or len(payload) != expected["size"]:
                raise ValueError(f"Release checksum mismatch: {name}")
        for resource in coverage["resources"]:
            if digest(archive.read(resource["path"])) != resource["sha256"]:
                raise ValueError(f"Download checksum mismatch: {resource['path']}")
        for meta, book, source in books(archive):
            entries = book.get("entries", [])
            identifiers = [entry["id"] for entry in entries]
            if len(identifiers) != len(set(identifiers)):
                raise ValueError(f"Duplicate entry identifiers: {meta['id']}")
            if "entryCount" in book and book["entryCount"] != len(entries):
                raise ValueError(f"Entry count mismatch: {source}")
        tutorials = read_json(archive, "release/tutorials.json")
        for tutorial in tutorials.get("tutorials", []):
            data = read_json(archive, f"release/tutorials/{tutorial['id']}.json")
            if len(data["slides"]) != tutorial["slideCount"]:
                raise ValueError(f"Missing tutorial slides: {tutorial['id']}")
        for table in tutorials.get("tables", []):
            data = read_json(archive, "release/" + table["data"])
            count = sum(row.get("type") == "row" for sheet in data["sheets"] for row in sheet["rows"])
            if len(data["sheets"]) != table["sheetCount"] or count != table["rowCount"]:
                raise ValueError(f"Table coverage mismatch: {table['id']}")
        return {"valid": True, "release_files": len(manifest["files"]),
                "downloaded_resources": len(coverage["resources"]), "failures": coverage["failures"]}


def summary():
    with open_archive() as archive:
        coverage = read_json(archive, "coverage.json")
        inventory = []
        for meta, book, source in books(archive):
            inventory.append({"id": meta["id"], "title": meta["title"],
                              "version": meta.get("version"), "entries": len(book.get("entries", [])),
                              "source": source, "categories": book.get("tree", [])})
        community = read_json(archive, "community.json") if "community.json" in archive.namelist() else {}
        for book in inventory:
            book["categories"] = [{"name": node["name"], "count": node.get("count")}
                                  for node in book["categories"]]
        emit({"release": coverage["release"], "fetched_at": coverage["fetched_at"],
              "archive_bytes": archive_size(), "books": inventory,
              "entries": sum(book["entries"] for book in inventory),
              "community_entries": len(community.get("entries", [])),
              "tutorials": read_json(archive, "release/tutorials.json"),
              "failures": coverage["failures"]})


def stats():
    with open_archive() as archive:
        data = read_json(archive, "release/nai5_community_pack.json")
    fields = {"steps": r"Steps:\s*([\d.]+)", "sampler": r"Sampler:\s*([^,\n]+)",
              "cfg": r"CFG scale:\s*([\d.]+)", "schedule": r"Noise schedule:\s*([^,\n]+)"}
    result = {}
    for field, pattern in fields.items():
        values = []
        for entry in data["entries"]:
            match = re.search(pattern, entry.get("note", ""))
            if match:
                values.append(match.group(1).strip())
        result[field] = {"matched_entries": len(values), "missing_entries": len(data["entries"]) - len(values),
                         "top_values": Counter(values).most_common(10)}
    emit({"book": data["id"], "version": data.get("version"), "total_entries": len(data["entries"]),
          "method": "First matching parameter in each entry note; not each image, not a model benchmark.",
          "fields": result})


def main():
    parser = argparse.ArgumentParser(description="Read-only website snapshot and offline NovelAI reference search.")
    parser.add_argument("command", choices=("refresh", "audit", "summary", "search", "document", "stats"))
    parser.add_argument("query", nargs="?")
    parser.add_argument("--book", action="append")
    parser.add_argument("--kind", choices=("entry", "tutorial", "community"))
    parser.add_argument("--id")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    if args.command == "refresh":
        refresh()
    elif args.command == "audit":
        emit(audit_archive(ARCHIVE))
    elif args.command == "summary":
        summary()
    elif args.command == "stats":
        stats()
    elif args.command == "document":
        if not args.query:
            parser.error("document requires an archive resource path")
        with open_archive() as archive:
            payload = archive.read(args.query)
            if args.query.endswith(".json"):
                emit(decode(payload))
            else:
                print(payload.decode("utf-8-sig"))
    else:
        if not args.query and not args.id and not args.book and not args.kind:
            parser.error("search requires a query or a filter")
        search(args)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        print(f"site_reference: {error}", file=sys.stderr)
        sys.exit(1)
