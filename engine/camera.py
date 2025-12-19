import math
from engine.math_utils import Vector3, rotate_y, rotate_x

class Camera:
    """
    Orbit camera that rotates around a target point (0,0,0).
    """
    def __init__(self, distance=10.0, pitch=20.0, yaw=0.0):
        """
        Initialize the camera.
        
        Args:
            distance (float): Distance from the target.
            pitch (float): Vertical angle in degrees.
            yaw (float): Horizontal angle in degrees.
        """
        self.distance = distance
        self.pitch = pitch
        self.yaw = yaw
        self.target = Vector3(0, 0, 0)

    def update(self):
        """
        Update and return the camera's position based on its spherical coordinates.
        
        Returns:
            Vector3: The calculated camera position.
        """
        pitch_rad = math.radians(self.pitch)
        yaw_rad = math.radians(self.yaw)

        y = self.distance * math.sin(pitch_rad)
        h_dist = self.distance * math.cos(pitch_rad)
        
        x = h_dist * math.sin(yaw_rad)
        z = -h_dist * math.cos(yaw_rad)

        return Vector3(x, y, z) + self.target

    def rotate(self, d_pitch, d_yaw):
        """
        Rotate the camera by the given delta amounts.
        
        Args:
            d_pitch (float): Change in pitch (degrees).
            d_yaw (float): Change in yaw (degrees).
        """
        self.pitch += d_pitch
        self.yaw += d_yaw
        
        # Clamp pitch to avoid flipping
        self.pitch = max(-89, min(89, self.pitch))

    def zoom(self, amount):
        """
        Zoom the camera in or out.
        
        Args:
            amount (float): Amount to zoom (positive zooms in, negative out).
        """
        self.distance -= amount
        self.distance = max(2.0, min(50.0, self.distance))
