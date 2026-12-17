import os

from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    config_file = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'iki_kaplumbaga.yaml'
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
            parameters=[config_file]
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[config_file]
        ),

    ])
