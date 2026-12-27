#!/usr/bin/env python3
"""K2 Custom Filament Brands - optional auto-repair (runs ON THE PRINTER from cron).

Why: whenever Creality publishes a new official material list (seen every
1-5 days), the printer downloads it and overwrites material_database.json and
material_option.json. The custom brands this tool added disappear from the
screen. This script notices that and adds the same entries back.
Since December 2026 the printer may instead delete material_option.json and only
write it again when the material screen is opened; the file is then rebuilt
from the database (same content as the printer's own).

It is turned on with `Enable-K2AutoRepair.cmd` and off with
`Disable-K2AutoRepair.cmd` (or by uninstalling the brands). It only re-adds
what the tool installed before (the ids in the marker file); if nothing was
installed, it does nothing.

Safety rules:
  - waits until the list files are at least SETTLE seconds old (the printer
    may still be writing them)
  - only works while the printer is idle (Moonraker print_stats)
  - builds the new files with printer_material_install.py into its own temp
    folder and checks them fully before copying them in
  - stops if the live files changed while it was working
  - keeps the last KEEP_BACKUPS backups of the files it replaced
  - if one official list cannot be repaired (for example Creality removed a
    Generic entry the custom entries are copied from), it writes FAILED in the
    log once and leaves that list alone until the list changes again

    python3 k2cfb_autorepair.py           normal run (cron, every 10 minutes)
    python3 k2cfb_autorepair.py --check   show status, change nothing
    python3 k2cfb_autorepair.py --dry     build and check new files, do not copy them in
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request

try:
    import fcntl
except ImportError:  # not on the printer (offline tests on a PC)
    fcntl = None

DIR = "/mnt/UDISK/k2-custom-filament-brands"
BOX = "/mnt/UDISK/creality/userdata/box"
MARKER_NAME = "k2_custom_filament_brands.json"
STATE_URL = "http://127.0.0.1:7125/printer/objects/query?print_stats"
IDLE_STATES = ("standby", "complete", "cancelled", "error")
KEEP_BACKUPS = 3


class Paths:
    def __init__(self, a):
        self.dir = a.dir
        self.box = a.box
        self.db = os.path.join(a.box, "material_database.json")
        self.opt = os.path.join(a.box, "material_option.json")
        self.marker = os.path.join(a.box, MARKER_NAME)
        self.saved_marker = os.path.join(a.dir, "last_marker.json")
        self.spec = os.path.join(a.dir, "custom_spec.json")
        self.installer = os.path.join(a.dir, "printer_material_install.py")
        self.log = os.path.join(a.dir, "autorepair.log")
        self.failed = os.path.join(a.dir, "failed_md5")
        self.backups = os.path.join(a.dir, "backup")
        self.work = os.path.join(a.tmp, "k2cfb_autorepair")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def md5(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def split_names(value):
    return [n for n in str(value).split("\n") if n != ""]


def log(p, msg):
    line = time.strftime("%Y-%m-%d %H:%M:%S ") + msg
    print(line)
    try:
        if os.path.exists(p.log) and os.path.getsize(p.log) > 100000:
            with open(p.log, encoding="utf-8", errors="replace") as f:
                tail = f.readlines()[-300:]
            with open(p.log, "w", encoding="utf-8") as f:
                f.writelines(tail)
        with open(p.log, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass


def wanted(p):
    """What the tool installed last time: the marker next to the list, or our saved copy."""
    for path in (p.marker, p.saved_marker):
        try:
            m = load(path)
        except (OSError, ValueError):
            continue
        if m.get("tool") == "k2-custom-filament-brands":
            return m
    return {"ids": [], "options": {}}


def missing(db, opt, marker):
    have = {x.get("base", {}).get("id") for x in db["result"]["list"]}
    miss_ids = [i for i in marker.get("ids", []) if i not in have]
    miss_names = []
    for brand, types in marker.get("options", {}).items():
        for mtype, names in types.items():
            present = set(split_names(opt.get(brand, {}).get(mtype, "")))
            miss_names += [n for n in names if n not in present]
    return miss_ids, miss_names


def option_from_db(db):
    """Same as printer_material_install.option_from_db: brand -> type -> names, in list order."""
    out = {}
    for x in db["result"]["list"]:
        b = x.get("base", {})
        names = out.setdefault(b.get("brand"), {}).setdefault(b.get("meterialType"), [])
        if b.get("name") not in names:
            names.append(b.get("name"))
    return {br: {t: "\n".join(n) for t, n in ts.items()} for br, ts in out.items()}


def printer_state(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.load(r)["result"]["status"]["print_stats"]["state"]


def build(p, want, old_len):
    os.makedirs(p.work, exist_ok=True)
    cmd = [sys.executable, p.installer, "--spec", p.spec, "--db", p.db, "--opt", p.opt,
           "--marker", p.marker, "--out-dir", p.work]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       universal_newlines=True, timeout=300)
    out = r.stdout.strip()
    if r.returncode != 0 or "RESULT entries=" not in out:
        raise RuntimeError("installer failed (exit %d): %s" % (r.returncode, out[-400:]))
    new = {
        "db": os.path.join(p.work, "new_material_database.json"),
        "opt": os.path.join(p.work, "new_material_option.json"),
        "marker": os.path.join(p.work, "new_" + MARKER_NAME),
    }
    ndb, nopt, nmarker = load(new["db"]), load(new["opt"]), load(new["marker"])
    lost = sorted(set(want.get("ids", [])) - set(nmarker.get("ids", [])))
    if lost:
        skips = [l for l in out.splitlines() if l.startswith("SKIP")]
        raise RuntimeError("could not re-add ids %s: %s" % (lost, " | ".join(skips)[:400]))
    mi, mn = missing(ndb, nopt, want)
    if mi or mn:
        raise RuntimeError("new files still miss ids=%s names=%s" % (mi, mn[:5]))
    lst = ndb["result"]["list"]
    if ndb["result"]["count"] != len(lst):
        raise RuntimeError("count %s does not match list length %d" % (ndb["result"]["count"], len(lst)))
    if len(lst) < old_len:
        raise RuntimeError("new list is shorter than the live list (%d < %d)" % (len(lst), old_len))
    return new, len(lst), out.splitlines()[-1]


def backup(p):
    os.makedirs(p.backups, exist_ok=True)
    d = os.path.join(p.backups, time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(d, exist_ok=True)
    for f in (p.db, p.opt, p.marker):
        if os.path.exists(f):
            shutil.copy2(f, d)
    for old in sorted(os.listdir(p.backups))[:-KEEP_BACKUPS]:
        shutil.rmtree(os.path.join(p.backups, old), ignore_errors=True)
    return d


def live_md5(p):
    return md5(p.db) + ":" + (md5(p.opt) if os.path.exists(p.opt) else "no-option-file")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="show status, change nothing")
    ap.add_argument("--dry", action="store_true", help="build and check new files, do not copy them in")
    ap.add_argument("--dir", default=DIR)
    ap.add_argument("--box", default=BOX)
    ap.add_argument("--tmp", default="/tmp")
    ap.add_argument("--state-url", default=STATE_URL)
    ap.add_argument("--settle", type=int, default=120, help="seconds the list files must be unchanged")
    a = ap.parse_args()
    p = Paths(a)

    if fcntl:
        lock = open(os.path.join(a.tmp, "k2cfb_autorepair.lock"), "w")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return 0

    want = wanted(p)
    opt_missing = not os.path.exists(p.opt)
    try:
        db = load(p.db)
        # The printer may delete the option file after a list update and only write it again when the
        # material screen is opened. The installer rebuilds it from the database in that case.
        opt = option_from_db(db) if opt_missing else load(p.opt)
    except (OSError, ValueError) as e:
        log(p, "material list unreadable right now (%s); retry later" % e)
        return 0
    version = db.get("result", {}).get("version")
    old_len = len(db["result"]["list"])
    mi, mn = missing(db, opt, want)

    if a.check:
        try:
            state = printer_state(a.state_url)
        except Exception as e:
            state = "unknown (%s)" % e
        print("list version %s | entries %d | tool entries wanted %d | missing ids %d | missing names %d | printer %s%s"
              % (version, old_len, len(want.get("ids", [])), len(mi), len(mn), state,
                 " | option file missing (will be rebuilt from the database)" if opt_missing else ""))
        return 0
    if a.dry:
        _, n, res = build(p, want, old_len)
        print("dry run OK: new list would have %d entries | %s" % (n, res))
        return 0

    if not want.get("ids") or (not mi and not mn):
        return 0
    age = time.time() - max([os.path.getmtime(p.db)] + ([] if opt_missing else [os.path.getmtime(p.opt)]))
    if age < a.settle:
        log(p, "custom entries missing, list files only %ds old; waiting" % age)
        return 0
    before = live_md5(p)
    try:
        if open(p.failed).read().strip() == before:
            return 0
    except OSError:
        pass
    try:
        state = printer_state(a.state_url)
    except Exception as e:
        log(p, "printer state unknown (%s); retry later" % e)
        return 0
    if state not in IDLE_STATES:
        log(p, "custom entries missing but printer is %s; retry later" % state)
        return 0

    log(p, "custom entries missing (ids %d, names %d) after list version %s (%d entries)%s; repairing"
        % (len(mi), len(mn), version, old_len,
           ", option file missing (rebuilt from the database)" if opt_missing else ""))
    try:
        new, n, res = build(p, want, old_len)
    except Exception as e:
        log(p, "FAILED: %s -- this list version is left alone; run the installer on the PC to see why" % e)
        with open(p.failed, "w") as f:
            f.write(before)
        return 1
    if live_md5(p) != before:
        log(p, "list files changed while working; retry next run")
        return 0
    bdir = backup(p)
    shutil.copyfile(new["db"], p.db)
    shutil.copyfile(new["opt"], p.opt)
    shutil.copyfile(new["marker"], p.marker)
    shutil.copyfile(new["marker"], p.saved_marker)
    if hasattr(os, "sync"):
        os.sync()
    if md5(p.db) != md5(new["db"]) or md5(p.opt) != md5(new["opt"]):
        log(p, "FAILED: copy check mismatch (backup in %s)" % bdir)
        return 1
    log(p, "repaired: %d entries | %s | backup %s" % (n, res, bdir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
