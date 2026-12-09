#!/usr/bin/env python3
"""Print the Basecamp and installed module/app versions of a profile, as YAML for a run record.

    python3 tools/versions.py <profile-dir> [--app <install-dir>]

<profile-dir> is Basecamp's data folder (the one holding modules/, plugins/ and logs/), or any folder
above it: a home folder or an XDG data folder (the script looks for Logos/LogosBasecamp under it, as
Linux, macOS and Windows lay it out). --app adds the modules and apps that come bundled with Basecamp,
read from its install folder (an unpacked AppImage, the .app bundle, the Windows install folder).

What it reads, all read-only (it never writes, and never starts Basecamp):
  * modules/<name>/manifest.json and plugins/<name>/manifest.json: name, version, type, root hash;
    the .lgpm-source next to each manifest: the URL the package was downloaded from;
  * the newest logs/basecamp*.log: the "LogosBasecamp version" line and the build commits Basecamp
    prints when it starts (the last Basecamp that ran on this profile), and the catalog it read;
  * the other logs: which versions opened this profile before (useful for an upgrade run).
Anything it can't find is printed as "not recorded", never guessed. Paths are printed relative to the
profile, so the output can go into a public run record as it is.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

LAYOUTS = [  # where Basecamp keeps its data folder, relative to a home or XDG data folder
    "",
    "Logos/LogosBasecamp",
    ".local/share/Logos/LogosBasecamp",
    "Library/Application Support/Logos/LogosBasecamp",
    "AppData/Roaming/Logos/LogosBasecamp",
    "data/Logos/LogosBasecamp",
]
VERSION_RE = re.compile(r"LogosBasecamp version (\S+)(?: \(([^)]*)\))?")
COMMIT_RE = re.compile(r"^\s+- (\S+) ([0-9a-f]{7,40})\s*$")
STAMP_RE = re.compile(r"^\[(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)")
CATALOG_RE = re.compile(r"catalog: (\S+) serves (\d+) packages")
NR = "not recorded"


def q(value):
    """A YAML scalar: JSON strings are valid double-quoted YAML."""
    if isinstance(value, int):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def find_profile(root):
    for rel in LAYOUTS:
        p = root / rel if rel else root
        if p.is_dir() and any((p / d).is_dir() for d in ("modules", "plugins", "logs")):
            return p
    return None


def read_manifest(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    entry = {"version": data.get("version") or NR, "type": data.get("type") or NR}
    if data.get("display_name"):
        entry["name"] = data["display_name"]
    root_hash = (data.get("hashes") or {}).get("root")
    if root_hash:
        entry["root_hash"] = root_hash
    src = path.parent / ".lgpm-source"
    if src.is_file():
        url = src.read_text(encoding="utf-8", errors="replace").strip()
        if url:
            entry["source"] = url
    return data.get("name") or path.parent.name, entry


def packages(folder):
    out = {}
    if folder.is_dir():
        for m in sorted(folder.glob("*/manifest.json")):
            got = read_manifest(m)
            if got:
                out[got[0]] = got[1]
    return out


def bundled(app_dir):
    """Manifests under any modules/ or plugins/ folder of the install folder, at most 6 levels down."""
    out = {"modules": {}, "apps": {}}
    for m in sorted(app_dir.rglob("manifest.json")):
        rel = m.relative_to(app_dir)
        if len(rel.parts) > 7 or len(rel.parts) < 3 or rel.parts[-3] not in ("modules", "plugins"):
            continue
        got = read_manifest(m)
        if got:
            out["modules" if rel.parts[-3] == "modules" else "apps"][got[0]] = got[1]
    return out


def read_log(path):
    info = {"log": path.name, "version": NR, "build": NR, "started": NR, "commits": {}, "catalog": None}
    last_stamp = None
    in_commits = False
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return info
    for line in lines:
        m = VERSION_RE.search(line)
        if m and info["version"] == NR:
            info["version"], info["build"] = m.group(1), m.group(2) or NR
            continue
        if line.startswith("Build commits:"):
            in_commits = True
            continue
        if in_commits:
            c = COMMIT_RE.match(line)
            if c:
                info["commits"][c.group(1)] = c.group(2)
                continue
            in_commits = False
        s = STAMP_RE.match(line)
        if s:
            last_stamp = s.group(1)
            if info["started"] == NR:
                info["started"] = last_stamp
        c = CATALOG_RE.search(line)
        if c and info["catalog"] is None:
            info["catalog"] = {"url": c.group(1), "packages": int(c.group(2)),
                               "logged_after": last_stamp or NR}
    return info


def emit_packages(key, pkgs, indent=""):
    if not pkgs:
        print(f"{indent}{key}: {{}}  # none installed")
        return
    print(f"{indent}{key}:")
    for name, e in pkgs.items():
        fields = ", ".join(f"{k}: {q(v)}" for k, v in e.items())
        print(f"{indent}  {name}: {{{fields}}}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("profile", type=Path, help="Basecamp's data folder, or a home or XDG data folder above it")
    ap.add_argument("--app", type=Path, help="Basecamp's install folder, to read its bundled modules and apps")
    args = ap.parse_args()

    profile = find_profile(args.profile)
    if profile is None:
        print(f"versions.py: no Basecamp data folder (modules/, plugins/ or logs/) found in or under "
              f"{args.profile}", file=sys.stderr)
        return 1

    # One entry per session: basecamp.log and a dated copy can hold the same one. Oldest first, by the
    # first timestamp inside each log (file times change when profiles are copied).
    sessions = {}
    for p in sorted((profile / "logs").glob("basecamp*.log")):
        i = read_log(p)
        key = (i["started"], i["version"])
        if key not in sessions or p.name == "basecamp.log":
            sessions[key] = i
    infos = sorted(sessions.values(), key=lambda i: (i["started"] == NR, i["started"]))
    newest = infos[-1] if infos else None
    now = datetime.datetime.now().astimezone().isoformat(timespec="minutes")

    print(f"# Read by tools/versions.py at {now} from the profile's installed manifests and its newest log.")
    print("# basecamp: the last Basecamp that ran on this profile (its log), not necessarily the one installed now.")
    print("basecamp:")
    if newest:
        print(f"  version: {q(newest['version'])}")
        print(f"  build: {q(newest['build'])}")
        print(f"  started: {q(newest['started'])}")
        print(f"  log: {q('logs/' + newest['log'])}")
        if newest["commits"]:
            print("  commits:")
            for repo, sha in newest["commits"].items():
                print(f"    {repo}: {q(sha)}")
        else:
            print(f"  commits: {q(NR)}")
    else:
        print(f"  version: {q(NR)}  # no logs/basecamp*.log in this profile")
    if len(infos) > 1:
        print("  opened_by:  # every log in the profile, oldest first: the versions that opened it")
        for i in infos:
            print(f"    - {{log: {q('logs/' + i['log'])}, version: {q(i['version'])}, started: {q(i['started'])}}}")

    emit_packages("modules", packages(profile / "modules"))
    emit_packages("apps", packages(profile / "plugins"))

    if args.app:
        if not args.app.is_dir():
            print(f"versions.py: --app {args.app} is not a folder", file=sys.stderr)
            return 1
        b = bundled(args.app)
        print("bundled:  # came with Basecamp, read from its install folder")
        emit_packages("modules", b["modules"], "  ")
        emit_packages("apps", b["apps"], "  ")
    else:
        print(f"bundled: {q(NR + ' (pass --app <install-dir> to read them)')}")

    cat = newest["catalog"] if newest else None
    if cat:
        print("catalog:  # the first catalog read logged in the newest log")
        print(f"  url: {q(cat['url'])}")
        print(f"  packages: {cat['packages']}")
        print(f"  logged_after: {q(cat['logged_after'])}  # time of the last timestamped log line before it")
    else:
        print(f"catalog: {q(NR)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
