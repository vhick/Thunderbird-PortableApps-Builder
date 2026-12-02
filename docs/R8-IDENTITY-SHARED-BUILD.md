# r8 acceptance checklist

- Verify stage and ZIP root both `ThunderbirdPortable.gh`, AppID same, Control.Start `ThunderbirdPortable.exe`, original icon resources.
- Verify both shared action tags and inputs; official-source build is 3.9.24, independent fallback is labeled. No old wizard invocation or local NSIS scripts remain active. Root help.html and Other/Source/installer.ini are mandatory for official path. Never ship populated Data.
- Review Actions run for actual installer engine, SHA-256 and exact payload acceptance. Confirm expected release assets and checksums; no unverified PAF may publish. Check fallback tag if appropriate.
- Test on Windows in disposable Platform root: install the PAF or extract ZIP, refresh menu, launch and confirm profile path and TraceGuard logs. Run updater with a catalog Thunderbird copy in a separate folder; confirm `.gh` is not offered as the official package. Test with current Platform version. If `.gh` is still offered, cancel and record updater version and screenshot; do not claim exclusion until observed.
- Follow README one-time migration using a backed-up known r7 GitHub Data tree. Test relocation, mail, calendars, credentials and user settings. Test same-ID PAF reinstall/upgrade and sentinel file under Data. Never accept a mismatched official package as a migration target.
- Confirm regular Thunderbird and shared Mozilla directories that existed before the portable session remain unchanged.

r7 runtime files are deliberately preserved byte-for-byte. All old r1–r7 docs are historical for packaging and naming. Do not follow their legacy installer tooling instructions for r8.
