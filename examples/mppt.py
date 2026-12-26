"""Reproduce both operating points in the GitHub profile graphic.

Run with Python 3.8+ using "python examples/mppt.py". No dependencies.
Model and interactive controls: https://wanchenrui.github.io/lab/mppt/

Two series PV modules at fixed irradiance (1000 and 350 W/m²), with ideal
bypass diodes. Each module's voltage is linear between its short-circuit,
knee and open-circuit points. This static illustration omits converter
dynamics, losses, temperature effects and noise. Power is in watts.
"""

from typing import NamedTuple


class Point(NamedTuple):
    voltage: float
    power: float


def module_voltage(current, isc):
    """Voltage at a given string current, including the ideal bypass."""
    if current >= isc:
        return 0.0
    if current >= 0.9 * isc:
        return 32.0 * (isc - current) / (0.1 * isc)
    return 40.0 - 8.0 * current / (0.9 * isc)


def string_curve(shaded_irradiance=350.0):
    """Build voltage and current pairs at all changes of slope."""
    if not 0 < shaded_irradiance <= 1000:
        raise ValueError("Expected irradiance in (0, 1000] W/m²")
    currents = (8.0, 8.0 * shaded_irradiance / 1000.0)
    knots = {0.0, *currents, *(0.9 * isc for isc in currents)}
    return [
        (sum(module_voltage(i, isc) for isc in currents), i)
        for i in sorted(knots, reverse=True)
    ]


def sample(curve, voltage):
    """Interpolate current at the requested string voltage, then form V × I."""
    for (v0, i0), (v1, i1) in zip(curve, curve[1:]):
        if v0 <= voltage <= v1:
            current = i0 + (i1 - i0) * (voltage - v0) / (v1 - v0)
            return Point(voltage, voltage * current)
    raise ValueError("Voltage outside the modeled string range")


def perturb_and_observe(curve, start):
    """Return the best of the last four samples after 240 one-volt steps."""
    direction = 1
    samples = [sample(curve, start)]
    for _ in range(240):
        previous = samples[-1]
        if previous.voltage <= 0:
            direction = 1
        elif previous.voltage >= 80:
            direction = -1
        voltage = min(80, max(0, previous.voltage + direction))
        candidate = sample(curve, voltage)
        if candidate.power <= previous.power:
            direction *= -1
        samples.append(candidate)
    return max(samples[-4:], key=lambda pt: pt.power)


if __name__ == "__main__":
    curve = string_curve()
    scan = max((sample(curve, i / 2) for i in range(161)), key=lambda pt: pt.power)
    for start in (60, 16):
        point = perturb_and_observe(curve, start)
        print(
            f"P&O from {start} V -> {point.voltage:.0f} V, {point.power:.2f} W"
            f" (gap to scan: {scan.power - point.power:.2f} W)"
        )
    print(f"0.5 V scan -> {scan.voltage:.0f} V, {scan.power:.2f} W")
