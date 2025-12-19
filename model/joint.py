from engine.math_utils import Vector3, rotate_x, rotate_y, rotate_z

class Joint:
    """
    Represents a joint in a skeletal hierarchy.

    A joint is a node in the skeleton tree structure. Each joint has a local
    offset from its parent and a rotation (in Euler angles). The joint's
    global position in world space is computed by traversing up the hierarchy
    and accumulating transformations.

    Attributes:
        name (str): The unique identifier for this joint.
        offset (Vector3): The local position offset relative to the parent joint.
        rotation (Vector3): The local rotation as Euler angles in degrees (x, y, z).
        parent (Joint): Reference to the parent joint in the hierarchy, or None for root.
        children (list): List of child Joint objects.
        global_position (Vector3): The computed world-space position of this joint.
        global_rotation (Vector3): The computed accumulated rotation in world space.
    """

    def __init__(self, name, position, parent=None):
        """
        Initialize a joint.

        The joint is automatically added to the parent's children list if a parent
        is provided.

        Args:
            name (str): Name of the joint (e.g., "Hips", "L_Shoulder").
            position (Vector3): Relative offset from the parent joint in local space.
            parent (Joint, optional): Parent joint in the hierarchy. Defaults to None
                (indicating this is a root joint).
        """
        self.name = name
        self.offset = position # Position relative to parent
        self.rotation = Vector3(0, 0, 0) # Euler angles (x, y, z)
        self.parent = parent
        self.children = []
        self.global_position = Vector3(0, 0, 0)

        if parent:
            parent.children.append(self)

    def update_global_position(self, parent_global_pos=None, parent_global_rot=None):
        # 1. mulai dari offset lokal
        current_pos = self.offset

        if parent_global_rot is not None:
            # 2a–c. rotasi offset oleh rotasi global parent (Z → Y → X)
            current_pos = rotate_z(current_pos, parent_global_rot.z)
            current_pos = rotate_y(current_pos, parent_global_rot.y)
            current_pos = rotate_x(current_pos, parent_global_rot.x)

            # 2d. posisi global = posisi parent + offset yang sudah diputar
            self.global_position = parent_global_pos + current_pos

            # 2e. rotasi global = rotasi parent + rotasi lokal
            self.global_rotation = parent_global_rot + self.rotation
        else:
            # 3. root joint
            self.global_position = self.offset
            self.global_rotation = self.rotation

        # 4. rekursi ke semua child
        for child in self.children:
            child.update_global_position(self.global_position, self.global_rotation)
