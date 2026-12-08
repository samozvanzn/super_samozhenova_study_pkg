from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():

    mode = LaunchConfiguration('mode')

    return LaunchDescription([

        DeclareLaunchArgument(
            'mode',
            default_value='default',
            choices=['default', 'fast', 'slow']
        ),

        DeclareLaunchArgument(
            'publish_frequency',
            default_value=PythonExpression([
                "20.0 if '", mode, "' == 'fast' else 5.0 if '",
                mode, "' == 'slow' else 8.0"
            ])
        ),

        DeclareLaunchArgument(
            'overflow_threshold',
            default_value=PythonExpression([
                "50 if '", mode, "' == 'fast' else 150 if '",
                mode, "' == 'slow' else 80"
            ])
        ),

        DeclareLaunchArgument(
            'topic_name',
            default_value=PythonExpression([
                "'/even_numbers_fast' if '", mode,
                "' == 'fast' else '/even_numbers_slow' if '",
                mode, "' == 'slow' else 'even_numbers'"
            ])
        ),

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
