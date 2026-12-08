from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([

        DeclareLaunchArgument('publish_frequency', default_value='8.0'),
        DeclareLaunchArgument('overflow_threshold', default_value='80'),
        DeclareLaunchArgument('topic_name', default_value='even_numbers'),
        DeclareLaunchArgument('overflow_topic', default_value='overflow'),
        DeclareLaunchArgument('publisher_name', default_value='even_pub'),
        DeclareLaunchArgument('listener_name', default_value='overflow_listener'),

        Node(
            package='super_samozhenova_study_pkg',
            executable='even_number_publisher',
            name=LaunchConfiguration('publisher_name'),
            output='screen',
            parameters=[{
                'publish_frequency': LaunchConfiguration('publish_frequency'),
                'overflow_threshold': LaunchConfiguration('overflow_threshold'),
                'topic_name': LaunchConfiguration('topic_name')
            }],
            remappings=[
                ('overflow', LaunchConfiguration('overflow_topic'))
            ]
        ),

        Node(
            package='super_samozhenova_study_pkg',
            executable='overflow_listener',
            name=LaunchConfiguration('listener_name'),
            output='screen',
            remappings=[
                ('overflow', LaunchConfiguration('overflow_topic'))
            ]
        )

    ])
