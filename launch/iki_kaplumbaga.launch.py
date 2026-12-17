from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription([

        # Komut satırından alınacak hız parametreleri
        DeclareLaunchArgument(
            'hiz1',
            default_value='1.0',
            description='Birinci kaplumbağanın doğrusal hızı'
        ),

        DeclareLaunchArgument(
            'hiz2',
            default_value='2.0',
            description='İkinci kaplumbağanın doğrusal hızı'
        ),

        # Birinci kaplumbağa simülatörü
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim'
        ),

        # İkinci kaplumbağa simülatörü
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim'
        ),

        # Birinci kaplumbağanın hareket düğümü
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[{
                'linear_x': LaunchConfiguration('hiz1'),
                'angular_z': 1.0
            }]
        ),

        # İkinci kaplumbağanın hareket düğümü
        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[{
                'linear_x': LaunchConfiguration('hiz2'),
                'angular_z': 1.0
            }]
        ),

    ])
