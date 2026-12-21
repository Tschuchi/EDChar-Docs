"""Count the figures for the facts page (showcase/facts) from the live state.

Procedure (see CLAUDE.md, section "Zählung im Faktenblatt"):
1. Read the live commits of backend and frontend from the live server.
2. Fetch the Docs instance's own clones (folder name ends with "-Docs").
3. Check that each live commit is contained in origin/main; otherwise stop.
4. Export exactly that commit with `git archive` (no working copy, no local changes).
5. Count lines of code (pygount), endpoints (OpenAPI spec), translations, commits.

Usage:
    python tools/count_facts.py --out <empty folder> \
        --fe <EDCharGen-Docs> --be <EDCharGen-Backend-Docs> \
        --board <EDChar-Coordination-Docs> --testing <EDChar-Testing> \
        [--previous <earlier result.json>]

The testing repository is not fetched (no own clone); its origin/main is used as it
is and reported as such. Exit codes: 0 ok, 2 live commit not in origin/main,
3 wrong clone, 1 other error.
"""

import argparse
import collections
import io
import json
import os
import subprocess
import sys
import tarfile
import urllib.request

from pygount import SourceAnalysis
import pygount

LIVE_URL = "https://edchar.schuchi.eu"


def git(repo, *args, binary=False):
    out = subprocess.run(["git", "-C", repo, *args], capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode("utf-8").strip()


def live_commits(base):
    with urllib.request.urlopen(base + "/api/meta/get_build.php", timeout=20) as r:
        be = json.load(r)["data"]
    with urllib.request.urlopen(base + "/build.json", timeout=20) as r:
        fe = json.load(r)
    return {
        "be": be["commit"], "be_version": be["version"], "be_branch": be["branch"],
        "fe": fe["build"].split("\u00b7")[-1].strip(), "fe_build": fe["build"],
    }


def prepare(repo, commit, fetch, label):
    if fetch:
        if not os.path.basename(os.path.normpath(repo)).endswith("-Docs"):
            print(f"{label}: {repo} is not an own clone (suffix -Docs), no fetch allowed", file=sys.stderr)
            sys.exit(3)
        git(repo, "fetch", "--quiet", "origin")
    tip = git(repo, "rev-parse", "--short", "origin/main")
    commit = commit or tip
    full = git(repo, "rev-parse", commit)
    try:
        git(repo, "merge-base", "--is-ancestor", full, "origin/main")
    except subprocess.CalledProcessError:
        print(f"{label}: commit {commit} is not in origin/main (tip {tip}). Stop and ask Thore.", file=sys.stderr)
        sys.exit(2)
    return git(repo, "rev-parse", "--short", full), tip


def export(repo, commit, dest):
    data = git(repo, "archive", "--format=tar", commit, binary=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(dest, filter="data")


def walk(root):
    for dp, _, fn in os.walk(root):
        for f in fn:
            yield os.path.join(dp, f).replace("\\", "/")


def select(base):
    """Same selection rules as the count of 2026-12-19 (facts page, 'Not counted')."""
    j = lambda *p: "/".join((base,) + p)
    sel = collections.defaultdict(list)
    for p in walk(j("fe", "lib")):
        if "/l10n/generated/" in p or p.endswith(".g.dart") or not p.endswith(".dart"):
            continue
        sel["fe_app"].append(p)
    sel["fe_app"] += [p for p in (j("fe", "web", "index.html"), j("fe", "web", ".htaccess")) if os.path.exists(p)]
    sel["t_fe"] = [p for p in walk(j("fe", "test")) if p.endswith(".dart")]
    sel["gen"] = [p for p in walk(j("fe", "tool")) if p.endswith(".dart")]
    sel["ci"] = list(walk(j("fe", ".github"))) + list(walk(j("be", ".github")))
    be = j("be") + "/"
    for p in walk(j("be")):
        r = p[len(be):]
        if r.startswith((".github", "templates", "vendor")):
            continue
        if r.startswith("tests/"):
            if p.endswith(".py"):
                sel["t_be"].append(p)
            elif p.endswith(".php"):
                sel["t_be_php"].append(p)
        elif r.startswith("scripts/"):
            sel["scripts"].append(p)
        elif p.endswith(".php"):
            sel["be_php"].append(p)
        elif p.endswith(".py"):
            sel["be_py"].append(p)
    sel["t_te"] = [p for p in walk(j("te")) if p.endswith(".py") and "/evidence/" not in p]
    sel["board"] = [p for p in (j("bo", "board_server.py"), j("bo", "start_board.bat")) if os.path.exists(p)]
    return sel


GROUPS = {
    "application": ["fe_app", "be_php", "be_py"],
    "tests": ["t_fe", "t_be", "t_be_php", "t_te"],
    "tools": ["scripts", "ci", "board", "gen"],
}


def count_loc(base):
    res = {}
    for key, paths in select(base).items():
        x = {"files": 0, "code": 0, "comments": 0, "blank": 0}
        for p in paths:
            a = SourceAnalysis.from_file(p, key, encoding="utf-8")
            x["files"] += 1
            x["code"] += a.code_count + a.string_count
            x["comments"] += a.documentation_count
            x["blank"] += a.empty_count
        res[key] = x
    for g, keys in list(GROUPS.items()) + [("total", sum(GROUPS.values(), []))]:
        res[g] = {f: sum(res.get(k, {}).get(f, 0) for k in keys) for f in ("files", "code", "comments", "blank")}
    return res


def count_api(base):
    with open(os.path.join(base, "be", "openapi", "dist", "openapi.json"), encoding="utf-8") as f:
        spec = json.load(f)
    # "Documented endpoints" on the facts page: each method of a path once. CORS preflights
    # (method options) are not endpoints of their own and are reported separately.
    methods = {"get", "post", "put", "delete", "patch", "head"}
    paths = spec.get("paths", {})
    ops = sum(1 for item in paths.values() for m in item if m in methods)
    preflight = sum(1 for item in paths.values() if "options" in item)
    deprecated = sum(1 for _ in _deprecated(spec))
    return {"operations": ops, "paths": len(paths), "cors_preflights": preflight, "deprecated_fields": deprecated}


def _deprecated(node):
    if isinstance(node, dict):
        if node.get("deprecated") is True:
            yield node
        for v in node.values():
            yield from _deprecated(v)
    elif isinstance(node, list):
        for v in node:
            yield from _deprecated(v)


def count_arb(base):
    res = {}
    for p in walk(os.path.join(base, "fe", "lib")):
        if p.endswith(".arb"):
            with open(p, encoding="utf-8") as f:
                text = f.read()
            keys = [k for k in json.loads(text) if not k.startswith("@")]
            res[os.path.basename(p)] = {"keys": len(keys), "lines": text.count("\n") + (0 if text.endswith("\n") else 1)}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--fe", required=True)
    ap.add_argument("--be", required=True)
    ap.add_argument("--board", required=True)
    ap.add_argument("--testing", required=True)
    ap.add_argument("--live", default=LIVE_URL)
    ap.add_argument("--previous")
    a = ap.parse_args()

    if os.path.exists(a.out) and os.listdir(a.out):
        print(f"{a.out} is not empty", file=sys.stderr)
        sys.exit(1)
    os.makedirs(a.out, exist_ok=True)

    live = live_commits(a.live)
    snap = {}
    snap["be"] = prepare(a.be, live["be"], True, "backend")
    snap["fe"] = prepare(a.fe, live["fe"], True, "frontend")
    snap["bo"] = prepare(a.board, None, True, "board")
    snap["te"] = prepare(a.testing, None, False, "testing")
    for key, repo in (("be", a.be), ("fe", a.fe), ("bo", a.board), ("te", a.testing)):
        export(repo, snap[key][0], os.path.join(a.out, key))

    result = {
        "live": live,
        "snapshots": {k: {"commit": v[0], "origin_main": v[1]} for k, v in snap.items()},
        "testing_fetched": False,
        "pygount": pygount.__version__,
        "commits": {
            "frontend_develop": int(git(a.fe, "rev-list", "--count", "origin/develop")),
            "backend_develop": int(git(a.be, "rev-list", "--count", "origin/develop")),
            "board_main": int(git(a.board, "rev-list", "--count", "origin/main")),
            "testing_main": int(git(a.testing, "rev-list", "--count", "origin/main")),
        },
        "loc": count_loc(a.out),
        "api": count_api(a.out),
        "arb": count_arb(a.out),
    }

    with open(os.path.join(a.out, "result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    print(json.dumps({k: result[k] for k in ("live", "snapshots", "commits", "api", "arb")}, indent=2, ensure_ascii=False))
    print(f"{'area':<14}{'files':>7}{'code':>9}{'comments':>10}{'blank':>8}")
    for k, v in result["loc"].items():
        print(f"{k:<14}{v['files']:>7}{v['code']:>9}{v['comments']:>10}{v['blank']:>8}")

    if a.previous:
        with open(a.previous, encoding="utf-8") as f:
            prev = json.load(f)
        print("\nPlausibility: change against", a.previous)
        for k, v in result["loc"].items():
            p = prev.get("loc", {}).get(k)
            if p:
                print(f"  {k:<14} files {v['files'] - p['files']:+d}, code {v['code'] - p['code']:+d}")
        for k, v in result["api"].items():
            print(f"  api.{k:<10} {v - prev.get('api', {}).get(k, 0):+d}")
        print("  Check each change against the delivered tickets (NOTIZEN.md / GOLIVE_DOKU.md).")


if __name__ == "__main__":
    main()
