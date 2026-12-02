# Thunderbird PortableApps Builder r8 — GitHub identity + shared packaging

Based on the user-confirmed working r7 kit. This revision changes packaging identity and the packaging workflow, not the Windows launcher or TraceGuard implementation.

| Item | r8 |
|---|---|
| Folder and AppID | `ThunderbirdPortable.gh` |
| Root executable | `ThunderbirdPortable.exe` |
| Menu name | Thunderbird Portable (GitHub Build) |
| Profile | `Data/profile` |
| Shared installer builder | `vhick/Portable-Package-Builder@v1.1.0` |
| Shared release publisher | `vhick/portable-release-publisher@v1.1.1` |
| Release tag | `portable-v<VERSION>-r8` (fallback suffixes as before) |

## Why the folder changes too

r7 already had `AppID=ThunderbirdPortable-vhick`, yet used the catalog folder `ThunderbirdPortable`. PortableApps documentation describes AppID-based identification and historical updater lookup by the canonical directory. To avoid that collision, the GitHub build now uses the distinct `.gh` identity for both folder and AppID. The root executable and genuine upstream icon are unchanged. This is an independent naming choice accepted by the shared builder's ID validation; it is not a claim of certification or a guarantee of exclusion on every Platform version. Do not change the AppID back to the official ID. Keep normal updater checks enabled for other applications.

## GitHub Desktop — replace r7 builder

1. Extract the r8 kit, open the existing independent builder in GitHub Desktop, and choose **Repository > Show in Explorer**.
2. Copy the contents of this ZIP into the repository, replacing the previous builder files (including `.github`). Keep `.git` intact.
3. Remove obsolete `scripts/build_paf.py`, `scripts/build_independent_nsis.py`, and `installer/ThunderbirdPortable.nsi` from the builder repository. They are not used by r8. Do not delete any installed application or user profile. Old documentation under `docs/` is historical unless named below.
4. Commit `Thunderbird r8: isolate GitHub AppID and integrate shared packager` and Push origin.
5. In GitHub, choose Actions > Build Thunderbird Portable (Independent Build) (shared package builder, ZIP). Run workflow, keeping `version=latest`. The public redistribution acknowledgement is required on public repositories; review applicable rights first. No visibility changes are made automatically.
6. Download completed outputs from Releases. Only validated packages are uploaded. No intermediate Actions artifact storage is used. Automatic release pruning remains off.

## Safely migrate an existing r7 installation (one time)

The new identity is intentionally not an in-place installer upgrade of r7. The shared custom installer rejects different AppIDs; do not bypass that check. Never overwrite a genuine catalog copy of Thunderbird Portable.

1. Close Thunderbird and the PortableApps Platform. Ensure the portable launcher and child process have exited.
2. Confirm the old folder belongs to your GitHub build: check `ThunderbirdPortable/App/AppInfo/appinfo.ini` and the wrapper source/provenance in `Other/Source`. r7 originally had `AppID=ThunderbirdPortable-vhick`. If an official updater already replaced the package, stop and review a known-good backup; do not assume a catalog installation belongs to r7.
3. Back up the entire old folder outside the Platform's `PortableApps` directory. Keep all `Data` subdirectories, not just profile.
4. Extract the verified r8 ZIP into `PortableApps` (or install the verified r8 PAF into a separate, empty `ThunderbirdPortable.gh` target). Check that `ThunderbirdPortable.gh/ThunderbirdPortable.exe` and `App/AppInfo/appinfo.ini` exist and AppID is `ThunderbirdPortable.gh`.
5. With both copies closed, copy the old `Data` tree into the new folder, merging only the empty first-run folders. Do not copy old App, Other, launcher or appinfo.ini. Keep the backup. The r7 launcher handles supported profile relocation paths; verify any external mail storage manually.
6. Keep the old GitHub copy outside the active Platform folder after backup, refresh app icons, and launch the new entry. Check mail, accounts, calendars, settings and `Data/TraceGuard/logs`. Do not run two copies against the same Data.
7. Run Platform Check for Updates. Verify the catalog's Thunderbird update is not offered for the `.gh` installation. If a separate official installation exists, its normal update should remain available. Cancel any unexpected update rather than letting it overwrite the GitHub build.
8. For later r8+ updates use the same AppID and folder, and retain Data; first test PAF upgrade with a disposable profile. ZIP updates: close the app, back up Data, replace managed App/Other/launcher/help files from a fresh extraction, retain Data (do not mix old and new application binaries).

## Shared build flow

The official Mozilla Windows x64 installer is SHA-256 checked and extracted without installation. Compile and test the unchanged r7 native launcher and official Thunderbird icon pipeline. Create an EXE-based ZIP and a single clean application stage. Invoke shared Package Builder v1.1.0 `engine: official` (bundled vendor 3.9.24 NSIS source compiled offline, not GUI wizard). Stage includes a root `help.html` and supported `Other/Source/installer.ini`. The shared engine excludes Data. Independently verify each returned installer SHA-256, provenance, PE, archive integrity and exact staged launcher, Thunderbird binary and metadata before acceptance. If official compilation/validation fails, optionally call the shared `custom-nsis` engine. Its installer is clearly labeled independent and not an official-tool output. If neither passes, publish only the validated ZIP on a `-ziponly` tag. The shared independent installer does not install arbitrary root HTML; a copy of help.html is also inside Other/Source. No local NSIS compilation implementation remains active.

Use shared publisher v1.1.1 for dry-run and publication. No custom uploader. Duplicate release detection and post-publication asset checks are retained; an existing release is skipped by expected asset names, not a claim of byte-identical reproducibility. The pipeline resolves stable Thunderbird automatically, keeps the existing public distribution gate, and uses a manual Windows runner. Full upstream compilation is not needed because the official application binaries are used.

## Preserved behavior and limitations

The r7 launcher, resource file, TraceGuard header and C++ fixture are unchanged. Original upstream icon acquisition, profile relocation, temporary/crash/plugin data redirection, Stormhen prevention policies, and conservative cleanup of newly created dedicated Thunderbird directories remain. Pre-existing or shared folders and ProgramData are protected. This does not guarantee zero Windows traces. See `docs/R6-TRACEGUARD-STORMHEN.md` for exact cleanup behavior and `docs/AUDIT.md` for upstream limitations (historical naming in those documents is superseded by r8).

The revised kit has local syntax, workflow structure, icon and simulated package checks. The real MSVC run, shared PAF compilation, real Windows installation, profile migration and PortableApps updater exclusion must be validated on Windows. No official endorsement/certification is claimed. Thunderbird's brand and original artwork remain subject to upstream trademark terms; public redistribution requires appropriate rights.

## Sources

- https://github.com/vhick/Portable-Package-Builder/blob/v1.1.0/action.yml
- https://github.com/vhick/Portable-Package-Builder/blob/v1.1.0/scripts/build-official.ps1
- https://github.com/vhick/portable-release-publisher/blob/v1.1.1/action.yml
- https://portableapps.com/development/portableapps.com_format
- https://portableapps.com/node/31885
- https://portableapps.com/node/57564
- https://github.com/thunderbird/thunderbird-desktop
