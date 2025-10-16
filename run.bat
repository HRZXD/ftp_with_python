@echo off
setlocal enabledelayedexpansion

REM File paths
set "HOST_PATH=script\server.py"
set "SCRIPT_PATH=script\client.py"
set "BACKUP_PATH=script\client_backup.py"

REM Check if the Python script exists
if not exist "%SCRIPT_PATH%" (
    echo Error: %SCRIPT_PATH% not found. Please make sure it's in the correct folder.
    pause
    exit /b
)

echo Welcome to sharing file section
echo Select your mode host mode type "h" or client mode type "c"
set /p mode="Enter mode (h/c): "

if "%mode%" == "c" (
    REM Prompt for the new server IP address
    echo This script will update the server IP in %SCRIPT_PATH%.
    set /p SERVER_IP="Enter the new server IP: "

    REM Basic validation for the IP address format using PowerShell for robustness
    REM This trims whitespace and uses a more reliable regex than findstr.
    powershell -NoProfile -Command "if ('!SERVER_IP!'.Trim() -match '^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$') { exit 0 } else { exit 1 }"
    if errorlevel 1 (
        echo Invalid IP address format entered. Aborting.
        pause
        exit /b
    )

    REM Backup original file before modifying, but only if a backup doesn't already exist from a previous run
    if not exist "%BACKUP_PATH%" (
        echo Creating a backup at %BACKUP_PATH%...
        copy "%SCRIPT_PATH%" "%BACKUP_PATH%" >nul
    )

    REM Use a regular expression to replace the old IP address with the new one.
    REM The regex '\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}' matches a standard IP address format.
    powershell -Command "(Get-Content '%SCRIPT_PATH%') -replace 'SERVER_IP = \"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\"', 'SERVER_IP = \"!SERVER_IP!\"' | Set-Content '%SCRIPT_PATH%'"

    echo.
    echo IP address in %SCRIPT_PATH% has been successfully updated to !SERVER_IP!.
    echo.

    REM Run the Python script
    echo Starting the Python script now...
    python "%SCRIPT_PATH%"
) else (
    python "%HOST_PATH%"
)


pause


