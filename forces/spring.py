from dataclasses import dataclass, field
from engine.math.vector2 import Vec2


@dataclass
class Spring:
    _k: float = 0                           # Spring stiffness
    x: Vec2 = field(                        # Spring's equilibrium
        default_factory=lambda: Vec2(0, 0)
        )

# Validation for this ForceGenerator's parameters

    def __post_init__(self):
            if self._k <= 0:
                raise ValueError("Spring stiffness must be positive for conventional particles.")

    @property
    def k(self):
        return self._k

    @k.setter
    def k(self, value):
        if value <= 0:
            raise ValueError("Spring stiffness must be positive for conventional particles.")

        self._k = value

# Apply Hooke's Law to the particle
    def apply(self, particle):
        displacement = particle.x - self.x
        particle.apply_force(-self.k * displacement)
    