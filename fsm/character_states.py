from fsm.state_machine import State
import pygame

class IdleState(State):
    """
    State when the character is standing still.

    In this state, the character plays a subtle idle animation with no movement.
    The character can transition to Walk, Run, or Wave states based on input.

    Transitions:
        - Press W: Walk state
        - Press R: Run state
        - Press E: Wave state
    """

    def __init__(self):
        """Initialize the Idle state."""
        super().__init__("Idle")

    def enter(self, character):
        """
        Called when entering the Idle state.

        Sets the character speed to 0 and plays the Idle animation.

        Args:
            character (Character): The character entering this state.
        """
        character.speed = 0.0
        character.animator.play(character.animations["Idle"])

    def handle_input(self, character, input_manager):
        """
        Handle user input to trigger state transitions.

        Args:
            character (Character): The character in this state.
            input_manager (InputManager): The input manager for querying key states.
        """
        if input_manager.is_key_down(pygame.K_w):
            character.state_machine.change_state("Walk")
        elif input_manager.is_key_down(pygame.K_r):
            character.state_machine.change_state("Run")
        elif input_manager.is_key_down(pygame.K_e):
            character.state_machine.change_state("Wave")

class WalkState(State):
    """
    State when the character is walking.

    In this state, the character plays a walking animation cycle at a fixed
    moderate speed (1.0). The animation speed multiplier affects playback.

    Transitions:
        - Press LEFT: Idle state
        - Press R: Run state
        - Press E: Wave state
    """

    def __init__(self):
        """Initialize the Walk state."""
        super().__init__("Walk")

    def enter(self, character):
        """
        Called when entering the Walk state.

        Sets the character speed to 1.0 and plays the Walk animation.

        Args:
            character (Character): The character entering this state.
        """
        character.speed = 1.0 # Fixed walking speed
        character.animator.play(character.animations["Walk"])

    def update(self, character, dt):
        """
        Update the walk state each frame.

        Args:
            character (Character): The character in this state.
            dt (float): Delta time in seconds.
        """
        pass

    def handle_input(self, character, input_manager):
        """
        Handle user input to trigger state transitions.

        Args:
            character (Character): The character in this state.
            input_manager (InputManager): The input manager for querying key states.
        """
        if input_manager.is_key_down(pygame.K_LEFT):
            character.state_machine.change_state("Idle")
        elif input_manager.is_key_down(pygame.K_r):
            character.state_machine.change_state("Run")
        elif input_manager.is_key_down(pygame.K_e):
            character.state_machine.change_state("Wave")

class RunState(State):
    """
    State when the character is running.

    In this state, the character plays a fast running animation cycle at 3x
    speed (3.0). The animation blends smoothly from the previous state with
    a short blend duration.

    Transitions:
        - Press LEFT: Idle state
        - Press W: Walk state
        - Press E: Wave state
    """

    def __init__(self):
        """Initialize the Run state."""
        super().__init__("Run")

    def enter(self, character):
        """
        Called when entering the Run state.

        Sets the character speed to 3.0 and plays the Run animation with
        a 0.2 second blend transition.

        Args:
            character (Character): The character entering this state.
        """
        character.speed = 3.0 # Running speed
        character.animator.play(character.animations["Run"], blend_duration=0.2)

    def update(self, character, dt):
        """
        Update the run state each frame.

        Args:
            character (Character): The character in this state.
            dt (float): Delta time in seconds.
        """
        pass

    def handle_input(self, character, input_manager):
        """
        Handle user input to trigger state transitions.

        Args:
            character (Character): The character in this state.
            input_manager (InputManager): The input manager for querying key states.
        """
        if input_manager.is_key_down(pygame.K_LEFT):
            character.state_machine.change_state("Idle")
        elif input_manager.is_key_down(pygame.K_w):
            character.state_machine.change_state("Walk")
        elif input_manager.is_key_down(pygame.K_e):
            character.state_machine.change_state("Wave")

class WaveState(State):
    """
    State when the character is waving.

    This is a non-looping animation state where the character raises and waves
    their right hand. When the animation completes, the character automatically
    returns to the Idle state.

    Transitions:
        - Animation complete: Idle state (automatic)
    """

    def __init__(self):
        """Initialize the Wave state."""
        super().__init__("Wave")

    def enter(self, character):
        """
        Called when entering the Wave state.

        Plays the Wave animation with a 0.2 second blend transition.

        Args:
            character (Character): The character entering this state.
        """
        character.animator.play(character.animations["Wave"], blend_duration=0.2)

    def update(self, character, dt):
        """
        Update the wave state each frame.

        Checks if the wave animation has completed and automatically transitions
        back to Idle state when finished.

        Args:
            character (Character): The character in this state.
            dt (float): Delta time in seconds.
        """
        if character.animator.current_time >= character.animator.current_animation.duration:
             character.state_machine.change_state("Idle")
