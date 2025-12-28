import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Get the package share directory
    package_dir = get_package_share_directory('spec_ai_book')

    # Node to publish sensor data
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
        sensor_publisher
    ])