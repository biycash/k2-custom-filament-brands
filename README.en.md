# K2 Custom Filament Brands

Add **your own filament brands** to the touchscreen of a Creality K2 printer.
Whatever you use, it shows on the screen under its own brand and name and can be assigned to a CFS slot.

🇹🇷 [Türkçe sürüm](README.md)

> **Unofficial tool, not affiliated with Creality.** It changes a system file inside the printer.
> Read the [risks](#read-first-risks-and-limitations) below. You use it at your own risk.

---

## What does it do?

| | Normally | With this tool |
|---|---|---|
| Brands on the screen | Only **Creality** and **Generic** | Creality, Generic **and your brands** |
| Custom filaments you made in Creality Print | **Not shown** | Shown **with their own brand and name** |
| Example | Generic → ABS → Generic ABS | **Porima** → ABS → **Porima ABS Basic** |

You run it once. Run it again after adding custom filaments in Creality Print or after a firmware update.
When Creality pushes a new official material list the brands are removed; if you like, **[auto-repair](#auto-repair-optional)**
puts them back on the printer by itself.

> **New in 1.1.0:** auto-repair and [what we ran into](#what-we-ran-into). If your brands disappear every few days, the
> reason and the fix are there.

## Why don't they show up?

The printer already downloads all personal filament profiles from your Creality account. It only puts the ones
**derived from a system profile** on the screen, though. Profiles made with **"Add custom filament"** in Creality
Print have an empty parent (`inherits`), so the printer silently skips them.

If you derive a profile from a Generic one with **"Save as"**, it does appear, but its brand always shows as **Generic**.
This tool adds real entries with your brand to the printer's own material list.

---

## Read first: risks and limitations

- **Root access is required.** You need to turn on root (SSH) login on the printer. Some sources say this may affect
  your warranty, and the printer shows a risk warning when you turn it on.
- **A system file is changed.** The tool edits the printer's material list. If something goes wrong, material
  selection on the screen could break. So before every change the tool **backs up** on both the printer and the PC,
  runs a **trial** first, and offers one-click **restore**.
- **A firmware update will most likely remove the entries.** Run the tool again after updating.
- **When Creality updates its official material list, the brands are removed.** This happens every 1-5 days (see
  [what we ran into](#what-we-ran-into)). Run the tool again or turn on auto-repair.
- **Auto-repair (optional) adds a scheduled job (cron) to the printer.** That is a system change too. The
  packaged version has not been run on a real printer yet (a personal version of the same method is in use on a K2 Pro). Turning it off is one click, and uninstalling the tool turns it off as well.
- **The screen entry only describes the slot.** Printing temperature, speed and other settings come from your Creality
  Print profile through the G-code. While loading and unloading filament, though, the printer may use the screen
  entry's temperature range; watch the first use of each new filament.
- **Creality Print may not match the slot to your profile automatically.** Pick the slot and the profile yourself when sending a print.
- **Auto refill:** slots with the same type and the same colour count as "the same material". If you use different
  brands, give their slots **different colours**, or the printer may switch to the other one when one runs out.
- **Types the printer does not know, such as HIPS,** show on the screen with their own type. This worked fine on a
  K2 Pro; if it causes trouble, see [Troubleshooting](#troubleshooting-faq).
- **Only tested on the K2 Pro.** Not tested on the K2 Plus, K2 or K2 SE. On those, run the trial mode first (`-DryRun`,
  below). Sharing the result in an [Issue](../../issues) helps others.
- **Do not run it while printing.** The tool stops on its own if the printer is printing.
- **The screen does not filter by nozzle size.** Each filament family is **one entry** on the screen covering its
  0.2/0.4/0.6/0.8 profiles together.
- **Do not create many profiles in Creality Print in a short time.** Not about this tool, but Creality's cloud can
  temporarily restrict an account after bulk operations (`1088 Please do not repeat the same operation`).

---

## Requirements

- **Printer:** Creality K2 Pro (tested). K2 Plus / K2 / K2 SE (not tested).
- **Computer:** Windows 10 or 11 (for the scripted install). For Mac / Linux: [Manual install](docs/manual-install.en.md).
- **Creality Print 7.x**, with your filaments added through **"Add custom filament"**, with the right **Vendor** and
  **Type** set. Creality Print names the profile like `Porima ABS Basic @Creality K2 Pro 0.4 nozzle` by itself.
- Printer and computer on the **same network**.
- Internet on the first run (the PowerShell module needed for SSH is downloaded automatically).

---

## Install (scripted, recommended)

### 1. Turn on root access on the printer

1. On the printer screen open **Settings**, scroll down and tap **Root account information**.
2. Read the warning and tick **"I have read and understood the risks of Root login"**.
3. Wait **30 seconds**, then press **OK**.
4. Write down the **root password** shown on the screen.

After a factory reset you need to do this again.
(Sources: [SimplyPrint K2 Pro guide](https://simplyprint.io/setup-guide/creality/k2-pro/on-printer),
[Helper Script Wiki – SSH](https://sw3defy.github.io/Creality-Helper-Script-Wiki-K2-Plus/firmwares/ssh-connection/))

### 2. Find the printer's IP address

On the screen: **Settings → Network**. Example: `192.168.1.25`.

### 3. Prepare your filaments in Creality Print

- Make a profile for each filament with **"Add custom filament"** in Creality Print. Fill in **Vendor** and **Type**.
- Every nozzle size you made a profile for (0.2/0.4/0.6/0.8) goes into one screen entry. Settings come from the 0.4
  profile; if there is none, from 0.6, 0.8, then 0.2.
- Profiles you made from a Generic one with **"Save as"** already show on the screen (as Generic); the tool leaves them alone.

### 4. Download the tool

1. Click the green **Code** button at the top of this page, then **Download ZIP**.
2. Right-click the ZIP and choose **Extract All**. Do not run it from inside the ZIP.

### 5. Run it

In the extracted folder, double-click **`Install-K2CustomFilamentBrands.cmd`**.

- If Windows says **"Windows protected your PC"**: **More info → Run anyway**.
- On the first run answer `E` or `Y` to **install Posh-SSH**.
- You are asked for the **IP address** and the **root password**. The password is not shown while typing, which is
  normal. It is never saved.
- If you have custom profiles for more than one printer in Creality Print, you are asked which one this printer is.
- The tool lists the entries it will add and **tries them on the printer first**; nothing changes at this stage.
- Answer `E` or `Y` to **"Write the entries above to the printer?"**.

Example output (shortened):

```text
[2] Creality Print profilleriniz okunuyor / Reading your Creality Print profiles
   Creality Print: 7.0 | account folder: 1234567890 | printer: Creality K2 Pro | families: 21
   90001 | Porima ABS Basic         | Porima   | ABS  | nozzles 0.2,0.4,0.6,0.8
   90019 | SAVA TPU 60A             | SAVA     | TPU  | nozzles 0.2,0.4,0.6,0.8
[3] Yazicida deneniyor (canli dosyalar degismez) / Trying on the printer (live files are not changed)
   RESULT entries=77 count=77 custom=21 skipped=0 brands=Creality,Generic,Porima,SAVA,...
Write the entries above to the printer? (E/H, Y/N): Y
[5] Kontrol / Check
Printer list: 77 materials, entries from this tool: 21
Done. The brands should show on the screen right away; if not, restart the printer.
```

### 6. Check the screen

Open filament selection for a CFS slot. Your brands and their filaments should be in the brand list.
If not, restart the printer.

**To only try it first** (writes nothing): type `cmd` in the folder's address bar, press Enter, and run:

```bat
Install-K2CustomFilamentBrands.cmd -DryRun
```

---

## When should I run it again?

- **After a firmware update** (if the brands are gone). If you use auto-repair, turn it on again too.
- **When Creality pushes a new official material list** (the brands disappear every few days). Not needed if
  auto-repair is on.
- When you **add a custom filament** in Creality Print or change the values of an existing one.

Running it again is safe: the tool first removes the entries it added earlier, then adds the current list. The IDs
(`90001`, `90002`…) stay the same. Saving a profile in Creality Print does not remove the entries (tested).

## Auto-repair (optional)

When Creality publishes a new official material list, the printer downloads it and overwrites the whole list. The brands
added by this tool are removed at that moment. With **auto-repair** on, the printer fixes this by itself.

- **Turn on:** first install the brands with `Install-K2CustomFilamentBrands.cmd`. Then double-click
  **`Enable-K2AutoRepair.cmd`** (it asks for the IP and root password, then for confirmation).
- **Turn off:** **`Disable-K2AutoRepair.cmd`**. `Uninstall-K2CustomFilamentBrands.cmd` turns auto-repair off as well.

How it works:

- A small job is added to the printer that runs every 10 minutes (`cron`). It checks whether the entries this tool
  installed are still in the list. If they are, it does nothing.
- If they were removed, it adds the same entries back, using the list copied over from your PC. It does this only when:
  - the list files have not changed for at least 2 minutes (the printer may still be downloading);
  - the printer is not printing (if it is, it waits until the print ends);
  - the new files pass a full check. The old files are backed up first, and the last 3 backups are kept.
- If one official list cannot be repaired (for example Creality removed a Generic entry the custom entries are copied
  from), it writes **FAILED** in its log. It then leaves that list alone and tries again when the list changes. Run
  `Install-K2CustomFilamentBrands.cmd` to see why; its `SKIP` lines tell you what is missing.
- When you add filaments in Creality Print and update with `Install-K2CustomFilamentBrands.cmd`, auto-repair starts
  using the new list too.

On the printer it lives in `/mnt/UDISK/k2-custom-filament-brands/`. Its log is `autorepair.log`, which is only written
when it does something. Status (SSH):
`python3 /mnt/UDISK/k2-custom-filament-brands/k2cfb_autorepair.py --check`

**After a firmware update** the scheduled job is most likely removed (it is stored under `/etc`). After installing the
brands, run `Enable-K2AutoRepair.cmd` once more.

## Uninstall and restore

| File | What it does |
|---|---|
| `Uninstall-K2CustomFilamentBrands.cmd` | Removes **only the entries this tool added**. Creality and Generic entries are not touched. Also turns auto-repair off. |
| `Restore-K2Backup.cmd` | Puts back the **newest backup** on the printer exactly as it was (if something goes wrong). |
| `Enable-K2AutoRepair.cmd` / `Disable-K2AutoRepair.cmd` | Turns [auto-repair](#auto-repair-optional) on / off. |

Backups:
- **On the printer:** `/mnt/UDISK/creality/userdata/box_backup_k2cfb_<date>/`
- **On the PC:** `Documents\K2CustomFilamentBrands\backups\<date>\`

---

## What we ran into

What we saw on a K2 Pro since the first release. If something similar happens to you, look here first.

**The brands disappeared by themselves after a few days.**
The cause is a new official material list from Creality. The printer downloads each new list from the cloud and
overwrites `material_database.json` and `material_option.json` completely. We saw this every 1-5 days, once only ~25
hours apart. Only the official Creality and Generic entries are left. Fix: run the tool again, or turn on
[auto-repair](#auto-repair-optional). A personal version using the same method re-added
the brands on a K2 Pro after every list update in November-December 2026; the result was byte-identical to a manual
install. The packaged version was tested on a PC with real list files taken from the printer; it has not been run on a
real printer yet. After turning it on, check `autorepair.log` during the first days.

**This time the brands stayed gone for 12 hours (December 2026).**
Since mid-December the printer **deletes** `material_option.json` when it downloads a new list, and only writes it again
when the material screen is opened. Once the file was missing for 12 hours. The first version of auto-repair waited for
this file, so the brands did not come back during that time. From 1.1.0 the tool builds this file from the database
itself when it is missing. The file it builds was identical to the printer's own on 4 different copies. If the log shows
`option file missing (rebuilt from the database)`, this happened and was handled.

**The list was reset after a firmware update.**
After two separate firmware updates the list went back to the official one. The root password did not change, and
running the tool again was enough. One of the updates also updated the CFS firmware; we saw no CFS errors afterwards.

**The CFS would not pull filament into a slot and the motor turned backwards. Is this tool the cause?**
We went through the printer logs (klippy.log): **it is not related to this tool**. The same slot did the same thing on
days before the tool was ever used. Slots assigned to this tool's entries loaded fine, and a 4-colour print finished
without errors. Power-cycling the CFS fixed it. The logs also showed one ~70-second loss of communication with the CFS;
if that happens again, check the CFS cable. If you still suspect the tool, `Uninstall-K2CustomFilamentBrands.cmd`
returns the list to how it was before the install.

**After moving to Creality Print 7.3.**
- 7.3 keeps its settings in a new folder (`%APPDATA%\Creality\Creality Print\7.3`). The tool always reads the newest
  folder; it was tested with 7.3 (21 filament families, same IDs).
- **Warning for K2 Pro users (not related to this tool):** 7.3's "repair lost G-code" feature filled the empty *Filament
  start G-code* of custom filament profiles with the **K2 Plus version**. That version contains a park move
  `G1 X205 Y345`, but the K2 Pro's Y axis ends at 332 mm. If you moved to 7.3, search your custom profiles for this line.
  If you find it, replace it with the short start G-code from the official K2 Pro profile of the same type. This tool
  does not carry G-code to the printer; it only creates the screen entry.

**Creality cloud says "1088 Please do not repeat the same operation".**
Creating or saving many profiles in Creality Print in a short time can restrict the account for a few days. This tool
does not change your cloud profiles; it only reads them.

---

## Troubleshooting (FAQ)

**"running scripts is disabled on this system"**
Do not run the `.ps1` file directly; use the `.cmd` files. They allow scripts for that run only, without changing your Windows settings.

**"Windows protected your PC"**
**More info → Run anyway**. This is a normal warning for downloaded files.

**Posh-SSH could not be installed**
Check your internet connection; a company network may block it. To install it yourself, in PowerShell:
`Install-Module Posh-SSH -Scope CurrentUser`

**"SSH connection failed"**
Is root access turned on, is the IP right, did you type the password exactly as on the screen? Are the printer and computer on the same network?

**"SKIPPED … filament type 'XYZ' has no matching printer entry"**
The profile's type could not be matched to a Generic type on the printer. In Creality Print change the profile's
**Type** to a supported one: PLA, PLA-CF, ABS, ABS-CF, ASA, PETG, PETG-CF, PET, PA, PA-CF, PC, PC-CF, TPU, PP, PVA, BVOH, HIPS.

**"SKIP … printer has no single 'Generic …' entry to copy"**
That Generic entry is not in your printer's list (other K2 models may have a different list). Change the profile's
type or open an Issue.

**"SKIP … this name is already used by another entry"**
Your filament has the same name as an entry already on the screen. Rename the profile in Creality Print.

**HIPS (or another custom type) causes trouble on the screen or CFS**
Open `tools\build_custom_spec.ps1` in Notepad, change the second `'HIPS'` in `$screenTypeOverride = @{ 'HIPS' = 'HIPS' }`
to `'ABS'`, and run the tool again.

**The brands do not show on the screen**
Restart the printer. After a firmware update, run the tool again. If the result line shows `skipped=` above zero, see the items above.

**The brands disappear every few days**
Creality pushed a new official list. Run the tool again, or turn on auto-repair with `Enable-K2AutoRepair.cmd`.

**Auto-repair is on but the brands did not come back**
Over SSH, look at `cat /mnt/UDISK/k2-custom-filament-brands/autorepair.log`:
- If you see `FAILED`, run `Install-K2CustomFilamentBrands.cmd` and read the `SKIP` lines.
- If the log is empty, a firmware update may have removed the job. Run `Enable-K2AutoRepair.cmd` again.
- It does not repair during a print; it does so within 10 minutes after the print ends.

**"The printer changed its list meanwhile"**
The printer downloaded a profile from the cloud at that moment. Wait a minute and run again.

**More than one Creality account**
The tool picks the account with the most custom profiles and lists the others in a warning. For another account use
`tools\K2CustomMaterials.ps1 -UserFolder <folder name>`.

---

## How does it work? (technical)

- `tools\build_custom_spec.ps1`: reads custom filaments with an empty parent under
  `%APPDATA%\Creality\Creality Print\<version>\user\<account>\filament\`, groups them by filament family and writes `custom_spec.json`.
- `tools\printer_material_install.py`: runs with the printer's own `python3`. Copies the Generic entry of the same type
  and replaces the id, brand, name, temperature range, density, nozzle list and matching settings. Writes the new files
  only to `/tmp`.
- `tools\K2CustomMaterials.ps1`: backs up, uploads, runs the trial, asks for confirmation, swaps the files in only if
  the live files did not change meanwhile, then reads the list back from the printer to check.
- `tools\k2cfb_autorepair.py`: optional auto-repair. Runs on the printer from `cron` every 10 minutes. If the entries
  were removed, it runs the installer above with the same checks and swaps the files in only if the printer is idle and
  the files did not change meanwhile.
- **Files on the printer:** `/mnt/UDISK/creality/userdata/box/material_database.json` (material list),
  `material_option.json` (brand → type → name list on the screen), `k2_custom_filament_brands.json` (record of what this tool added).
  With auto-repair on: `/mnt/UDISK/k2-custom-filament-brands/` (scripts, list copy, `autorepair.log`, `backup/`) and one
  line in `/etc/crontabs/root`.
- **On the PC:** `Documents\K2CustomFilamentBrands\`: `custom_ids.json` (stable IDs; do not delete), `custom_spec.json`,
  `settings.json` (last IP), `backups\`.

## Manual install (Mac / Linux / without the script)

Step by step: **[docs/manual-install.en.md](docs/manual-install.en.md)**

## Contributing and feedback

If you tried it on another K2 model, please share the result in an [Issue](../../issues): printer model, firmware
version, `-DryRun` output. Screenshots help a lot.

## License and disclaimer

[MIT License](LICENSE). This software is provided "as is". The developers cannot be held responsible for any damage
to your printer, filament or warranty. "Creality", "K2" and other brand names belong to their owners; this project is
not affiliated with them.
