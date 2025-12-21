from engine.math_utils import Vector3
import math

class IKSolver:
    """
    Implements Inverse Kinematics using Gradient Descent (CCD-like approach).

    This solver iteratively adjusts joint rotations to position an end effector
    (e.g., a hand) at a target location. It uses gradient descent by sampling
    small rotation changes along each axis and moving in the direction that
    reduces the distance to the target.

    Attributes:
        skeleton (Skeleton): The skeleton structure to manipulate.
        chain (list): List of Joint objects forming the IK chain, from end effector
            to root (e.g., [Hand, Elbow, Shoulder]).
        target (Vector3): The target position in world space.
        iterations (int): Maximum number of solving iterations per frame.
        tolerance (float): Distance threshold for convergence (in world units).
        learning_rate (float): Rotation step size in degrees for gradient descent.
    """

    def __init__(self, skeleton):
        """
        Initialize the IK solver.

        Args:
            skeleton (Skeleton): The skeleton to operate on.
        """
        self.skeleton = skeleton
        self.chain = [] # List of joints in the IK chain
        self.target = Vector3(0, 0, 0)
        self.iterations = 50
        self.tolerance = 0.1
        self.learning_rate = 5.0 # Degrees per step

    def set_chain(self, end_effector_name, length):
        """
        Define the kinematic chain for IK.

        The chain is built by traversing up the skeleton hierarchy from the end
        effector, including the specified number of ancestor joints.

        Args:
            end_effector_name (str): Name of the end effector joint (e.g., "R_Hand").
            length (int): Number of ancestors to include in the chain (not counting
                the end effector itself). For example, length=2 for a hand would
                include [Hand, Elbow, Shoulder].
        """
        self.chain = []
        current = self.skeleton.get_joint(end_effector_name)
        if not current:
            return
        
        self.chain.append(current)
        for _ in range(length):
            if current.parent:
                current = current.parent
                self.chain.append(current)

    def solve(self, target):
        """
        Solve IK to reach the target position using gradient descent.

        This method iteratively adjusts joint rotations to minimize the distance
        between the end effector and the target. For each joint in the chain,
        it samples small rotation changes on each axis (x, y, z) and applies
        the change that most reduces the distance to the target.

        The algorithm:
        1. Check if end effector is within tolerance of target (early exit)
        2. For each joint in the chain (excluding end effector):
           a. For each rotation axis (x, y, z):
              - Sample rotation +learning_rate
              - Sample rotation -learning_rate
              - Apply the rotation that reduces distance most
        3. Repeat for max iterations or until convergence

        Args:
            target (Vector3): The target position in world space.

        Note:
            The skeleton is updated multiple times per iteration for distance
            calculations. This is computationally expensive but ensures accuracy.
        """
        self.target = target
        if not self.chain:
            return
            
        end_effector = self.chain[0]

        for _ in range(self.iterations):
            self.skeleton.update()
            current_pos = end_effector.global_position
            dist = (current_pos - self.target).length()
            if dist < self.tolerance:
                break
            
            for joint in self.chain[1:]:
                for axis in ['x', 'y', 'z']:
                    current_rot = getattr(joint.rotation, axis)
                    
                    setattr(joint.rotation, axis, current_rot + self.learning_rate)
                    self.skeleton.update()
                    dist_pos = (end_effector.global_position - self.target).length()
                    
                    setattr(joint.rotation, axis, current_rot - self.learning_rate)
                    self.skeleton.update()
                    dist_neg = (end_effector.global_position - self.target).length()
                    
                    if dist_pos < dist_neg:
                        setattr(joint.rotation, axis, current_rot + self.learning_rate)
                    elif dist_neg < dist:
                        setattr(joint.rotation, axis, current_rot - self.learning_rate)
                    else:
                        setattr(joint.rotation, axis, current_rot)
