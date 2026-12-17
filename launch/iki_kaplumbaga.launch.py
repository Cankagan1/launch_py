import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    yaml_dosyasi = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'params.yaml'
    )

    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim'
        ),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim'
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[yaml_dosyasi]
        ),
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[yaml_dosyasi]
        ),
    ])
