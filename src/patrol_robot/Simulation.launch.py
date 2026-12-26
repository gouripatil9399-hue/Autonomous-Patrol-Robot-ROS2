form launch import LaunchDescription
from launcha.action import IncludeLaunchDescription
from launch.launcha_description_sources import PythonLaunchDescriptionSource
from launch_ros.sustitution import FindPackageShare
from launch, substitutions import PathJoinSubstitution
def generate_launch_description():
  return LaunchDescription([
    IncludeLaunchDescription(
      PythonLaunchDescriptionSource(
        pathJoinSubstion([
          FindPackageShare('turtlebot3_gazebo'),
          'launch',
          'turtlebo3_world.launch.py
        ])
      )
    )
  ])
