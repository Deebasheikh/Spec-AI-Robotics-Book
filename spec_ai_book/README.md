# ROS 2 Educational Module - AI-Robot Brain (NVIDIA Isaac)

Welcome to the AI-Robot Brain module - your comprehensive guide to NVIDIA Isaac tools for AI-driven robotics development. This module covers Isaac Sim for photorealistic simulation, Isaac ROS for GPU-accelerated perception, and Nav2 for navigation planning.

## Module Overview

This educational module provides a structured learning path for students and developers interested in AI-driven robotics using NVIDIA Isaac tools. The content covers simulation foundations through advanced perception and navigation with practical examples and hands-on exercises.

## Learning Path

### Module 3: AI-Robot Brain (NVIDIA Isaac)

#### Chapter 1: Isaac Sim Foundations
- Photorealistic simulation and synthetic data generation
- NVIDIA Isaac Sim for high-quality training data
- Physics-accurate environments for AI development

#### Chapter 2: Perception & Localization with Isaac ROS
- Visual SLAM (VSLAM), sensor pipelines and GPU acceleration
- Isaac ROS for GPU-accelerated perception
- Real-time environment understanding and mapping

#### Chapter 3: Navigation & Planning (Nav2)
- Path planning for humanoid robots, integrating perception with motion
- Nav2 integration with Isaac perception systems
- Humanoid-specific navigation and motion planning

## Prerequisites

- Ubuntu 22.04 LTS
- NVIDIA GPU with CUDA support (RTX 30xx/40xx recommended)
- CUDA 11.8+ installed
- ROS 2 Humble Hawksbill
- Isaac Sim and Isaac ROS installed

## Getting Started

To get started with this educational module, navigate to the first chapter and begin your journey into AI-driven robotics development with NVIDIA Isaac tools. Each chapter builds upon the previous one, providing both theoretical knowledge and practical implementation examples.

## Technical Architecture

The AI-Robot Brain pipeline follows this flow:

1. **Simulation**: Isaac Sim creates photorealistic environments with synthetic sensor data
2. **Perception**: Isaac ROS processes sensor data using GPU acceleration for VSLAM
3. **Navigation**: Nav2 integrates perception data for path planning with humanoid kinematics

## Development

This website is built using [Docusaurus](https://docusaurus.io/), a modern static website generator.

### Installation

```bash
yarn
```

### Local Development

```bash
yarn start
```

This command starts a local development server and opens up a browser window. Most changes are reflected live without having to restart the server.

### Build

```bash
yarn build
```

This command generates static content into the `build` directory and can be served using any static contents hosting service.

### Deployment

Using SSH:

```bash
USE_SSH=true yarn deploy
```

Not using SSH:

```bash
GIT_USER=<Your GitHub username> yarn deploy
```

If you are using GitHub pages for hosting, this command is a convenient way to build the website and push to the `gh-pages` branch.
