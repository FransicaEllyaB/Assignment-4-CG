from animation.interpolator import interpolate_pose
from engine.math_utils import Vector3

class Animator:
    """
    Handles animation playback and blending for a skeleton.
    """
    def __init__(self, skeleton):
        """
        Initialize the animator.
        
        Args:
            skeleton (Skeleton): The skeleton to animate.
        """
        self.skeleton = skeleton
        self.current_animation = None
        self.current_time = 0.0
        self.interpolation_method = "linear" # "linear" or "spline"
        self.blending = False
        self.blend_time = 0.0
        self.blend_duration = 0.5
        self.previous_pose = None # For blending

    def play(self, animation, blend_duration=0.5):
        """
        Start playing an animation, optionally blending from the current state.
        
        Args:
            animation (Animation): The animation to play.
            blend_duration (float): Duration of the blend transition in seconds.
        """
        if self.current_animation == animation:
            return
            
        if self.current_animation:
            # Start blending
            self.blending = True
            self.blend_time = 0.0
            self.blend_duration = blend_duration
            # Capture current pose as previous pose
            self.previous_pose = self._capture_current_pose()
        
        self.current_animation = animation
        self.current_time = 0.0

    def update(self, dt):
        """
        Update the animation state and apply poses to the skeleton.

        Args:
            dt (float): Delta time in seconds.
        """
        if not self.current_animation:
            return

        self.current_time += dt
        
        # Handle looping
        if self.current_time > self.current_animation.duration:
            if self.current_animation.loop:
                self.current_time %= self.current_animation.duration
            else:
                self.current_time = self.current_animation.duration

        # Get current keyframes
        keyframes = self.current_animation.keyframes
        if not keyframes:
            return

        # TODO: Implement Animation Playback Logic
        # 1. Find the current keyframes (k1, k2) based on self.current_time
        #    - Iterate through self.current_animation.keyframes
        #    - Find i such that keyframes[i].time <= current_time <= keyframes[i+1].time
        # 2. Calculate interpolation factor t (0.0 to 1.0)
        #    - t = (current_time - k1.time) / (k2.time - k1.time)
        
        # Placeholder values to prevent crash before implementation
        k1 = keyframes[0]
        k2 = keyframes[-1]
        t = 0.0
        idx = 0
        
        # Interpolate
        prev_k = keyframes[idx - 1] if idx > 0 else keyframes[-1]
        next_k = keyframes[idx + 2] if idx + 2 < len(keyframes) else keyframes[0]
        
        current_pose = interpolate_pose(
            k1.poses, k2.poses, t, 
            self.interpolation_method, 
            prev_k.poses if self.interpolation_method == "spline" else None, 
            next_k.poses if self.interpolation_method == "spline" else None
        )
        
        # Handle Blending
        if self.blending:
            self.blend_time += dt
            blend_t = self.blend_time / self.blend_duration
            if blend_t >= 1.0:
                self.blending = False
                blend_t = 1.0
            
            # Blend between previous_pose and current_pose
            current_pose = interpolate_pose(self.previous_pose, current_pose, blend_t, "linear")

        # Apply to skeleton
        self._apply_pose(current_pose)
        self.skeleton.update()

    def _capture_current_pose(self):
        pose = {}
        for joint in self.skeleton.joints:
            pose[joint.name] = joint.rotation
        return pose

    def _apply_pose(self, pose):
        for name, rotation in pose.items():
            joint = self.skeleton.get_joint(name)
            if joint:
                joint.rotation = rotation
