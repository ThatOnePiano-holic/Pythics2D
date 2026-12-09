from dataclasses import dataclass
from math import sqrt, sin, cos, acos, atan2, pi, isclose

# Precision of Pi used within this module
pi = 3.141592

# FP tolerance within this module
global tolerance
tolerance = 1e-5

# Two-Dimensional Vector
@dataclass
class Vec2:

    # Coordinates of vector
    x: float
    y: float

# Manual definitions of basic arithmetic operations since vector operations differ slightly from normal

    # Addition
    def __add__(self, other: Vec2) -> Vec2:
        return Vec2(
            self.x + other.x,
            self.y + other.y
        )

    # Subtraction
    def __sub__(self, other: Vec2) -> Vec2:
        return Vec2(
            self.x - other.x,
            self.y - other.y
        )

    # Multiplication
    def __mul__(self, scalar: int):
        return Vec2(
            self.x * scalar,
            self.y * scalar
        )

    # Precise Division (float)
    def __truediv__(self, scalar: int):
        return Vec2(
            self.x / scalar,
            self.y / scalar
        )

    # Negation
    def __neg__(self):
        return Vec2(
            -self.x,
            -self.y,
            
        )

    def __rmul__(self, scalar: int) -> Vec2:
        return self.__mul__(scalar)


    @property
    def magnitude(self) -> float:
        return sqrt(self.x ** 2 + self.y ** 2)

    @property
    def squared_magnitude(self) -> float:
        return self.x ** 2 + self.y ** 2

    @property
    def angle(self) -> float:
        return atan2(self.y, self.x)

    def normalized(self) -> Vec2:
        return self / self.magnitude if self.magnitude != 0 else 0

    def dot(self, other: Vec2) -> float:
        assert isinstance(other, Vec2), "Dot product is for 2D vectors only"
        return self.x * other.x + self.y * other.y

    def cross(self, other: Vec2) -> float:
        assert isinstance(other, Vec2), "Cross product is for 2D vectors only"
        return self.x * other.y - self.y * other.x

    def angle_to(self, other: Vec2) -> float:
        return acos(self.dot(other) / self.magnitude * other.magnitude)

    def rotated(self, angle: float) -> Vec2:
        x = round(self.x * cos(angle) - self.y * sin(angle), ndigits=3)
        y = round(self.x * sin(angle) + self.y * cos(angle), ndigits=3)

        return Vec2(x, y)

    def project_onto(self, other: Vec2) -> Vec2:
        assert other.squared_magnitude != 0, "Cannot project onto a zero vector"
        return (self.dot(other) / other.squared_magnitude) * other

    def perpendicular(self) -> Vec2: # Counterclockwise perpendicular vector
        return Vec2(-self.y, self.x)

    def clockwise_perpendicular(self) -> Vec2: # Clockwise perpendicular vector
        return Vec2(self.y, -self.x)

    def distance_to(self, other: Vec2) -> Vec2:
        return (self - other).magnitude

    def distance2_to(self, other: Vec2) -> Vec2:
        return (self - other).squared_magnitude

    def lerp(self, other: Vec2, t: float) -> Vec2:
        return self + t*(other - self)

    def almost_equals(self, other: Vec2) -> bool:
        return (
        isclose(self.x, other.x, abs_tol=tolerance)
        and isclose(self.y, other.y, abs_tol=tolerance)
    )

    def is_zero(self):
        return (
        isclose(self.x, 0, abs_tol=tolerance)
        and isclose(self.y, 0, abs_tol=tolerance)
    )