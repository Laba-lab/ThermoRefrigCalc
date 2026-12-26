"""Build the Windows executable: python build_exe.py

Needs the packages of requirements-dev.txt. The result is dist/ThermoRefrigCalc_v1.2.exe
(one file, no console window, no Python needed on the target PC).
The GitHub Actions workflow runs this same script.
"""

import subprocess
import sys

PROGRAM = "ThermoRefrigCalc_v1.2.py"
EXE_NAME = "ThermoRefrigCalc_v1.2"

command = [
    sys.executable, "-m", "PyInstaller",
    "--noconfirm", "--clean",
    "--onefile", "--windowed",
    "--name", EXE_NAME,
    "--icon", "assets/icon.ico",
    # CoolProp has compiled modules and data files: collect all of them
    "--collect-all", "CoolProp",
    PROGRAM,
]

print("Running:", " ".join(command))
subprocess.check_call(command)
print(f"Done. The executable is dist/{EXE_NAME}.exe")
