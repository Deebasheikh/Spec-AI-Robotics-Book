#!/usr/bin/env python3
"""
Intent Parsing Example for VLA Integration
This script demonstrates how to parse voice commands into structured intents
that can be mapped to robot actions.
"""

import re
import json
from typing import Dict, List, Optional

class IntentParser:
    """
    A simple intent parser that converts natural language commands into structured intents.
    """

    def __init__(self):
        # Define action patterns with regex
        self.patterns = {
            "move": [
                r"move\s+(?P<direction>forward|backward|left|right|up|down)\s*(?P<distance>\d+\.?\d*)?\s*(?P<unit>meters|cm|units)?",
                r"go\s+(?P<direction>forward|backward|left|right|up|down)\s*(?P<distance>\d+\.?\d*)?\s*(?P<unit>meters|cm|units)?",
            ],
            "grasp": [
                r"pick\s+up\s+(?P<object>.+)",
                r"grasp\s+(?P<object>.+)",
                r"take\s+(?P<object>.+)",
                r"grab\s+(?P<object>.+)",
            ],
            "navigate": [
                r"go\s+to\s+(?P<location>.+)",
                r"move\s+to\s+(?P<location>.+)",
                r"navigate\s+to\s+(?P<location>.+)",
                r"walk\s+to\s+(?P<location>.+)",
            ],
            "speak": [
                r"say\s+(?P<text>.+)",
                r"speak\s+(?P<text>.+)",
                r"tell\s+me\s+(?P<text>.+)",
            ],
            "look_at": [
                r"look\s+at\s+(?P<target>.+)",
                r"face\s+(?P<target>.+)",
                r"turn\s+to\s+(?P<target>.+)",
            ],
            "wave": [
                r"wave\s+(?P<target>.+)?",
                r"wave\s+to\s+(?P<target>.+)",
                r"say\s+hi\s+(?P<target>.+)?",
            ]
        }

    def parse_intent(self, text: str) -> Dict:
        """
        Parse the input text and return a structured intent.

        Args:
            text (str): The input text to parse

        Returns:
            Dict: A dictionary containing the intent type, parameters, and confidence
        """
        text = text.lower().strip()

        for action_type, patterns in self.patterns.items():
            for pattern in patterns:
                match = re.search(pattern, text)
                if match:
                    parameters = match.groupdict()
                    return {
                        "type": action_type,
                        "parameters": parameters,
                        "confidence": 0.9  # High confidence for pattern matching
                    }

        # If no pattern matches, return a generic intent
        return {
            "type": "unknown",
            "parameters": {"text": text},
            "confidence": 0.1
        }

def main():
    """
    Main function to demonstrate intent parsing.
    """
    parser = IntentParser()

    print("VLA Intent Parsing Demo")
    print("=======================")
    print("Enter voice commands to see how they are parsed into structured intents.")
    print("Type 'quit' to exit.\n")

    # Example commands to demonstrate the parser
    example_commands = [
        "Move forward 2 meters",
        "Go to the kitchen",
        "Pick up the red cup",
        "Say hello to everyone",
        "Look at the person",
        "Wave to John",
        "Turn to the left",
        "Grasp the object on the table"
    ]

    print("Example commands and their parsed intents:")
    print("-" * 50)

    for command in example_commands:
        intent = parser.parse_intent(command)
        print(f"Command: '{command}'")
        print(f"Parsed Intent: {json.dumps(intent, indent=2)}")
        print()

    print("\nNow try your own commands:")
    print("-" * 30)

    while True:
        user_input = input("\nEnter a command (or 'quit' to exit): ").strip()

        if user_input.lower() in ['quit', 'exit', 'q']:
            print("Exiting intent parsing demo.")
            break

        if not user_input:
            continue

        intent = parser.parse_intent(user_input)
        print(f"Parsed Intent: {json.dumps(intent, indent=2)}")

if __name__ == "__main__":
    main()