# Quickstart: ROS 2 Educational Module

## Prerequisites

1. **System Requirements**:
   - Node.js 18+ and npm/yarn
   - Python 3.8+
   - Git

2. **ROS 2 Installation** (for running examples):
   - Install ROS 2 Humble Hawksbill from https://docs.ros.org/en/humble/Installation.html
   - Source the ROS 2 environment: `source /opt/ros/humble/setup.bash`

## Setup Instructions

### 1. Clone and Initialize the Documentation Site

```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Install dependencies
npm install
```

### 2. Start the Development Server

```bash
# Start Docusaurus development server
npm run start

# The site will be available at http://localhost:3000
```

### 3. Add the ROS 2 Educational Module

```bash
# Create the module directory
mkdir -p docs/module-1-ros2-fundamentals

# Create the three chapter files
touch docs/module-1-ros2-fundamentals/chapter-1-ros2-fundamentals.mdx
touch docs/module-1-ros2-fundamentals/chapter-2-python-ros2-integration.mdx
touch docs/module-1-ros2-fundamentals/chapter-3-urdf-humanoid-modeling.mdx
```

### 4. Configure Navigation

Update or create `sidebars.js`:

```javascript
module.exports = {
  docs: [
    {
      type: 'category',
      label: 'Module 1: The Robotic Nervous System (ROS 2)',
      items: [
        'module-1-ros2-fundamentals/chapter-1-ros2-fundamentals',
        'module-1-ros2-fundamentals/chapter-2-python-ros2-integration',
        'module-1-ros2-fundamentals/chapter-3-urdf-humanoid-modeling',
      ],
    },
  ],
};
```

### 5. Update Docusaurus Configuration

In `docusaurus.config.js`, ensure proper configuration for the documentation:

```javascript
module.exports = {
  // ... other config
  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: require.resolve('./sidebars.js'),
          editUrl: 'https://github.com/your-org/your-repo/edit/main/',
        },
        // ... other presets
      },
    ],
  ],
  // ... rest of config
};
```

## Running Examples

### For ROS 2 Examples:

1. Open a new terminal and source ROS 2:
   ```bash
   source /opt/ros/humble/setup.bash
   ```

2. Navigate to the example directory and run Python nodes:
   ```bash
   cd examples/ros2-python-examples
   python3 your_example_node.py
   ```

## Building for Production

```bash
# Build the static site
npm run build

# Serve the built site locally for testing
npm run serve
```

## Deployment

The site can be deployed to GitHub Pages using the standard Docusaurus deployment process:

```bash
# Deploy to GitHub Pages
GIT_USER=<your-github-username> npm run deploy
```

## Module Content Overview

### Chapter 1: ROS 2 Fundamentals
- Understanding ROS 2 architecture
- Nodes, topics, services, and messages
- Middleware concepts in physical AI

### Chapter 2: Python Agents with ROS 2
- Using rclpy to create ROS 2 nodes
- Publishing and subscribing to topics
- Creating and using services
- Connecting AI agents to robot controllers

### Chapter 3: Humanoid Modeling with URDF
- Understanding URDF (Unified Robot Description Format)
- Defining links, joints, and frames
- Creating humanoid structure definitions
- Integrating URDF with ROS 2