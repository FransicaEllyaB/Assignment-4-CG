import pygame
from engine.renderer import Renderer
from engine.camera import Camera
from engine.input_manager import InputManager
from game.character import Character
from engine.math_utils import Vector3

def main():
    """
    Main game loop. Initializes the engine and runs the application.
    """
    pygame.init()
    
    width, height = 800, 600
    renderer = Renderer(width, height)
    camera = Camera()
    input_manager = InputManager()
    character = Character()
    
    clock = pygame.time.Clock()
    running = True
    
    ik_toggle_pressed = False
    s_pressed = False
    space_pressed = False
    x_pressed = False
    paused = False
    show_axes = False
    
    while running:
        dt = clock.tick(60) / 1000.0
        
        # Input
        input_manager.update()
        if input_manager.quit:
            running = False
            
        # Camera Control
        if input_manager.is_key_down(pygame.K_a):
            camera.rotate(0, -2)
        if input_manager.is_key_down(pygame.K_d):
            camera.rotate(0, 2)
        
        # Zoom
        if input_manager.scroll_y != 0:
            camera.zoom(input_manager.scroll_y * 2.0) # Zoom speed factor
            
        # Character Input
        character.handle_input(input_manager)
        
        # IK Toggle Logic
        if input_manager.is_mouse_down(1):
            if not ik_toggle_pressed:
                character.ik_mode = not character.ik_mode
                ik_toggle_pressed = True
        else:
            ik_toggle_pressed = False

        # Interpolation Toggle Logic
        if input_manager.is_key_down(pygame.K_s):
            if not s_pressed:
                if character.animator.interpolation_method == "linear":
                    character.animator.interpolation_method = "spline"
                else:
                    character.animator.interpolation_method = "linear"
                s_pressed = True
        else:
            s_pressed = False

        # Pause Logic
        if input_manager.is_key_down(pygame.K_SPACE):
            if not space_pressed:
                paused = not paused
                space_pressed = True
        else:
            space_pressed = False

        # Axis Toggle Logic
        if input_manager.is_key_down(pygame.K_x):
            if not x_pressed:
                show_axes = not show_axes
                x_pressed = True
        else:
            x_pressed = False
            
        # IK Target Control
        if character.ik_mode:
            # Use absolute mouse position
            mouse_pos = input_manager.mouse_pos
            world_target = renderer.screen_to_world(camera, mouse_pos)
            character.ik_target = world_target
        
        # Update
        if not paused:
            character.update(dt)
        
        # Render
        renderer.clear()
        
        # Get joints and connections
        joints = character.skeleton.joints
        connections = character.skeleton.get_connections()
        
        renderer.render_scene(camera, {j: j.global_position for j in joints}, connections, show_axes=show_axes)
        
        # Draw IK Target
        if character.ik_mode:
            # Draw IK Target
            renderer.draw_point3d(camera, character.ik_target, (0, 255, 0))
            
        # UI Overlay
        state_name = character.state_machine.current_state.name if character.state_machine.current_state else "None"
        speed = f"{character.speed:.2f}"
        method = character.animator.interpolation_method.capitalize()
        ik_status = "ON" if character.ik_mode else "OFF"
        cam_angle = f"{int(camera.yaw)}°"
        pause_text = " | PAUSED" if paused else ""
        axes_text = "ON" if show_axes else "OFF"
        
        ui_text_1 = f"State: {state_name} | Speed: {speed} | Method: {method} | IK: {ik_status}{pause_text}"
        ui_text_2 = f"Cam: {cam_angle} | W: Walk | R: Run | E: Wave | Space: Pause | X: Axes ({axes_text})"
        
        renderer.draw_text(ui_text_1, 10, 10)
        renderer.draw_text(ui_text_2, 10, 35)
        
        renderer.present()

    pygame.quit()

if __name__ == "__main__":
    main()
