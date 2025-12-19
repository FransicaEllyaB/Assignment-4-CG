class State:
    """
    Base class for all states in the state machine.
    """
    def __init__(self, name):
        """Initialize the state with a name."""
        self.name = name

    def enter(self, character):
        """Called when entering the state."""
        pass

    def exit(self, character):
        """Called when exiting the state."""
        pass

    def update(self, character, dt):
        """Called every frame to update the state."""
        pass

    def handle_input(self, character, input_manager):
        """Called to handle user input."""
        pass

class StateMachine:
    """
    Manages state transitions and updates for a character.
    """
    def __init__(self, character):
        """
        Initialize the state machine.
        
        Args:
            character (Character): The character controlled by this state machine.
        """
        self.character = character
        self.current_state = None
        self.states = {}

    def add_state(self, state):
        """Add a state to the machine."""
        self.states[state.name] = state

    def change_state(self, state_name):
        """
        Transition to a new state.
        
        Args:
            state_name (str): The name of the state to transition to.
        """
        if self.current_state:
            self.current_state.exit(self.character)
        
        self.current_state = self.states.get(state_name)
        
        if self.current_state:
            self.current_state.enter(self.character)

    def update(self, dt):
        """Update the current state."""
        if self.current_state:
            self.current_state.update(self.character, dt)

    def handle_input(self, input_manager):
        """Pass input to the current state."""
        if self.current_state:
            self.current_state.handle_input(self.character, input_manager)
