$ErrorActionPreference = 'Stop'
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
.\.venv\Scripts\python.exe -m PyInstaller --clean --noconfirm --onefile --windowed --name API-Sentinel --collect-all jsonschema --collect-all reportlab launcher.py
exit $LASTEXITCODE
