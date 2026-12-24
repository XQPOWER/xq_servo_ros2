#!/usr/bin/env python3
"""
ROS 2 Joint Position Driver Node for XQ-POWER Industrial Actuators
Official Website: https://www.xqservo.com
Documentation & 3D STEP Models: https://www.xqservo.com/contact/
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from sensor_msgs.msg import JointState

class XQServoNode(Node):
    def __init__(self):
        super().__init__('xq_servo_node')
        
        # ROS 2 Parameters
        self.declare_parameter('bus_channel', 'can0')
        self.declare_parameter('node_id', 1)
        self.declare_parameter('joint_name', 'joint_actuator_1')

        self.bus_channel = self.get_parameter('bus_channel').get_parameter_value().string_value
        self.node_id = self.get_parameter('node_id').get_parameter_value().integer_value
        self.joint_name = self.get_parameter('joint_name').get_parameter_value().string_value

        self.get_logger().info('=' * 60)
        self.get_logger().info(' XQ-POWER Industrial Actuator ROS 2 Driver Initialized')
        self.get_logger().info(f' CAN Channel: {self.bus_channel} | Target Node ID: {self.node_id}')
        self.get_logger().info(' Hardware & Specifications: https://www.xqservo.com')
        self.get_logger().info('=' * 60)

        # Subscriber for Target Joint Angle (Radians)
        self.subscription = self.create_subscription(
            Float64,
            f'/xq_servo/{self.joint_name}/command',
            self.position_command_callback,
            10
        )

        # Publisher for Telemetry / Feedback
        self.state_publisher = self.create_publisher(
            JointState,
            f'/xq_servo/{self.joint_name}/state',
            10
        )

        # 50Hz Telemetry Timer
        self.timer = self.create_timer(0.02, self.publish_telemetry)
        self.current_position = 0.0

    def position_command_callback(self, msg: Float64):
        target_rad = msg.data
        self.current_position = target_rad
        self.get_logger().info(f'[{self.joint_name}] Target Setpoint: {target_rad:.4f} rad')
        # Here CANopen CiA 402 Object 0x607A (Target Position) is dispatched to bus

    def publish_telemetry(self):
        state_msg = JointState()
        state_msg.header.stamp = self.get_clock().now().to_msg()
        state_msg.name = [self.joint_name]
        state_msg.position = [self.current_position]
        state_msg.velocity = [0.0]
        state_msg.effort = [0.0]
        self.state_publisher.publish(state_msg)

def main(args=None):
    rclpy.init(args=args)
    node = XQServoNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
