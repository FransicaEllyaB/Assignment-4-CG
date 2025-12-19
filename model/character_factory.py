from model.joint import Joint
from model.skeleton import Skeleton
from engine.math_utils import Vector3

def create_character():
    """
    Factory function to create the character skeleton.
    
    Returns:
        Skeleton: A fully assembled character skeleton.
    """
    # Root (Hips)
    root = Joint("Hips", Vector3(0, 2, 0))
    
    # Spine
    spine = Joint("Spine", Vector3(0, 1.0, 0), root)
    head = Joint("Head", Vector3(0, 1.0, 0), spine)
    
    # Left Arm
    l_shoulder = Joint("L_Shoulder", Vector3(-0.5, 0.8, 0), spine) # Attached to spine, offset left
    l_elbow = Joint("L_Elbow", Vector3(-0.5, -0.8, 0), l_shoulder) # Down
    l_hand = Joint("L_Hand", Vector3(0, -1.0, 0), l_elbow)
    
    # Right Arm
    r_shoulder = Joint("R_Shoulder", Vector3(0.5, 0.8, 0), spine)
    r_elbow = Joint("R_Elbow", Vector3(0.5, -0.8, 0), r_shoulder)
    r_hand = Joint("R_Hand", Vector3(0, -1.0, 0), r_elbow)
    
    # Left Leg
    l_hip = Joint("L_Hip", Vector3(-0.5, -0.2, 0), root)
    l_knee = Joint("L_Knee", Vector3(0, -1.5, 0), l_hip)
    l_foot = Joint("L_Foot", Vector3(0, -1.5, 0), l_knee)
    
    # Right Leg
    r_hip = Joint("R_Hip", Vector3(0.5, -0.2, 0), root)
    r_knee = Joint("R_Knee", Vector3(0, -1.5, 0), r_hip)
    r_foot = Joint("R_Foot", Vector3(0, -1.5, 0), r_knee)
    
    return Skeleton(root)
