# Data Model: Digital Twin Simulation (Gazebo & Unity)

## Simulation Entities

### Simulation World
- **name**: String (e.g., "Basic World", "Humanoid Arena", "Obstacle Course")
- **description**: String (detailed description of the world's purpose and contents)
- **physicsProperties**: Object containing gravity, friction, damping, and other physics parameters
- **objects**: Array of objects (static and dynamic) in the world with positions and properties
- **lighting**: Object containing ambient light, directional light, and other lighting settings
- **environmentSettings**: Object containing parameters like air resistance, material properties

### Robot Model
- **name**: String (e.g., "Simple Humanoid", "Nao Robot", "Custom Humanoid")
- **urdfPath**: String (path to the URDF file describing the robot)
- **links**: Array of link objects (body parts like torso, head, arms, legs)
- **joints**: Array of joint objects (connections between links with movement constraints)
- **sensors**: Array of sensor objects attached to the robot
- **initialPose**: Object containing position and orientation in the simulation world

### Sensor Data
- **sensorType**: Enum ("lidar", "depth_camera", "imu", "camera", "sonar")
- **data**: Object containing the actual sensor readings (point cloud for LiDAR, image for cameras, etc.)
- **timestamp**: Number (time when the data was captured in simulation time)
- **frameId**: String (coordinate frame where the sensor is mounted)
- **configuration**: Object containing sensor-specific parameters (range, resolution, etc.)
- **accuracy**: Object containing noise parameters and accuracy characteristics

### Unity Scene
- **name**: String (e.g., "Humanoid Interaction Scene", "Sensor Visualization")
- **description**: String (what the scene is designed for)
- **objects**: Array of Unity GameObjects with positions and properties
- **cameras**: Array of camera configurations for different viewpoints
- **interactionElements**: Array of UI elements and interaction points
- **renderingSettings**: Object containing lighting, shadows, and quality settings

### Simulation Configuration
- **name**: String (e.g., "Physics Test", "Sensor Calibration", "Interaction Demo")
- **world**: Reference to Simulation World entity
- **robot**: Reference to Robot Model entity
- **sensorsEnabled**: Array of sensor types to be active in the simulation
- **simulationSpeed**: Number (real-time factor, e.g., 0.5 for half speed, 1.0 for real-time)
- **duration**: Number (how long to run the simulation in seconds)

## Relationships

- Simulation World 1-* Robot Model (one world can contain multiple robots)
- Robot Model 1-* Sensor Data (one robot can have multiple sensors generating data)
- Unity Scene 1-* Simulation World (one Unity scene can visualize one simulation world)
- Simulation Configuration *-1 Simulation World (many configurations can use the same world)
- Simulation Configuration *-1 Robot Model (many configurations can use the same robot)

## Validation Rules

1. **Simulation World Requirements**:
   - Must have valid physics properties with realistic values
   - All objects must have valid positions within world boundaries
   - Gravity value must be within reasonable range (e.g., 5.0 to 15.0 m/s²)

2. **Robot Model Requirements**:
   - URDF file must be valid and parseable
   - All joints must have valid limits and types
   - Robot must be physically stable (center of mass within support polygon)

3. **Sensor Data Requirements**:
   - Data must be consistent with physical simulation
   - Timestamps must be sequential and within simulation time
   - Sensor configuration must match actual sensor capabilities

4. **Unity Scene Requirements**:
   - All objects must have valid Unity components
   - Scene must load without errors
   - Interaction elements must be properly configured

5. **Simulation Configuration Requirements**:
   - Must reference valid world and robot entities
   - Simulation speed must be positive
   - Duration must be within reasonable limits

## State Transitions

Simulation configurations follow these states:
- `draft` → `configured` → `validated` → `ready` → `executing` → `completed`

Robot models follow these states:
- `design` → `validated` → `integrated` → `tested`

Unity scenes follow these states:
- `created` → `configured` → `tested` → `published`