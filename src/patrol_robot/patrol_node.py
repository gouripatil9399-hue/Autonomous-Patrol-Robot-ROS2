import rclpy
from rclpy.node import Node
from nav2_simple_commander.robot_navigator import BasicNavigator 
from geometry_msgs.msg import PoseStamped 
from.waypoint_manager import WaypointManager 

class PatrolNode(Node):

  def_init_(self):
     super()._init_('patrol_node')
     self .navigator = BasicNavigator()
     self .manager = WaypointManager()
     self.get_logger().info('Autonomous Patrol Started')
def main(args=None):
  rcly.init(args=args)
  node = Patrol node()
  rcly.spin(node)
  node.destory_node()
  rclpy. shutdown ()
if_name_=='_Main_':
main()


