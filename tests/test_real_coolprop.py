"""Checks against a textbook example with the REAL CoolProp library.

Skipped when CoolProp is not installed. Reference: Cengel and Boles,
ideal vapor-compression cycle with R-134a between 0.14 MPa and 0.8 MPa
(refrigerating effect about 143.7 kJ/kg, compressor work about 36.2 kJ/kg,
COP about 3.97). Tolerances are about 1 %.
"""

import pytest

from conftest import REAL_COOLPROP, load_program

pytestmark = pytest.mark.skipif(
    not REAL_COOLPROP, reason="real CoolProp is not installed"
)


def test_r134a_textbook_example():
    P = load_program()
    r = P.solve_cycle(P.Refrigerant("R134a"), p_evap=140.0, p_cond=800.0)
    assert r["q_evap"] == pytest.approx(143.7, abs=1.5)
    assert r["w"] == pytest.approx(36.2, abs=0.6)
    assert r["cop_cooling"] == pytest.approx(3.97, abs=0.06)


@pytest.mark.parametrize("text", ["R404A", "R410A", "R717", "R290"])
def test_blend_and_natural_names_work(text):
    P = load_program()
    fluid = P.Refrigerant(P.resolve_fluid_name(text))
    r = P.solve_cycle(fluid, 0.10 * fluid.p_crit, 0.40 * fluid.p_crit,
                      superheat=5.0)
    assert r["cop_cooling"] > 1.0
