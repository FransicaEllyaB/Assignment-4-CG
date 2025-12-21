from model.character_factory import create_character
from animation.animator import Animator
from animation.keyframe import Keyframe, Animation
from animation.ik_solver import IKSolver
from fsm.state_machine import StateMachine
from fsm.character_states import IdleState, WalkState, WaveState, RunState
from engine.math_utils import Vector3
import math

class Character:
    """
    Represents the game character, managing its skeleton, animation, and state.
    """
    def __init__(self):
        """Initialize the character, skeleton, animator, and state machine."""
        self.skeleton = create_character()
        self.animator = Animator(self.skeleton)
        self.state_machine = StateMachine(self)
        
        self.animations = {}
        self._create_animations()
        
        # IK Setup
        self.ik_solver = IKSolver(self.skeleton)
        self.ik_mode = False
        self.ik_target = Vector3(0, 0, 0)
        self.ik_solver.set_chain("R_Hand", 2) # Hand, Elbow, Shoulder
        
        # Initialize States
        self.state_machine.add_state(IdleState())
        self.state_machine.add_state(WalkState())
        self.state_machine.add_state(RunState())
        self.state_machine.add_state(WaveState())
        
        self.state_machine.change_state("Idle")
        
        self.speed = 0.0

    def update(self, dt):
        """
        Update the character's state, animation, and IK.
        
        Args:
            dt (float): Delta time in seconds.
        """
        self.state_machine.update(dt)
        self.animator.update(dt * self.speed if self.speed > 0 else dt)
        
        if self.ik_mode:
            self.ik_solver.solve(self.ik_target)
        
        self.skeleton.update()

    def handle_input(self, input_manager):
        self.state_machine.handle_input(input_manager)
        
        # Toggle IK
        if input_manager.is_mouse_down(1): # Left click
             # Toggle logic needs debounce or state check
             pass 

    def _create_animations(self):
        # Helper to create simple animations
        
        # IDLE
        idle = Animation("Idle", 2.0, loop=True)
        idle.add_keyframe(Keyframe(0.0, {
            "Hips": Vector3(0, 0, 0),
            "L_Shoulder": Vector3(0, 0, 10),
            "R_Shoulder": Vector3(0, 0, -10)
        }))
        idle.add_keyframe(Keyframe(1.0, {
            "Hips": Vector3(0, 2, 0), # Slight bob? No, rotation.
            "L_Shoulder": Vector3(0, 0, 15),
            "R_Shoulder": Vector3(0, 0, -15)
        }))
        idle.add_keyframe(Keyframe(2.0, {
            "Hips": Vector3(0, 0, 0),
            "L_Shoulder": Vector3(0, 0, 10),
            "R_Shoulder": Vector3(0, 0, -10)
        }))
        self.animations["Idle"] = idle
        
        # WALK - Natural Cycle
        walk = Animation("Walk", 1.2, loop=True)
        
        # Pose 1: Contact (Left Foot Forward, Right Foot Back)
        walk.add_keyframe(Keyframe(0.0, {
            "Hips": Vector3(0, 0, 0),
            "L_Hip": Vector3(-30, 0, 0),
            "L_Knee": Vector3(0, 0, 0),
            "R_Hip": Vector3(20, 0, 0),
            "R_Knee": Vector3(20, 0, 0),
            "L_Shoulder": Vector3(20, 0, 0),
            "L_Elbow": Vector3(10, 0, 0),
            "R_Shoulder": Vector3(-20, 0, 0),
            "R_Elbow": Vector3(-10, 0, 0)
        }))

        # Pose 2: Passing (Right Leg Passing Left)
        walk.add_keyframe(Keyframe(0.3, {
            "Hips": Vector3(0, 1, 0), # Bob up
            "L_Hip": Vector3(0, 0, 0),
            "L_Knee": Vector3(10, 0, 0), # Slight bend on support
            "R_Hip": Vector3(-40, 0, 0), # Lifting leg
            "R_Knee": Vector3(80, 0, 0), # Bent knee
            "L_Shoulder": Vector3(0, 0, 0),
            "L_Elbow": Vector3(5, 0, 0),
            "R_Shoulder": Vector3(0, 0, 0),
            "R_Elbow": Vector3(-5, 0, 0)
        }))

        # Pose 3: Contact (Right Foot Forward, Left Foot Back)
        walk.add_keyframe(Keyframe(0.6, {
            "Hips": Vector3(0, 0, 0),
            "L_Hip": Vector3(20, 0, 0),
            "L_Knee": Vector3(20, 0, 0),
            "R_Hip": Vector3(-30, 0, 0),
            "R_Knee": Vector3(0, 0, 0),
            "L_Shoulder": Vector3(-20, 0, 0),
            "L_Elbow": Vector3(-10, 0, 0),
            "R_Shoulder": Vector3(20, 0, 0),
            "R_Elbow": Vector3(10, 0, 0)
        }))

        # Pose 4: Passing (Left Leg Passing Right)
        walk.add_keyframe(Keyframe(0.9, {
            "Hips": Vector3(0, 1, 0),
            "L_Hip": Vector3(-40, 0, 0),
            "L_Knee": Vector3(80, 0, 0),
            "R_Hip": Vector3(0, 0, 0),
            "R_Knee": Vector3(10, 0, 0),
            "L_Shoulder": Vector3(0, 0, 0),
            "L_Elbow": Vector3(5, 0, 0),
            "R_Shoulder": Vector3(0, 0, 0),
            "R_Elbow": Vector3(-5, 0, 0)
        }))

        # Loop back to Pose 1
        walk.add_keyframe(Keyframe(1.2, {
            "Hips": Vector3(0, 0, 0),
            "L_Hip": Vector3(-30, 0, 0),
            "L_Knee": Vector3(0, 0, 0),
            "R_Hip": Vector3(20, 0, 0),
            "R_Knee": Vector3(20, 0, 0),
            "L_Shoulder": Vector3(20, 0, 0),
            "L_Elbow": Vector3(10, 0, 0),
            "R_Shoulder": Vector3(-20, 0, 0),
            "R_Elbow": Vector3(-10, 0, 0)
        }))
        self.animations["Walk"] = walk
        
        # WAVE
        wave = Animation("Wave", 2.0, loop=False)
        wave.add_keyframe(Keyframe(0.0, {
            "R_Shoulder": Vector3(0, 0, -10),
            "R_Elbow": Vector3(0, 0, 0)
        }))
        wave.add_keyframe(Keyframe(0.3, {
            "R_Shoulder": Vector3(-20, 0, 90),
            "R_Elbow": Vector3(0, 0, 100)
        }))
        wave.add_keyframe(Keyframe(0.5, {
            "R_Shoulder": Vector3(-30, 0, 90),
            "R_Elbow": Vector3(0, 0, 110)
        }))
        wave.add_keyframe(Keyframe(0.7, {
            "R_Shoulder": Vector3(-20, 0, 90),
            "R_Elbow": Vector3(0, 0, 100)
        }))
        wave.add_keyframe(Keyframe(0.9, {
            "R_Shoulder": Vector3(-30, 0, 90),
            "R_Elbow": Vector3(0, 0, 110)
        }))
        wave.add_keyframe(Keyframe(1.1, {
            "R_Shoulder": Vector3(-20, 0, 90),
            "R_Elbow": Vector3(0, 0, 100)
        }))
        wave.add_keyframe(Keyframe(1.5, {
            "R_Shoulder": Vector3(0, 0, 40),
            "R_Elbow": Vector3(0, 0, 20)
        }))
        wave.add_keyframe(Keyframe(2.0, {
            "R_Shoulder": Vector3(0, 0, -10),
            "R_Elbow": Vector3(0, 0, 0)
        }))
        self.animations["Wave"] = wave
        # Run Animation
        run = Animation("Run", 0.8, loop=True)

        run.add_keyframe(Keyframe(0.0, {
            "Hips": Vector3(10, 0, 0),
            "Spine": Vector3(20, 0, 0),
            "L_Hip": Vector3(-50, 0, 0),
            "L_Knee": Vector3(20, 0, 0),
            "R_Hip": Vector3(40, 0, 0),
            "R_Knee": Vector3(60, 0, 0),
            "L_Shoulder": Vector3(85, 0, 0),
            "L_Elbow": Vector3(20, 0, -30),
            "R_Shoulder": Vector3(-85, 0, 0),
            "R_Elbow": Vector3(-20, 0, 30)
        }))

        run.add_keyframe(Keyframe(0.2, {
            "Hips": Vector3(10, 5, 0),
            "Spine": Vector3(20, 0, 0),
            "L_Hip": Vector3(10, 0, 0),
            "L_Knee": Vector3(40, 0, 0),
            "R_Hip": Vector3(-30, 0, 0),
            "R_Knee": Vector3(90, 0, 0),
            "L_Shoulder": Vector3(30, 0, 0),
            "L_Elbow": Vector3(0, 0, 0),
            "R_Shoulder": Vector3(-30, 0, 0),
            "R_Elbow": Vector3(0, 0, 0)
        }))

        run.add_keyframe(Keyframe(0.4, {
            "Hips": Vector3(10, 0, 0),
            "Spine": Vector3(20, 0, 0),
            "L_Hip": Vector3(40, 0, 0),
            "L_Knee": Vector3(60, 0, 0),
            "R_Hip": Vector3(-50, 0, 0),
            "R_Knee": Vector3(20, 0, 0),
            "L_Shoulder": Vector3(-85, 0, 0),
            "L_Elbow": Vector3(-20, 0, 30),
            "R_Shoulder": Vector3(85, 0, 0),
            "R_Elbow": Vector3(20, 0, -30)
        }))

        run.add_keyframe(Keyframe(0.6, {
            "Hips": Vector3(10, 5, 0),
            "Spine": Vector3(20, 0, 0),
            "L_Hip": Vector3(-30, 0, 0),
            "L_Knee": Vector3(90, 0, 0),
            "R_Hip": Vector3(10, 0, 0),
            "R_Knee": Vector3(40, 0, 0),
            "L_Shoulder": Vector3(-30, 0, 0),
            "L_Elbow": Vector3(0, 0, 0),
            "R_Shoulder": Vector3(30, 0, 0),
            "R_Elbow": Vector3(0, 0, 0)
        }))

        run.add_keyframe(Keyframe(0.8, {
            "Hips": Vector3(10, 0, 0),
            "L_Hip": Vector3(-50, 0, 0),
            "L_Knee": Vector3(20, 0, 0),
            "R_Hip": Vector3(40, 0, 0),
            "R_Knee": Vector3(60, 0, 0),
            "L_Shoulder": Vector3(85, 0, 0),
            "L_Elbow": Vector3(25, 0, 0),
            "R_Shoulder": Vector3(-85, 0, 0),
            "R_Elbow": Vector3(-35, 0, 0)
        }))
        self.animations["Run"] = run