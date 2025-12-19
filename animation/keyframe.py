class Keyframe:
    """
    Represents a single pose at a specific time in an animation.

    A keyframe defines the exact rotations for one or more joints at a specific
    timestamp. The animator interpolates between keyframes to create smooth motion.

    Attributes:
        time (float): The timestamp of this keyframe in seconds.
        poses (dict): Dictionary mapping joint names (str) to rotation vectors (Vector3).
            Each Vector3 contains Euler angles in degrees (x, y, z).
    """

    def __init__(self, time, poses):
        """
        Initialize a keyframe.

        Args:
            time (float): The time stamp for this keyframe in seconds.
            poses (dict): A dictionary mapping joint names (str) to rotation vectors (Vector3).
                Example: {"Hips": Vector3(0, 0, 0), "L_Shoulder": Vector3(20, 0, 10)}
        """
        self.time = time
        self.poses = poses # Dictionary of joint_name -> Vector3 (rotation)

class Animation:
    """
    Represents a sequence of keyframes defining a motion.

    An animation contains multiple keyframes that define poses at specific times.
    The Animator class interpolates between these keyframes to produce smooth
    motion over the animation's duration.

    Attributes:
        name (str): The name identifier for this animation (e.g., "Walk", "Run").
        duration (float): Total duration of the animation in seconds.
        loop (bool): Whether the animation should loop back to the start when finished.
        keyframes (list): List of Keyframe objects, automatically sorted by time.
    """

    def __init__(self, name, duration, loop=True):
        """
        Initialize an animation.

        Args:
            name (str): Name of the animation (used for identification).
            duration (float): Total duration of the animation in seconds.
            loop (bool, optional): Whether the animation should loop continuously.
                Defaults to True.
        """
        self.name = name
        self.duration = duration
        self.loop = loop
        self.keyframes = []

    def add_keyframe(self, keyframe):
        """
        Add a keyframe to the animation and automatically sort by time.

        Keyframes are kept in chronological order to ensure proper interpolation
        during playback. Multiple keyframes can be added in any order.

        Args:
            keyframe (Keyframe): The keyframe to add to this animation.
        """
        self.keyframes.append(keyframe)
        self.keyframes.sort(key=lambda k: k.time)
