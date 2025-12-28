# Quickstart: AI-Robot Brain (NVIDIA Isaac)

## Prerequisites

- Ubuntu 22.04 LTS
- NVIDIA GPU with CUDA support (RTX 30xx/40xx recommended)
- CUDA 11.8+ installed
- ROS 2 Humble Hawksbill
- Isaac Sim and Isaac ROS installed
- Isaac ROS Dev Kit

## Setup

1. **Install Isaac Sim**
   ```bash
   # Follow NVIDIA Isaac Sim installation guide
   # Download from NVIDIA Developer website
   ```

2. **Install Isaac ROS**
   ```bash
   sudo apt update
   sudo apt install ros-humble-isaac-ros-dev
   ```

3. **Clone the educational repository**
   ```bash
   git clone [repository-url]
   cd [repository-name]
   ```

4. **Configure Isaac Sim scenes**
   ```bash
   # Navigate to the simulation assets directory
   cd spec_ai_book/static/simulations/ai-robot-brain/isaac-sim-scenes/
   # Follow Isaac Sim scene configuration instructions
   ```

5. **Configure Isaac ROS pipelines**
   ```bash
   # Navigate to the ROS configuration directory
   cd spec_ai_book/static/simulations/ai-robot-brain/isaac-ros-configs/
   # Configure perception and VSLAM pipelines
   ```

6. **Configure Nav2 navigation**
   ```bash
   # Navigate to the Nav2 configuration directory
   cd spec_ai_book/static/simulations/ai-robot-brain/nav2-configs/
   # Configure navigation parameters for humanoid robots
   ```

## Running the Examples

### 1. Isaac Sim Foundations
```bash
# Launch photorealistic simulation
ros2 launch isaac_ros_examples sim_foundations.launch.py
```

### 2. Perception & Localization
```bash
# Run VSLAM pipeline
ros2 launch isaac_ros_examples perception_localization.launch.py
```

### 3. Navigation & Planning
```bash
# Execute humanoid navigation
ros2 launch isaac_ros_examples navigation_planning.launch.py
```

## Understanding the Pipeline

The AI-Robot Brain pipeline follows this flow:

1. **Simulation**: Isaac Sim creates photorealistic environments with synthetic sensor data
2. **Perception**: Isaac ROS processes sensor data using GPU acceleration for VSLAM
3. **Navigation**: Nav2 integrates perception data for path planning with humanoid kinematics

## Key Configuration Files

- `isaac-sim-scenes/`: Simulation scene definitions
- `isaac-ros-configs/`: Perception pipeline configurations
- `nav2-configs/`: Navigation parameters and planners

## Troubleshooting

- **GPU acceleration not working**: Verify CUDA installation and GPU drivers
- **Simulation performance poor**: Reduce scene complexity or increase GPU memory allocation
- **Perception pipeline errors**: Check sensor configurations and data types