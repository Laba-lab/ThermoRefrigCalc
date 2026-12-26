import importlib.util
import os
import sys
import types
from unittest.mock import MagicMock

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

PROGRAM_FILE = "ThermoRefrigCalc_v1.2.py"

# Headless machines may have no Tkinter: the tests never open a window.
try:
    import tkinter  # noqa: F401
except ImportError:
    _tk = types.ModuleType("tkinter")

    class _Window:
        def __init__(self, *args, **kwargs):
            pass

    _tk.Tk = _Window
    _tk.Toplevel = _Window

    for _name in ("ttk", "messagebox", "filedialog"):
        setattr(_tk, _name, MagicMock())
        sys.modules["tkinter." + _name] = getattr(_tk, _name)

    for _name in ("BOTH", "LEFT", "RIGHT", "TOP", "BOTTOM", "X", "Y", "E",
                  "W", "EW", "N", "NW", "END", "VERTICAL", "NONE", "WORD"):
        setattr(_tk, _name, _name)

    sys.modules["tkinter"] = _tk

    _backend = types.ModuleType("matplotlib.backends.backend_tkagg")
    _backend.FigureCanvasTkAgg = MagicMock()
    _backend.NavigationToolbar2Tk = MagicMock()
    sys.modules["matplotlib.backends.backend_tkagg"] = _backend

# Without CoolProp the program is still importable (stand-in module).
try:
    import CoolProp.CoolProp  # noqa: F401
    REAL_COOLPROP = True
except ImportError:
    from fake_coolprop import fake_props_si as _stub

    _package = types.ModuleType("CoolProp")
    _module = types.ModuleType("CoolProp.CoolProp")
    _module.PropsSI = _stub
    _package.CoolProp = _module
    _package.__version__ = "stub"
    sys.modules["CoolProp"] = _package
    sys.modules["CoolProp.CoolProp"] = _module
    REAL_COOLPROP = False

_program = None


def load_program():
    """Import the program file (its name contains a version number)."""

    global _program

    if _program is None:
        spec = importlib.util.spec_from_file_location(
            "program", os.path.join(ROOT, PROGRAM_FILE)
        )
        _program = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(_program)

    return _program


@pytest.fixture
def fake_coolprop(monkeypatch):
    """Use the stand-in property model instead of real CoolProp."""

    from fake_coolprop import fake_props_si

    monkeypatch.setattr(load_program(), "PropsSI", fake_props_si)
