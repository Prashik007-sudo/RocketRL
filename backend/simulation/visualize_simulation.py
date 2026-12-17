
import matplotlib.pyplot as plt

from backend.simulation.rocket import Rocket


def main():

    # Create rocket
    rocket = Rocket(
        initial_altitude=1000,
        mass=1000,
        max_thrust=20000,
        dt=0.1
    )

    total_steps = 150

    # Store simulation data
    times = []
    altitudes = []
    velocities = []
    accelerations = []
    throttles = []

    # Run simulation
    for step in range(total_steps):

        # Manual throttle control
        if step < 50:
            throttle = 0.0

        elif step < 100:
            throttle = 0.6

        else:
            throttle = 0.8

        # Advance rocket simulation
        state = rocket.step(throttle)

        # Store values
        times.append(state["time"])
        altitudes.append(state["altitude"])
        velocities.append(state["velocity"])
        accelerations.append(state["acceleration"])
        throttles.append(state["throttle"])

        if state["crashed"]:
            print("Rocket crashed!")
            break

    print("Simulation completed.")
    print(f"Total simulation time: {times[-1]:.1f} seconds")
    print(f"Final altitude: {altitudes[-1]:.2f} m")
    print(f"Final velocity: {velocities[-1]:.2f} m/s")

    # Create three graphs
    fig, axes = plt.subplots(
        3, 1,
        figsize=(11, 10),
        sharex=True
    )

    # Graph 1: Altitude vs Time
    axes[0].plot(times, altitudes, label="Altitude")
    axes[0].set_title("Rocket Altitude vs Time")
    axes[0].set_ylabel("Altitude (m)")
    axes[0].grid(True)
    axes[0].legend()

    # Graph 2: Velocity vs Time
    axes[1].plot(times, velocities, label="Velocity")
    axes[1].set_title("Rocket Velocity vs Time")
    axes[1].set_ylabel("Velocity (m/s)")
    axes[1].grid(True)
    axes[1].legend()

    # Graph 3: Acceleration vs Time
    axes[2].plot(
        times,
        accelerations,
        label="Acceleration"
    )
    axes[2].set_title("Rocket Acceleration vs Time")
    axes[2].set_xlabel("Time (seconds)")
    axes[2].set_ylabel("Acceleration (m/s²)")
    axes[2].grid(True)
    axes[2].legend()

    # Adjust graph spacing
    plt.tight_layout()

    # Display graphs
    plt.show()


if __name__ == "__main__":
    main()
