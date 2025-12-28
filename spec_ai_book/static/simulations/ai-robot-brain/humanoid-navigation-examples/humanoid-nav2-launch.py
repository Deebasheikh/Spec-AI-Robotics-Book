#!/usr/bin/env python3

import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from nav2_common.launch import RewrittenYaml


def generate_launch_description():
    # Get the launch directory
    bringup_dir = os.getenv('NAV2_BUNDLE_DIR')

    # Create the launch configuration variables
    namespace = LaunchConfiguration('namespace')
    use_sim_time = LaunchConfiguration('use_sim_time')
    autostart = LaunchConfiguration('autostart')
    params_file = LaunchConfiguration('params_file')
    default_bt_xml_filename = LaunchConfiguration('default_bt_xml_filename')
    map_subscribe_transient_local = LaunchConfiguration('map_subscribe_transient_local')

    # Declare the launch arguments
    declare_namespace_cmd = DeclareLaunchArgument(
        'namespace',
        default_value='',
        description='Top-level namespace')

    declare_use_sim_time_cmd = DeclareLaunchArgument(
        'use_sim_time',
        default_value='false',
        description='Use simulation (Gazebo) clock if true')

    declare_params_file_cmd = DeclareLaunchArgument(
        'params_file',
        default_value=os.path.join(bringup_dir, 'params', 'nav2_params.yaml'),
        description='Full path to the ROS2 parameters file to use for all launched nodes')

    declare_autostart_cmd = DeclareLaunchArgument(
        'autostart',
        default_value='true',
        description='Automatically startup the nav2 stack')

    declare_default_bt_xml_cmd = DeclareLaunchArgument(
        'default_bt_xml_filename',
        default_value=os.path.join(bringup_dir, 'behavior_trees', 'navigate_w_replanning_and_recovery.xml'),
        description='Full path to the behavior tree xml file to use')

    declare_map_subscribe_transient_local_cmd = DeclareLaunchArgument(
        'map_subscribe_transient_local',
        default_value='false',
        description='Whether to set the map subscriber QoS to transient local')

    # Substitute the keys in the param file
    param_substitutions = {
        'use_sim_time': use_sim_time,
        'default_nav_to_pose_bt_xml': default_bt_xml_filename,
        'map_subscribe_transient_local': map_subscribe_transient_local}

    configured_params = RewrittenYaml(
        source_file=params_file,
        root_key=namespace,
        param_rewrites=param_substitutions,
        convert_types=True)

    # Create the launch description and populate
    ld = LaunchDescription()

    # Declare the launch options
    ld.add_action(declare_namespace_cmd)
    ld.add_action(declare_use_sim_time_cmd)
    ld.add_action(declare_params_file_cmd)
    ld.add_action(declare_autostart_cmd)
    ld.add_action(declare_default_bt_xml_cmd)
    ld.add_action(declare_map_subscribe_transient_local_cmd)

    # Add the navigation stack nodes
    lifecycle_nodes = ['controller_server',
                       'planner_server',
                       'recoveries_server',
                       'bt_navigator',
                       'waypoint_follower',
                       'velocity_smoother']

    # Create the navigation server node
    nav2_node = Node(
        package='nav2_lifecycle_manager',
        executable='lifecycle_manager',
        name='lifecycle_manager_navigation',
        namespace=namespace,
        parameters=[{'use_sim_time': use_sim_time},
                   {'autostart': autostart},
                   {'node_names': lifecycle_nodes}],
        output='screen'
    )

    # Add the navigation server node to the launch description
    ld.add_action(nav2_node)

    # Create the controller server node
    controller_server_node = Node(
        package='nav2_controller',
        executable='controller_server',
        name='controller_server',
        namespace=namespace,
        parameters=[configured_params],
        remappings=[('cmd_vel', 'cmd_vel'),
                    ('odom', 'odom')],
        output='screen'
    )

    # Add the controller server node to the launch description
    ld.add_action(controller_server_node)

    # Create the planner server node
    planner_server_node = Node(
        package='nav2_planner',
        executable='planner_server',
        name='planner_server',
        namespace=namespace,
        parameters=[configured_params],
        remappings=[('scan', 'scan'),
                    ('global_costmap/costmap_raw', 'global_costmap/costmap_raw'),
                    ('global_costmap/costmap', 'global_costmap/costmap'),
                    ('global_costmap/footprint', 'global_costmap/footprint'),
                    ('global_costmap/clearing_endpoints', 'global_costmap/clearing_endpoints'),
                    ('global_costmap/global_costmap', 'global_costmap/global_costmap'),
                    ('local_costmap/costmap_raw', 'local_costmap/costmap_raw'),
                    ('local_costmap/costmap', 'local_costmap/costmap'),
                    ('local_costmap/footprint', 'local_costmap/footprint'),
                    ('local_costmap/clearing_endpoints', 'local_costmap/clearing_endpoints'),
                    ('local_costmap/local_costmap', 'local_costmap/local_costmap')],
        output='screen'
    )

    # Add the planner server node to the launch description
    ld.add_action(planner_server_node)

    # Create the behavior tree navigator node
    bt_navigator_node = Node(
        package='nav2_bt_navigator',
        executable='bt_navigator',
        name='bt_navigator',
        namespace=namespace,
        parameters=[configured_params],
        remappings=[('navigate_to_pose', 'navigate_to_pose'),
                    ('navigate_through_poses', 'navigate_through_poses')],
        output='screen'
    )

    # Add the behavior tree navigator node to the launch description
    ld.add_action(bt_navigator_node)

    # Create the velocity smoother node
    velocity_smoother_node = Node(
        package='nav2_velocity_smoother',
        executable='velocity_smoother',
        name='velocity_smoother',
        namespace=namespace,
        parameters=[configured_params],
        remappings=[('cmd_vel', 'cmd_vel'),
                    ('smoothed_cmd_vel', 'smoothed_cmd_vel')],
        output='screen'
    )

    # Add the velocity smoother node to the launch description
    ld.add_action(velocity_smoother_node)

    # Create the waypoint follower node
    waypoint_follower_node = Node(
        package='nav2_waypoint_follower',
        executable='waypoint_follower',
        name='waypoint_follower',
        namespace=namespace,
        parameters=[configured_params],
        remappings=[('goal_pose', 'goal_pose'),
                    ('global_costmap/costmap_raw', 'global_costmap/costmap_raw'),
                    ('global_costmap/costmap', 'global_costmap/costmap'),
                    ('global_costmap/footprint', 'global_costmap/footprint'),
                    ('global_costmap/clearing_endpoints', 'global_costmap/clearing_endpoints'),
                    ('global_costmap/global_costmap', 'global_costmap/global_costmap'),
                    ('local_costmap/costmap_raw', 'local_costmap/costmap_raw'),
                    ('local_costmap/costmap', 'local_costmap/costmap'),
                    ('local_costmap/footprint', 'local_costmap/footprint'),
                    ('local_costmap/clearing_endpoints', 'local_costmap/clearing_endpoints'),
                    ('local_costmap/local_costmap', 'local_costmap/local_costmap')],
        output='screen'
    )

    # Add the waypoint follower node to the launch description
    ld.add_action(waypoint_follower_node)

    return ld