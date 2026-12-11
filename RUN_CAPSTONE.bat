@echo off
setlocal
set "CAPSTONE=%~dp0fin43900-work\Capstone Project\capstone_orcl_integrated"

if not exist "%CAPSTONE%\run_app.bat" (
    echo Capstone launcher not found at:
    echo %CAPSTONE%
    echo Make sure this file is kept at the top level of the ORCL---Research repository.
    pause
    exit /b 1
)

call "%CAPSTONE%\run_app.bat"
