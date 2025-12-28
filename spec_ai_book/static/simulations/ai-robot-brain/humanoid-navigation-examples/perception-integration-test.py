#!/usr/bin/env python3

"""
Perception Integration Test for Isaac ROS and Nav2

This script tests the integration between Isaac ROS perception
and Nav2 navigation systems for humanoid robots.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import PointCloud2, LaserScan
from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import Odometry
from std_msgs.msg import Header
import numpy as np
from scipy.spatial.transform import Rotation as R
import time
import math


class PerceptionIntegrationTestNode(Node):
    def __init__(self):
        super().__init__('perception_integration_test')

        # Publishers for Isaac ROS perception simulation
        self.pointcloud_pub = self.create_publisher(
            PointCloud2,
            '/isaac_ros/pointcloud',
            10
        )

        self.laser_scan_pub = self.create_publisher(
            LaserScan,
            '/scan',
            10
        )

        self.odom_pub = self.create_publisher(
            Odometry,
            '/odom',
            10
        )

        # Subscribers for Nav2
        self.nav_goal_sub = self.create_subscription(
            PoseStamped,
            '/goal_pose',
            self.goal_callback,
            10
        )

        # Timer for simulation
        self.timer = self.create_timer(0.1, self.timer_callback)

        # Robot state
        self.robot_x = 0.0
        self.robot_y = 0.0
        self.robot_theta = 0.0

        # Obstacles in the environment
        self.obstacles = [
            {'x': 3.0, 'y': 2.0, 'radius': 0.5},  # Obstacle 1
            {'x': 5.0, 'y': 4.0, 'radius': 0.3},  # Obstacle 2
            {'x': 1.0, 'y': 5.0, 'radius': 0.7},  # Obstacle 3
        ]

        self.test_active = False
        self.test_start_time = None
        self.test_duration = 30.0  # seconds

        self.get_logger().info('Perception Integration Test Node started')

    def goal_callback(self, msg):
        """Handle navigation goal from Nav2"""
        goal_x = msg.pose.position.x
        goal_y = msg.pose.position.y
        self.get_logger().info(f'Received navigation goal: ({goal_x:.2f}, {goal_y:.2f})')

        # Start the test
        self.test_active = True
        self.test_start_time = self.get_clock().now().nanoseconds / 1e9

    def generate_pointcloud(self):
        """Generate a simulated point cloud from Isaac ROS"""
        header = Header()
        header.stamp = self.get_clock().now().to_msg()
        header.frame_id = 'laser_frame'

        # Create a simple point cloud with some obstacles
        points = []

        # Add some ground points
        for i in range(100):
            angle = np.random.uniform(0, 2*np.pi)
            distance = np.random.uniform(0.5, 10.0)
            x = self.robot_x + distance * np.cos(angle)
            y = self.robot_y + distance * np.sin(angle)
            z = 0.0
            points.append([x, y, z])

        # Add obstacle points
        for obs in self.obstacles:
            for i in range(20):
                angle = np.random.uniform(0, 2*np.pi)
                offset_x = obs['radius'] * np.cos(angle)
                offset_y = obs['radius'] * np.sin(angle)
                x = obs['x'] + offset_x
                y = obs['y'] + offset_y
                z = np.random.uniform(0, 1.5)  # Height variation
                points.append([x, y, z])

        # Convert to PointCloud2 format
        # This is a simplified representation
        # In reality, PointCloud2 has a more complex binary format
        pc2_msg = PointCloud2()
        pc2_msg.header = header
        pc2_msg.height = 1
        pc2_msg.width = len(points)
        pc2_msg.is_dense = False
        pc2_msg.is_bigendian = False
        pc2_msg.point_step = 12  # 3 floats * 4 bytes
        pc2_msg.row_step = pc2_msg.point_step * pc2_msg.width

        # For simulation purposes, we'll just set some basic data
        # In a real system, this would be actual binary point cloud data
        return pc2_msg

    def generate_laser_scan(self):
        """Generate a simulated laser scan"""
        scan_msg = LaserScan()
        scan_msg.header.stamp = self.get_clock().now().to_msg()
        scan_msg.header.frame_id = 'laser_frame'

        scan_msg.angle_min = -np.pi / 2
        scan_msg.angle_max = np.pi / 2
        scan_msg.angle_increment = np.pi / 180  # 1 degree
        scan_msg.time_increment = 0.0
        scan_msg.scan_time = 0.1
        scan_msg.range_min = 0.1
        scan_msg.range_max = 10.0

        # Calculate number of ranges
        num_ranges = int((scan_msg.angle_max - scan_msg.angle_min) / scan_msg.angle_increment) + 1
        scan_msg.ranges = [float('inf')] * num_ranges

        # Add simulated obstacles to the scan
        for obs in self.obstacles:
            # Calculate relative position of obstacle to robot
            rel_x = obs['x'] - self.robot_x
            rel_y = obs['y'] - self.robot_y
            distance = math.sqrt(rel_x**2 + rel_y**2)
            angle = math.atan2(rel_y, rel_x)

            # Check if obstacle is in the laser's field of view
            if scan_msg.angle_min <= angle <= scan_msg.angle_max:
                # Calculate which beam this obstacle falls into
                beam_index = int((angle - scan_msg.angle_min) / scan_msg.angle_increment)
                if 0 <= beam_index < len(scan_msg.ranges):
                    # Account for obstacle radius
                    obstacle_distance = distance - obs['radius']
                    if obstacle_distance < scan_msg.ranges[beam_index]:
                        scan_msg.ranges[beam_index] = obstacle_distance

        # Add some noise and infinite distances for free space
        for i in range(len(scan_msg.ranges)):
            if scan_msg.ranges[i] == float('inf'):
                # Random free space distance or just set to max range
                if np.random.random() > 0.1:  # 90% of the time, set to max range
                    scan_msg.ranges[i] = scan_msg.range_max
            else:
                # Add some noise to the distance measurement
                scan_msg.ranges[i] += np.random.normal(0, 0.05)
                # Ensure it's within valid range
                scan_msg.ranges[i] = max(scan_msg.range_min,
                                        min(scan_msg.range_max, scan_msg.ranges[i]))

        return scan_msg

    def publish_odometry(self):
        """Publish robot odometry"""
        odom_msg = Odometry()
        odom_msg.header.stamp = self.get_clock().now().to_msg()
        odom_msg.header.frame_id = 'odom'
        odom_msg.child_frame_id = 'base_footprint'

        # Set position
        odom_msg.pose.pose.position.x = self.robot_x
        odom_msg.pose.pose.position.y = self.robot_y
        odom_msg.pose.pose.position.z = 0.0

        # Convert theta to quaternion
        q = R.from_euler('z', self.robot_theta).as_quat()
        odom_msg.pose.pose.orientation.x = q[0]
        odom_msg.pose.pose.orientation.y = q[1]
        odom_msg.pose.pose.orientation.z = q[2]
        odom_msg.pose.pose.orientation.w = q[3]

        # Set velocity (zero for now)
        odom_msg.twist.twist.linear.x = 0.0
        odom_msg.twist.twist.linear.y = 0.0
        odom_msg.twist.twist.angular.z = 0.0

        self.odom_pub.publish(odom_msg)

    def timer_callback(self):
        """Main timer callback"""
        if self.test_active:
            # Check if test duration has passed
            current_time = self.get_clock().now().nanoseconds / 1e9
            if self.test_start_time is not None:
                elapsed = current_time - self.test_start_time
                if elapsed > self.test_duration:
                    self.get_logger().info('Test completed after {:.2f} seconds'.format(elapsed))
                    self.test_active = False
                    return

            # Generate and publish sensor data
            pointcloud_msg = self.generate_pointcloud()
            self.pointcloud_pub.publish(pointcloud_msg)

            laser_scan_msg = self.generate_laser_scan()
            self.laser_scan_pub.publish(laser_scan_msg)

            self.publish_odometry()

            # Log test status
            self.get_logger().info(
                f'Test running... Robot at ({self.robot_x:.2f}, {self.robot_y:.2f}), '
                f'Obstacles detected: {len(self.obstacles)}'
            )

    def run_test(self):
        """Run the perception integration test"""
        self.get_logger().info('Starting perception integration test...')

        # Simulate robot movement
        self.robot_x = 0.0
        self.robot_y = 0.0
        self.robot_theta = 0.0

        # Set a navigation goal
        goal_msg = PoseStamped()
        goal_msg.header.stamp = self.get_clock().now().to_msg()
        goal_msg.header.frame_id = 'map'
        goal_msg.pose.position.x = 8.0
        goal_msg.pose.position.y = 8.0
        goal_msg.pose.orientation.w = 1.0

        # For simulation, we'll just log that we're setting a goal
        self.get_logger().info('Setting navigation goal to (8.0, 8.0)')

        # Activate the test
        self.test_active = True
        self.test_start_time = self.get_clock().now().nanoseconds / 1e9


def main(args=None):
    rclpy.init(args=args)

    test_node = PerceptionIntegrationTestNode()

    # Run the test
    test_node.run_test()

    try:
        rclpy.spin(test_node)
    except KeyboardInterrupt:
        pass
    finally:
        test_node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()