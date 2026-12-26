# ThermoRefrigeration

Refrigeration and heat pump cycle calculator with CoolProp refrigerant data (desktop program).

Part of the **ThermoCalc** family of thermodynamic calculators by Josip Labetic: process calculator, ideal-gas cycles, Rankine and refrigeration. A browser version of this calculator (Refrigeration calculator) is in the ThermoCalc web app: https://YOUR-APP-NAME.streamlit.app (replace with your address).

## Download

Windows users do not need Python: download `ThermoRefrigCalc_v1.2.exe` from the [latest release](../../releases/latest) and run it. The file is not signed, so Windows may show a warning on the first start.

## Features

- **Refrigeration cycle** and **heat pump cycle** (same thermodynamics, different useful effect and capacity basis).
- Configurations: single-stage; single-stage with internal (suction-line) heat exchanger; two-stage with flash-tank economizer.
- About 60 refrigerants in a list (R22, R12, R134a, R32, R404A, R407C, R410A, R507A, HFOs such as R1234yf and R1234ze(E), ammonia R717, propane R290, isobutane R600a, CO2 R744 and more). Any other CoolProp fluid name or a mixture string can be typed.
- Blends: temperature glide handled (dew-point and bubble-point temperatures).
- Inputs: evaporating and condensing temperature or pressure, superheat, subcooling, compressor isentropic efficiency, motor efficiency, capacity (kW) or mass flow.
- Results: compressor work, refrigerating effect, condenser heat, COP for cooling and heating, Carnot COP and second-law efficiency, pressure ratio, discharge temperature, volumetric capacity, power and suction volume flow.
- Warnings for high discharge temperature, high pressure ratio and sub-atmospheric evaporating pressure.
- Diagrams: **p-h** (log pressure), **T-s** and **h-s** (with optional background isobars). Save as PNG, JPEG, PDF or SVG.
- Export of all results to CSV.

## Example

R134a, refrigeration cycle, evaporating pressure 1.4 bar, condensing pressure 8 bar, everything else empty. The COP for cooling is about 3.97.

## Run from source

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python ThermoRefrigCalc_v1.2.py
```

On macOS and Linux activate with `source .venv/bin/activate`. Tkinter must be available (it is part of the standard Python installer for Windows and macOS).

## Build the Windows executable

Locally:

```
pip install -r requirements-dev.txt
python build_exe.py
```

The file `dist/ThermoRefrigCalc_v1.2.exe` is created.

With GitHub Actions: open the **Actions** tab and run **Build Windows executable**, or push a tag. The executable is attached to the release of that tag:

```
git tag v1.2
git push origin v1.2
```

When the program file is renamed (new version number), change `PROGRAM` and `EXE_NAME` in `build_exe.py`.

## Tests

```
pip install -r requirements-dev.txt
pytest
```

Most tests use a simple stand-in property model, so they check the logic of the solver, the diagrams and the exports. The tests in `tests/test_real_coolprop.py` compare the results with a textbook example using real CoolProp.

## Limits

- Subcritical cycles only; transcritical CO2 is not supported.
- No pressure drops in pipes and heat exchangers.
- Blends other than R404A, R407C, R410A and R507A can be entered as CoolProp mixture strings, for example `HEOS::R32[0.697615]&R125[0.302385]`.
- Some less common fluids may fail outside the range of their equation of state; the program then shows CoolProp's message.

The results are engineering estimates. Check important results against another source.

## Credits and licence

Author: Josip Labetic. Developed with the assistance of Perplexity AI.

Refrigerant properties: CoolProp. Diagrams: Matplotlib. Interface: Tkinter.

Licensed under the MIT licence, see `LICENSE`.

## Changelog

## v1.2
- Internal heat exchanger, two-stage cycle with flash-tank economizer, background isobars in the h-s diagram.

## v1.1
- h-s (Mollier) diagram added.

## v1.0
- First version: refrigeration and heat pump cycles, CoolProp refrigerant properties, p-h and T-s diagrams, CSV export.
