import pygame
from engine.math_utils import project, Vector3

class Renderer:
    """
    Handles 3D projection and rendering of the scene using Pygame.
    """
    def __init__(self, width, height):
        """
        Initialize the renderer.
        
        Args:
            width (int): Screen width.
            height (int): Screen height.
        """
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Modular Mini Animation Engine")
        self.fov = 400
        self.viewer_distance = 4.0
        
        pygame.font.init()
        self.font = pygame.font.SysFont('Arial', 18)

    def draw_text(self, text, x, y, color=(255, 255, 255)):
        """
        Draw 2D text on the screen.
        
        Args:
            text (str): The text string to display.
            x (int): X coordinate.
            y (int): Y coordinate.
            color (tuple): RGB color tuple.
        """
        text_surface = self.font.render(text, True, color)
        self.screen.blit(text_surface, (x, y))

    def clear(self):
        """Clear the screen with a dark background color."""
        self.screen.fill((30, 30, 30))

    def draw_line(self, start_3d, end_3d, color=(255, 255, 255), width=1):
        pass

    def draw_point3d(self, camera, point, color=(255, 255, 255)):
        cam_pos = camera.update()
        
        # 1. Translate
        p = point - cam_pos
        
        # 2. Rotate Y
        p = self.rotate_y(p, camera.yaw)
        
        # 3. Rotate X
        p = self.rotate_x(p, -camera.pitch)
        
        if p.z > -self.viewer_distance:
            s = project(p, self.width, self.height, self.fov, self.viewer_distance)
            pygame.draw.circle(self.screen, color, s, 5)

    def screen_to_world(self, camera, screen_pos):
        x_s, y_s = screen_pos
        
        # 1. Calculate Z depth of the center of the world (0,0,0) in camera space
        cam_pos = camera.update()
        p_center = Vector3(0, 0, 0) - cam_pos
        p_center = self.rotate_y(p_center, camera.yaw)
        p_center = self.rotate_x(p_center, -camera.pitch)
        
        target_z = p_center.z
        
        # 2. Unproject
        factor = self.fov / (self.viewer_distance + target_z)
        if factor == 0: return Vector3(0,0,0)
        
        x_cam = (x_s - self.width / 2) / factor
        y_cam = -(y_s - self.height / 2) / factor
        
        p_cam = Vector3(x_cam, y_cam, target_z)
        
        # 3. Inverse Transform
        p = self.rotate_x(p_cam, camera.pitch)
        p = self.rotate_y(p, -camera.yaw)
        p = p + cam_pos
        
        return p

    def render_scene(self, camera, joints, connections, show_axes=True):
        cam_pos = camera.update()
        
        # Inverse camera rotation (World -> Camera)
        # 1. Translate by -cam_pos
        # 2. Rotate by -yaw (Y)
        # 3. Rotate by -pitch (X)
        
        transformed_joints = {}
        
        for joint in joints:
            # 1. Translate
            p = joint.global_position - cam_pos
            
            # 2. Rotate Y (inverse yaw)
            p = self.rotate_y(p, camera.yaw)
            
            # 3. Rotate X (inverse pitch)
            p = self.rotate_x(p, -camera.pitch)
            
            transformed_joints[joint] = p

        # Draw Grid
        self.draw_grid(camera)

        # Draw Connections (Bones)
        for start_joint, end_joint in connections:
            p1 = transformed_joints[start_joint]
            p2 = transformed_joints[end_joint]
            
            # Clip if behind camera
            if p1.z > -self.viewer_distance and p2.z > -self.viewer_distance:
                s1 = project(p1, self.width, self.height, self.fov, self.viewer_distance)
                s2 = project(p2, self.width, self.height, self.fov, self.viewer_distance)
                pygame.draw.line(self.screen, (200, 200, 200), s1, s2, 2)

        # Draw Joints
        for joint, p in transformed_joints.items():
            if p.z > -self.viewer_distance:
                s = project(p, self.width, self.height, self.fov, self.viewer_distance)
                pygame.draw.circle(self.screen, (255, 100, 100), s, 4)
                
            # Draw Axes
            if show_axes:
                self.draw_axes(camera, joint)

    def draw_axes(self, camera, joint):
        from engine.math_utils import rotate_x, rotate_y, rotate_z
        
        origin = joint.global_position
        rot = joint.global_rotation
        
        # Axis length
        length = 0.2
        
        # Basis vectors
        axes = [
            (Vector3(length, 0, 0), (255, 0, 0)),   # X - Red
            (Vector3(0, length, 0), (0, 255, 0)),   # Y - Green
            (Vector3(0, 0, length), (0, 0, 255))    # Z - Blue
        ]
        
        cam_pos = camera.update()
        
        for axis_vec, color in axes:
            # Rotate axis by joint rotation
            # Order: Z, Y, X (matches joint update logic)
            v = rotate_z(axis_vec, rot.z)
            v = rotate_y(v, rot.y)
            v = rotate_x(v, rot.x)
            
            end_point = origin + v
            
            # Transform to Camera Space
            # Start (Origin)
            p1 = origin - cam_pos
            p1 = self.rotate_y(p1, camera.yaw)
            p1 = self.rotate_x(p1, -camera.pitch)
            
            # End
            p2 = end_point - cam_pos
            p2 = self.rotate_y(p2, camera.yaw)
            p2 = self.rotate_x(p2, -camera.pitch)
            
            if p1.z > -self.viewer_distance and p2.z > -self.viewer_distance:
                s1 = project(p1, self.width, self.height, self.fov, self.viewer_distance)
                s2 = project(p2, self.width, self.height, self.fov, self.viewer_distance)
                pygame.draw.line(self.screen, color, s1, s2, 2)

    def draw_grid(self, camera):
        size = 20
        step = 2
        color = (50, 50, 50)
        
        cam_pos = camera.update()
        
        # Helper to transform and draw a line
        def transform_and_draw(p1, p2):
            # 1. Translate
            p1_t = p1 - cam_pos
            p2_t = p2 - cam_pos
            
            # 2. Rotate Y
            p1_t = self.rotate_y(p1_t, camera.yaw)
            p2_t = self.rotate_y(p2_t, camera.yaw)
            
            # 3. Rotate X
            p1_t = self.rotate_x(p1_t, -camera.pitch)
            p2_t = self.rotate_x(p2_t, -camera.pitch)
            
            if p1_t.z > -self.viewer_distance and p2_t.z > -self.viewer_distance:
                s1 = project(p1_t, self.width, self.height, self.fov, self.viewer_distance)
                s2 = project(p2_t, self.width, self.height, self.fov, self.viewer_distance)
                pygame.draw.line(self.screen, color, s1, s2, 1)

        for i in range(-size, size + 1, step):
            # Lines parallel to X
            transform_and_draw(Vector3(-size, -2, i), Vector3(size, -2, i))
            # Lines parallel to Z
            transform_and_draw(Vector3(i, -2, -size), Vector3(i, -2, size))
        
    def rotate_y(self, point, angle):
        # Re-implement or import? Imported from math_utils
        from engine.math_utils import rotate_y
        return rotate_y(point, angle)

    def rotate_x(self, point, angle):
        from engine.math_utils import rotate_x
        return rotate_x(point, angle)

    def present(self):
        pygame.display.flip()
