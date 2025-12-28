#!/usr/bin/env python3
"""
Speech-to-Text Demo for VLA Integration
This script demonstrates the speech recognition component of the VLA system
using OpenAI Whisper to convert voice commands to text.
"""

import whisper
import pyaudio
import wave
import time
import argparse

def record_audio(duration=5, filename="temp_audio.wav"):
    """Record audio from microphone for specified duration."""
    # Audio recording parameters
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1
    rate = 44100

    p = pyaudio.PyAudio()

    print(f"Recording for {duration} seconds...")
    stream = p.open(format=format,
                    channels=channels,
                    rate=rate,
                    input=True,
                    frames_per_buffer=chunk)

    frames = []

    for i in range(0, int(rate / chunk * duration)):
        data = stream.read(chunk)
        frames.append(data)

    print("Finished recording")

    # Stop recording
    stream.stop_stream()
    stream.close()
    p.terminate()

    # Save the recorded data as a WAV file
    wf = wave.open(filename, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))
    wf.close()

    return filename

def transcribe_audio(audio_file_path, model_size="base"):
    """Transcribe audio file using Whisper."""
    print(f"Loading Whisper model ({model_size})...")
    model = whisper.load_model(model_size)

    print("Transcribing audio...")
    result = model.transcribe(audio_file_path)

    return result["text"]

def main():
    parser = argparse.ArgumentParser(description="Speech-to-Text Demo for VLA Integration")
    parser.add_argument("--duration", type=int, default=5, help="Recording duration in seconds")
    parser.add_argument("--model", type=str, default="base",
                       choices=["tiny", "base", "small", "medium", "large"],
                       help="Whisper model size")

    args = parser.parse_args()

    print("VLA Speech-to-Text Demo")
    print("=======================")
    print(f"Recording duration: {args.duration} seconds")
    print(f"Model size: {args.model}")
    print("\nPress Enter to start recording...")
    input()

    # Record audio
    audio_file = record_audio(args.duration)

    # Transcribe audio
    text = transcribe_audio(audio_file, args.model)

    print(f"\nTranscribed text: {text}")

    # Clean up temporary file
    import os
    os.remove(audio_file)

if __name__ == "__main__":
    main()