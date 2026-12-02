"""Offline sanity checks (no Windows tools or Mozilla download required)."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent.parent
wf=(root/'.github/workflows/build-portableapps.yml').read_text('utf-8')
assert 'workflow_dispatch:' in wf
assert 'windows-2022' in wf
assert wf.count('uses: vhick/portable-release-publisher@v1.1.1')==2
assert 'dry-run: \'true\'' in wf and 'dry-run: \'false\'' in wf
assert 'actions/upload-artifact' not in wf
launcher=(root/'launcher/ThunderbirdPortable.cpp').read_text('utf-8')
assert 'CreateProcessW' in launcher and ' -profile ' in launcher and 'Data' in launcher
assert 'RegSetValue' not in launcher
assert 'traceguard::Session' in launcher
assert 'MOZ_CRASHREPORTER_DATA_DIRECTORY' in launcher
assert (root/'launcher/TraceGuard.h').is_file()
assert 'CAPTURED' in (root/'launcher/TraceGuard.h').read_text('utf-8')
assert (root/'tests/traceguard_fixture.cpp').is_file()
assert 'test_traceguard.ps1' in wf
assert 'DisableAppUpdate' in (root/'scripts/package.py').read_text('utf-8')
assert (root/'scripts/compile-launcher.cmd').is_file()
assert 'work/icons' in (root/'scripts/package.py').read_text('utf-8')
assert r'work\\icons\\appicon.ico' in (root/'launcher/launcher.rc').read_text('utf-8')
assert 'Homepage={homepage}' in (root/'scripts/package.py').read_text('utf-8')
assert (root/'scripts/prepare_icons.py').is_file() and (root/'scripts/test_icons.py').is_file()
assert 'prepare_icons.py --verify-launcher' in wf
assert 'python scripts/prepare_icons.py' in wf
for name in ['resolve.py','download.py','extract_thunderbird.py','accept_shared_installer.py','validate.py','package.py','verify_publisher.py','confirm_release.py','check_existing.py']:
    assert (root/'scripts'/name).is_file()
print('PASS: static builder inventory, launcher behavior references, upstream Thunderbird icons and publisher integration')

# Canonical naming regression checks. Must pass before downloads/compilation.
from pathlib import Path
import ast
source=(root/'scripts/resolve.py').read_text('utf-8')
assert "ThunderbirdPortable.gh_" in source and "-r8" in source
assert "ThunderbirdPortable" in (root/'scripts/package.py').read_text('utf-8')
assert "Start=ThunderbirdPortable.exe" in (root/'scripts/package.py').read_text('utf-8')
assert wf.count('uses: vhick/Portable-Package-Builder@v1.1.0')==2
assert wf.count('source-dir: stage/ThunderbirdPortable.gh')==2
assert 'engine: official' in wf and 'engine: custom-nsis' in wf
assert 'help.html' in (root/'scripts/package.py').read_text('utf-8')
assert (root/'scripts/verify_packager.py').is_file()
assert "AppID=ThunderbirdPortable.gh" in (root/'scripts/package.py').read_text('utf-8')
for sourcefile in [root/'launcher/ThunderbirdPortable.cpp',root/'scripts/build_launcher.ps1',root/'scripts/compile-launcher.cmd',root/'scripts/smoke.ps1',root/'scripts/accept_shared_installer.py',root/'scripts/validate.py',root/'scripts/prepare_icons.py']:
    assert sourcefile.exists(), sourcefile
    assert 'ThunderbirdCommunityPortable' not in sourcefile.read_text('utf-8'), sourcefile
assert 'mail/branding/thunderbird/messengerWindow.ico' in (root/'scripts/prepare_icons.py').read_text('utf-8')
assert 'appicon_256.png' in (root/'scripts/package.py').read_text('utf-8')
assert 'assets/appicon.ico' not in (root/'scripts/package.py').read_text('utf-8')
print('PASS: r8 distinct ThunderbirdPortable stage/EXE/AppID/installer names and official artwork')

# r7: Stormhen-derived prevention and safe LocalLow coexistence.
assert 'roots.localLow/L"Thunderbird"' in (root/'launcher/TraceGuard.h').read_text('utf-8')
assert 'MOZ_MAINTENANCE_SERVICE' in launcher and 'MOZ_UPDATER' in launcher
assert 'MOZ_PLUGIN_PATH' in launcher and 'MOZ_CRASHREPORTER_DISABLE' in launcher
assert 'mail.winsearch.enable' in (root/'scripts/package.py').read_text('utf-8')
assert 'mail.shell.checkDefaultClient' in (root/'scripts/package.py').read_text('utf-8')
assert 'Data/plugins' in (root/'scripts/package.py').read_text('utf-8')
print('PASS: r7 Stormhen prevention alongside TraceGuard, LocalLow coverage and policy safeguards')

# r7: compile-error regression checks from failed 2026-11-02 Windows action.
import re
tg=(root/'launcher/TraceGuard.h').read_text('utf-8')
assert 'inline bool trace_exists(' in tg and 'inline bool trace_is_directory(' in tg
# Unqualified fs::path helpers named exists()/is_directory() collide with std::filesystem via ADL.
assert not re.search(r'(?<!:)(?<!->)\b(?:exists|is_directory)\(', tg), 'C2668: ambiguous unqualified std::filesystem-like function'
# Two wide string literals cannot be directly joined using the path / operator.
assert not re.search(r'\badd\([^,\n]+,\s*L"[^"]+"\s*/', tg), 'C2296: invalid literal/literal path expression'
for relative in ['Roaming', 'Local', 'LocalLow']:
    assert f'fs::path(L"{relative}")/L"Thunderbird"' in tg
assert 'Compile and run isolated TraceGuard safety fixture' in wf
assert wf.index('Compile and run isolated TraceGuard safety fixture') < wf.index('Download official Thunderbird installer with Mozilla SHA-256 verification'), 'Compile TraceGuard before costly application download'
print('PASS: r7 TraceGuard source compile regression checks (ADL/path-operator failures)')
