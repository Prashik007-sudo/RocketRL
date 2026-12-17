
import numpy as np


GRAVITY = 9.81


def calculate_acceleration(thrust, mass, gravity=GRAVITY):
    """
    Calculate rocket acceleration using Newton's second law.

    Upward direction is considered positive.
    """

    if mass <= 0:
        raise ValueError("Mass must be greater than zero.")

    if not np.isfinite(thrust) or not np.isfinite(mass):
        raise ValueError("Thrust and mass must be finite numbers.")

    net_force = thrust - (mass * gravity)

    acceleration = net_force / mass

    return acceleration


def calculate_new_velocity(current_velocity, acceleration, dt):
    """
    Calculate new velocity using acceleration.
    """

    new_velocity = current_velocity + acceleration * dt

    return new_velocity


def calculate_new_altitude(current_altitude, current_velocity,
                           acceleration, dt):
    """
    Calculate new altitude using the kinematic equation.
    """

    new_altitude = (
        current_altitude
        + current_velocity * dt
        + 0.5 * acceleration * (dt ** 2)
    )

    return new_altitude
