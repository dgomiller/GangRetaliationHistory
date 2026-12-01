"""Builds the Gang Retaliation History release package from Working/ (the source of truth).

  python -I build_release.py [--skip-checks]

1.3.0+ is a migration helper only: one CET init.lua that exports getHistoryLines() to Gang Retaliation.
No redscript, no archive.

1. Pre-flight (unless --skip-checks): Lua syntax check of init.lua (lupa). Aborts on failure.
2. Verifies the version string matches in init.lua and CHANGELOG.md.
3. Writes the in-game tree to  Distribution/GangRetaliationHistory/<version>/  and builds
   GangRetaliationHistory_v<version>.zip from only that tree.
   NEXUS_DESCRIPTION.txt is deliberately NOT shipped (publishing-only text).
Never touches the game folder.
"""
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MOD = HERE.parent                                   # Working/GangRetaliationHistory
ROOT = MOD.parent.parent                            # CYBERPUNK MODS
NAME = "GangRetaliationHistory"
VERSION = "1.3.0"

CET = Path("bin/x64/plugins/cyber_engine_tweaks/mods") / NAME
FILES = [  # (source relative to Working/<mod>, destination relative to the game root)
    (CET / "init.lua", CET / "init.lua"),
    (CET / "data/.keep", CET / "data/.keep"),
    (Path("README.md"), CET / "README.md"),
    (Path("LICENSE"), CET / "LICENSE"),
    (Path("CHANGELOG.md"), CET / "CHANGELOG.md"),
]
NOT_SHIPPED = ["NEXUS_DESCRIPTION.txt", "history.log", "tagger.lua", ".reds", ".archive"]


def fail(msg):
    sys.exit("BUILD FAILED: " + msg)


def run_checks():
    print("== pre-flight: Lua syntax check")
    try:
        import lupa
    except ImportError:
        fail("lupa not installed (pip install lupa) - or pass --skip-checks")
    lua = lupa.LuaRuntime()
    src = (MOD / CET / "init.lua").read_text(encoding="utf-8")
    err = lua.eval('function(s) local f, e = load(s); if f then return "" end; return e end')(src)
    if err:
        fail("init.lua does not parse: " + str(err))
    print("   init.lua parses")


def check_version():
    for rel, pattern in [(CET / "init.lua", rf'local VERSION = "{re.escape(VERSION)}"'),
                         (Path("CHANGELOG.md"), rf"## {re.escape(VERSION)}\b"),
                         (Path("README.md"), r"Gang Retaliation History")]:
        text = (MOD / rel).read_text(encoding="utf-8")
        if not re.search(pattern, text):
            fail(f"version/text check failed for {rel} (expected {pattern})")
    print(f"== version {VERSION} consistent")


def main():
    if "--skip-checks" not in sys.argv:
        run_checks()
    check_version()
    for src, _ in FILES:
        if not (MOD / src).is_file():
            fail(f"missing source file: {src}")

    out = ROOT / "Distribution" / NAME / VERSION
    stage = Path(tempfile.mkdtemp(prefix="grchron_release_"))          # system temp: no OneDrive locks
    for src, dst in FILES:
        target = stage / dst
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MOD / src, target)

    zip_path = stage / f"{NAME}_v{VERSION}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for src, dst in FILES:
            z.write(stage / dst, dst.as_posix())

    # publish into Distribution (copy file by file; never delete anything there)
    for src, dst in FILES:
        target = out / dst
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(stage / dst, target)
    shutil.copy2(zip_path, out / zip_path.name)

    with zipfile.ZipFile(out / zip_path.name) as z:
        names = z.namelist()
    for bad in NOT_SHIPPED:
        if any(n.endswith(bad) for n in names):
            fail(f"{bad} must not be inside the zip")
    print(f"\nOK: {out / zip_path.name}  ({(out / zip_path.name).stat().st_size} bytes)")
    for n in names:
        print("   ", n)


if __name__ == "__main__":
    main()
