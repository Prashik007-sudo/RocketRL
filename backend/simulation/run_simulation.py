
from backend.simulation.rocket import Rocket


def main():

    # Create a rocket
    rocket = Rocket(
        initial_altitude=1000,
        mass=1000,
        max_thrust=20000,
        dt=0.1
    )

    total_steps = 150

    print("\nROCKET SIMULATION STARTED")
    print("-" * 75)

    print(
        f"{'Time':>8} "
        f"{'Altitude':>12} "
        f"{'Velocity':>12} "
        f"{'Acceleration':>15} "
        f"{'Throttle':>12}"
    )

    print("-" * 75)

    for step in range(total_steps):

        # Manually control engine throttle
        if step < 50:
            throttle = 0.0

        elif step < 100:
            throttle = 0.6

        else:
            throttle = 0.8

        # Advance simulation
        state = rocket.step(throttle)

        # Print telemetry every second
        if (step + 1) % 10 == 0:

            print(
                f"{state['time']:8.1f} "
                f"{state['altitude']:12.2f} "
                f"{state['velocity']:12.2f} "
                f"{state['acceleration']:15.2f} "
                f"{state['throttle']:12.2f}"
            )

        if state["crashed"]:
            print("\nROCKET CRASHED!")
            break

    print("-" * 75)
    print("SIMULATION COMPLETED")


if __name__ == "__main__":
    main()
