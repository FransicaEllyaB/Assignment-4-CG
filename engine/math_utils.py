import math

class Vector3:
    """
    A 3D vector class supporting basic arithmetic operations.

    This class represents a point or direction in 3D space and provides
    common vector operations used throughout the animation engine.

    Attributes:
        x (float): The x-coordinate of the vector.
        y (float): The y-coordinate of the vector.
        z (float): The z-coordinate of the vector.
    """

    def __init__(self, x, y, z):
        """
        Initialize the vector with x, y, z coordinates.

        Args:
            x (float): The x-coordinate.
            y (float): The y-coordinate.
            z (float): The z-coordinate.
        """
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        """
        Return the vector addition of self and other.

        Args:
            other (Vector3): The vector to add.

        Returns:
            Vector3: A new vector representing the sum.
        """
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        """
        Return the vector subtraction of self and other.

        Args:
            other (Vector3): The vector to subtract.

        Returns:
            Vector3: A new vector representing the difference.
        """
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar):
        """
        Return a new vector scaled by the given scalar.

        Args:
            scalar (float): The scaling factor.

        Returns:
            Vector3: A new scaled vector.
        """
        return Vector3(self.x * scalar, self.y * scalar, self.z * scalar)

    def __truediv__(self, scalar):
        """
        Return a new vector divided by the given scalar.

        Args:
            scalar (float): The divisor.

        Returns:
            Vector3: A new divided vector.

        Raises:
            ZeroDivisionError: If scalar is zero.
        """
        return Vector3(self.x / scalar, self.y / scalar, self.z / scalar)

    def length(self):
        """
        Calculate the magnitude (Euclidean length) of the vector.

        Returns:
            float: The length of the vector using the formula sqrt(x² + y² + z²).
        """
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalize(self):
        """
        Return a normalized (unit length) version of this vector.

        A normalized vector has the same direction but a length of 1.
        If the vector has zero length, returns a zero vector.

        Returns:
            Vector3: A unit vector in the same direction, or zero vector if length is zero.
        """
        l = self.length()
        if l == 0: return Vector3(0, 0, 0)
        return self / l

    def to_tuple(self):
        """
        Return the vector coordinates as a tuple (x, y, z).

        Returns:
            tuple: A 3-tuple of (x, y, z) coordinates.
        """
        return (self.x, self.y, self.z)

    def __repr__(self):
        """
        Return a string representation of the vector.

        Returns:
            str: String in the format "Vector3(x, y, z)" with 2 decimal places.
        """
        return f"Vector3({self.x:.2f}, {self.y:.2f}, {self.z:.2f})"

def rotate_x(point, angle):
    """
    Rotate a point around the X axis using Euler rotation.

    This applies a rotation matrix around the X axis, leaving the x-coordinate
    unchanged while rotating the y and z coordinates.

    Args:
        point (Vector3): The point to rotate.
        angle (float): The rotation angle in degrees.

    Returns:
        Vector3: A new rotated point.
    """
    rad = math.radians(angle)
    c = math.cos(rad)
    s = math.sin(rad)
    y = point.y * c - point.z * s
    z = point.y * s + point.z * c
    return Vector3(point.x, y, z)

def rotate_y(point, angle):
    """
    Rotate a point around the Y axis using Euler rotation.

    This applies a rotation matrix around the Y axis, leaving the y-coordinate
    unchanged while rotating the x and z coordinates.

    Args:
        point (Vector3): The point to rotate.
        angle (float): The rotation angle in degrees.

    Returns:
        Vector3: A new rotated point.
    """
    rad = math.radians(angle)
    c = math.cos(rad)
    s = math.sin(rad)
    x = point.x * c + point.z * s
    z = -point.x * s + point.z * c
    return Vector3(x, point.y, z)

def rotate_z(point, angle):
    """
    Rotate a point around the Z axis using Euler rotation.

    This applies a rotation matrix around the Z axis, leaving the z-coordinate
    unchanged while rotating the x and y coordinates.

    Args:
        point (Vector3): The point to rotate.
        angle (float): The rotation angle in degrees.

    Returns:
        Vector3: A new rotated point.
    """
    rad = math.radians(angle)
    c = math.cos(rad)
    s = math.sin(rad)
    x = point.x * c - point.y * s
    y = point.x * s + point.y * c
    return Vector3(x, y, point.z)

def project(point, width, height, fov, viewer_distance):
    """
    Project a 3D point to 2D screen coordinates using perspective projection.

    This function performs a simple perspective projection where objects farther
    from the camera appear smaller. The projection formula accounts for the
    field of view (fov) and viewer distance.

    Args:
        point (Vector3): The 3D point in camera space to project.
        width (int): The screen width in pixels.
        height (int): The screen height in pixels.
        fov (float): Field of view scaling factor (larger = wider view).
        viewer_distance (float): Distance of the viewer from the projection plane.

    Returns:
        tuple: A 2-tuple of (x, y) screen coordinates as integers.
            The origin (0, 0) is at the top-left corner.
    """
    factor = fov / (viewer_distance + point.z)
    x = point.x * factor + width / 2
    y = -point.y * factor + height / 2
    return (int(x), int(y))
