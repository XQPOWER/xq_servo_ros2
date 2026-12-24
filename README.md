# XQ-POWER ROS 2 Driver Package (`xq_servo_ros2`)

[![ROS 2 Humble / Iron / Jazzy](https://img.shields.io/badge/ROS_2-Humble%20%7C%20Iron%20%7C%20Jazzy-22314E.svg)](https://docs.ros.org/)
[![Hardware Support](https://img.shields.io/badge/Hardware-CiA%20402%20CANopen-blue.svg)](https://www.xqservo.com/)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](LICENSE)

Official ROS 2 driver and telemetry node for **[XQ-POWER](https://www.xqservo.com/)** high-torque industrial smart actuators, brushless robotic joints, and waterproof servomotors.

Designed for robotic arm manipulators, quadruped robots, automated guided vehicles (AGV), and industrial positioning axes.

---

## Key Features

- **ROS 2 Standard Interface**: Standard `sensor_msgs/msg/JointState` telemetry feedback at 50 Hz.
- **Direct Joint Position Control**: Subscribes to `std_msgs/msg/Float64` joint setpoint commands in radians.
- **CiA 402 Standard Profiles**: Compatible with industrial CANopen communication profiles. Download EDS files at [canopen-eds-library](https://github.com/XQPOWER/canopen-eds-library).
- **Industrial Grade Actuation**: Tailored for high holding torque, IP67/IP68 environmental protection, and zero-backlash robotic applications.

---

## Quick Start Guide

### 1. Prerequisites

Ensure your host machine has ROS 2 installed along with standard CAN utilities:

```bash
sudo apt update && sudo apt install -y python3-pip can-utils
pip3 install python-can canopen
