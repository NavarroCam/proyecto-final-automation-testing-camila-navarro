"""Ejecuta las features de Behave desde Pytest (clase 14, tarea 5)."""
import subprocess
import sys

import pytest


def correr_behave(*argumentos):
    """Lanza behave como subproceso y devuelve el resultado."""
    return subprocess.run(
        [sys.executable, "-m", "behave", *argumentos],
        capture_output=True,
        text=True,
    )


@pytest.mark.bdd
@pytest.mark.smoke
def test_behave_smoke():
    r = correr_behave("-t", "@smoke", "-f", "pretty", "-f", "json", "-o", "reports/behave_smoke.json")
    print(r.stdout)
    assert r.returncode == 0, "Falló algún escenario @smoke de Behave"


@pytest.mark.bdd
@pytest.mark.regression
def test_behave_regression():
    r = correr_behave("-t", "@regression", "-f", "pretty", "-f", "json", "-o", "reports/behave_regression.json")
    print(r.stdout)
    assert r.returncode == 0, "Falló algún escenario @regression de Behave"
