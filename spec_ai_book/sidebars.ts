import type { SidebarsConfig } from '@docusaurus/plugin-content-docs';

const sidebars: SidebarsConfig = {
  tutorialSidebar: [
    {
      type: 'doc',
      id: 'intro', // This should match the filename of your landing page MDX (without .md or .mdx)
    },
    {
      type: 'category',
      label: 'Module 1: ROS 2 Educational Module',
      collapsed: false,
      items: [
        'module-1-ros2-fundamentals/chapter-1-ros2-fundamentals',
        'module-1-ros2-fundamentals/chapter-2-python-ros2-integration',
        'module-1-ros2-fundamentals/chapter-3-urdf-humanoid-modeling',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin Simulation',
      collapsed: false,
      items: [
        'module-2-digital-twin/chapter-1-gazebo-simulation-basics',
        'module-2-digital-twin/chapter-2-sensors-in-simulation',
        'module-2-digital-twin/chapter-3-unity-digital-twin',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: AI-Robot Brain (NVIDIA Isaac)',
      collapsed: false,
      items: [
        'module-3-ai-robot-brain/chapter-1-isaac-sim-foundations',
        'module-3-ai-robot-brain/chapter-2-perception-localization-isaac-ros',
        'module-3-ai-robot-brain/chapter-3-navigation-planning-nav2',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA) Integration',
      collapsed: false,
      items: [
        'module-4-vla-integration/chapter-1-vla-foundations',
        'module-4-vla-integration/chapter-2-voice-to-action-pipelines',
        'module-4-vla-integration/chapter-3-cognitive-planning-llms',
      ],
    },
  ],
};

export default sidebars;
