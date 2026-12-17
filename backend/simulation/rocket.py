
from backend.simulation.physics import (
    calculate_acceleration,
    calculate_new_velocity,
    calculate_new_altitude,
)


class Rocket:

    def __init__(
        self,
        initial_altitude=1000.0,
        mass=1000.0,
        max_thrust=20000.0,
        dt=0.1
    ):

        if initial_altitude <= 0:
            raise ValueError("Initial altitude must be positive.")

        if mass <= 0 or max_thrust < 0 or dt <= 0:
            raise ValueError("Invalid rocket configuration.")

        self.altitude = initial_altitude
        self.velocity = 0.0

        self.mass = mass
        self.max_thrust = max_thrust

        self.dt = dt
        self.time = 0.0

        self.throttle = 0.0
        self.acceleration = 0.0
        self.crashed = False

    def step(self, throttle=0.0):

        if self.crashed:
            raise RuntimeError("Simulation has already ended.")

        if not 0.0 <= throttle <= 1.0:
            raise ValueError("Throttle must be between 0 and 1.")

        self.throttle = throttle

        # Calculate engine thrust
        thrust = self.throttle * self.max_thrust

        # Calculate acceleration
        self.acceleration = calculate_acceleration(
            thrust,
            self.mass
        )

        # Calculate new altitude and velocity
        new_altitude = calculate_new_altitude(
            self.altitude,
            self.velocity,
            self.acceleration,
            self.dt
        )

        new_velocity = calculate_new_velocity(
            self.velocity,
            self.acceleration,
            self.dt
        )

        # Update simulation time
        self.time += self.dt

        # Detect ground collision
        if new_altitude <= 0:

            self.altitude = 0.0
            self.velocity = new_velocity
            self.crashed = True

        else:

            self.altitude = new_altitude
            self.velocity = new_velocity

        return self.get_state()

    def get_state(self):

        return {
            "time": self.time,
            "altitude": self.altitude,
            "velocity": self.velocity,
            "acceleration": self.acceleration,
            "mass": self.mass,
            "throttle": self.throttle,
            "crashed": self.crashed
        }
