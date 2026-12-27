@echo off
rem K2 Custom Filament Brands - turn OFF auto-repair (your brands stay on the screen until the next official list).
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\K2CustomMaterials.ps1" -Action AutoRepairOff %*
echo.
pause
