from launch import LaunchDescription
from launch_ros.action import Nade
def generate_launch_description():
  return LaunchaDescription([
    Node(
      package='slam_toolbox'.
      executable='async_slam_toolbox_node',
      name='slam_toolbox',
      output='screen',
      parameters=[
        {'use_sim_time': True}
      ]
    )
  ])
