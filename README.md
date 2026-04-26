# Collision-of-Balls

A straightforward 2D physics simulation built with Python and Pygame. This project demonstrates foundational physics concepts including gravity, friction, boundary constraints, and elastic collisions between circular objects.

## Features

* **Vector-Based Movement:** Utilizes `pygame.math.Vector2` for calculating positions, velocities, and collision responses.
* **Environmental Forces:** Simulates continuous gravity, air friction, and ground friction.
* **Elastic Collisions:** Calculates realistic bounce trajectories and momentum transfer between objects of different masses using 1D elastic collision formulas.
* **Boundary Management:** Keeps objects contained within the 800x600 window with customizable energy loss (elasticity) upon wall impacts.
* **Real-time Metrics:** Displays a live counter of total collisions occurring during the runtime.

## Requirements

* Python 3.x
* Pygame library

## Installation

1. Ensure Python is installed on your system.
2. Install the required Pygame dependency using pip:

```bash
pip install pygame
```

## Usage

Save the source code to a file (e.g., `main.py`) and run it via the command line:

```bash
python main.py
```

A window will open displaying the physics simulation. Close the window to terminate the program.

## Customization

You can easily modify the parameters within the codebase to change the simulation's behavior:

* **Physics Constants:** Adjust `self.gravity`, `self.elasticity`, `self.air_friction`, and `self.ground_friction` within the `Circle` class `__init__` method to alter the environmental rules.
* **Add Objects:** The `balls` list initializes the objects in the simulation. You can add more instances of the `Circle` class by providing `(position, velocity, radius, mass)`.
* **Stress Testing:** A large array of sample circles is provided in the comments. Uncomment these lines to test the engine's performance with a high volume of colliding objects.
