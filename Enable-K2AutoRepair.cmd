@echo off
rem K2 Custom Filament Brands - turn ON auto-repair: the printer re-adds your brands by itself
rem whenever Creality pushes a new official material list. Run Install first.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\K2CustomMaterials.ps1" -Action AutoRepairOn %*
echo.
pause
