import pygame

class InputManager:
    """
    Manages keyboard and mouse input states for the application.

    This class polls Pygame events each frame and tracks the state of keys,
    mouse buttons, mouse position, mouse movement, and scroll wheel input.
    It provides a clean interface for querying input states throughout the
    game loop.

    Attributes:
        keys (dict): Dictionary mapping Pygame key codes to their pressed state (bool).
        mouse_buttons (dict): Dictionary mapping mouse button indices to their pressed state (bool).
        mouse_pos (tuple): Current mouse position as (x, y) screen coordinates.
        mouse_rel (tuple): Relative mouse movement since last frame as (dx, dy).
        scroll_y (int): Scroll wheel vertical movement (-1 for down, 0 for none, 1 for up).
        quit (bool): True if the user has requested to quit the application.
    """

    def __init__(self):
        """
        Initialize input state storage.

        All input states are set to default values (no keys pressed, mouse at origin).
        """
        self.keys = {}
        self.mouse_buttons = {}
        self.mouse_pos = (0, 0)
        self.mouse_rel = (0, 0)
        self.scroll_y = 0
        self.quit = False

    def update(self):
        """
        Process Pygame events and update input states.

        This method should be called once per frame at the beginning of the game loop.
        It processes all pending Pygame events and updates the internal state tracking.

        The method handles:
        - QUIT events (sets self.quit to True)
        - KEYDOWN/KEYUP events (updates key states)
        - MOUSEBUTTONDOWN/MOUSEBUTTONUP events (updates mouse button states)
        - Mouse scroll wheel (button 4 = scroll up, button 5 = scroll down)
        - MOUSEMOTION events (updates mouse position and relative movement)

        Note:
            mouse_rel and scroll_y are reset to (0, 0) and 0 respectively at the
            start of each update to ensure they only reflect current frame events.
        """
        self.mouse_rel = (0, 0)
        self.scroll_y = 0 # Reset scroll
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit = True
            elif event.type == pygame.KEYDOWN:
                self.keys[event.key] = True
            elif event.type == pygame.KEYUP:
                self.keys[event.key] = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self.mouse_buttons[event.button] = True
                if event.button == 4: # Scroll Up
                    self.scroll_y = 1
                elif event.button == 5: # Scroll Down
                    self.scroll_y = -1
            elif event.type == pygame.MOUSEBUTTONUP:
                self.mouse_buttons[event.button] = False
            elif event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos
                self.mouse_rel = event.rel

    def is_key_down(self, key):
        """
        Check if a specific key is currently held down.
        
        Args:
            key (int): Pygame key code.
            
        Returns:
            bool: True if the key is down, False otherwise.
        """
        return self.keys.get(key, False)

    def is_mouse_down(self, button):
        """
        Check if a specific mouse button is currently held down.
        
        Args:
            button (int): Mouse button index (1=Left, 2=Middle, 3=Right).
            
        Returns:
            bool: True if the button is down, False otherwise.
        """
        return self.mouse_buttons.get(button, False)
