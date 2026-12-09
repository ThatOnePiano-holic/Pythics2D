from dataclasses import dataclass, field

from engine.forces.gravity import GForce
from engine.math.vector2 import Vec2

@dataclass
class Buoyancy:
    _d: float = 0
    _v: float = 0
    g: Vec2 = GForce

    # Validation for this ForceGenerator's parameters
    def __post_init__(self):
        if self._d < 0: # Density cannot physically be negative in reality
            raise ValueError(f"Fluid density must be positive. Found {self._d}")
        elif self._v < 0: # Volume cannot be negative in reality
            raise ValueError(f"Displaced volume must be positive. Found {self._v}")

    @property
    def d(self):
        return self._d
    
    @property
    def v(self): return self._v

    @d.setter
    def d(self, value):
        if value < 0: # Density cannot physically be negative in reality
            raise ValueError(f"Fluid density must be positive. Found {self._d}")

        self._d = value
    
    @v.setter
    def v(self, value):
        if value < 0: # Volume cannot be negative in reality
           raise ValueError(f"Displaced volume must be positive. Found {self._v}")

        self._d = value 

    # Apply Archimedes' Principle to particle
    def apply(self, particle):
        particle.apply_force(self.d * self.v * -self.g)