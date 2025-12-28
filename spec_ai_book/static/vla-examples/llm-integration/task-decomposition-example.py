#!/usr/bin/env python3
"""
Task Decomposition Example for VLA Integration
This script demonstrates how complex commands are broken down into action sequences.
"""

import json
from typing import List, Dict

class TaskDecomposer:
    """
    A task decomposer that breaks down complex commands into action sequences.
    This example shows both simple pattern-based decomposition and LLM-based decomposition.
    """

    def __init__(self):
        # Define common task patterns
        self.patterns = {
            "pick_and_place": [
                {"action_type": "perceive", "parameters": {"target": "object"}, "description": "Locate the target object"},
                {"action_type": "navigate", "parameters": {"target": "object_location"}, "description": "Move to object location"},
                {"action_type": "manipulate", "parameters": {"action": "grasp", "target": "object"}, "description": "Grasp the object"},
                {"action_type": "navigate", "parameters": {"target": "destination"}, "description": "Move to destination"},
                {"action_type": "manipulate", "parameters": {"action": "release", "target": "object"}, "description": "Release the object"}
            ],
            "fetch_and_carry": [
                {"action_type": "perceive", "parameters": {"target": "object"}, "description": "Locate the requested object"},
                {"action_type": "navigate", "parameters": {"target": "object_location"}, "description": "Move to object location"},
                {"action_type": "manipulate", "parameters": {"action": "grasp", "target": "object"}, "description": "Grasp the object"},
                {"action_type": "navigate", "parameters": {"target": "delivery_location"}, "description": "Navigate to delivery location"},
                {"action_type": "manipulate", "parameters": {"action": "release", "target": "object"}, "description": "Release the object at destination"},
                {"action_type": "navigate", "parameters": {"target": "start_location"}, "description": "Return to start location"}
            ],
            "explore_room": [
                {"action_type": "perceive", "parameters": {"target": "room"}, "description": "Scan the room for objects"},
                {"action_type": "navigate", "parameters": {"target": "waypoint_1"}, "description": "Move to first exploration point"},
                {"action_type": "perceive", "parameters": {"target": "local_area"}, "description": "Scan local area"},
                {"action_type": "navigate", "parameters": {"target": "waypoint_2"}, "description": "Move to second exploration point"},
                {"action_type": "perceive", "parameters": {"target": "local_area"}, "description": "Scan local area"},
                {"action_type": "navigate", "parameters": {"target": "waypoint_3"}, "description": "Move to third exploration point"},
                {"action_type": "perceive", "parameters": {"target": "local_area"}, "description": "Scan local area"}
            ]
        }

    def decompose_simple_task(self, command: str) -> List[Dict]:
        """
        Decompose a task using simple pattern matching.
        """
        command_lower = command.lower()

        if "pick up" in command_lower and "place" in command_lower:
            return self.patterns["pick_and_place"]
        elif "fetch" in command_lower or "carry" in command_lower:
            return self.patterns["fetch_and_carry"]
        elif "explore" in command_lower or "look around" in command_lower:
            return self.patterns["explore_room"]
        else:
            # Return a generic sequence for unknown commands
            return [
                {
                    "action_type": "speak",
                    "parameters": {"text": f"Unknown command: {command}"},
                    "description": "Speak error message"
                }
            ]

    def decompose_complex_task(self, command: str, environment_state: Dict,
                              robot_state: Dict) -> Dict:
        """
        Simulate a more complex decomposition that would typically use an LLM.
        In a real implementation, this would call an LLM API.
        """
        # This is a simulation of what an LLM-based decomposition would return
        # In a real implementation, this would be replaced with an actual LLM call

        if "pick up the red ball and place it on the table" in command.lower():
            return {
                "action_sequence": [
                    {
                        "action_type": "perceive",
                        "parameters": {"object_type": "ball", "color": "red"},
                        "estimated_duration": 1.5,
                        "description": "Locate the red ball in the environment"
                    },
                    {
                        "action_type": "navigate",
                        "parameters": {"target_position": environment_state["objects"][0]["location"]},
                        "estimated_duration": 3.0,
                        "description": "Move to the location of the red ball"
                    },
                    {
                        "action_type": "manipulate",
                        "parameters": {"action": "grasp", "object": "red ball"},
                        "estimated_duration": 2.0,
                        "description": "Grasp the red ball with the manipulator"
                    },
                    {
                        "action_type": "perceive",
                        "parameters": {"object_type": "table"},
                        "estimated_duration": 1.0,
                        "description": "Locate the table in the environment"
                    },
                    {
                        "action_type": "navigate",
                        "parameters": {"target_position": environment_state["objects"][1]["location"]},
                        "estimated_duration": 2.5,
                        "description": "Move to the location of the table"
                    },
                    {
                        "action_type": "manipulate",
                        "parameters": {"action": "release", "object": "red ball"},
                        "estimated_duration": 1.5,
                        "description": "Release the red ball onto the table"
                    }
                ],
                "confidence": 0.92,
                "reasoning": "Command involves picking up an object and placing it elsewhere, requiring perception, navigation, and manipulation steps."
            }
        elif "go to the kitchen and bring me a cup" in command.lower():
            return {
                "action_sequence": [
                    {
                        "action_type": "perceive",
                        "parameters": {"object_type": "kitchen"},
                        "estimated_duration": 2.0,
                        "description": "Locate the kitchen area"
                    },
                    {
                        "action_type": "navigate",
                        "parameters": {"target_position": environment_state["rooms"]["kitchen"]["location"]},
                        "estimated_duration": 5.0,
                        "description": "Navigate to the kitchen"
                    },
                    {
                        "action_type": "perceive",
                        "parameters": {"object_type": "cup"},
                        "estimated_duration": 2.0,
                        "description": "Look for a cup in the kitchen"
                    },
                    {
                        "action_type": "manipulate",
                        "parameters": {"action": "grasp", "object": "cup"},
                        "estimated_duration": 2.0,
                        "description": "Grasp the cup"
                    },
                    {
                        "action_type": "navigate",
                        "parameters": {"target_position": robot_state["start_position"]},
                        "estimated_duration": 5.0,
                        "description": "Return to the starting position"
                    },
                    {
                        "action_type": "manipulate",
                        "parameters": {"action": "release", "object": "cup"},
                        "estimated_duration": 1.5,
                        "description": "Release the cup at the destination"
                    }
                ],
                "confidence": 0.87,
                "reasoning": "Command requires going to a specific location, finding an object, and bringing it back."
            }
        else:
            # Default response for unrecognized commands
            return {
                "action_sequence": [
                    {
                        "action_type": "speak",
                        "parameters": {"text": f"Could not decompose command: {command}"},
                        "estimated_duration": 2.0,
                        "description": "Speak error message for unrecognized command"
                    }
                ],
                "confidence": 0.1,
                "reasoning": "Command pattern not recognized."
            }

def main():
    """
    Main function to demonstrate task decomposition.
    """
    decomposer = TaskDecomposer()

    print("VLA Task Decomposition Demo")
    print("===========================")
    print()

    # Example commands to demonstrate decomposition
    example_commands = [
        "Pick up the red ball and place it on the table",
        "Fetch the blue cup from the kitchen",
        "Go to the living room and look around",
        "Bring me a book from the shelf"
    ]

    # Example environment and robot states
    example_environment = {
        "objects": [
            {"name": "red ball", "location": {"x": 1.0, "y": 2.0, "z": 0.5}},
            {"name": "table", "location": {"x": 3.0, "y": 1.0, "z": 0.0}},
        ],
        "rooms": {
            "kitchen": {"location": {"x": 5.0, "y": 0.0, "z": 0.0}},
            "living_room": {"location": {"x": -2.0, "y": 3.0, "z": 0.0}}
        }
    }

    example_robot_state = {
        "start_position": {"x": 0.0, "y": 0.0, "z": 0.0},
        "battery_level": 0.8,
        "manipulator_status": "ready"
    }

    print("Demonstrating complex task decomposition:")
    print("-" * 50)

    for command in example_commands:
        print(f"\nCommand: '{command}'")
        print("Decomposing...")

        result = decomposer.decompose_complex_task(command, example_environment, example_robot_state)

        print(f"Confidence: {result['confidence']}")
        print(f"Reasoning: {result['reasoning']}")
        print("Action Sequence:")

        for i, action in enumerate(result['action_sequence'], 1):
            print(f"  {i}. {action['description']}")
            print(f"     Type: {action['action_type']}, Params: {action['parameters']}")
            if 'estimated_duration' in action:
                print(f"     Duration: {action['estimated_duration']}s")

        print("-" * 30)

    print("\nDemonstrating simple pattern-based decomposition:")
    print("-" * 50)

    simple_commands = [
        "Pick up the object and place it down",
        "Fetch something and bring it here",
        "Explore the room"
    ]

    for command in simple_commands:
        print(f"\nCommand: '{command}'")
        sequence = decomposer.decompose_simple_task(command)

        print("Action Sequence:")
        for i, action in enumerate(sequence, 1):
            print(f"  {i}. {action['description']}")
            print(f"     Type: {action['action_type']}, Params: {action['parameters']}")

        print("-" * 30)

if __name__ == "__main__":
    main()