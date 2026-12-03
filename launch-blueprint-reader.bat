@echo off
REM ============================================
REM  MMS Blueprint Reader & Showroom launcher
REM  Opens showroom\index.html in an app window
REM ============================================
set APP=%~dp0showroom\index.html

set EDGE_PATH=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
if exist "%EDGE_PATH%" (
    start "" "%EDGE_PATH%" --app="file:///%APP:\=/%" --start-maximized
    exit /b
)
set CHROME_PATH=C:\Program Files\Google\Chrome\Application\chrome.exe
if exist "%CHROME_PATH%" (
    start "" "%CHROME_PATH%" --app="file:///%APP:\=/%" --start-maximized
    exit /b
)
set CHROME_PATH_X86=C:\Program Files (x86)\Google\Chrome\Application\chrome.exe
if exist "%CHROME_PATH_X86%" (
    start "" "%CHROME_PATH_X86%" --app="file:///%APP:\=/%" --start-maximized
    exit /b
)
start "" "%APP%"
