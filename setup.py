from setuptools import find_packages, setup

package_name = 'xq_servo_ros2'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools', 'python-can', 'canopen'],
    zip_safe=True,
    maintainer='XQ-POWER Engineering',
    maintainer_email='sales@xqservo.com',
    description='ROS 2 driver node for XQ-POWER industrial smart actuators',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'servo_node = xq_servo_ros2.servo_node:main',
        ],
    },
)
