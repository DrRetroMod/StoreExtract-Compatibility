#!/usr/bin/env python3
"""Sync the compatibility list with a StoreExtract checkout, then rebuild the
README tables and compatibility.json.

    python3 tools/build.py                       # sync from ../StoreExtract, render
    python3 tools/build.py --storeextract PATH   # sync from another checkout
    python3 tools/build.py --render-only         # just rebuild README / JSON

Each game lives in games/<id>.json. The sync step only writes the "code"
section and adds missing releases; test reports, notes and wishlist entries
(games with no module yet) are written by people and never overwritten.

Two kinds of game come from StoreExtract:
  * ROM collections (romextractor/collections/*.json): "module"
  * source port game data (storeextract/data/ports.json): "ports"
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = os.path.join(ROOT, "games")
DEFAULT_SRC = os.path.join(os.path.dirname(ROOT), "StoreExtract")
SKIP = {"bios"}

# Result a tester can give one release.
RESULTS = ("verified", "partial", "broken", "untested")

# The two things tracked for every game, kept apart on purpose.
# Code: what StoreExtract has for it. key -> (icon, label, meaning)
CODE = [
    ("module", "🧩", "Module", "StoreExtract has a module with a checklist of what should come out."),
    ("ports", "🎮", "Port data", "StoreExtract recognises the game's data files by hash and copies them out for source ports."),
    ("partial", "🧩", "Module (partial)", "Has a module, but some of its ROMs are known not to come out exactly."),
    ("generic", "🔎", "Generic scan", "No module. The general scanner may find the ROMs."),
    ("needs-work", "🛠️", "Needs work", "The ROMs are converted or packed in a way StoreExtract can't undo yet."),
    ("none", "❌", "None", "Nothing for it yet."),
    ("not-a-rom", "➖", "No ROMs inside", "The games are ports or rewrites, so there is nothing to extract."),
]
# Tested: what happened with a real copy.
TESTED = [
    ("verified", "✅", "Yes", "At least one release gave everything on its checklist."),
    ("partial", "🟡", "Partly", "A real copy was scanned and some of it came out."),
    ("broken", "⛔", "Fails", "A real copy was scanned and nothing came out."),
    ("untested", "⬜", "Not yet", "No one has reported a test."),
]
CODE_D = {k: (icon, label) for k, icon, label, _ in CODE}
TEST_D = {k: (icon, label) for k, icon, label, _ in TESTED}
# Module statuses StoreExtract uses -> the code column above.
MODULE_CODE = {"supported": "module", "untested": "module", "best-effort": "module"}


def load_games():
    out = {}
    for p in sorted(glob.glob(os.path.join(GAMES, "*.json"))):
        with open(p, encoding="utf-8") as f:
            g = json.load(f)
        out[g["id"]] = g
    return out


def save_game(g):
    with open(os.path.join(GAMES, g["id"] + ".json"), "w", encoding="utf-8") as f:
        json.dump(g, f, indent=2, ensure_ascii=False)
        f.write("\n")


# ------------------------------------------------------------------ sync ---
def _git(src, *args):
    try:
        return subprocess.run(["git", "-C", src] + list(args), capture_output=True,
                              text=True, check=True).stdout.strip()
    except Exception:
        return ""


def _since(src, path):
    """First StoreExtract release tag that contains this file."""
    rel = os.path.relpath(path, src)
    first = _git(src, "log", "--diff-filter=A", "--format=%H", "--", rel).splitlines()
    if not first:
        return None
    tags = _git(src, "tag", "--contains", first[-1], "--sort=version:refname").splitlines()
    return tags[0] if tags else "unreleased"


def _release_key(r):
    return (r.get("label", ""), tuple(r.get("ids", [])))


def _sync_game(games, gid, base, code, versions, src_version, expected_of):
    g = games.get(gid) or {"id": gid, "notes": ""}
    g.update(base)
    g["code"] = code
    rels = g.setdefault("releases", [])
    have = {_release_key(r): r for r in rels}
    for v in versions:
        key = (v.get("label", ""), tuple(v.get("ids", [])))
        r = have.get(key)
        if r is None:
            r = {"label": key[0], "ids": list(key[1]), "result": "untested", "reports": []}
            rels.append(r)
            have[key] = r
        # The module says the author tested this release and nobody has
        # written a report for it yet: record that once.
        if v.get("tested") and not r["reports"]:
            r["result"] = "verified"
            r["reports"].append({
                "date": datetime.date.today().isoformat(), "storeextract": src_version,
                "result": "verified", "tester": "module author",
                "notes": "Marked tested in the StoreExtract module."})
        r["expected_roms"], r["expected_bios"] = expected_of(v)
    save_game(g)
    return g


def sync(src):
    sys.path.insert(0, src)
    try:
        from romextractor import modules
    except ImportError:
        sys.exit("No StoreExtract checkout at %s (use --storeextract PATH)" % src)
    # Built-in modules only: the user's own folder isn't part of the release.
    # "bios" is a catalogue of boot ROMs, not a game, so it isn't listed.
    colls = [c for c in modules.load_collections(log=lambda *_: None) if c.builtin and c.id not in SKIP]
    version = _git(src, "describe", "--tags", "--abbrev=0") or "unreleased"
    games = load_games()
    seen = set()
    for c in colls:
        seen.add(c.id)
        versions = c.versions or ([] if (games.get(c.id) or {}).get("releases") else
                                  [{"label": c.platform or "Any release", "ids": []}])
        g = _sync_game(
            games, c.id, {"title": c.title, "group": c.group, "platform": c.platform},
            {"status": c.status, "module": os.path.basename(c.path), "since": _since(src, c.path), "needs": c.needs},
            versions, version,
            lambda v, c=c: (len(v.get("expected") or c.expected), len(v.get("bios") or c.bios)))
        if not c.versions:
            for r in g["releases"]:
                r["expected_roms"], r["expected_bios"] = len(c.expected), len(c.bios)
            save_game(g)
    # Source port game data: one game per title, one release per known version.
    table = os.path.join(src, "storeextract", "data", "ports.json")
    nports = 0
    if os.path.exists(table):
        with open(table, encoding="utf-8") as f:
            data = json.load(f)
        since = _since(src, table)
        by_game = {}
        for e in data["games"]:
            by_game.setdefault((e["family"], e["game"]), []).append(e)
        for (family, title), es in by_game.items():
            gid = "port-" + re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            seen.add(gid)
            nports += 1
            used = sorted({p for e in es for p in e.get("ports", [])})
            versions = [{"label": e["release"], "ids": []} for e in es]
            nfiles = {e["release"]: (1 if e.get("match") == "any" else len(e["files"])) for e in es}
            g = _sync_game(
                games, gid, {"title": title, "group": family, "platform": "Steam / GOG / Epic (source port data)"},
                {"status": "ports", "module": "ports.json", "since": since,
                 "needs": [], "works_with": used},
                versions, version, lambda v: (nfiles.get(v["label"], 0), 0))
    # A module that went away: keep the entry and its history, mark it unsupported.
    for gid, g in games.items():
        if gid not in seen and g.get("code", {}).get("module"):
            g["code"] = {"status": "none", "module": None, "since": None, "needs": [],
                         "removed_from": version}
            save_game(g)
    with open(os.path.join(GAMES, ".synced"), "w", encoding="utf-8") as f:
        f.write(version + "\n")
    print("Synced %d modules and %d port data titles from StoreExtract %s" % (len(colls), nports, version))


# ---------------------------------------------------------------- render ---
def code_status(g):
    st = g.get("code", {}).get("status", "none")
    return MODULE_CODE.get(st, st)


def tested_status(g):
    results = [r.get("result", "untested") for r in g.get("releases", [])]
    return next((k for k in ("verified", "partial", "broken") if k in results), "untested")


def last_report(r):
    return (r.get("reports") or [{}])[-1]


def tested_with(rep):
    """Reports from before the split were made with RomExtract; newer ones with StoreExtract."""
    if rep.get("storeextract"):
        return "StoreExtract " + rep["storeextract"].lstrip("v")
    if rep.get("romextract"):
        return "RomExtract " + rep["romextract"].lstrip("v")
    return ""


def _esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def _best(g):
    """The release the game's Tested status comes from."""
    ts = tested_status(g)
    return next((r for r in g.get("releases", []) if r.get("result") == ts and r.get("reports")), {})


def _tested_cell(g):
    if code_status(g) == "not-a-rom" and tested_status(g) == "untested":
        return "—"
    return "%s %s" % TEST_D[tested_status(g)]


def _releases_cell(g):
    """Tested releases by name, untested ones as a list of what's still wanted."""
    rels = g.get("releases", [])
    done = ["%s %s" % (TEST_D[r["result"]][0], _esc(r["label"])) for r in rels
            if r.get("result", "untested") != "untested"]
    todo = [_esc(r["label"]) for r in rels if r.get("result", "untested") == "untested"]
    if todo and done:
        done.append("⬜ " + " · ".join(todo))
    return "<br>".join(done) if done else ("⬜ " + " · ".join(todo) if todo else "—")


def _bar(n, total, width=20):
    full = round(width * n / total) if total else 0
    return "█" * full + "░" * (width - full)


def _pct(n, total):
    return round(100 * n / total) if total else 0


def render():
    games = load_games()
    for g in games.values():
        if code_status(g) not in CODE_D:
            sys.exit("%s: unknown code status %r" % (g["id"], g["code"]["status"]))
        for r in g.get("releases", []):
            if r.get("result", "untested") not in RESULTS:
                sys.exit("%s / %s: unknown result %r" % (g["id"], r.get("label"), r.get("result")))
            if r.get("reports") and last_report(r)["result"] != r["result"]:
                sys.exit("%s / %s: result doesn't match its last report" % (g["id"], r["label"]))
    torder = [k for k, *_ in TESTED]
    rows = sorted(games.values(), key=lambda g: (torder.index(tested_status(g)), g["title"].lower()))
    mods = [g for g in rows if code_status(g) in ("module", "partial")]
    prts = [g for g in rows if code_status(g) == "ports"]
    rest = sorted((g for g in rows if g not in mods and g not in prts and code_status(g) != "not-a-rom"),
                  key=lambda g: (g.get("platform", ""), g["title"].lower()))
    norom = sorted((g for g in rows if code_status(g) == "not-a-rom"), key=lambda g: g["title"].lower())
    trackable = mods + prts + rest
    ccount = {k: sum(code_status(g) == k for g in rows) for k, *_ in CODE}
    tcount = {k: sum(tested_status(g) == k for g in trackable) for k in torder}
    rels = [r for g in mods + prts for r in g.get("releases", [])]
    rtested = sum(r.get("result", "untested") != "untested" for r in rels)
    version = ""
    meta_path = os.path.join(ROOT, "games", ".synced")
    if os.path.exists(meta_path):
        with open(meta_path, encoding="utf-8") as f:
            version = f.read().strip()

    # compatibility.json: one flat file the app (or anyone) can fetch.
    flat = [{"id": g["id"], "title": g["title"], "group": g.get("group"), "platform": g.get("platform"),
             "code": code_status(g), "module_status": g.get("code", {}).get("status", "none"),
             "tested": tested_status(g), "since": g.get("code", {}).get("since"),
             "releases": [{"label": r["label"], "ids": r.get("ids", []), "result": r.get("result"),
                           "found": last_report(r).get("found"),
                           "last_tested": tested_with(last_report(r)) or None}
                          for r in g.get("releases", [])]} for g in rows]
    with open(os.path.join(ROOT, "compatibility.json"), "w", encoding="utf-8") as f:
        json.dump({"storeextract": version, "counts": {"games": len(rows), "code": ccount, "tested": tcount},
                   "games": flat}, f, indent=2, ensure_ascii=False)
        f.write("\n")

    with open(os.path.join(ROOT, "docs", "README.head.md"), encoding="utf-8") as f:
        head = f.read()
    marker = "<!-- progress -->"
    ok, part = tcount["verified"], tcount["partial"]
    prog = ["## Progress", "",
            "Up to date with **StoreExtract %s**. Tracking **%d games**." % (version.lstrip("v"), len(rows)), "",
            "| | | | |", "|---|---|---:|---:|",
            "| **Has a module or port data** | `%s` | %d of %d | %d%% |" % (
                _bar(len(mods) + len(prts), len(trackable)), len(mods) + len(prts), len(trackable),
                _pct(len(mods) + len(prts), len(trackable))),
            "| **Tested on a real copy** | `%s` | %d of %d | %d%% |" % ((lambda n: (
                _bar(n, len(mods) + len(prts)), n, len(mods) + len(prts), _pct(n, len(mods) + len(prts))))(
                    sum(tested_status(g) != "untested" for g in mods + prts))),
            "| **Releases tested** (regions and revisions) | `%s` | %d of %d | %d%% |" % (
                _bar(rtested, len(rels)), rtested, len(rels), _pct(rtested, len(rels))), ""]
    if marker not in head:
        sys.exit("docs/README.head.md needs a %s line" % marker)
    out = [head.replace(marker, "\n".join(prog)).rstrip(), ""]

    out += ["## Games with a module", "",
            "| Game | Platform | Tested | ROMs found | Tested with | Releases | Module since |",
            "|---|---|---|---|---|---|---|"]
    for g in mods:
        rep = last_report(_best(g))
        name = "[%s](games/%s.json)" % (_esc(g["title"]), g["id"])
        out.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            name, _esc(g.get("platform")), _tested_cell(g), _esc(rep.get("found")) or "—",
            _esc(tested_with(rep)) or "—", _releases_cell(g),
            (g["code"].get("since") or "—").lstrip("v")))
    out += ["", "## Source port game data", "",
            "The original data files that source ports need (IWADs, GRPs, PAKs...), found in your installs by hash and copied out by StoreExtract. "
            "**Files found** counts the files StoreExtract recognised in the tested release.", "",
            "| Game | Works with | Tested | Files found | Tested with | Releases | Since |",
            "|---|---|---|---|---|---|---|"]
    for g in prts:
        rep = last_report(_best(g))
        out.append("| [%s](games/%s.json) | %s | %s | %s | %s | %s | %s |" % (
            _esc(g["title"]), g["id"], _esc(", ".join(g.get("code", {}).get("works_with", [])[:4])),
            _tested_cell(g), _esc(rep.get("found")) or "—", _esc(tested_with(rep)) or "—", _releases_cell(g),
            (g["code"].get("since") or "—").lstrip("v")))
    out += ["", "## Games without a module", "",
            "The general scanner may still find ROMs in the 🔎 ones. A test report on any of these is especially useful.", "",
            "| Game | Platform | Code | Tested | Notes |", "|---|---|---|---|---|"]
    for g in rest:
        out.append("| [%s](games/%s.json) | %s | %s %s | %s | %s |" % (
            (_esc(g["title"]), g["id"], _esc(g.get("platform"))) + CODE_D[code_status(g)] +
            (_tested_cell(g), _esc(g.get("notes")))))
    out += ["", "## No ROMs inside", "",
            "Listed so nobody has to check them again.", "",
            "| Game | Platform | Why |", "|---|---|---|"]
    for g in norom:
        out.append("| [%s](games/%s.json) | %s | %s |" % (
            _esc(g["title"]), g["id"], _esc(g.get("platform")), _esc(g.get("notes"))))
    out += ["", "_Generated by `tools/build.py`. Edit the files in `games/`, not these tables._", ""]
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("Rendered %d games. Code: %s. Tested: %s" % (len(rows), ccount, tcount))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--storeextract", default=DEFAULT_SRC, help="path to a StoreExtract checkout")
    ap.add_argument("--render-only", action="store_true")
    a = ap.parse_args()
    os.makedirs(GAMES, exist_ok=True)
    if not a.render_only:
        sync(os.path.abspath(os.path.expanduser(a.storeextract)))
    render()


if __name__ == "__main__":
    main()
