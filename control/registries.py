from dataclasses import dataclass, field

from engine.forces import *

@dataclass
class Forces:
    '''
    Active list of all registered forces to be used within the simulation.
    Includes methods to manage the registry and to apply the forces to their paired Particle.
    '''
    forces: list = field(default_factory=list)

    def add(self, generator, particle):
        if (generator, particle) not in self.forces:
            self.forces.append((generator, particle))
    def remove(self, particle, generator):
        if (generator, particle) in self.forces:
            self.forces.remove((generator, particle))
    def clear(self):
        self.forces = []
    def update(self):
        for generator, particle in self.forces:
            generator.apply(particle)

