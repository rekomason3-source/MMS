@echo off
REM Creates an "MMS Blueprint Reader" shortcut on the Desktop. Run once.
set SCRIPT_DIR=%~dp0
powershell -NoProfile -Command ^
  "$ws = New-Object -ComObject WScript.Shell; " ^
  "$s = $ws.CreateShortcut([Environment]::GetFolderPath('Desktop') + '\MMS Blueprint Reader.lnk'); " ^
  "$s.TargetPath = '%SCRIPT_DIR%launch-blueprint-reader.bat'; " ^
  "$s.WorkingDirectory = '%SCRIPT_DIR%'; " ^
  "$s.WindowStyle = 7; " ^
  "$s.IconLocation = 'shell32.dll,126'; " ^
  "$s.Description = 'MMS Blueprint Reader & Showroom'; " ^
  "$s.Save()"
if %ERRORLEVEL% EQU 0 (echo SUCCESS - "MMS Blueprint Reader" shortcut is on your Desktop.) else (echo ERROR - could not create shortcut.)
pause
