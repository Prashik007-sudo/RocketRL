
import pytest

from backend.simulation.physics import calculate_acceleration
from backend.simulation.rocket import Rocket


def test_gravity_without_thrust():

    acceleration = calculate_acceleration(
        thrust=0,
        mass=1000
    )

    assert acceleration == pytest.approx(-9.81)


def test_thrust_equal_to_weight():

    acceleration = calculate_acceleration(
        thrust=9810,
        mass=1000
    )

    assert acceleration == pytest.approx(0.0)


def test_rocket_moves_upward():

    rocket = Rocket()

    state = rocket.step(throttle=1.0)

    assert state["altitude"] > 1000
    assert state["velocity"] > 0


def test_rocket_falls_without_thrust():

    rocket = Rocket()

    state = rocket.step(throttle=0.0)

    assert state["altitude"] < 1000
    assert state["velocity"] < 0


def test_invalid_throttle():

    rocket = Rocket()

    with pytest.raises(ValueError):
        rocket.step(throttle=1.5)
