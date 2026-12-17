#!/usr/bin/env python3
"""Generate UPDATE.md: what each recent release contains and what it is missing.

Reads releases from the GitHub API through the `gh` CLI (works locally and inside
GitHub Actions, where GH_TOKEN is set), then writes a Markdown file with:
  1. a release summary table,
  2. an asset matrix (rows = assets, columns = releases, check mark = present),
  3. a "missing" list per release, relative to the newest full release.

Usage:
  python tools/make_update_md.py                      # last 5 releases -> UPDATE.md
  python tools/make_update_md.py -n 8 -o out.md
  python tools/make_update_md.py --repo owner/name
"""
import argparse
import json
import re
import subprocess
import sys

DEFAULT_REPO = "mayankfct/log-collector-releases"
OK, NO = "✅", "➖"


def gh_json(path):
    out = subprocess.run(["gh", "api", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def classify(name):
    """Return (collector, platform) for an asset name."""
    if name == "SHA256SUMS":
        return "(checksums)", "-"
    if name.endswith("-win7.exe"):
        return name[: -len("-win7.exe")], "Windows 7 / 2008 R2"
    if name.endswith(".exe"):
        return name[: -len(".exe")], "Windows"
    m = re.match(r"^(.*?)-linux-(.+)$", name)
    if m:
        arch = m.group(2)
        label = {"x86_64": "Linux x86_64", "amd64": "Linux x86_64", "aarch64": "Linux ARM64",
                 "x86_64-legacy": "Linux x86_64 (legacy)"}.get(arch, "Linux " + arch)
        return m.group(1), label
    return name, "?"


def cell(present):
    return OK if present else NO


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=5, help="how many releases to show")
    ap.add_argument("-o", "--out", default="UPDATE.md")
    ap.add_argument("--repo", default=DEFAULT_REPO)
    a = ap.parse_args()

    rels = [r for r in gh_json(f"repos/{a.repo}/releases?per_page={max(a.n, 1) * 2}")
            if not r.get("draft")][: a.n]
    if not rels:
        sys.exit("no releases found")

    sets = {r["tag_name"]: {x["name"] for x in r["assets"]} for r in rels}
    tags = [r["tag_name"] for r in rels]
    union = sorted(set().union(*sets.values()))

    L = []
    L.append("# Release contents\n")
    L.append(f"Generated from `{a.repo}`. Last {len(rels)} releases, newest first. Do not edit by hand: "
             "this file is rewritten whenever a release is published or edited.\n")
    L.append("An updater takes the newest release that carries *its own* asset, so a release with few "
             "assets only updates those collectors. Hosts of the others stay on the last release that "
             "has their asset.\n")

    try:
        latest = gh_json(f"repos/{a.repo}/releases/latest")["tag_name"]
    except Exception:
        latest = None

    L.append("## Releases\n")
    L.append("| Release | Date | Title | Assets | Latest |")
    L.append("|---|---|---|---:|:---:|")
    for r in rels:
        t = r["tag_name"]
        title = (r.get("name") or "").replace(t, "").lstrip(": ").replace("|", "/") or "-"
        L.append(f"| [{t}]({r['html_url']}) | {r['published_at'][:10]} | {title} | "
                 f"{len(sets[t])} | {'**Latest**' if t == latest else ''} |")

    L.append("\n## Asset matrix\n")
    L.append(f"{OK} present, {NO} not in that release.\n")
    L.append("| Collector | Platform | " + " | ".join(tags) + " |")
    L.append("|---|---|" + "|".join([":---:"] * len(tags)) + "|")
    for name in sorted(union, key=lambda n: (classify(n)[0] == "(checksums)", classify(n)[0], classify(n)[1])):
        col, plat = classify(name)
        L.append(f"| {col} | {plat} | " + " | ".join(cell(name in sets[t]) for t in tags) + " |")

    L.append("\n## Missing from each release\n")
    L.append("Compared with every asset seen in the releases above. Long lists are shown as a count; "
             "the matrix has the names.\n")
    L.append("| Release | Missing Windows `.exe` | Missing Linux | Other |")
    L.append("|---|---|---|---|")
    for t in tags:
        # anything present in another shown release but not in this one
        miss = sorted(set(union) - sets[t])
        if len(sets[t] - {"SHA256SUMS"}) <= 4:
            L.append(f"| {t} | single-collector release: only the assets listed above are meant to be in it | | |")
            continue
        win = [m for m in miss if m.endswith(".exe")]
        lin = [m for m in miss if "-linux-" in m]
        oth = [m for m in miss if m not in win and m not in lin]
        fmt = lambda xs: "none" if not xs else (", ".join(f"`{x}`" for x in xs) if len(xs) <= 4
                                                else f"{len(xs)} assets")
        L.append(f"| {t} | {fmt(win)} | {fmt(lin)} | {fmt(oth)} |")

    text = "\n".join(L) + "\n"
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {a.out}: {len(rels)} releases, {len(union)} distinct assets")


if __name__ == "__main__":
    main()
