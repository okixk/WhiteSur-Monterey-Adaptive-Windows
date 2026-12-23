"""Build the full and CSS-only Lite release ZIPs, each with Install.cmd."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = (
    "Install.cmd", "Install-Lite.cmd", "Uninstall.cmd", "Check-Installation.cmd",
    "Install.sh", "install_posix.py",
    "Install-WhiteSur-Monterey-Adaptive.ps1", "Editable-Tabs-Runtime.ps1",
    "Install-Editable-Tabs-Loader.ps1", "Theme-Updater-Install.ps1", "VERSION.txt", "README.md", "README.de.md",
    "LICENSE", "COPYRIGHT", "THIRD_PARTY_NOTICES.md",
)


def build(tag: str, output: Path) -> list[Path]:
    if not re.fullmatch(r"v\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?", tag):
        raise ValueError("Expected a version tag such as v0.2.0-beta.3")
    output.mkdir(parents=True, exist_ok=True)
    files = {name: ROOT / name for name in ROOT_FILES}
    for folder in ("chrome", "firefox", "docs", "licenses"):
        files.update({p.relative_to(ROOT).as_posix(): p for p in (ROOT / folder).rglob("*") if p.is_file()})
    archives = []
    for lite in (False, True):
        edition = 'Lite' if lite else 'Full'
        package = "WhiteSur-Monterey-Adaptive-Windows-" + edition
        archive = output / f"{package}-{tag}.zip"
        payload = {}
        with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
            for name, source in sorted(files.items()):
                if lite and (name.startswith("firefox/") or name in (
                    "chrome/tab-search.uc.js", "chrome/tab-search.css", "chrome/whitesur-updater.sys.mjs", "Install-Editable-Tabs-Loader.ps1")):
                    continue
                if not lite and name == 'chrome/lite.css':
                    continue
                data = source.read_bytes()
                if lite and name == "chrome/userChrome.css":
                    data = data.replace(b'@import "tab-search.css";\r\n', b'').replace(b'@import "tab-search.css";\n', b'')
                    data = data.replace(b'@import "customChrome.css";', b'@import "lite.css";\n@import "customChrome.css";')
                if lite and name == "Install.cmd":
                    data = data.replace(b' -Launch %*', b' -Edition Lite %*')
                if name.startswith('chrome/'):
                    payload[name] = hashlib.sha256(data).hexdigest()
                member = f"{package}/{name}"
                if name == "Install.sh":
                    launcher = zipfile.ZipInfo(member)
                    launcher.create_system = 3
                    launcher.external_attr = 0o100755 << 16
                    launcher.compress_type = zipfile.ZIP_DEFLATED
                    bundle.writestr(launcher, data.replace(b"\r\n", b"\n"))
                else:
                    bundle.writestr(member, data)
            manifest = {'schema':1, 'edition':edition, 'tag':tag,
                        'version':(ROOT/'VERSION.txt').read_text().strip(),
                        'loaderProtocol':1, 'minimumFirefoxMajor':158 if not lite else 117,
                        'files':payload}
            bundle.writestr(f'{package}/release-manifest.json', json.dumps(manifest,indent=2)+'\n')
            bundle.writestr(f"{package}/PACKAGE-FLAVOR.txt", "Lite\n" if lite else "Full\n")
            if lite:
                bundle.writestr(f"{package}/README-LITE.md",
                    "# WhiteSur Lite\n\nClose Firefox and extract this archive.\n"
                    "Run Install.cmd on Windows or use Install.sh on Linux and macOS (see README.md).\n"
                    "Installs the Lite CSS theme. Click the selected title in inline layout or use Ctrl+L to edit; no hover editing.\n"
                    "No editable-tab script, AutoConfig loader, Firefox copy, or extra shortcut is installed.\n"
                    "Firefox installation files are left untouched. User.js enables custom stylesheets and disables editable tabs.\n"
                    "Existing customChrome.css and unrelated preferences are preserved. Uninstall.cmd restores the previous theme.\n"
                    "Full adds privileged click editing, animations and release updates via AutoConfig.\n")
        archives.append(archive)
    checksums = output / "SHA256SUMS.txt"
    checksums.write_text("".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in archives), encoding="ascii")
    return archives + [checksums]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    for artifact in build(args.tag, args.output.resolve()):
        print(artifact)
