@echo off
setlocal
cd /d "%~dp0"

echo Installing required packages...
python -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo.
echo Running verification tests...
python -m unittest discover -s tests -v
if errorlevel 1 goto :error

echo.
echo Starting the Streamlit app...
python -m streamlit run app.py
goto :end

:error
echo.
echo The launch stopped. Copy the error shown above into the cold-run log or issue report.

:end
pause
