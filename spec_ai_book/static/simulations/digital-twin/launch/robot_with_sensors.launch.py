import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Declare launch arguments
    world_arg = DeclareLaunchArgument(
        'world',
        default_value='basic_world.world',
        description='Choose one of the world files from `/spec_ai_book/static/simulations/digital-twin/worlds`'
    )

    # Get the launch directory
    launch_dir = os.path.join(get_package_share_directory('gazebo_ros'), 'launch')

    # Launch Gazebo with the specified world
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(launch_dir, 'gazebo.launch.py')),
        launch_arguments={
            'world': LaunchConfiguration('world'),
        }.items()
    )

    # Node to spawn the robot with sensors
    spawn_entity = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'simple_humanoid_with_sensors',
            '-file', os.path.join(get_package_share_directory('spec_ai_book'), 'static/simulations/digital-twin/robot-models/simple_humanoid.urdf'),
            '-x', '0',
            '-y', '0',
            '-z', '1'
        ],
        output='screen'
    )

    # Launch sensor data publisher
    sensor_publisher = Node(
        package='spec_ai_book',
        executable='sensor_data_publisher',
        name='sensor_data_publisher',
        output='screen',
        parameters=[
            {'use_sim_time': True}
        ]
    )

    return LaunchDescription([
        world_arg,
        gazebo,
        spawn_entity,
        sensor_publisher
    ])