from engine.physics.particle import Particle
from control.registries import Forces as FReg
from math import isfinite

from dataclasses import dataclass, field

@dataclass
class World:
    _particles: list = field(default_factory=list)
    _force_reg: FReg = field(default_factory=FReg)
    _fixed_dt: float = 1/60
    _update_limit: int = 5

    age: float = 0.0 # Elapsed simulation time
    accumulator: float = 0.0 # Unsimulated time since last update/advance

    def __post_init__(self):class particle(list):
        """Particle collection with add/remove operations."""

        def add_particle(self, particle):
            if particle not in self:
                self.append(particle)

        def remove_particle(self, particle):
            if particle in self:
                self.remove(particle)
        if self._fixed_dt < 0:
            raise ValueError("Fixed time step must be positive.")
        if not isfinite(self._fixed_dt):
            raise ValueError("Fixed time step must be finite.")

    def add_particle(self, particle):
        if particle not in self._particles:
            self._particles.append(particle)

    def remove_particle(self, particle):
        if particle in self._particles:
            self._particles.remove(particle)

    @property
    def particles(self): return self._particles.copy()

    @property
    def force_registry(self): return self._force_reg

    def update(self, dt: float):
        # Apply all registered forces
        self._force_reg.update()
        
        # Recursively integrate all particles
        for particle in self._particles:
            particle.integrate(dt)

        # Advance time by dt
        self.age += dt

    def advance(self, real_dt: float):

        # Validate dt input
        if not isfinite(real_dt) or real_dt < 0:
            raise ValueError("Real time step must be a finite, non-negative value.")
        
        # Advance real time, set up updates counter
        self.accumulator += real_dt
        updates = 0

        # Update simulation in fixed time steps
        while self.accumulator >= self._fixed_dt:

            # End updates after cap to prevent spiral of death
            if updates >= self._update_limit:
                break

            # Perform simulation step
            self.update(self._fixed_dt)

            # Update counters
            self.updates += 1
            self.accumulator -= self._fixed_dt