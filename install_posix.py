"""Install WhiteSur into an existing Firefox profile on Linux or macOS."""

import argparse
import configparser
from pathlib import Path
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MARKER = ".whitesur-monterey-adaptive-windows"
BEGIN = "// BEGIN WhiteSur Monterey Adaptive Windows"
END = "// END WhiteSur Monterey Adaptive Windows"


def loader_files(firefox, platform):
    if platform == "darwin":
        if not (firefox / "Contents/MacOS/firefox").is_file():
            raise ValueError("Pass the path to Firefox.app as --firefox.")
        firefox = firefox / "Contents/Resources"
    elif not (firefox / "firefox").is_file():
        raise ValueError("Pass the Firefox installation directory as --firefox.")
    ini = configparser.ConfigParser(interpolation=None)
    ini.read(firefox / "application.ini", encoding="utf-8")
    version = re.match(r"\d+", ini.get("App", "Version", fallback=""))
    if not version or int(version[0]) < 158:
        raise ValueError("Full requires a desktop Firefox installation at version 158 or later.")
    sources = ROOT / "firefox"
    pairs = [(source, firefox / source.relative_to(sources))
             for source in (sources / "whitesur.cfg", sources / "defaults/pref/whitesur-autoconfig.js")]
    managed_pref = pairs[1][1]
    if not managed_pref.parent.is_dir():
        raise ValueError("Firefox's defaults/pref directory is missing.")
    for directory in (firefox / "defaults/pref", firefox / "defaults/preferences"):
        for pref in directory.glob("*.js"):
            if pref != managed_pref and re.search(r'["\']general\.config\.', pref.read_text(errors="replace")):
                raise ValueError(f"Existing Firefox AutoConfig settings in {pref}. Use Lite.")
    for source, target in pairs:
        if target.is_symlink() or (target.exists() and target.read_bytes() != source.read_bytes().replace(b"\r\n", b"\n")):
            raise ValueError(f"Existing Firefox configuration at {target}. Use Lite.")
    return pairs


def install(profile, edition, firefox=None, platform=sys.platform):
    profile = profile.resolve(strict=True)
    if not profile.is_dir() or not (profile / "prefs.js").is_file():
        raise ValueError("Select an existing Firefox profile folder containing prefs.js (see about:profiles).")
    if (profile / "lock").is_symlink():
        raise ValueError("The profile appears to be in use. Quit Firefox before installing.")
    full = edition == "Full"
    if full and firefox is None:
        raise ValueError("Full requires --firefox pointing to a writable desktop Firefox installation.")
    loaders = loader_files(firefox.resolve(strict=True), platform) if full else []
    chrome = profile / "chrome"
    prefs = profile / "user.js"
    if chrome.is_symlink() or prefs.is_symlink():
        raise ValueError("Select a profile with a local chrome folder and user.js.")
    prior = prefs.read_text(encoding="utf-8-sig") if prefs.exists() else ""
    if BEGIN in prior or END in prior:
        block = re.compile(r"(?m)^" + re.escape(BEGIN) + r"$[\s\S]*?^" + re.escape(END) + r"$\n?")
        prior, count = block.subn("", prior)
        if count != 1 or BEGIN in prior or END in prior:
            raise ValueError("The existing WhiteSur preferences block is incomplete.")
    enabled = "true" if full else "false"
    settings = (
        f'{BEGIN}\nuser_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);\n'
        f'user_pref("userChrome.tabSearch.enabled", {enabled});\n{END}\n'
    )
    version = (ROOT / "VERSION.txt").read_text().strip()
    created_loaders = []
    with tempfile.TemporaryDirectory(prefix=".whitesur-install-", dir=profile) as directory:
        stage = Path(directory)
        styles = stage / "chrome"
        shutil.copytree(ROOT / "chrome", styles)
        if not full:
            for name in ("tab-search.uc.js", "tab-search.css", "whitesur-updater.sys.mjs"):
                (styles / name).unlink(missing_ok=True)
            entry = styles / "userChrome.css"
            data = entry.read_text(encoding="utf-8")
            data = data.replace('@import "tab-search.css";\n', '')
            if '@import "lite.css";' not in data:
                data = data.replace('@import "customChrome.css";', '@import "lite.css";\n@import "customChrome.css";')
            entry.write_text(data, encoding="utf-8")
        else:
            (styles / "lite.css").unlink(missing_ok=True)
        if (chrome / "customChrome.css").is_file():
            shutil.copyfile(chrome / "customChrome.css", styles / "customChrome.css")
        method = "AutoConfig" if full else "Compatible"
        (styles / MARKER).write_text(f"Version: {version}\nMethod: {method}\nEdition: {edition}\n", encoding="utf-8")
        staged_prefs = stage / "user.js"
        staged_prefs.write_text(prior + ("\n" if prior and not prior.endswith("\n") else "") + settings, encoding="utf-8")
        backup = Path(tempfile.mkdtemp(prefix="whitesur-backup-", dir=profile)) if chrome.exists() or prefs.exists() else None
        backed_up_chrome = False
        installed_chrome = False
        try:
            for source, target in loaders:
                if not target.exists():
                    payload = source.read_bytes().replace(b"\r\n", b"\n")
                    with target.open("xb") as output:
                        created_loaders.append(target)
                        output.write(payload)
            if backup and prefs.exists():
                shutil.copy2(prefs, backup / "user.js")
            if backup and chrome.exists():
                chrome.rename(backup / "chrome")
                backed_up_chrome = True
            styles.rename(chrome)
            installed_chrome = True
            staged_prefs.replace(prefs)
        except OSError:
            if installed_chrome:
                chrome.rename(styles)
            if backed_up_chrome:
                (backup / "chrome").rename(chrome)
            for target in reversed(created_loaders):
                target.unlink()
            raise
    return backup


def main():
    flavor_file = ROOT / "PACKAGE-FLAVOR.txt"
    flavor = flavor_file.read_text().strip() if flavor_file.is_file() else None
    parser = argparse.ArgumentParser(description=__doc__,
                                     epilog="Quit Firefox before installing. Windows users should use Install.cmd.")
    parser.add_argument("--profile", required=True, type=Path, help="profile folder shown in about:profiles")
    parser.add_argument("--edition", choices=("Full", "Lite"), default=flavor or "Lite")
    parser.add_argument("--firefox", type=Path, help="writable Firefox installation directory or Firefox.app (Full)")
    args = parser.parse_args()
    if sys.platform not in ("linux", "darwin"):
        parser.error("Use Install.cmd on Windows.")
    if flavor and args.edition != flavor:
        parser.error(f"Use the {args.edition} archive to install that edition.")
    try:
        backup = install(args.profile, args.edition, args.firefox)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Installation failed: {error}\n")
    print(f"Installed WhiteSur {args.edition} in {args.profile}.")
    if backup:
        print(f"Previous theme and preferences backed up to {backup}.")


if __name__ == "__main__":
    main()
