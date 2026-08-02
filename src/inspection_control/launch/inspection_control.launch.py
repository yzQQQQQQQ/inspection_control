import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    package_share = get_package_share_directory(
        'inspection_control'
    )
    config_file = os.path.join(
        package_share,
        'config',
        'velocity_limits.yaml'
    )

    return LaunchDescription([
        Node(
            package='inspection_control',
            executable='velocity_publisher',
            name='velocity_publisher',
            output='screen'
        ),
        Node(
            package='inspection_control',
            executable='velocity_limiter',
            name='velocity_limiter',
            parameters=[config_file],
            output='screen'
        ),
        Node(
            package='inspection_control',
            executable='velocity_monitor',
            name='velocity_monitor',
            output='screen'
        ),
    ])
