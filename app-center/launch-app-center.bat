@echo off
REM Opens the AI Tool Center in a clean app window (Edge, then Chrome, then default browser)
set PAGE=%~dp0index.html
set EDGE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
if exist "%EDGE%" ( start "" "%EDGE%" --app="file:///%PAGE%" --start-maximized & exit /b )
set CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe
if exist "%CHROME%" ( start "" "%CHROME%" --app="file:///%PAGE%" --start-maximized & exit /b )
start "" "%PAGE%"
