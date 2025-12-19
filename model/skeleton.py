from model.joint import Joint

class Skeleton:
    """
    Manages a hierarchy of joints.
    """
    def __init__(self, root):
        """
        Initialize the skeleton with a root joint.
        
        Args:
            root (Joint): The root joint of the hierarchy.
        """
        self.root = root
        self.joints = []
        self._collect_joints(root)

    def _collect_joints(self, joint):
        """Recursively collect all joints into a flat list."""
        self.joints.append(joint)
        for child in joint.children:
            self._collect_joints(child)

    def update(self):
        """Update global positions for all joints in the hierarchy."""
        self.root.update_global_position()

    def get_joint(self, name):
        """
        Find a joint by name.
        
        Args:
            name (str): The name of the joint to find.
            
        Returns:
            Joint: The joint object if found, else None.
        """
        for joint in self.joints:
            if joint.name == name:
                return joint
        return None
    
    def get_connections(self):
        """
        Get a list of connections (bones) for rendering.
        
        Returns:
            list: A list of tuples (parent_joint, child_joint).
        """
        connections = []
        for joint in self.joints:
            if joint.parent:
                connections.append((joint.parent, joint))
        return connections
