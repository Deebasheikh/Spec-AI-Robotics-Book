#!/usr/bin/env python3
"""
Integrated VLA Pipeline Demo for VLA Integration
This script demonstrates the complete VLA pipeline: voice → plan → action
"""

import openai
import whisper
import pyaudio
import wave
import json
import time
import argparse
from typing import Dict, List

# Import the components we've created in previous phases
try:
    from speech_to_text_demo import record_audio, transcribe_audio
    from intent_parsing_example import IntentParser
    from cognitive_planning_demo import CognitivePlanner
except ImportError:
    # If running from the main project directory structure
    from spec_ai_book.static.vla_examples.voice_command_processing.speech_to_text_demo import record_audio, transcribe_audio
    from spec_ai_book.static.vla_examples.voice_command_processing.intent_parsing_example import IntentParser
    from spec_ai_book.static.vla_examples.llm_integration.cognitive_planning_demo import CognitivePlanner

class IntegratedVLAPipeline:
    """
    An integrated VLA pipeline that combines all components:
    - Voice input and speech recognition
    - Intent parsing
    - Cognitive planning
    - Action execution simulation
    """

    def __init__(self, api_key: str):
        openai.api_key = api_key
        self.intent_parser = IntentParser()
        self.cognitive_planner = CognitivePlanner(api_key)
        self.whisper_model = None  # Will be loaded when needed

    def load_whisper_model(self):
        """Load the Whisper model for speech recognition."""
        if self.whisper_model is None:
            print("Loading Whisper model...")
            self.whisper_model = whisper.load_model("base")
        return self.whisper_model

    def process_voice_command(self, duration=5) -> Dict:
        """
        Process a voice command through the complete VLA pipeline.

        Args:
            duration: Recording duration in seconds

        Returns:
            Dictionary containing the action sequence and processing information
        """
        print("Starting VLA Pipeline...")
        print(f"1. Recording voice command for {duration} seconds...")

        # Step 1: Record audio
        audio_file = record_audio(duration)

        # Step 2: Transcribe audio using Whisper
        print("2. Transcribing speech to text...")
        model = self.load_whisper_model()
        result = model.transcribe(audio_file)
        transcribed_text = result["text"]
        print(f"   Transcribed text: '{transcribed_text}'")

        # Step 3: Parse intent
        print("3. Parsing intent from transcribed text...")
        intent = self.intent_parser.parse_intent(transcribed_text)
        print(f"   Parsed intent: {json.dumps(intent, indent=2)}")

        # Step 4: If it's a simple command, execute directly
        if intent["type"] != "unknown" and intent["confidence"] > 0.5:
            print("4. Executing simple command directly...")
            action_sequence = self._simple_intent_to_actions(intent)
            return {
                "action_sequence": action_sequence,
                "confidence": intent["confidence"],
                "reasoning": "Simple intent mapping"
            }
        else:
            # Step 4: For complex commands, use cognitive planning
            print("4. Using cognitive planning for complex command...")

            # Define example environment and robot states
            environment_state = {
                "objects": [
                    {"name": "red ball", "location": {"x": 1.0, "y": 2.0, "z": 0.5}, "color": "red"},
                    {"name": "table", "location": {"x": 3.0, "y": 1.0, "z": 0.0}, "type": "furniture"},
                    {"name": "blue cube", "location": {"x": 0.5, "y": 1.5, "z": 0.5}, "color": "blue"}
                ],
                "robot_position": {"x": 0.0, "y": 0.0, "z": 0.0},
                "workspace_bounds": {"min": {"x": -5.0, "y": -5.0}, "max": {"x": 5.0, "y": 5.0}}
            }

            robot_state = {
                "battery_level": 0.85,
                "gripper_status": "open",
                "manipulator_position": {"x": 0.0, "y": 0.0, "z": 1.0},
                "available_actions": ["perceive", "navigate", "manipulate", "speak"]
            }

            # Use cognitive planner to decompose the task
            planning_result = self.cognitive_planner.decompose_task(
                transcribed_text,
                environment_state,
                robot_state
            )

            return planning_result

    def _simple_intent_to_actions(self, intent: Dict) -> List[Dict]:
        """
        Convert a simple parsed intent to an action sequence.
        """
        action_mapping = {
            "move": {
                "action_type": "navigate",
                "estimated_duration": 3.0,
                "description": f"Move {intent['parameters'].get('direction', 'forward')}"
            },
            "speak": {
                "action_type": "speak",
                "estimated_duration": 2.0,
                "description": f"Speak: {intent['parameters'].get('text', 'Hello')}"
            },
            "navigate": {
                "action_type": "navigate",
                "estimated_duration": 5.0,
                "description": f"Navigate to {intent['parameters'].get('location', 'target')}"
            }
        }

        if intent["type"] in action_mapping:
            action_info = action_mapping[intent["type"]]
            return [{
                "action_type": action_info["action_type"],
                "parameters": intent["parameters"],
                "estimated_duration": action_info["estimated_duration"],
                "description": action_info["description"]
            }]
        else:
            return [{
                "action_type": "speak",
                "parameters": {"text": f"Unknown action: {intent['type']}"},
                "estimated_duration": 2.0,
                "description": "Unknown action error"
            }]

    def execute_action_sequence(self, action_sequence: List[Dict]):
        """
        Simulate execution of an action sequence.
        """
        print("\nExecuting action sequence:")
        total_duration = 0

        for i, action in enumerate(action_sequence, 1):
            print(f"  Step {i}: {action['description']}")
            print(f"    Action: {action['action_type']}")
            print(f"    Parameters: {action['parameters']}")
            print(f"    Estimated duration: {action['estimated_duration']} seconds")

            # Simulate action execution
            time.sleep(min(1.0, action['estimated_duration']))  # Don't wait too long in simulation
            total_duration += action['estimated_duration']

        print(f"\nTotal execution time: {total_duration} seconds")
        print("Action sequence completed successfully!")

def main():
    parser = argparse.ArgumentParser(description="Integrated VLA Pipeline Demo")
    parser.add_argument("--api-key", type=str, required=True,
                       help="OpenAI API key for LLM access")
    parser.add_argument("--duration", type=int, default=5,
                       help="Recording duration in seconds")
    parser.add_argument("--command", type=str,
                       help="Optional: provide command directly instead of voice input")

    args = parser.parse_args()

    print("VLA Integrated Pipeline Demo")
    print("============================")
    print("This demo shows the complete flow: Voice → Plan → Action")
    print()

    # Initialize the integrated pipeline
    pipeline = IntegratedVLAPipeline(args.api_key)

    if args.command:
        # For demo purposes, we'll simulate the transcription of a text command
        print(f"Processing command: '{args.command}'")
        # In a real implementation, we would convert text to the same format as speech recognition
        # For this demo, we'll just pass it through the intent parser
        intent = pipeline.intent_parser.parse_intent(args.command)

        if intent["type"] != "unknown" and intent["confidence"] > 0.5:
            action_sequence = pipeline._simple_intent_to_actions(intent)
            result = {
                "action_sequence": action_sequence,
                "confidence": intent["confidence"],
                "reasoning": "Simple intent mapping"
            }
        else:
            # Use cognitive planning for complex commands
            environment_state = {
                "objects": [
                    {"name": "red ball", "location": {"x": 1.0, "y": 2.0, "z": 0.5}, "color": "red"},
                    {"name": "table", "location": {"x": 3.0, "y": 1.0, "z": 0.0}, "type": "furniture"},
                    {"name": "blue cube", "location": {"x": 0.5, "y": 1.5, "z": 0.5}, "color": "blue"}
                ],
                "robot_position": {"x": 0.0, "y": 0.0, "z": 0.0},
                "workspace_bounds": {"min": {"x": -5.0, "y": -5.0}, "max": {"x": 5.0, "y": 5.0}}
            }

            robot_state = {
                "battery_level": 0.85,
                "gripper_status": "open",
                "manipulator_position": {"x": 0.0, "y": 0.0, "z": 1.0},
                "available_actions": ["perceive", "navigate", "manipulate", "speak"]
            }

            result = pipeline.cognitive_planner.decompose_task(
                args.command,
                environment_state,
                robot_state
            )
    else:
        # Process voice command through the complete pipeline
        result = pipeline.process_voice_command(args.duration)

    print(f"\nPipeline Result:")
    print(f"Confidence: {result['confidence']}")
    print(f"Reasoning: {result['reasoning']}")
    print(f"Action sequence: {json.dumps(result['action_sequence'], indent=2)}")

    # Execute the action sequence
    pipeline.execute_action_sequence(result['action_sequence'])

    print("\nVLA Pipeline execution completed!")

if __name__ == "__main__":
    main()