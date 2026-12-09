from dataclasses import dataclass

@dataclass
class LinearDrag:
    _b: float = 0


# Validation for this ForceGenerator's parameters

    def __post_init__(self):
                if self._b < 0: # Drag coefficients are almost always positive. There are exceptions, but they are weird and unnecessary at this stage of development.
                    raise ValueError("Drag coefficient must be positive for conventional physics")

    @property
    def b(self):
        return self._b

    @b.setter
    def b(self, value):
        if value < 0: # See above
            raise ValueError("Drag coefficient must be positive for conventional physics.")

        self._b = value

    # Apply drag to particle
    def apply(self, particle):
        particle.apply_force(-self.b * particle.vel)

class QuadraticDrag:
    _c: float = 0

    # Validation for this ForceGenerator's parameters

    def __post_init__(self):
        if self._c < 0: # See LinearDrag.__post_init__ for explanation
            raise ValueError("Drag coefficient must be positive for conventional physics")

    @property
    def c(self):
        return self._c

    @c.setter
    def c(self, value):
        if value < 0: # See LinearDrag.__post_init__ for explanation
            raise ValueError("Drag coefficient must be positive for conventional physics.")

        self._c = value

    # Apply drag to particle
    def apply(self, particle):
        particle.apply_force(-self.c * particle.vel.magnitude() * particle.vel)
