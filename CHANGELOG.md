# Changelog

## 1.1.0 – 2026-12-27

- **Auto-repair (optional):** `Enable-K2AutoRepair.cmd` / `Disable-K2AutoRepair.cmd`. A cron job on the printer
  (`tools/k2cfb_autorepair.py`, every 10 minutes) re-adds the tool's entries after Creality pushes a new official
  material list. It waits until the list files have settled and the printer is idle, checks the new files fully,
  keeps the last 3 backups, and does not retry a list it could not repair.
- **Missing `material_option.json`:** since mid-December 2026 the printer deletes this file after a list update and only
  writes it again when the material screen is opened (seen missing for 12 hours). The installer and auto-repair now build
  it from the database when it is missing (same content as the printer's own file, checked on 4 copies), instead of
  waiting or stopping. Backup and restore also handle the missing file.
- Uninstall also turns auto-repair off; Install and Restore keep its copy of the list in step.
- README: new "What we ran into" section: official list updates remove the brands every 1-5 days; firmware updates;
  the CFS slot issue that turned out to be unrelated; Creality Print 7.3 notes (new settings folder; the "repair lost
  G-code" feature puts a K2 Plus park move `Y345` into K2 Pro custom profiles).
- Tested with Creality Print 7.3.

## 1.0.0 – 2026-11-10

- First release. Tested on a Creality K2 Pro (model code F012) with Creality Print 7.2.
- Windows one-click install, uninstall and restore (`.cmd` launchers, no system setting changes).
- Reads "Add custom filament" profiles from Creality Print, one screen entry per filament family covering all nozzle sizes.
- Printer-side installer (`tools/printer_material_install.py`) with trial run, marker file, safe re-runs and `--remove`.
- Backups on the printer and the PC before every change.
- Takes over entries left by an earlier manual install when their ID and name match.
- Manual install guide for Mac / Linux (Turkish and English).
