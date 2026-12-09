from dataclasses import dataclass, field
from engine.math.vector2 import Vec2

@dataclass
class Particle: 
    pos: Vec2 = field(default_factory=lambda: Vec2(0, 0)) # Position
    vel: Vec2 = field(default_factory=lambda: Vec2(0, 0)) # Velocity
    accel: Vec2 = field(default_factory=lambda: Vec2(0, 0)) # Acceleration
    mass: float = 1                                       # Mass (m > 0)
    force: Vec2 = field(default_factory=lambda: Vec2(0, 0)) # Accumulated forces

    def __post_init__(self):
        if self.mass <= 0:
            raise ValueError("Mass must be positive for conventional particles.")
        
    # Validation of parameters
    @property
    def m(self):
        return self.mass

    @m.setter
    def m(self, value):
        if value <= 0:
            raise ValueError("Mass must be positive for conventional particles.")

        self.mass = value

    # Semi-Implicit Euler Integration
    def integrate(self, dt: float):
        # Augment accel. and velocity vectors by the time passed
        self.accel = self.force / self.mass
        a_vector = self.accel * dt
        self.vel = self.vel + a_vector
        v_vector = self.vel * dt

        self.pos = self.pos + v_vector
        self.force = Vec2(0, 0)
        return

    # Apply forces to particle; should only be called by Forces under normal circumstances
    def apply_force(self, force: Vec2):
        self.force += force