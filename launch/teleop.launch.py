from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='teleop_twist_keyboard',
            executable='teleop_twist_keyboard',
            name='teleop',
            output='screen',
            launch_prefix ='xterm -e',
            remappings=[
                ('cmd_vel', '/diff_cont/cmd_vel_unstamped'),
            ],
        ),
    ])

