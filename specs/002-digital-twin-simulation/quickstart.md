# Quickstart: Digital Twin Simulation (Gazebo & Unity)

## Prerequisites

Before starting with the Digital Twin simulation module, ensure you have the following installed:

- **ROS 2 Humble Hawksbill** (or newer LTS version)
- **Gazebo Harmonic** (or compatible version)
- **Unity 2022.3 LTS** (or newer LTS version)
- **Python 3.8+** with pip
- **Git** for version control
- **Basic knowledge** of ROS 2 concepts (nodes, topics, services)

## Setup Instructions

### 1. Install ROS 2 and Gazebo
```bash
# Follow the official ROS 2 Humble installation guide for your OS
# Ubuntu: http://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debians.html
# Windows: http://docs.ros.org/en/humble/Installation/Windows-Install-Binary.html
# macOS: http://docs.ros.org/en/humble/Installation/macOS-Install-Binary.html

# Gazebo is included with ROS 2 installation, but you can install separately if needed
sudo apt install ros-humble-gazebo-*
```

### 2. Install Unity
```bash
# Download Unity Hub from https://unity.com/download
# Install Unity 2022.3 LTS through Unity Hub
# Install the Universal Render Pipeline (URP) package for better performance
```

### 3. Clone and Setup the Project
```bash
# Clone the repository
git clone [repository-url]
cd [repository-name]

# Navigate to the simulation examples directory
cd spec_ai_book/static/simulations/digital-twin/
```

## Running Your First Simulation

### 1. Basic Gazebo World
```bash
# Source ROS 2 environment
source /opt/ros/humble/setup.bash

# Launch a basic simulation world
ros2 launch gazebo_ros empty_world.launch.py world_name:=worlds/basic_world.world
```

### 2. Add a Simple Robot
```bash
# In a new terminal, source ROS 2 environment
source /opt/ros/humble/setup.bash

# Spawn a robot in the simulation
ros2 run gazebo_ros spawn_entity.py -entity simple_humanoid -file $(pwd)/robot-models/simple_humanoid.urdf -x 0 -y 0 -z 1
```

### 3. Launch Sensor Simulation
```bash
# Launch robot with sensors
ros2 launch launch/robot_with_sensors.launch.py
```

## Unity Digital Twin Connection

### 1. Prepare Unity Scene
1. Open Unity Hub and launch Unity 2022.3 LTS
2. Create a new 3D project or open an existing one
3. Import the ROS# package for Unity-ROS communication
4. Load the provided scene from `spec_ai_book/static/simulations/digital-twin/unity-scenes/digital-twin-scene.unity`

### 2. Connect to Gazebo Simulation
1. Configure the ROS connection settings in Unity
2. Set the ROS master URI to match your Gazebo instance
3. Run the Unity scene to visualize the simulation

## Key Examples to Explore

### 1. Gazebo Simulation Basics
- `worlds/basic_world.world` - Simple environment with gravity and collision
- `worlds/physics_demo.world` - Example world demonstrating physics properties
- `robot-models/simple_humanoid.urdf` - Basic humanoid robot model
- `launch/basic_simulation.launch.py` - Basic simulation launch file

### 2. Sensor Simulation
- `robot-models/lidar_sensor.urdf.xacro` - LiDAR sensor configuration
- `robot-models/depth_camera.urdf.xacro` - Depth camera sensor configuration
- `robot-models/imu_sensor.urdf.xacro` - IMU sensor configuration
- `sensor_data_publisher.py` - Python script to publish sensor data
- `launch/robot_with_sensors.launch.py` - Launch file for robot with sensors

### 3. Unity Digital Twin
- `unity-scenes/digital-twin-scene.unity` - Main Unity scene for visualization
- `unity-scenes/robot_visualizer.cs` - C# script for robot visualization
- `unity-scenes/sensor_visualizer.cs` - C# script for sensor data visualization

## Troubleshooting

### Common Issues
1. **Gazebo won't start**: Ensure ROS 2 environment is sourced and X11 forwarding is enabled if using SSH
2. **Unity-ROS connection fails**: Check that ROS master URI matches between Unity and Gazebo
3. **Robot falls through ground**: Verify that collision properties are properly set in URDF
4. **Sensor data not publishing**: Check that sensor plugins are properly loaded in Gazebo

### Performance Tips
- Reduce physics update rate if simulation is too slow
- Use simpler collision meshes for better performance
- Limit the number of active sensors during testing
- Adjust Unity rendering quality settings based on hardware capabilities

## Next Steps

1. Complete Chapter 1: Gazebo Simulation Basics
2. Explore Chapter 2: Sensors in Simulation
3. Implement Chapter 3: Unity Digital Twin
4. Try the advanced examples in the `spec_ai_book/static/simulations/digital-twin/advanced-examples/` directory