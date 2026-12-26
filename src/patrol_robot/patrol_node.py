import rclpy
from rclpy.node import sin,cos
from nav2_simple_commander.robot_navigator import BasicNavigator,TaskResult  
from.waypoint_manager import WaypointManager 

  def main():
    rclpy.init()
     navigator = BasicNavigator()
     manager = WaypointManager()
navigator.WaituntilNav2Active ()
while rclpy.ok():
  for x,y,yaw in manager.get_waypoint():
    goal=PoseStamped()
    goal.header,frame_id='map'
    goal.geader.stamp=navigato.get_clock().now().to
