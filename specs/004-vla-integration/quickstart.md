# Quickstart: Vision-Language-Action (VLA) Integration

## Prerequisites

- Ubuntu 22.04 LTS
- Python 3.8+ installed
- ROS 2 Humble Hawksbill
- OpenAI API key (or local LLM setup)
- Microphone for voice input
- Access to a humanoid robot or simulation environment (from previous modules)

## Setup

1. **Install Python dependencies**
   ```bash
   pip install openai speech-recognition pyaudio transformers torch ros2
   ```

2. **Set up OpenAI API key**
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

3. **Clone the educational repository**
   ```bash
   git clone [repository-url]
   cd [repository-name]
   ```

4. **Configure VLA examples**
   ```bash
   # Navigate to the VLA examples directory
   cd spec_ai_book/static/vla-examples/
   # Follow VLA configuration instructions
   ```

## Running the Examples

### 1. Voice Command Processing
```bash
# Run speech-to-text demo
python voice-command-processing/speech-to-text-demo.py
```

### 2. Intent Parsing
```bash
# Run intent parsing example
python voice-command-processing/intent-parsing-example.py
```

### 3. Cognitive Planning
```bash
# Run cognitive planning demo
python llm-integration/cognitive-planning-demo.py
```

### 4. Integrated VLA Pipeline
```bash
# Run the full VLA pipeline
python integrated-workflows/vla-pipeline-demo.py
```

### 5. Capstone Demo
```bash
# Run the complete capstone example
python integrated-workflows/capstone-demo.py
```

## Understanding the Pipeline

The VLA integration pipeline follows this flow:

1. **Voice Input**: Capture spoken commands using microphone
2. **Speech-to-Text**: Convert speech to text using OpenAI Whisper
3. **Intent Parsing**: Parse text commands into structured intents
4. **Cognitive Planning**: Use LLMs to decompose high-level commands into action sequences
5. **ROS 2 Execution**: Execute action sequences through ROS 2

## Key Configuration Files

- `voice-command-processing/`: Speech recognition and intent parsing examples
- `llm-integration/`: Cognitive planning and task decomposition examples
- `integrated-workflows/`: Full pipeline and capstone examples

## Troubleshooting

- **Speech recognition not working**: Verify microphone access and audio permissions
- **API errors**: Check OpenAI API key and internet connectivity
- **ROS 2 integration errors**: Verify ROS 2 installation and environment setup
- **LLM response quality**: Adjust prompt engineering or try different model parameters