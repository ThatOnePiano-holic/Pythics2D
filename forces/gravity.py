from engine.math.vector2 import Vec2

from dataclasses import dataclass, field


GForce = Vec2(0, -9.81) # Default gravitational acceleration

# 
@dataclass
class Gravity:
    gravity: Vec2 = field(default_factory=lambda: GForce.copy()) # Assigned gravitational acceleration vector

    # Apply gravitational force
    def apply(self, particle):
        particle.apply_force(self.gravity * particle.mass)

    # Update GForce with inputted value; this will affect all Gravity instances
    def change(self, g: float):
        global GForce

        # Update the global gravitational force vector.
        # Negative absolute value is used to ensure GForce is always a downward force
        GForce = Vec2(0, -abs(g))