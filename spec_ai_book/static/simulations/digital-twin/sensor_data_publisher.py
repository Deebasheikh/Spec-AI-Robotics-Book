#!/usr/bin/env python3

"""
Sensor Data Publisher for Digital Twin Simulation

This script demonstrates how to publish sensor data that would typically come from Gazebo simulation.
It publishes mock sensor data that can be visualized in the Unity digital twin.
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan, Imu, Image, CameraInfo
from geometry_msgs.msg import PointStamped
from std_msgs.msg import Header
import numpy as np
import math


class SensorDataPublisher(Node):
    def __init__(self):
        super().__init__('sensor_data_publisher')

        # Create publishers for different sensor types
        self.lidar_publisher = self.create_publisher(LaserScan, '/scan', 10)
        self.imu_publisher = self.create_publisher(Imu, '/imu/data', 10)
        self.camera_publisher = self.create_publisher(Image, '/camera/image_raw', 10)
        self.camera_info_publisher = self.create_publisher(CameraInfo, '/camera/camera_info', 10)

        # Timer for publishing data
        self.timer = self.create_timer(0.1, self.publish_sensor_data)  # 10Hz

        self.get_logger().info('Sensor Data Publisher node started')

        # Initialize some variables for simulation
        self.scan_angle = 0.0
        self.imu_orientation = 0.0

    def publish_sensor_data(self):
        """Publish mock sensor data"""
        self.publish_lidar_data()
        self.publish_imu_data()
        self.publish_camera_data()
        self.publish_camera_info()

    def publish_lidar_data(self):
        """Publish mock LiDAR scan data"""
        msg = LaserScan()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'lidar_frame'

        # LiDAR parameters
        msg.angle_min = -math.pi
        msg.angle_max = math.pi
        msg.angle_increment = 2 * math.pi / 360  # 1 degree resolution
        msg.time_increment = 0.0
        msg.scan_time = 0.1
        msg.range_min = 0.1
        msg.range_max = 10.0

        # Generate mock scan data with some obstacles
        num_readings = 360
        msg.ranges = []

        for i in range(num_readings):
            angle = msg.angle_min + i * msg.angle_increment + self.scan_angle
            # Create a simple environment with some obstacles
            distance = 5.0 + 2.0 * math.sin(3 * angle)  # Circular pattern
            msg.ranges.append(distance)

        self.lidar_publisher.publish(msg)
        self.scan_angle += 0.01  # Rotate the pattern slowly

    def publish_imu_data(self):
        """Publish mock IMU data"""
        msg = Imu()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'imu_frame'

        # Set orientation (simplified)
        msg.orientation.x = 0.0
        msg.orientation.y = 0.0
        msg.orientation.z = math.sin(self.imu_orientation / 2.0)
        msg.orientation.w = math.cos(self.imu_orientation / 2.0)

        # Set angular velocity (simplified)
        msg.angular_velocity.x = 0.1 * math.sin(self.imu_orientation)
        msg.angular_velocity.y = 0.05 * math.cos(self.imu_orientation)
        msg.angular_velocity.z = 0.0

        # Set linear acceleration (simplified)
        msg.linear_acceleration.x = 9.8 * math.sin(self.imu_orientation)
        msg.linear_acceleration.y = 0.0
        msg.linear_acceleration.z = 9.8 * math.cos(self.imu_orientation)

        # Set covariance matrices to indicate unknown/no correlation
        msg.orientation_covariance = [0.0] * 9
        msg.angular_velocity_covariance = [0.0] * 9
        msg.linear_acceleration_covariance = [0.0] * 9

        self.imu_publisher.publish(msg)
        self.imu_orientation += 0.02  # Slowly change orientation

    def publish_camera_data(self):
        """Publish mock camera data"""
        msg = Image()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_frame'

        # Set image parameters
        msg.height = 480
        msg.width = 640
        msg.encoding = 'rgb8'
        msg.is_bigendian = False
        msg.step = 640 * 3  # Width * bytes per pixel

        # Create a simple mock image (just a gradient for now)
        # In a real implementation, this would come from Gazebo camera
        total_pixels = msg.height * msg.width
        msg.data = list(range(0, total_pixels * 3, 3))  # Simple gradient
        msg.data = msg.data[:total_pixels * 3]  # Ensure correct size

        self.camera_publisher.publish(msg)

    def publish_camera_info(self):
        """Publish camera info"""
        msg = CameraInfo()
        msg.header = Header()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'camera_frame'

        # Set camera parameters
        msg.height = 480
        msg.width = 640
        msg.distortion_model = 'plumb_bob'

        # Mock camera matrix (intrinsic parameters)
        msg.k = [640.0, 0.0, 320.0, 0.0, 640.0, 240.0, 0.0, 0.0, 1.0]  # 3x3 matrix flattened
        msg.r = [1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]  # 3x3 rectification matrix flattened
        msg.p = [640.0, 0.0, 320.0, 0.0, 0.0, 640.0, 240.0, 0.0, 0.0, 0.0, 1.0, 0.0]  # 3x4 projection matrix flattened

        # No distortion coefficients
        msg.d = [0.0, 0.0, 0.0, 0.0, 0.0]

        self.camera_info_publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)

    sensor_publisher = SensorDataPublisher()

    try:
        rclpy.spin(sensor_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        sensor_publisher.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()